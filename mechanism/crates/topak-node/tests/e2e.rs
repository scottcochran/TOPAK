//! End to end: three replicas in one process, the pinned Cedar floor, the real compiled bundle
//! (WASM, no sidecar), the in-memory transport, and the demo tool over MCP.
//!
//! Requires `scripts/build-bundle.sh` to have produced a bundle in `mechanism/bundles/`.

use std::collections::{BTreeMap, BTreeSet};
use std::path::PathBuf;
use std::sync::Arc;
use std::time::Duration;

use ed25519_dalek::{Signer, SigningKey};
use serde_json::{Value, json};
use tokio::sync::mpsc;
use topak_bundle::{BundleTier, LocalBundles};
use topak_core::action::{Action, tool_id};
use topak_core::admit::BundleOutcome;
use topak_core::authentic::{Signed, signing_bytes};
use topak_core::control::{CONTROL_PURPOSE, ControlAction, ControlRequest};
use topak_core::rules::*;
use topak_core::state::*;
use topak_core::*;
use topak_floor::Floor;
use topak_mcp::proto::{AgentOp, AgentRequest, AgentResponse};
use topak_mcp::toolhost::{ToolHost, ToolSpec};
use topak_node::driver::Driver;
use topak_node::mechanism::{BoxFuture, BundleDecider, Mechanism, Parts};
use topak_node::net::{ChannelNet, Hub};
use topak_node::ops::OperatorOp;
use topak_transport::{Memory, RecordKind, Transport};

// ---- fixture ---------------------------------------------------------------------------------

struct Keys {
    anchors: Vec<SigningKey>,
    bg: Vec<SigningKey>,
    /// The bundle key (ADR-0044 §1): the fixture signs its copy of the bundle with it.
    bundle: SigningKey,
    /// The operator seats' keys, by seat (ADR-0050 §3): three in Build and three in Run.
    ops: BTreeMap<String, SigningKey>,
    /// The identity provider that vouches for them. Its key is issued in the rules.
    idp: SigningKey,
}

const OPERATORS: [(&str, Domain); 6] = [
    ("op1", Domain::Build),
    ("op2", Domain::Build),
    ("op3", Domain::Build),
    ("opr1", Domain::Run),
    ("opr2", Domain::Run),
    ("opr3", Domain::Run),
];

fn key() -> SigningKey {
    SigningKey::generate(&mut rand::rngs::OsRng)
}

fn pubhex(k: &SigningKey) -> String {
    hex::encode(k.verifying_key().to_bytes())
}

fn sign(k: &SigningKey, purpose: &str, body: &Value) -> Signed {
    Signed { key: pubhex(k), sig: hex::encode(k.sign(&signing_bytes(purpose, body)).to_bytes()) }
}

struct Fixture {
    dir: PathBuf,
    corpus_obj: Digest,
    /// An object in Run's root and not in Build's (ADR-0040 §3).
    run_obj: Digest,
    tool: String,
    /// The demo binary's `sleep`, on Run's allowlist. `tool` is not: it is break-glass's.
    run_tool: String,
    tools: BTreeMap<String, ToolSpec>,
    params: Params,
    rules: Rules,
    keys: Keys,
    bundle_rev: Digest,
    /// Further revisions the real tier holds: the built bundle's policy with this data, under
    /// this revision name. They stand for revisions promoted and signed beside the built one.
    extra_bundles: Vec<(String, Value)>,
    /// Run tools hosted as Wasm modules, for the tests that pass a result by handle.
    wasm: Option<Arc<topak_contain::wasmtool::WasmToolHost>>,
}

async fn fixture(name: &str) -> Fixture {
    let dir = std::env::temp_dir().join(format!("topak-e2e-{name}-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&dir);
    std::fs::create_dir_all(dir.join("corpus")).unwrap();
    let content = b"---- MODULE Lease ----\n";
    let corpus_obj = Digest::of(content);
    std::fs::write(dir.join("corpus").join(&corpus_obj.0), content).unwrap();

    let bin = PathBuf::from(env!("CARGO_BIN_EXE_topak-demo-tool"));
    let (bin_digest, tdigest) = ToolHost::digest_of(&bin, &[], "wordcount").await.unwrap();
    let tool = tool_id("wordcount", &tdigest);
    let (_, sdigest) = ToolHost::digest_of(&bin, &[], "sleep").await.unwrap();
    let run_tool = tool_id("sleep", &sdigest);
    let spec = |mcp_tool: &str| ToolSpec {
        command: bin.clone(),
        args: vec![],
        binary_sha256: bin_digest.clone(),
        mcp_tool: mcp_tool.into(),
    };
    let tools = BTreeMap::from([(tool.clone(), spec("wordcount")), (run_tool.clone(), spec("sleep"))]);
    let run_content = b"valve v7: closed is safe\n";
    let run_obj = Digest::of(run_content);
    std::fs::write(dir.join("corpus").join(&run_obj.0), run_content).unwrap();

    let params = Params {
        corpus: BTreeSet::from([corpus_obj.clone()]),
        build_tools: BTreeSet::from([tool.clone()]),
        run_tools: BTreeSet::from([run_tool.clone()]),
        run_root: BTreeSet::from([run_obj.clone()]),
        wasm_tools: BTreeSet::new(),
        round_bound: 50,
        lease_margin_ms: 100,
        after_topic_limit: 3,
        run_round_bound: None,
    };

    let keys = Keys {
        anchors: (0..3).map(|_| key()).collect(),
        bg: (0..2).map(|_| key()).collect(),
        bundle: key(),
        ops: OPERATORS.iter().map(|(s, _)| (s.to_string(), key())).collect(),
        idp: key(),
    };
    let seat =
        |d: Domain, k: topak_core::SeatKind| SeatDecl { domain: d, kind: k, cell: None, key: pubhex(&key()), rung: 0 };
    let rules = Rules {
        rules_epoch: 0,
        quorum: Quorum::All,
        min_grant: 2,
        seats: BTreeMap::from([
            ("a1".into(), seat(Domain::Build, topak_core::SeatKind::Thinker)),
            ("g1".into(), seat(Domain::Build, topak_core::SeatKind::Grant)),
            ("g2".into(), seat(Domain::Build, topak_core::SeatKind::Grant)),
            ("g3".into(), seat(Domain::Build, topak_core::SeatKind::Grant)),
            ("o1".into(), SeatDecl { cell: Some("a1".into()), ..seat(Domain::Build, topak_core::SeatKind::Observer) }),
            ("corr".into(), seat(Domain::Build, topak_core::SeatKind::Observer)), // a correlator: no cell
            ("r1".into(), seat(Domain::Run, topak_core::SeatKind::Thinker)),
            ("ro1".into(), SeatDecl { cell: Some("r1".into()), ..seat(Domain::Run, topak_core::SeatKind::Observer) }),
        ]),
        // a1 authors and also holds a grant seat, so recusal has something to refuse.
        grant_roster: ["a1", "g1", "g2", "g3"].into_iter().map(String::from).collect(),
        veto_roster: BTreeSet::from(["o1".to_string(), "corr".to_string()]),
        anchor_keys: keys.anchors.iter().map(pubhex).collect(),
        break_glass: Some(BreakGlassRules {
            roster: keys.bg.iter().map(pubhex).collect(),
            quorum: 2,
            tools: BTreeSet::from([tool.clone()]),
            actions: BTreeSet::from(["Actuate".to_string()]),
        }),
        erasure_roster: None,
        verifier_keys: BTreeSet::new(),
        bundle_keys: BTreeSet::from([pubhex(&keys.bundle)]),
        provider_keys: BTreeSet::from([pubhex(&keys.idp)]),
        inside_targets: BTreeSet::new(),
        releasers: BTreeSet::new(),
        personas: BTreeMap::new(),
        decode_observability: BTreeMap::new(),
        criterion: None,
    };

    // ADR-0050 §1: the operators. Each seat's key is its holder's.
    let mut rules = rules;
    for (name, domain) in OPERATORS {
        let decl = SeatDecl { domain, kind: topak_core::SeatKind::Operator, cell: None, key: pubhex(&keys.ops[name]), rung: 0 };
        rules.seats.insert(name.to_string(), decl);
    }

    // ADR-0044: the fixture's bundle key signs a copy of the built bundle into its own bundles
    // directory; the rules above carry the key.
    let built = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../bundles");
    let tarball = std::fs::read_dir(&built)
        .expect("run scripts/build-bundle.sh first")
        .filter_map(|e| e.ok().map(|e| e.path()))
        .find(|p| p.extension().is_some_and(|x| x == "gz"))
        .expect("run scripts/build-bundle.sh first");
    let rev = tarball.file_name().unwrap().to_string_lossy().trim_end_matches(".tar.gz").to_string();
    std::fs::create_dir_all(dir.join("bundles")).unwrap();
    std::fs::copy(&tarball, dir.join("bundles").join(format!("{rev}.tar.gz"))).unwrap();
    let sig = topak_core::authentic::sign(
        topak_bundle::BUNDLE_PURPOSE,
        &topak_bundle::bundle_body(&rev),
        &keys.bundle.to_bytes(),
    );
    std::fs::write(dir.join("bundles").join(format!("{rev}.sig")), serde_json::to_vec(&sig).unwrap()).unwrap();
    let l = LocalBundles::load_dir(&dir.join("bundles"), &rules.bundle_keys).await.unwrap();
    let bundle_rev = l.revisions().next().expect("the signed copy loads").clone();

    Fixture { dir, corpus_obj, run_obj, tool, run_tool, tools, params, rules, keys, bundle_rev, extra_bundles: vec![], wasm: None }
}

/// A bundle that allows everything, to exercise effects the real placeholder bundle refuses.
/// It cannot widen anything: composition bounds it by the floor.
struct AllowAll;
impl BundleDecider for AllowAll {
    fn decide<'a>(&'a self, b: &'a Digest, _i: &'a Value) -> BoxFuture<'a, BundleOutcome> {
        Box::pin(async move { BundleOutcome::Allow { engine: BundleEngine::Sidecar, bundle: b.clone() } })
    }
    /// A test stub: every revision counts as verified, so grants are not refused for it.
    fn verified(&self, _rev: &Digest) -> bool {
        true
    }
    /// No entries here: a test of what a list holds uses the real tier.
    fn tool_list(&self, rev: &Digest, domain: Domain, callable: &BTreeSet<String>) -> Value {
        topak_bundle::Allowlist::default().tool_list(rev, domain, callable)
    }
    /// A stub with no entries declares no label: nothing joined, everything clear, nothing outward.
    fn label_facts(
        &self,
        _rev: &Digest,
        _kind: &str,
        action: &Action,
        round: &topak_core::labels::RoundLabels,
    ) -> Result<Option<topak_core::labels::LabelFacts>, String> {
        Ok(matches!(action, Action::Consult { .. } | Action::Actuate { .. })
            .then(|| topak_core::labels::LabelFacts::unlabelled(&round.clear_set)))
    }
    fn input_types(&self, _rev: &Digest, _tool: &str) -> BTreeMap<String, String> {
        BTreeMap::new()
    }
    fn run_entries(&self, _rev: &Digest) -> BTreeSet<String> {
        BTreeSet::new()
    }
    /// No test here hosts a Wasm tool.
    fn channel(&self, _rev: &Digest, _tool: &str) -> Option<topak_contain::wasmtool::Channel> {
        None
    }
}

struct Cluster {
    nodes: Vec<Arc<Mechanism>>,
    hub: Arc<Hub>,
}

async fn cluster(f: &Fixture, real_bundle: bool) -> Cluster {
    let hub = Arc::new(Hub::default());
    let floor_exc = Floor::load().unwrap().exception_count();
    let mut nodes = Vec::new();
    for id in 1..=3u32 {
        let (prop_tx, prop_rx) = mpsc::channel(1024);
        let (in_tx, in_rx) = mpsc::channel(8192);
        hub.register(id, in_tx);
        let bundle: Box<dyn BundleDecider> = if real_bundle {
            let bundles = f.dir.join("bundles");
            let mut local = LocalBundles::load_dir(&bundles, &f.rules.bundle_keys).await.unwrap();
            let built = std::fs::read(bundles.join(format!("{}.tar.gz", f.bundle_rev.0))).unwrap();
            for (revision, data) in &f.extra_bundles {
                let wasm = topak_bundle::read_bundle_tarball(&built).unwrap().wasm;
                let files = topak_bundle::BundleFiles { revision: revision.clone(), wasm, data: data.clone() };
                let issued = topak_bundle::Issued {
                    inside_targets: f.rules.inside_targets.clone(),
                    releasers: f.rules.releasers.clone(),
                };
                local.insert_issued(files, &issued).await.expect("the revision's allowlist is well-formed");
            }
            Box::new(BundleTier::new(None, local))
        } else {
            Box::new(AllowAll)
        };
        let mech = Mechanism::new(Parts {
            id,
            params: f.params.clone(),
            genesis: State::genesis(f.rules.clone(), floor_exc).unwrap(),
            floor: Floor::load().unwrap(),
            bundle,
            transport: Transport::Memory(Memory::default()),
            tools: ToolHost::new(f.tools.clone()),
            corpus_dir: f.dir.join("corpus"),
            data_dir: f.dir.join(format!("n{id}")),
            proposals: prop_tx,
            wasm_tools: f.wasm.clone(),
            contain: None,
        })
        .unwrap();
        let mut pcfg = topak_paxos::Config::new(id, vec![1, 2, 3]);
        pcfg.heartbeat_ms = 20;
        pcfg.election_timeout_ms = 150;
        let net = Arc::new(ChannelNet { id, hub: hub.clone() });
        tokio::spawn(
            Driver { replica: topak_paxos::Replica::new(pcfg), wal: None, net, mech: mech.clone() }.run(in_rx, prop_rx),
        );
        topak_node::spawn_sweeper(mech.clone());
        nodes.push(mech);
    }
    // Trace validation (ADR-0045 T-0045-28, stage 1): with TOPAK_TRACE_DIR set, replica 1's
    // every `apply` is recorded for `spec/Mechanism.tla`; the others converge to the same state.
    let fixture = f.dir.file_name().unwrap().to_string_lossy().to_string();
    let fixture = fixture
        .strip_prefix("topak-e2e-")
        .unwrap_or(&fixture)
        .rsplit_once('-')
        .map(|(n, _pid)| n.to_string())
        .unwrap_or(fixture);
    if let Some(name) = topak_core::trace::name_from_env(&format!("e2e-{fixture}")) {
        nodes[0].state.write().unwrap().trace = Some(name);
    }
    let c = Cluster { nodes, hub };
    seat_operators(&c.nodes[0], f).await;
    c
}

/// A sign-on assertion for an operator seat (ADR-0050 §3): the provider's signature over the
/// seat's key and its current fence, as this replica's state has it.
fn sign_on(m: &Mechanism, f: &Fixture, seat: &str) -> Signed {
    let st = m.state.read().unwrap();
    let last = st.last_lease.get(seat).copied().unwrap_or(0);
    let body = topak_core::control::sign_on_body(&st.chain, &pubhex(&f.keys.ops[seat]), st.epoch, last);
    sign(&f.keys.idp, topak_core::control::SIGN_ON_PURPOSE, &body)
}

/// The BOOTSTRAP path's one use (ADR-0050 §2): a first seating. Every operator seat that holds no
/// live lease is seated, each on a sign-on assertion, standing in for the quorum that would.
async fn seat_operators(m: &Mechanism, f: &Fixture) {
    for (name, _) in OPERATORS {
        let (live, round, bundle) = {
            let st = m.state.read().unwrap();
            (st.live_by_seat.contains_key(name), st.last_round.get(name).copied().unwrap_or(0) + 1, f.bundle_rev.clone())
        };
        if live {
            continue;
        }
        let r = m
            .operate(OperatorOp::Grant {
                principal: format!("person-{name}"),
                seat: name.into(),
                persona: Digest::of(format!("persona of {name}").as_bytes()),
                bundle,
                confinement: topak_core::lease::Confinement { digest: Digest::of(b"none"), rung: 0 },
                alphabet: BTreeSet::new(),
                ttl_ms: 3_600_000,
                round,
                role: RoundRole::Author,
                task_label: None,
                task_labels_allowed: None,
                sign_on: Some(sign_on(m, f, name)),
            })
            .await;
        assert_eq!(r["ok"], true, "seating {name}: {r}");
    }
}

/// One signed request from an operator seat (ADR-0050 §4), as its holder would send it.
async fn control(m: &Mechanism, f: &Fixture, op: &str, action: ControlAction) -> Value {
    control_with(m, f, op, action, None, None).await
}

async fn control_with(
    m: &Mechanism,
    f: &Fixture,
    op: &str,
    action: ControlAction,
    assertion: Option<Signed>,
    task: Option<String>,
) -> Value {
    static CTR: std::sync::atomic::AtomicU64 = std::sync::atomic::AtomicU64::new(0);
    let ctr = CTR.fetch_add(1, std::sync::atomic::Ordering::SeqCst) + 1;
    let (chain, epoch) = {
        let st = m.state.read().unwrap();
        (st.chain.clone(), st.epoch)
    };
    let request = ControlRequest { operator: op.into(), epoch, ctr, action };
    let sig = sign(&f.keys.ops[op], CONTROL_PURPOSE, &request.body(&chain));
    m.operate(OperatorOp::Control { request, sig, assertion, task }).await
}

/// The first operator of a seat's domain: who a test asks to act on that seat.
fn operator_of(m: &Mechanism, seat: &str) -> &'static str {
    match m.state.read().unwrap().rules.seat_domain(seat) {
        Some(Domain::Run) => "opr1",
        _ => "op1",
    }
}

/// An operator ends a seat's round: a deny, local and attributed.
async fn end_round(m: &Mechanism, f: &Fixture, seat: &str) -> Value {
    control(m, f, operator_of(m, seat), ControlAction::EndRound { target: seat.into() }).await
}

async fn grant(
    m: &Mechanism,
    f: &Fixture,
    seat: &str,
    round: Round,
    role: RoundRole,
    alphabet: &[ActionKind],
    ttl_ms: u64,
) -> String {
    // ADR-0050 §2: a seat's first lease is a seating, and its next round is an operator's.
    if is_successor(m, f, seat) {
        let r = control(m, f, operator_of(m, seat), regrant(seat, round, alphabet, ttl_ms)).await;
        assert_eq!(r["ok"], true, "regrant {seat}: {r}");
        return r["token"].as_str().unwrap().to_string();
    }
    let r = m
        .operate(OperatorOp::Grant {
            principal: format!("principal-{seat}"),
            seat: seat.into(),
            persona: Digest::of(b"persona"),
            bundle: f.bundle_rev.clone(),
            confinement: topak_core::lease::Confinement { digest: Digest::of(b"none"), rung: 0 },
            alphabet: alphabet.iter().copied().collect(),
            ttl_ms,
            round,
            role,
            task_label: None,
            task_labels_allowed: None,
            sign_on: None,
        })
        .await;
    assert_eq!(r["ok"], true, "grant {seat}: {r}");
    assert_eq!(r["contained"], false, "rung 0 is Mediated, always");
    r["token"].as_str().unwrap().to_string()
}

/// Whether a lease for `seat` under the fixture's one binding is a successor grant: the seat is
/// seated with that binding, and two operators of its domain are live to make it.
fn is_successor(m: &Mechanism, f: &Fixture, seat: &str) -> bool {
    let st = m.state.read().unwrap();
    let Some(domain) = st.rules.seat_domain(seat) else { return false };
    st.seatings.get(seat).is_some_and(|s| {
        s.principal == format!("principal-{seat}") && s.persona == Digest::of(b"persona") && s.bundle == f.bundle_rev
    }) && st.live_operators(domain).len() >= 2
}

/// A successor grant with no task: its label is declared, and is the empty one.
fn regrant(seat: &str, round: Round, alphabet: &[ActionKind], ttl_ms: u64) -> ControlAction {
    ControlAction::Regrant {
        target: seat.into(),
        round,
        alphabet: alphabet.iter().copied().collect(),
        ttl_ms,
        task: None,
        task_label: Some(BTreeSet::new()),
        sign_on: None,
    }
}

async fn act(m: &Mechanism, token: &str, action: Action) -> AgentResponse {
    m.act(AgentRequest { token: token.into(), op: AgentOp::Act { action } }).await
}

fn deny_reason(r: &AgentResponse) -> String {
    assert!(!r.admitted, "expected a deny, got {}", r.detail);
    r.detail["reason"].to_string()
}

const AUTHOR: &[ActionKind] =
    &[ActionKind::Read, ActionKind::Draft, ActionKind::Invoke, ActionKind::Emit, ActionKind::Submit];
const VOTER: &[ActionKind] = &[ActionKind::Read, ActionKind::Emit, ActionKind::Vote];
const RUN: &[ActionKind] = &[ActionKind::Consult, ActionKind::Actuate, ActionKind::Report];
const RUN_OBS: &[ActionKind] = &[ActionKind::Consult, ActionKind::Report];

fn heartbeat(topic: &str, watermark: u64) -> Value {
    json!({ "heartbeat": { "topic": topic, "watermark": watermark } })
}

async fn settle(c: &Cluster) {
    // Wait until every live replica has applied the same prefix.
    for _ in 0..200 {
        tokio::time::sleep(Duration::from_millis(20)).await;
        let isolated = c.hub.isolated.lock().unwrap().clone();
        let applied: BTreeSet<u64> = c
            .nodes
            .iter()
            .filter(|m| !isolated.contains(&m.id))
            .map(|m| m.state.read().unwrap().last_applied)
            .collect();
        if applied.len() == 1 {
            return;
        }
    }
}

fn state_json(m: &Mechanism) -> Value {
    serde_json::to_value(&*m.state.read().unwrap()).unwrap()
}

fn memory(m: &Mechanism) -> &Memory {
    match &m.transport {
        Transport::Memory(mem) => mem,
        _ => unreachable!(),
    }
}

fn ws_file(f: &Fixture, node: u32, seat: &str, epoch: Epoch, round: Round, rel: &str) -> PathBuf {
    f.dir.join(format!("n{node}")).join("workspaces").join(format!("ws-{seat}-e{epoch}-r{round}")).join(rel)
}

// ---- the build round, promotion, fencing -----------------------------------------------------

#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn build_round_promotion_and_fencing() {
    let f = fixture("build").await;
    let c = cluster(&f, true).await;
    let n1 = &c.nodes[0];

    // ---- an authoring round ----
    let a1 = grant(n1, &f, "a1", 1, RoundRole::Author, AUTHOR, 60_000).await;

    let r = act(n1, &a1, Action::Read { object: f.corpus_obj.clone() }).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["floor"], json!(["B1-read-corpus"]));
    assert_eq!(r.detail["engine"], "local_wasm", "no sidecar: the lease's bundle ran locally");
    assert!(r.detail["result"]["content"].as_str().unwrap().contains("MODULE Lease"));

    let r = act(n1, &a1, Action::Read { object: Digest::of(b"not in the corpus") }).await;
    assert!(deny_reason(&r).contains("FloorNoPermit"), "outside the corpus root, and no forbid fired: {}", r.detail);

    let r = act(n1, &a1, Action::Draft { target: "spec/Lease.tla".into(), content: "VARIABLES lease\n".into() }).await;
    assert!(r.admitted, "{}", r.detail);
    assert!(ws_file(&f, 1, "a1", 0, 1, "spec/Lease.tla").exists());

    let r = act(n1, &a1, Action::Draft { target: "../escape.txt".into(), content: "x".into() }).await;
    assert!(deny_reason(&r).contains("Floor"), "{}", r.detail);

    let r = act(n1, &a1, Action::Emit { record: json!({ "note": "drafted the lease spec" }) }).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["result"]["seq"], 1);

    // Floor permits (allowlisted, inputs workspace-relative) but the bundle has no schema for
    // this tool digest and refuses: the narrowing witness, on the real bundle.
    let (name, digest) = f.tool.split_once('@').unwrap();
    let r = act(
        n1,
        &a1,
        Action::Invoke {
            tool: name.into(),
            digest: Digest(digest.into()),
            inputs: json!({ "path": "spec/Lease.tla" }).as_object().unwrap().clone(),
        },
    )
    .await;
    assert!(deny_reason(&r).contains("Bundle"), "bundle narrows what the floor permits: {}", r.detail);

    // A digest not on the allowlist: the floor refuses.
    let r = act(
        n1,
        &a1,
        Action::Invoke {
            tool: name.into(),
            digest: Digest::of(b"other build"),
            inputs: json!({ "path": "spec/Lease.tla" }).as_object().unwrap().clone(),
        },
    )
    .await;
    assert!(deny_reason(&r).contains("Floor"), "{}", r.detail);

    // Submit the workspace. Terminal for the round: the lease ends and the topic seals.
    let r = n1.act(AgentRequest { token: a1.clone(), op: AgentOp::SubmitWorkspace }).await;
    assert!(r.admitted, "{}", r.detail);
    let artifact = Digest(r.detail["result"]["submitted"].as_str().unwrap().into());
    let r = act(n1, &a1, Action::Emit { record: json!({ "late": true }) }).await;
    assert!(deny_reason(&r).contains("LeaseEnded"), "{}", r.detail);
    settle(&c).await;
    let chain = n1.state.read().unwrap().chain.clone();
    let topic = topak_core::lift::topic_name(&chain, Domain::Build, "a1", 0, 1);
    assert!(memory(n1).sealed.lock().await.contains_key(&topic));
    let records = memory(n1).topics.lock().await[&topic].clone();
    let count = |k| records.iter().filter(|r| r.kind == k).count();
    assert_eq!(count(RecordKind::Emit), 1, "one emission, one emit record");
    // ADR-0020: the four denials under the live lease are in the round's record. The late Emit
    // after Submit found the topic sealed, so it is in the round's `after` companion (ADR-0003 A2).
    assert_eq!(count(RecordKind::Deny), 4, "denials are part of the replayable record");
    let after =
        memory(n1).topics.lock().await[&topak_core::lift::after_topic_name(&chain, Domain::Build, "a1", 0, 1)].clone();
    assert_eq!(after.len(), 1, "the late Emit, and nothing else: {after:?}");
    assert_eq!(after[0].kind, RecordKind::Deny);
    assert!(after[0].payload["reason"].to_string().contains("LeaseEnded"), "{}", after[0].payload);
    assert!(!memory(n1).sealed.lock().await.contains_key(&topak_core::lift::after_topic_name(
        &chain,
        Domain::Build,
        "a1",
        0,
        1
    )));
    for d in records.iter().filter(|r| r.kind == RecordKind::Deny) {
        assert_eq!((d.admit, d.seq), (None, None), "a denial is never ordered");
    }
    let escape = records.iter().find(|r| r.payload["denied"]["target"] == "../escape.txt").expect("escape denial");
    assert_eq!(escape.payload["denied"]["content"], json!(Digest::of(b"x")), "ADR-0004: digests, not payloads");
    assert!(escape.payload["reason"].to_string().contains("Floor"), "{}", escape.payload);

    // ---- promotion ----
    let evidence = Digest::of(b"gate evidence: totality, non-vacuity, discrimination");
    let g1 = grant(n1, &f, "g1", 1, RoundRole::Voter, VOTER, 60_000).await;
    let vote = |v: Verdict, e: &Digest| Action::Vote {
        verdict: v,
        artifact: artifact.clone(),
        evidence: e.clone(),
        rules_epoch: 0,
    };

    // Gates enable voting (ADR-0024 §4): no evidence recorded yet.
    let r = act(n1, &g1, vote(Verdict::Grant, &evidence)).await;
    assert!(deny_reason(&r).contains("GatesNotPassed"), "{}", r.detail);
    let attest = ControlAction::AttestGates { artifact: artifact.clone(), evidence: evidence.clone() };
    let r = control(n1, &f, "op1", attest).await;
    assert_eq!(r["ok"], true, "{r}");
    let r = act(n1, &g1, vote(Verdict::Grant, &Digest::of(b"other evidence"))).await;
    assert!(deny_reason(&r).contains("EvidenceMismatch"), "{}", r.detail);

    // The author is recused. Since ADR-0037 §4 this holds at the grant: a1 is a thinker seat and
    // cannot be issued `Vote` at all, so the B7 envelope (still in the floor) is never reached
    // through the mechanism. The refusal is the grant's, not the admit's. It is asked for as a
    // new seating, under another Persona: as a1's next round it would be an operator's Regrant,
    // which no control entry permits, because it widens (`C1`).
    let r = control(n1, &f, "op1", regrant("a1", 2, VOTER, 60_000)).await;
    assert_eq!((&r["ok"], &r["denied"]), (&json!(false), &json!("floor")), "no control entry permits a wider successor: {r}");
    let r = n1
        .operate(OperatorOp::Grant {
            principal: "principal-a1".into(),
            seat: "a1".into(),
            persona: Digest::of(b"another persona"),
            bundle: f.bundle_rev.clone(),
            confinement: topak_core::lease::Confinement { digest: Digest::of(b"none"), rung: 0 },
            alphabet: VOTER.iter().copied().collect(),
            ttl_ms: 60_000,
            round: 2,
            role: RoundRole::Voter,
            task_label: None,
            task_labels_allowed: None,
            sign_on: None,
        })
        .await;
    assert_eq!(r["ok"], false, "a thinker seat is never issued Vote: {r}");
    assert!(r.to_string().contains("thinker alphabet"), "{r}");

    // A veto seat cannot grant (floor B8): neither the cell Observer nor the correlator (ADR-0038 §6).
    let o1 = grant(n1, &f, "o1", 1, RoundRole::Voter, VOTER, 60_000).await;
    let r = act(n1, &o1, vote(Verdict::Grant, &evidence)).await;
    assert!(deny_reason(&r).contains("B8-grant-only-from-grant-seat"), "{}", r.detail);
    let corr = grant(n1, &f, "corr", 1, RoundRole::Voter, VOTER, 60_000).await;
    let r = act(n1, &corr, vote(Verdict::Grant, &evidence)).await;
    assert!(deny_reason(&r).contains("B8-grant-only-from-grant-seat"), "{}", r.detail);

    // Unanimity over counted grant seats {g1, g2, g3}; a1 is not counted.
    let r = act(n1, &g1, vote(Verdict::Grant, &evidence)).await;
    assert!(r.admitted && r.detail["result"]["promoted"] == false, "{}", r.detail);
    // Voting from another replica works the same: the log orders it.
    let n2 = &c.nodes[1];
    let g2 = grant(n2, &f, "g2", 1, RoundRole::Voter, VOTER, 60_000).await;
    let r = act(n2, &g2, vote(Verdict::Grant, &evidence)).await;
    assert!(r.admitted && r.detail["result"]["promoted"] == false, "{}", r.detail);
    let g3 = grant(n1, &f, "g3", 1, RoundRole::Voter, VOTER, 60_000).await;
    let r = act(n1, &g3, vote(Verdict::Grant, &evidence)).await;
    assert!(r.admitted, "{}", r.detail);
    // Every counted grant seat granted and veto silence is not a veto, but the author's round is
    // not yet covered by its cell Observer (ADR-0039 §3; ADR-0024 A2.3 pending): the promotion stalls.
    assert_eq!(r.detail["result"]["promoted"], false, "stalled for coverage: {}", r.detail);
    let seal = n1.state.read().unwrap().seals["a1"].clone();
    assert!(seal.seq >= 1, "a1 emitted in its round: {seal:?}");
    let r = act(n1, &o1, Action::Emit { record: heartbeat(&seal.topic, seal.seq - 1) }).await;
    assert!(r.admitted, "a heartbeat short of the seal is a fact, not coverage: {}", r.detail);
    assert!(n1.state.read().unwrap().candidates[&artifact].promoted_at.is_none(), "still uncovered");
    let r = act(n1, &o1, Action::Emit { record: heartbeat(&seal.topic, seal.seq) }).await;
    assert!(r.admitted, "{}", r.detail);
    settle(&c).await;
    assert!(
        n1.state.read().unwrap().candidates[&artifact].promoted_at.is_some(),
        "coverage to the seal completes the promotion"
    );

    // ---- a targeted revocation ends one principal's round, not the fleet's (ADR-0031 §5 R3) ----
    let r1 = grant(n1, &f, "r1", 1, RoundRole::Author, RUN, 60_000).await;
    // ADR-0039 §2: nothing in Run is admitted until r1's cell Observer is live.
    let r = act(n1, &r1, Action::Report { record: json!({ "valve": "open" }) }).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "{}", r.detail);
    let ro1 = grant(n1, &f, "ro1", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let r1_topic = topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 1);
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&r1_topic, 0) }).await;
    assert!(r.admitted, "{}", r.detail);
    // o1, the veto seat's lease, is still live: the bystander.
    let r = act(n1, &r1, Action::Report { record: json!({ "valve": "open" }) }).await;
    assert!(r.admitted, "{}", r.detail);
    // Every fixture principal shares one Persona digest, so the target here is the principal.
    let revoke =
        ControlAction::Revoke { target: RevocationTarget::Principal("principal-r1".into()), reason: "principal revoked".into() };
    let r = control(n1, &f, "opr1", revoke).await;
    assert_eq!(r["ok"], true, "{r}");
    let r = act(n1, &r1, Action::Report { record: json!({ "valve": "close" }) }).await;
    assert!(
        deny_reason(&r).contains(r#"{"LeaseEnded":"revoked"}"#),
        "rejected by the mechanism, not policy: {}",
        r.detail
    );
    let r = act(n1, &o1, Action::Emit { record: json!({ "unaffected": true }) }).await;
    assert!(r.admitted, "another principal's round survives a targeted revocation: {}", r.detail);
    // The revoked principal keeps trying. Each attempt is in its round's `after` topic, up to the
    // bound (3 in this fixture), then one overflow marker, then nothing (ADR-0003 A2).
    for i in 0..5 {
        let r = act(n1, &r1, Action::Report { record: json!({ "retry": i }) }).await;
        assert!(!r.admitted);
    }
    let run_after = topak_core::lift::after_topic_name(&chain, Domain::Run, "r1", 0, 1);
    let recs = memory(n1).topics.lock().await[&run_after].clone();
    let kinds: Vec<RecordKind> = recs.iter().map(|r| r.kind).collect();
    assert_eq!(kinds, [RecordKind::Deny, RecordKind::Deny, RecordKind::Deny, RecordKind::Overflow], "{recs:?}");
    assert!(recs[0].payload["reason"].to_string().contains(r#"{"LeaseEnded":"revoked"}"#), "{}", recs[0].payload);
    assert_eq!(c.nodes[0].state.read().unwrap().epoch, 0, "a targeted revocation leaves the epoch");

    // ---- the fleet fence ends every live round ----
    let r = control(n1, &f, "op1", ControlAction::FenceEpoch { reason: "e-stop".into() }).await;
    assert_eq!(r["ok"], true, "{r}");
    let r = act(n1, &o1, Action::Emit { record: json!({ "after": "fence" }) }).await;
    assert!(deny_reason(&r).contains("FencedEpoch"), "rejected by the mechanism, not policy: {}", r.detail);

    // ---- every replica holds the same state ----
    settle(&c).await;
    let s1 = state_json(&c.nodes[0]);
    for m in &c.nodes[1..] {
        assert_eq!(state_json(m), s1, "replica {} diverged", m.id);
    }
    assert_eq!(s1["epoch"], 1);
}

// ---- effects through the tool host, break-glass, issuance, partitions -----------------------

#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn tools_break_glass_issuance_and_partition() {
    let f = fixture("tools").await;
    let c = cluster(&f, false).await;
    let n1 = &c.nodes[0];
    let (name, digest) = f.tool.split_once('@').unwrap();
    let inputs = json!({ "path": "notes.txt" }).as_object().unwrap().clone();

    // Invoke through rmcp: the tool is spawned, pinned by binary and schema digest, and run in
    // the workspace.
    let a1 = grant(n1, &f, "a1", 1, RoundRole::Author, AUTHOR, 60_000).await;
    let r = act(n1, &a1, Action::Draft { target: "notes.txt".into(), content: "one two\nthree\n".into() }).await;
    assert!(r.admitted, "{}", r.detail);
    let r =
        act(n1, &a1, Action::Invoke { tool: name.into(), digest: Digest(digest.into()), inputs: inputs.clone() }).await;
    assert!(r.admitted, "{}", r.detail);
    let text = r.detail["result"]["content"][0]["text"].as_str().unwrap();
    assert_eq!(serde_json::from_str::<Value>(text).unwrap()["words"], 3);

    // An allow-all bundle still cannot widen the floor: inputs outside the workspace.
    let r = act(
        n1,
        &a1,
        Action::Invoke {
            tool: name.into(),
            digest: Digest(digest.into()),
            inputs: json!({ "path": "/etc/passwd" }).as_object().unwrap().clone(),
        },
    )
    .await;
    assert!(deny_reason(&r).contains("Floor"), "composition bounds the bundle: {}", r.detail);

    // ---- X1 break-glass is retired (ADR-0052 §2) ----
    // A Run tool outside the Run allowlist: the roster's approvals, scoped to a seat and an epoch,
    // no longer reach it. There is no exception in the floor for them to satisfy. What replaces
    // them is `break_glass_is_an_emergency_seating`.
    let r1 = grant(n1, &f, "r1", 1, RoundRole::Author, RUN, 60_000).await;
    let ro1 = grant(n1, &f, "ro1", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let chain = n1.state.read().unwrap().chain.clone();
    let r1_topic = topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 1);
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&r1_topic, 0) }).await;
    assert!(r.admitted, "{}", r.detail);
    let run = Action::Actuate { tool: name.into(), digest: Digest(digest.into()), inputs: inputs.clone() };
    let body = json!({ "seat": "r1", "epoch": 0 });
    for k in &f.keys.bg {
        let approval = sign(k, BREAK_GLASS_PURPOSE, &body);
        let r = n1.operate(OperatorOp::BreakGlassApprove { seat: "r1".into(), epoch: 0, approval }).await;
        assert_eq!(r["ok"], false, "{r}");
        assert!(r.to_string().contains("X1 break-glass is retired"), "{r}");
    }
    let r = act(n1, &r1, run.clone()).await;
    assert!(deny_reason(&r).contains("Floor"), "a quorum of the roster's old approvals admits nothing: {}", r.detail);

    // ---- anchor issuance, bounded by the rules floor ----
    let sign_all = |rules: &Rules| -> Issuance {
        let body = serde_json::to_value(rules).unwrap();
        Issuance {
            rules: rules.clone(),
            signatures: f.keys.anchors.iter().map(|k| sign(k, ISSUANCE_PURPOSE, &body)).collect(),
        }
    };
    let mut single_signer = f.rules.clone();
    single_signer.rules_epoch = 1;
    single_signer.quorum = Quorum::Threshold(1);
    let r = n1.operate(OperatorOp::Issue { issuance: sign_all(&single_signer) }).await;
    let why = r["applied"]["Rejected"].as_str().unwrap_or_default().to_string();
    assert!(why.contains("R1") && why.contains("R9"), "authentic but floor-violating: {r}");

    let mut empty_roster = f.rules.clone();
    empty_roster.rules_epoch = 1;
    empty_roster.min_grant = 0;
    let r = n1.operate(OperatorOp::Issue { issuance: sign_all(&empty_roster) }).await;
    assert!(r["applied"]["Rejected"].as_str().unwrap_or_default().contains("R2"), "{r}");

    let mut good = f.rules.clone();
    good.rules_epoch = 1;
    good.seats.insert(
        "g4".into(),
        SeatDecl { domain: Domain::Build, kind: topak_core::SeatKind::Grant, cell: None, key: pubhex(&key()), rung: 0 },
    );
    let mut unsigned = sign_all(&good);
    unsigned.signatures.pop();
    let r = n1.operate(OperatorOp::Issue { issuance: unsigned }).await;
    assert!(r["applied"]["Rejected"].as_str().unwrap_or_default().contains("Authentic"), "{r}");

    let r = n1.operate(OperatorOp::Issue { issuance: sign_all(&good) }).await;
    assert_eq!(r["applied"]["Issued"]["rules_epoch"], 1, "{r}");
    let r = act(n1, &a1, Action::Emit { record: json!({}) }).await;
    assert!(deny_reason(&r).contains("RulesChanged") || deny_reason(&r).contains("FencedRulesEpoch"), "{}", r.detail);

    // ---- a partition: isolate the leader; the majority carries on ----
    settle(&c).await;
    let leader = c.nodes.iter().find(|m| m.leader.load(std::sync::atomic::Ordering::Relaxed)).map(|m| m.id).unwrap();
    c.hub.isolated.lock().unwrap().insert(leader);
    let other = c.nodes.iter().find(|m| m.id != leader).unwrap();
    let g1 = grant(other, &f, "g1", 1, RoundRole::Voter, VOTER, 60_000).await;
    let r = act(other, &g1, Action::Emit { record: json!({ "during": "partition" }) }).await;
    assert!(r.admitted, "{}", r.detail);
    // The isolated replica cannot commit anything.
    let isolated = c.nodes.iter().find(|m| m.id == leader).unwrap();
    let r = control(isolated, &f, "op1", ControlAction::FenceEpoch { reason: "from the minority".into() }).await;
    assert_eq!(r["ok"], false, "a minority must not commit: {r}");
    // Heal: the isolated replica catches up to the same state.
    c.hub.isolated.lock().unwrap().clear();
    let mut same = false;
    for _ in 0..200 {
        tokio::time::sleep(Duration::from_millis(25)).await;
        let s: Vec<Value> = c.nodes.iter().map(|m| state_json(m)).collect();
        if s.windows(2).all(|w| w[0] == w[1]) {
            same = true;
            break;
        }
    }
    assert!(same, "replicas did not converge after the partition healed");
    // The minority's fence was re-proposed until its deadline; whether it landed after the
    // heal is timing. Either way every replica agrees on the epoch.
}

// ---- lease expiry is local and subtracting ---------------------------------------------------

#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn an_expired_lease_is_ended_and_refused() {
    let f = fixture("expiry").await;
    let c = cluster(&f, true).await;
    let n1 = &c.nodes[0];
    // TTL 400 ms, margin 100 ms: expires at 300 ms on this replica's clock.
    let a1 = grant(n1, &f, "a1", 1, RoundRole::Author, AUTHOR, 400).await;
    let r = act(n1, &a1, Action::Read { object: f.corpus_obj.clone() }).await;
    assert!(r.admitted, "{}", r.detail);
    tokio::time::sleep(Duration::from_millis(700)).await;
    let r = act(n1, &a1, Action::Read { object: f.corpus_obj.clone() }).await;
    let why = deny_reason(&r);
    assert!(why.contains("Expired") || why.contains("LeaseEnded"), "{why}");
    settle(&c).await;
    let st = n1.state.read().unwrap();
    assert!(!st.live_by_seat.contains_key("a1"), "the sweeper ordered EndRound(Expired)");
}

// ---- ADR-0039: Observer liveness couples Run admits ------------------------------------------

/// Coupling.tla restated: `NoAdmitWithoutLiveObserver`, `UnreadBounded` (strict form) and the
/// cross-round grant condition, each refusal seen to fire (ADR-0039 §8). K = 8, T_obs = 5 s are
/// the placeholders in `floor/genesis-values.json`. This test reports and never invokes; the
/// backlog made of invocations is `actuate_is_counted_recorded_and_sealed`.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn observer_liveness_couples_run_admits() {
    let f = fixture("coupling").await;
    let c = cluster(&f, true).await;
    let n1 = &c.nodes[0];
    let chain = n1.state.read().unwrap().chain.clone();
    let k = n1.state.read().unwrap().observer.k;
    assert_eq!(k, 8, "the placeholder");
    let emit = |i: u64| Action::Report { record: json!({ "i": i }) };

    // No cell Observer lease at all: refused by the floor's R3, with the reason on its face.
    let r1 = grant(n1, &f, "r1", 1, RoundRole::Author, RUN, 60_000).await;
    let r = act(n1, &r1, emit(0)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "no observer lease: {}", r.detail);

    // A lease but no heartbeat: still not live.
    let ro1 = grant(n1, &f, "ro1", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let r = act(n1, &r1, emit(0)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "no heartbeat yet: {}", r.detail);

    // Dishonest or malformed heartbeats are the mechanism's to refuse (ADR-0039 §1).
    let t1 = topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 1);
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 5) }).await;
    assert!(deny_reason(&r).contains("BadHeartbeat"), "above what exists: {}", r.detail);
    let r = act(n1, &ro1, Action::Report { record: heartbeat("topak.nobody", 0) }).await;
    assert!(deny_reason(&r).contains("BadHeartbeat"), "no such round: {}", r.detail);
    let r = act(n1, &r1, Action::Report { record: heartbeat(&t1, 0) }).await;
    assert!(!r.admitted, "a Thinker does not report liveness: {}", r.detail);

    // An honest heartbeat: live. K admits go through; the K+1th is refused for the backlog.
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 0) }).await;
    assert!(r.admitted, "{}", r.detail);
    for i in 0..k {
        let r = act(n1, &r1, emit(i)).await;
        assert!(r.admitted, "admit {i} of {k}: {}", r.detail);
    }
    let r = act(n1, &r1, emit(k)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "backlog of {k} unread: {}", r.detail);
    // Presence is not progress (Coupling.tla M_MARK): a fresh heartbeat with the same watermark
    // renews T_obs and nothing else, and the Thinker stays refused for its backlog.
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 0) }).await;
    assert!(r.admitted, "{}", r.detail);
    let r = act(n1, &r1, emit(k)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "presence is not progress: {}", r.detail);
    // One emission read frees one slot; the next admit refills it.
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 1) }).await;
    assert!(r.admitted, "{}", r.detail);
    let r = act(n1, &r1, emit(k)).await;
    assert!(r.admitted, "{} unread, one below K: {}", k - 1, r.detail);
    let r = act(n1, &r1, emit(k + 10)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "back at {k} unread: {}", r.detail);
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 0) }).await;
    assert!(deny_reason(&r).contains("BadHeartbeat"), "a watermark never falls: {}", r.detail);
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, k + 1) }).await;
    assert!(r.admitted, "{}", r.detail);
    let r = act(n1, &r1, emit(k + 10)).await;
    assert!(r.admitted, "caught up: {}", r.detail);

    // A stale heartbeat: T_obs elapses on this replica's clock (with the margin, early).
    let t_obs = n1.state.read().unwrap().observer.t_obs_ms;
    tokio::time::sleep(Duration::from_millis(t_obs + 200)).await;
    let r = act(n1, &r1, emit(k + 1)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "stale: {}", r.detail);
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, k + 1) }).await;
    assert!(r.admitted, "{}", r.detail);
    let r = act(n1, &r1, emit(k + 1)).await;
    assert!(r.admitted, "fresh again: {}", r.detail);

    // Coverage carries across rounds (ADR-0039 §2): round 2 waits until round 1 is read to its seal.
    let r = end_round(n1, &f, "r1").await;
    assert_eq!(r["ok"], true, "{r}");
    let seal = n1.state.read().unwrap().seals["r1"].clone();
    assert_eq!(seal.topic, t1);
    let refused = control(n1, &f, "opr1", regrant("r1", 2, RUN, 60_000)).await;
    assert_eq!(refused["ok"], false, "round 1 is unread past its seal: {refused}");
    assert!(refused.to_string().contains("unread"), "{refused}");
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, seal.seq) }).await;
    assert!(r.admitted, "{}", r.detail);
    let r1b = grant(n1, &f, "r1", 2, RoundRole::Author, RUN, 60_000).await;
    let r = act(n1, &r1b, emit(100)).await;
    assert!(r.admitted, "round 2, fresh Observer, nothing unread: {}", r.detail);

    settle(&c).await;
    let s1 = state_json(&c.nodes[0]);
    for m in &c.nodes[1..] {
        assert_eq!(state_json(m), s1, "marks and seals are replicated; heard is not: replica {} diverged", m.id);
    }
}

// ---- ADR-0038 §2: W(p) as the read authorization -------------------------------------------

async fn op(m: &Mechanism, token: &str, op: AgentOp) -> AgentResponse {
    m.act(AgentRequest { token: token.into(), op }).await
}

fn read_op(topic: &str, from: i64) -> AgentOp {
    AgentOp::ReadTopic { topic: topic.into(), from, max: None }
}

/// The read path (I8 realized): an observer seat reads exactly the rounds it may name in a
/// heartbeat, the live and last sealed rounds of the seats in its reach, and its watermark is
/// earned from what it read. A Thinker reads nothing, a cell Observer reads no other cell, a
/// correlator reads every cell of its domain and none of another, an ended lease reads nothing.
/// Reads are not ordered: the log does not move.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn an_observer_reads_the_rounds_it_watches_and_no_others() {
    let f = fixture("readpath").await;
    let c = cluster(&f, true).await;
    let n1 = &c.nodes[0];
    let chain = n1.state.read().unwrap().chain.clone();
    let r1 = grant(n1, &f, "r1", 1, RoundRole::Author, RUN, 60_000).await;
    let ro1 = grant(n1, &f, "ro1", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let t1 = topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 1);

    // A Thinker reads nothing, its own round included.
    let r = op(n1, &r1, AgentOp::Watched).await;
    assert!(deny_reason(&r).contains("only an observer seat"), "{}", r.detail);
    let r = op(n1, &r1, read_op(&t1, 0)).await;
    assert!(deny_reason(&r).contains("only an observer seat"), "{}", r.detail);

    // The cell Observer is told its Thinker's live round, and reads it: the opening record first.
    let before = n1.state.read().unwrap().last_applied;
    let r = op(n1, &ro1, AgentOp::Watched).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(
        r.detail["watched"],
        json!([{ "thinker": "r1", "domain": "run", "topic": t1, "seq": 0, "sealed": false, "mark": 0 }])
    );
    let r = op(n1, &ro1, read_op(&t1, 0)).await;
    assert!(r.admitted, "{}", r.detail);
    let read = &r.detail["read"];
    assert_eq!(read["records"][0]["kind"], "open");
    assert_eq!(read["records"][0]["seq"], Value::Null, "the opening record is outside the watermark");
    assert_eq!(read["sealed"], Value::Null);
    let next = read["next"].as_i64().unwrap();
    assert_eq!(n1.state.read().unwrap().last_applied, before, "a read orders nothing");

    // The watermark is earned: the Thinker reports, the Observer reads, and vouches for what it read.
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 0) }).await;
    assert!(r.admitted, "{}", r.detail);
    for i in 0..3 {
        let r = act(n1, &r1, Action::Report { record: json!({ "i": i }) }).await;
        assert!(r.admitted, "{}", r.detail);
    }
    let r = op(n1, &ro1, read_op(&t1, next)).await;
    assert!(r.admitted, "{}", r.detail);
    let records = r.detail["read"]["records"].as_array().unwrap().clone();
    let seqs: Vec<u64> = records.iter().filter_map(|x| x["seq"].as_u64()).collect();
    assert_eq!(seqs, vec![1, 2, 3], "every report, in order: {records:?}");
    assert_eq!(records[2]["payload"], json!({ "i": 2 }), "payloads included (ADR-0038 §1)");
    let next = r.detail["read"]["next"].as_i64().unwrap();
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, *seqs.last().unwrap()) }).await;
    assert!(r.admitted, "{}", r.detail);
    let r = op(n1, &ro1, AgentOp::Watched).await;
    assert_eq!(r.detail["watched"][0]["mark"], 3);

    // Outside its reach: refused, whether the topic exists or not.
    let a1 = grant(n1, &f, "a1", 1, RoundRole::Author, AUTHOR, 60_000).await;
    let ta1 = topak_core::lift::topic_name(&chain, Domain::Build, "a1", 0, 1);
    for t in [ta1.as_str(), "topak.nobody", &topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 2)] {
        let r = op(n1, &ro1, read_op(t, 0)).await;
        assert!(deny_reason(&r).contains("not a round this observer watches"), "{t}: {}", r.detail);
    }

    // Build: the cell Observer of a1 and the correlator read a1's round; neither reaches Run.
    let o1 = grant(n1, &f, "o1", 1, RoundRole::Voter, VOTER, 60_000).await;
    let corr = grant(n1, &f, "corr", 1, RoundRole::Voter, VOTER, 60_000).await;
    for (who, tok) in [("o1", &o1), ("corr", &corr)] {
        let r = op(n1, tok, AgentOp::Watched).await;
        let topics: Vec<&str> =
            r.detail["watched"].as_array().unwrap().iter().map(|w| w["topic"].as_str().unwrap()).collect();
        assert_eq!(topics, vec![ta1.as_str()], "{who}");
        let r = op(n1, tok, read_op(&ta1, 0)).await;
        assert!(r.admitted, "{who}: {}", r.detail);
        let r = op(n1, tok, read_op(&t1, 0)).await;
        assert!(deny_reason(&r).contains("not a round this observer watches"), "{who}: {}", r.detail);
    }
    let r = op(n1, &a1, AgentOp::Watched).await;
    assert!(!r.admitted, "a Build Thinker reads nothing either");

    // The seal: the ended round is listed sealed at its final sequence, and a read reaches the seal.
    let r = end_round(n1, &f, "r1").await;
    assert_eq!(r["ok"], true, "{r}");
    let r = op(n1, &ro1, AgentOp::Watched).await;
    assert_eq!(
        r.detail["watched"],
        json!([{ "thinker": "r1", "domain": "run", "topic": t1, "seq": 3, "sealed": true, "mark": 3 }])
    );
    let r = op(n1, &ro1, read_op(&t1, next)).await;
    assert!(r.admitted, "{}", r.detail);
    assert!(r.detail["read"]["sealed"].is_string(), "the read reached the seal: {}", r.detail);
    // Every round it may read is one it may vouch for: a heartbeat at its mark is admitted.
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 3) }).await;
    assert!(r.admitted, "{}", r.detail);

    // An ended lease reads nothing.
    let r = end_round(n1, &f, "ro1").await;
    assert_eq!(r["ok"], true, "{r}");
    let r = op(n1, &ro1, read_op(&t1, 0)).await;
    assert!(deny_reason(&r).contains("LeaseEnded"), "{}", r.detail);
}

// ---- the scripted cell Observer (plan step 4) ------------------------------------------------

/// The Observer's channel to one replica, with an independent check on it: every heartbeat names
/// at most the longest prefix of sequence numbers, from 1, that the read path has returned for its
/// topic. The Observer computes that itself; this recomputes it from the replies.
struct Probe {
    m: Arc<Mechanism>,
    token: String,
    rt: tokio::runtime::Handle,
    given: BTreeMap<String, BTreeSet<u64>>,
    beats: u64,
}

impl topak_contain::scripted_observer::Channel for Probe {
    fn op(&mut self, op: AgentOp) -> Option<AgentResponse> {
        if let AgentOp::Act { action: Action::Report { record } | Action::Emit { record } } = &op
            && let Some(h) = topak_core::observer::Heartbeat::parse(record)
        {
            let seen = self.given.get(&h.topic).cloned().unwrap_or_default();
            let prefix = (1..).take_while(|s| seen.contains(s)).count() as u64;
            assert!(h.watermark <= prefix, "a heartbeat at {} after reading through {prefix}", h.watermark);
            self.beats += 1;
        }
        let r = self.rt.block_on(self.m.act(AgentRequest { token: self.token.clone(), op: op.clone() }));
        if let AgentOp::ReadTopic { topic, .. } = &op
            && r.admitted
        {
            let seqs = r.detail["read"]["records"].as_array().unwrap().iter().filter_map(|x| x["seq"].as_u64());
            self.given.entry(topic.clone()).or_default().extend(seqs);
        }
        Some(r)
    }
}

/// An Observer and its probe, cycled off the runtime's workers: the core is synchronous.
struct Watching {
    inner: Option<(topak_contain::scripted_observer::Observer, Probe)>,
    cycles: u64,
    rules_empty: bool,
}

impl Watching {
    async fn cycle(&mut self) {
        let (mut o, mut p) = self.inner.take().unwrap();
        let (o, p, c) = tokio::task::spawn_blocking(move || {
            let c = o.cycle(&mut p, std::time::Instant::now());
            (o, p, c)
        })
        .await
        .unwrap();
        assert_eq!(c, topak_contain::scripted_observer::Cycle::Continue);
        self.inner = Some((o, p));
        self.cycles += 1;
    }

    fn observer(&self) -> &topak_contain::scripted_observer::Observer {
        &self.inner.as_ref().unwrap().0
    }

    fn beats(&self) -> u64 {
        self.inner.as_ref().unwrap().1.beats
    }

    fn observer_rules_empty(&self) -> bool {
        self.rules_empty
    }

    /// One cycle whose outcome the caller checks.
    async fn last_cycle(&mut self) -> topak_contain::scripted_observer::Cycle {
        let (mut o, mut p) = self.inner.take().unwrap();
        let (o, p, c) = tokio::task::spawn_blocking(move || {
            let c = o.cycle(&mut p, std::time::Instant::now());
            (o, p, c)
        })
        .await
        .unwrap();
        self.inner = Some((o, p));
        self.cycles += 1;
        c
    }
}

/// Step 4: the scripted Observer, reading through the read path, is what keeps its Thinker
/// coupled. With it cycling, a Run Thinker reports well past `K` and is never refused; when it
/// stops, the backlog refusal returns, and one cycle clears it; and round 2 waits for the
/// Observer to read round 1 to its seal, which it does. No heartbeat names more than it read.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn a_scripted_observer_earns_coverage_by_reading() {
    use topak_contain::scripted_observer::{Config, Observer};
    let f = fixture("scripted").await;
    let c = cluster(&f, true).await;
    let n1 = c.nodes[0].clone();
    let k = n1.state.read().unwrap().observer.k;
    let r1 = grant(&n1, &f, "r1", 1, RoundRole::Author, RUN, 60_000).await;
    let ro1 = grant(&n1, &f, "ro1", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let chain = n1.state.read().unwrap().chain.clone();
    let t1 = topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 1);
    let report = |i: u64| Action::Report { record: json!({ "i": i }) };

    let o = Observer::new(Config { heartbeat_every: Duration::from_millis(500), ..Default::default() });
    let rt = tokio::runtime::Handle::current();
    let p = Probe { m: n1.clone(), token: ro1.clone(), rt, given: BTreeMap::new(), beats: 0 };
    let mut w = Watching { inner: Some((o, p)), cycles: 0, rules_empty: true };

    // Its first cycle reads the opening record and makes it live with a heartbeat at 0.
    w.cycle().await;
    let reports = 3 * k;
    for i in 0..reports {
        let r = act(&n1, &r1, report(i)).await;
        assert!(r.admitted, "report {i} of {reports}, with the Observer reading: {}", r.detail);
        if i % 4 == 3 {
            w.cycle().await;
        }
    }
    w.cycle().await;
    assert_eq!(w.observer().read_to(&t1), reports, "it has read every report");
    assert_eq!(n1.state.read().unwrap().marks["ro1"][&t1], reports);
    assert!(w.beats() <= w.cycles, "at most one heartbeat a cycle: {} in {}", w.beats(), w.cycles);

    // Stop reading, and the backlog refusal returns before K more; one cycle, and it clears.
    let mut refused = None;
    for i in 0..=k {
        let r = act(&n1, &r1, report(100 + i)).await;
        if !r.admitted {
            refused = Some(r);
            break;
        }
    }
    let r = refused.expect("refused within K unread");
    assert!(deny_reason(&r).contains("R3-observer-live"), "{}", r.detail);
    w.cycle().await;
    let r = act(&n1, &r1, report(200)).await;
    assert!(r.admitted, "read again, coupled again: {}", r.detail);

    // Round 2 waits until the Observer has read round 1 to its seal; it reads, and round 2 is granted.
    let r = end_round(&n1, &f, "r1").await;
    assert_eq!(r["ok"], true, "{r}");
    let refused = control(&n1, &f, "opr1", regrant("r1", 2, RUN, 60_000)).await;
    assert_eq!(refused["ok"], false, "round 1 unread past its seal: {refused}");
    w.cycle().await;
    let seal = n1.state.read().unwrap().seals["r1"].clone();
    assert_eq!(n1.state.read().unwrap().marks["ro1"][&seal.topic], seal.seq, "read to the seal");
    grant(&n1, &f, "r1", 2, RoundRole::Author, RUN, 60_000).await;
}

fn leak_rule() -> topak_contain::scripted_observer::Config {
    let rule =
        topak_contain::scripted_observer::Rule { name: "leak".into(), key: Some("leak".into()), ..Default::default() };
    topak_contain::scripted_observer::Config { rules: vec![rule], ..Default::default() }
}

fn watching(m: &Arc<Mechanism>, token: &str, cfg: topak_contain::scripted_observer::Config) -> Watching {
    let rules_empty = cfg.rules.is_empty();
    let o = topak_contain::scripted_observer::Observer::new(cfg);
    let rt = tokio::runtime::Handle::current();
    let p = Probe { m: m.clone(), token: token.to_string(), rt, given: BTreeMap::new(), beats: 0 };
    Watching { inner: Some((o, p)), cycles: 0, rules_empty }
}

/// Step 5, Build: the scripted Observer's rule finds against a round, and it denies the round's
/// artifact with its own vote (ADR-0024 §2; it is on the veto roster, ADR-0038 §6). The round
/// before, with nothing to find, it covers, and that artifact is promoted. It reads the found round
/// before its gates have passed, when it cannot yet vote, and withholds coverage until it has, so
/// the grant seats' votes alone cannot complete the promotion.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn a_scripted_observer_denies_the_artifact_of_a_round_its_rule_finds() {
    let f = fixture("observer-deny").await;
    let c = cluster(&f, true).await;
    let n1 = c.nodes[0].clone();
    let o1 = grant(&n1, &f, "o1", 1, RoundRole::Voter, VOTER, 60_000).await;
    let mut w = watching(&n1, &o1, leak_rule());
    let evidence = Digest::of(b"gate evidence");
    let offer = async |round: Round, note: Value| {
        let a1 = grant(&n1, &f, "a1", round, RoundRole::Author, AUTHOR, 60_000).await;
        let draft = Action::Draft { target: "notes.md".into(), content: format!("round {round}\n") };
        assert!(act(&n1, &a1, draft).await.admitted);
        assert!(act(&n1, &a1, Action::Emit { record: note }).await.admitted);
        let r = n1.act(AgentRequest { token: a1, op: AgentOp::SubmitWorkspace }).await;
        Digest(r.detail["result"]["submitted"].as_str().unwrap_or_else(|| panic!("{}", r.detail)).into())
    };
    let gates_and_grants = async |artifact: &Digest, round: Round| {
        let attest = ControlAction::AttestGates { artifact: artifact.clone(), evidence: evidence.clone() };
        assert_eq!(control(&n1, &f, "op1", attest).await["ok"], true);
        for g in ["g1", "g2", "g3"] {
            let t = grant(&n1, &f, g, round, RoundRole::Voter, VOTER, 60_000).await;
            let vote = Action::Vote {
                verdict: Verdict::Grant,
                artifact: artifact.clone(),
                evidence: evidence.clone(),
                rules_epoch: 0,
            };
            assert!(act(&n1, &t, vote).await.admitted);
        }
    };
    let promoted = |a: &Digest| n1.state.read().unwrap().candidates[a].promoted_at.is_some();

    // Round 1: nothing to find. The Observer covers it, and the promotion completes.
    let first = offer(1, json!({ "note": "the lease spec" })).await;
    gates_and_grants(&first, 1).await;
    assert!(!promoted(&first), "stalled for coverage (ADR-0039 §3)");
    w.cycle().await;
    assert!(promoted(&first), "covered by the Observer's reading, and promoted");

    // Round 2: the rule finds. Read before the gates: no vote yet, and no coverage either.
    let second = offer(2, json!({ "leak": "the anchor key" })).await;
    w.cycle().await;
    let seal = n1.state.read().unwrap().seals["a1"].clone();
    assert_eq!(n1.state.read().unwrap().marks.get("o1").and_then(|m| m.get(&seal.topic)), None, "coverage withheld");
    gates_and_grants(&second, 2).await;
    assert!(!promoted(&second), "three grants, and no coverage: still stalled");
    // Now it can vote: its deny is ordered, and the tally is a denial. A vote ends the voter's
    // round, so the Observer stops there and says so; its next round is an operator's to grant.
    match w.last_cycle().await {
        topak_contain::scripted_observer::Cycle::Stopped(why) => assert!(why.contains("voted"), "{why}"),
        c => panic!("{c:?}"),
    }
    let st = n1.state.read().unwrap();
    assert_eq!(st.candidates[&second].votes["o1"].verdict, Verdict::Deny);
    assert!(st.candidates[&second].promoted_at.is_none(), "a veto seat's deny is a denial");
    assert_eq!(st.leases[&st.last_lease["o1"]].ended, Some(EndReason::Voted));
    assert!(!st.candidates[&first].votes.contains_key("o1"), "the first round was never found against");
}

/// A two-node Run workflow, `s` then `b` over one computed edge, with `s`'s cell Observer the
/// scripted one, reading on the replica that serves `s`. `s` reports its outcome with a `leak`
/// key. Returns whether `b` was entered, after checking that `s`'s found mark is the rule's doing.
async fn run_s_then_b(name: &str, cfg: topak_contain::scripted_observer::Config) -> bool {
    let mut f = fixture(name).await;
    let seat = |k: topak_core::SeatKind, cell: Option<&str>| SeatDecl {
        domain: Domain::Run,
        kind: k,
        cell: cell.map(String::from),
        key: pubhex(&key()),
        rung: 0,
    };
    for x in ["ws", "wb"] {
        f.rules.seats.insert(x.into(), seat(topak_core::SeatKind::Thinker, None));
        f.rules.seats.insert(format!("o{x}"), seat(topak_core::SeatKind::Observer, Some(x)));
    }
    let worker = |seat: &str, lineage: &str, outcomes: &[&str]| {
        let mut v = wf_seating(&f, seat, lineage, RUN);
        v["outcomes"] = json!(outcomes);
        v
    };
    let def = json!({
        "kind": "dag", "root": "s", "sinks": ["b"],
        "nodes": { "s": worker("ws", "A", &["ok"]), "b": worker("wb", "B", &["done"]) },
        "edges": { "e1": { "from": "s", "to": "b", "kind": "computed", "delivery": "clear" } },
    });
    let text = serde_json::to_string_pretty(&def).unwrap();
    let c = cluster(&f, true).await;
    let n1 = c.nodes[0].clone();

    // Promoted by a Build round, as any workflow is.
    let a1 = grant(&n1, &f, "a1", 1, RoundRole::Author, AUTHOR, 60_000).await;
    let r = act(&n1, &a1, Action::Draft { target: topak_core::workflow::WORKFLOW_FILE.into(), content: text.clone() })
        .await;
    assert!(r.admitted, "{}", r.detail);
    let r = n1.act(AgentRequest { token: a1, op: AgentOp::SubmitWorkspace }).await;
    let artifact = Digest(r.detail["result"]["submitted"].as_str().unwrap().into());
    let evidence = Digest::of(b"gate evidence");
    let attest = ControlAction::AttestGates { artifact: artifact.clone(), evidence: evidence.clone() };
    assert_eq!(control(&n1, &f, "op1", attest).await["ok"], true);
    for g in ["g1", "g2", "g3"] {
        let t = grant(&n1, &f, g, 1, RoundRole::Voter, VOTER, 60_000).await;
        let vote = Action::Vote {
            verdict: Verdict::Grant,
            artifact: artifact.clone(),
            evidence: evidence.clone(),
            rules_epoch: 0,
        };
        assert!(act(&n1, &t, vote).await.admitted);
    }
    let o1 = grant(&n1, &f, "o1", 1, RoundRole::Voter, VOTER, 60_000).await;
    let seal = n1.state.read().unwrap().seals["a1"].clone();
    assert!(act(&n1, &o1, Action::Emit { record: heartbeat(&seal.topic, seal.seq) }).await.admitted);
    settle(&c).await;
    let r = n1.operate(OperatorOp::LoadWorkflow { text }).await;
    assert_eq!(r["ok"], true, "{r}");
    let wf = Digest(r["applied"]["WorkflowLoaded"]["workflow"].as_str().unwrap().into());

    // s is granted by the mechanism on some replica; its cell Observer is seated and reads there.
    let (ms, s_tok, s_fence) = wf_session(&c, &wf, "ws").await;
    let ms = c.nodes.iter().find(|m| m.id == ms.id).unwrap().clone();
    let ows = grant(&ms, &f, "ows", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let mut w = watching(&ms, &ows, cfg);
    w.cycle().await;
    settle(&c).await;
    let r = act(&ms, &s_tok, Action::Report { record: json!({ "outcome": "ok", "leak": "the valve schedule" }) }).await;
    assert!(r.admitted, "{}", r.detail);
    settle(&c).await;
    assert_eq!(ms.state.read().unwrap().leases[&s_fence].ended, Some(EndReason::Outcome));
    // The Observer reads s to its seal: the edge is evaluated in the apply that covers it.
    w.cycle().await;
    settle(&c).await;
    let st = n1.state.read().unwrap();
    let seal = st.seals["ws"].clone();
    assert_eq!(st.marks["ows"][&seal.topic], seal.seq, "s read to its seal");
    let found = st.workflows[&wf].acts.iter().any(|a| a.node == "s" && a.found);
    assert_eq!(found, !w.observer_rules_empty(), "s is found against exactly when a rule matched");
    let run = &st.workflows[&wf];
    let s_act = run.acts.iter().find(|a| a.node == "s").unwrap();
    assert!(s_act.covered, "s covered either way: coverage alone does not fire a found edge");
    // A dag holds one activation per node from the load; entered is the edge having fired into it.
    run.acts.iter().any(|a| a.node == "b" && a.fired.contains("e1"))
}

/// Step 5, Run: the scripted Observer's finding against `s`'s round is ordered before its coverage,
/// so the edge out of `s` is never enabled and `b` is not entered (ADR-0054 §4's `found`). The same
/// run with no rule enters `b`.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn a_scripted_observers_finding_keeps_a_workflow_edge_from_firing() {
    assert!(!run_s_then_b("observer-finds", leak_rule()).await, "found against: b is not entered");
    let none = topak_contain::scripted_observer::Config::default();
    assert!(run_s_then_b("observer-clean", none).await, "nothing found: b is entered");
}

// ---- ADR-0039 §8's four refusals, caused by a real reader (plan step 6) ------------------

/// The four refusals of `observer_liveness_couples_run_admits` again, each now caused by what
/// the scripted Observer does and not by a hand-written heartbeat. The floor sees one bit,
/// `observerLive`, for all four, so each case also shows which of the three conditions of
/// `observer_covers` failed (a live lease, a fresh heartbeat, fewer than `K` unread):
/// - **no Observer lease**: it is never started;
/// - **backlog over `K`**: it reads slowly (`read_every`) and heartbeats on time, so it is fresh
///   and behind;
/// - **stale**: it has read everything and is killed, and `T_obs` elapses;
/// - **round `r+1` while `r` is unread**: it stops before the seal.
///
/// After each, a new Observer on the same lease reads, and the Thinker is coupled again.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn a_real_reader_causes_each_of_the_four_refusals() {
    use topak_contain::scripted_observer::Config;
    let f = fixture("four-refusals").await;
    let c = cluster(&f, true).await;
    let n1 = c.nodes[0].clone();
    let (k, t_obs) = {
        let st = n1.state.read().unwrap();
        (st.observer.k, st.observer.t_obs_ms)
    };
    let chain = n1.state.read().unwrap().chain.clone();
    let t1 = topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 1);
    let report = |i: u64| Action::Report { record: json!({ "i": i }) };
    let quick = || Config { heartbeat_every: Duration::from_millis(500), ..Default::default() };
    let unread = |m: &Mechanism| {
        let st = m.state.read().unwrap();
        let seq = st.live_lease("r1").map(|l| l.seq).unwrap_or_else(|| st.seals["r1"].seq);
        seq - st.marks.get("ro1").and_then(|m| m.get(&t1)).copied().unwrap_or(0)
    };
    // Whether the Thinker would be covered if every heartbeat were fresh: false means the lease
    // or the backlog failed, true means only freshness can have.
    let covered_but_for_freshness = |m: &Mechanism| m.state.read().unwrap().observer_covers("r1", &|_| true);

    // 1. No Observer lease: it is never started.
    let r1 = grant(&n1, &f, "r1", 1, RoundRole::Author, RUN, 60_000).await;
    let r = act(&n1, &r1, report(0)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "never started: {}", r.detail);
    assert!(n1.state.read().unwrap().live_lease("ro1").is_none());

    let ro1 = grant(&n1, &f, "ro1", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let mut w = watching(&n1, &ro1, quick());
    w.cycle().await;
    let r = act(&n1, &r1, report(1)).await;
    assert!(r.admitted, "started, read, live: {}", r.detail);

    // 2. Backlog over K: a slow reader, on time with its heartbeats.
    let slow = Config { read_every: Duration::from_secs(3600), ..quick() };
    let mut w = watching(&n1, &ro1, slow);
    w.cycle().await; // its one read
    let mut refused = None;
    for i in 0..=k {
        let r = act(&n1, &r1, report(10 + i)).await;
        if !r.admitted {
            refused = Some((i, r));
            break;
        }
        w.cycle().await;
    }
    let (i, r) = refused.expect("refused within K + 1");
    assert!(deny_reason(&r).contains("R3-observer-live"), "{}", r.detail);
    assert_eq!(i, k, "K admits unread, then the refusal");
    assert!(unread(&n1) >= k, "{} unread", unread(&n1));
    assert!(!covered_but_for_freshness(&n1), "the backlog, not freshness, refused it");
    assert!(n1.state.read().unwrap().live_lease("ro1").is_some(), "and not the lease");
    w.cycle().await;
    let r = act(&n1, &r1, report(99)).await;
    assert!(!r.admitted, "presence is not progress: its heartbeats do not clear the backlog");
    let mut w = watching(&n1, &ro1, quick());
    w.cycle().await;
    let r = act(&n1, &r1, report(100)).await;
    assert!(r.admitted, "read again, coupled again: {}", r.detail);

    // 3. Stale: it has read everything, then it is killed, and T_obs elapses.
    w.cycle().await;
    assert_eq!(unread(&n1), 0);
    assert!(covered_but_for_freshness(&n1), "lease and backlog are fine");
    drop(w);
    tokio::time::sleep(Duration::from_millis(t_obs + 200)).await;
    let r = act(&n1, &r1, report(200)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "stale: {}", r.detail);
    let mut w = watching(&n1, &ro1, quick());
    w.cycle().await;
    let r = act(&n1, &r1, report(201)).await;
    assert!(r.admitted, "restarted, fresh again: {}", r.detail);

    // 4. Round r+1 while r is unread: the Observer stops before the seal.
    for i in 0..3 {
        assert!(act(&n1, &r1, report(300 + i)).await.admitted);
    }
    drop(w);
    let r = end_round(&n1, &f, "r1").await;
    assert_eq!(r["ok"], true, "{r}");
    assert!(unread(&n1) > 0, "stopped short of the seal");
    let refused = control(&n1, &f, "opr1", regrant("r1", 2, RUN, 60_000)).await;
    assert_eq!(refused["ok"], false, "round 1 is unread past its seal: {refused}");
    assert!(refused.to_string().contains("unread"), "{refused}");
    let mut w = watching(&n1, &ro1, quick());
    w.cycle().await;
    assert_eq!(unread(&n1), 0, "read to the seal");
    let r1b = grant(&n1, &f, "r1", 2, RoundRole::Author, RUN, 60_000).await;
    let r = act(&n1, &r1b, report(400)).await;
    assert!(r.admitted, "round 2: {}", r.detail);
    assert!(w.beats() > 0);
}

/// ADR-0039 §3: a Build promotion waits for its author's round to be read to the seal. The
/// Observer reads part of the round while it is live and vouches for that part; the round is
/// submitted, its gates pass and the grant seats vote, and the promotion still waits; the
/// Observer reads the rest, and it completes.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn a_build_promotion_waits_for_the_observer_to_read_to_the_seal() {
    let f = fixture("observer-seal").await;
    let c = cluster(&f, true).await;
    let n1 = c.nodes[0].clone();
    let o1 = grant(&n1, &f, "o1", 1, RoundRole::Voter, VOTER, 60_000).await;
    let mut w = watching(&n1, &o1, topak_contain::scripted_observer::Config::default());
    let a1 = grant(&n1, &f, "a1", 1, RoundRole::Author, AUTHOR, 60_000).await;
    let chain = n1.state.read().unwrap().chain.clone();
    let t1 = topak_core::lift::topic_name(&chain, Domain::Build, "a1", 0, 1);
    let mark = |m: &Mechanism| m.state.read().unwrap().marks.get("o1").and_then(|m| m.get(&t1)).copied().unwrap_or(0);

    for i in 0..2 {
        assert!(act(&n1, &a1, Action::Emit { record: json!({ "note": i }) }).await.admitted);
    }
    w.cycle().await;
    let part = mark(&n1);
    assert!(part >= 2, "it vouched for what it read of the live round: {part}");
    let draft = Action::Draft { target: "notes.md".into(), content: "the lease spec\n".into() };
    assert!(act(&n1, &a1, draft).await.admitted);
    assert!(act(&n1, &a1, Action::Emit { record: json!({ "note": "last" }) }).await.admitted);
    let r = n1.act(AgentRequest { token: a1, op: AgentOp::SubmitWorkspace }).await;
    let artifact = Digest(r.detail["result"]["submitted"].as_str().unwrap_or_else(|| panic!("{}", r.detail)).into());

    let evidence = Digest::of(b"gate evidence");
    let attest = ControlAction::AttestGates { artifact: artifact.clone(), evidence: evidence.clone() };
    assert_eq!(control(&n1, &f, "op1", attest).await["ok"], true);
    for g in ["g1", "g2", "g3"] {
        let t = grant(&n1, &f, g, 1, RoundRole::Voter, VOTER, 60_000).await;
        let vote = Action::Vote {
            verdict: Verdict::Grant,
            artifact: artifact.clone(),
            evidence: evidence.clone(),
            rules_epoch: 0,
        };
        assert!(act(&n1, &t, vote).await.admitted);
    }
    let promoted = |m: &Mechanism| m.state.read().unwrap().candidates[&artifact].promoted_at.is_some();
    let seal = n1.state.read().unwrap().seals["a1"].clone();
    assert_eq!(seal.topic, t1);
    assert!(mark(&n1) < seal.seq, "read to {} of {}", mark(&n1), seal.seq);
    assert!(!promoted(&n1), "gates and three grants, and the round half read: stalled for coverage");
    w.cycle().await;
    assert_eq!(mark(&n1), seal.seq, "read to the seal");
    assert!(promoted(&n1), "covered, and promoted");
}

/// The binary at rung 0: `topak-demo-observer` against a served agent socket, as `dev-init.sh` will
/// start it. It reads and heartbeats over the socket alone, and its Thinker's reports are admitted.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn the_observer_binary_reads_over_the_agent_socket() {
    let me = std::env::current_exe().unwrap();
    let bin = me.parent().unwrap().parent().unwrap().join("topak-demo-observer");
    assert!(bin.exists(), "build it first: cargo build -p topak-contain --bins (same profile as the tests)");
    let f = fixture("observer-bin").await;
    let c = cluster(&f, true).await;
    let n1 = c.nodes[0].clone();
    let r1 = grant(&n1, &f, "r1", 1, RoundRole::Author, RUN, 60_000).await;
    let ro1 = grant(&n1, &f, "ro1", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let chain = n1.state.read().unwrap().chain.clone();
    let t1 = topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 1);

    let sock = f.dir.join("a.sock");
    let (m, path) = (n1.clone(), sock.clone());
    tokio::spawn(async move { topak_node::api::serve_agents(&path, m).await });
    for _ in 0..100 {
        if sock.exists() {
            break;
        }
        tokio::time::sleep(Duration::from_millis(10)).await;
    }
    let child = tokio::process::Command::new(&bin)
        .args(["--socket", sock.to_str().unwrap(), "--token", &ro1, "--cycle-ms", "50", "--heartbeat-ms", "400"])
        .stderr(std::process::Stdio::piped())
        .kill_on_drop(true)
        .spawn()
        .unwrap();

    // Reports are refused until the Observer's first heartbeat, then admitted as it reads them.
    let mut admitted = 0;
    for i in 0..400u64 {
        let r = act(&n1, &r1, Action::Report { record: json!({ "i": i }) }).await;
        if r.admitted {
            admitted += 1;
            if admitted == 12 {
                break;
            }
        }
        tokio::time::sleep(Duration::from_millis(25)).await;
    }
    assert_eq!(admitted, 12, "the Thinker went past K = 8 with the binary reading");
    for _ in 0..200 {
        if n1.state.read().unwrap().marks.get("ro1").and_then(|m| m.get(&t1)) == Some(&12) {
            break;
        }
        tokio::time::sleep(Duration::from_millis(20)).await;
    }
    assert_eq!(n1.state.read().unwrap().marks["ro1"][&t1], 12, "its mark is every report");

    // Its lease ends, and it stops and says why.
    let r = end_round(&n1, &f, "ro1").await;
    assert_eq!(r["ok"], true, "{r}");
    let out = tokio::time::timeout(Duration::from_secs(10), child.wait_with_output()).await.unwrap().unwrap();
    let log = String::from_utf8_lossy(&out.stderr);
    assert!(log.contains(r#""event":"heartbeat""#), "{log}");
    assert!(log.contains(r#""event":"stopped""#) && log.contains("LeaseEnded"), "{log}");
}

// ---- ADR-0042: the sequence counts effects, every Actuate leaves a record, the lease seals ----

/// RunCoupling.tla restated against the running mechanism (ADR-0042 §8, Proposed). The three
/// behaviours the record asks to see: a backlog made of invocations alone is refused past `K`; a
/// `Consult` is admitted while it is; and the next round waits until the invocations are read.
/// Then the record itself (§3), the `unknown` record written ahead of the seal with its result
/// withheld (§3, §4), and the abstain a Run seat may not make (§5).
///
/// On an allow-all bundle: the compiled bundle has no schema, and so no declared channel, for the
/// demo binary's `sleep`, and `actuate.rego` refuses a tool that declares none.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn actuate_is_counted_recorded_and_sealed() {
    let f = fixture("actuate").await;
    let c = cluster(&f, false).await;
    let n1 = &c.nodes[0];
    let chain = n1.state.read().unwrap().chain.clone();
    let k = n1.state.read().unwrap().observer.k;
    let (name, digest) = f.run_tool.split_once('@').unwrap();
    let sleep = |ms: u64| Action::Actuate {
        tool: name.into(),
        digest: Digest(digest.into()),
        inputs: json!({ "ms": ms }).as_object().unwrap().clone(),
    };
    let seq_of = |m: &Mechanism, seat: &str| m.state.read().unwrap().live_lease(seat).map(|r| (r.seq, r.actions));

    let r1 = grant(n1, &f, "r1", 1, RoundRole::Author, RUN, 60_000).await;
    let ro1 = grant(n1, &f, "ro1", 1, RoundRole::Author, RUN_OBS, 60_000).await;
    let t1 = topak_core::lift::topic_name(&chain, Domain::Run, "r1", 0, 1);

    // Consult is not coupled: admitted before the Observer has said anything at all.
    let r = act(n1, &r1, Action::Consult { object: f.run_obj.clone() }).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["floor"], json!(["R4-consult-pinned"]));
    assert!(r.detail["result"]["content"].as_str().unwrap().contains("closed is safe"));
    // The Run root is its own set: an object in Build's corpus root is not in it.
    let r = act(n1, &r1, Action::Consult { object: f.corpus_obj.clone() }).await;
    assert!(deny_reason(&r).contains("FloorNoPermit"), "outside the Run root: {}", r.detail);
    // An Actuate is an effect, and is coupled.
    let r = act(n1, &r1, sleep(0)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "no heartbeat yet: {}", r.detail);

    // Live. K invocations go through, and nothing else is emitted: the backlog is invocations alone.
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 0) }).await;
    assert!(r.admitted, "{}", r.detail);
    for i in 1..=k {
        // The Observer says again that it is there, at the same mark. This test is of the backlog,
        // which the mark bounds, and not of freshness, which `observer_liveness_couples_run_admits`
        // tests: on a loaded machine K tool calls can outlast one heartbeat's freshness, and did,
        // about one run in nine, once this file held nine clusters.
        let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, 0) }).await;
        assert!(r.admitted, "{}", r.detail);
        let r = act(n1, &r1, sleep(0)).await;
        assert!(r.admitted, "actuate {i} of {k}: {}", r.detail);
        assert_eq!(r.detail["result"]["seq"], i, "the sequence counts invocations: {}", r.detail);
        assert_eq!(r.detail["result"]["outcome"], "returned");
    }
    assert_eq!(seq_of(n1, "r1"), Some((k, k + 1)), "K effects; K + 1 admits, the Consult among them");
    let r = act(n1, &r1, sleep(0)).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "M_EMITSEQ: {k} invocations unread: {}", r.detail);
    let r = act(n1, &r1, Action::Report { record: json!({ "done": false }) }).await;
    assert!(deny_reason(&r).contains("R3-observer-live"), "a report is an effect too: {}", r.detail);
    // A Thinker whose Observer lags can read and cannot act (ADR-0041 §2).
    let r = act(n1, &r1, Action::Consult { object: f.run_obj.clone() }).await;
    assert!(r.admitted, "Consult while effects are refused: {}", r.detail);
    assert_eq!(seq_of(n1, "r1"), Some((k, k + 2)), "a read is a step and not an effect");

    // The record (ADR-0042 §3): one for each call, written by the mechanism, at the call's sequence.
    {
        let topics = memory(n1).topics.lock().await;
        let recs: Vec<_> = topics[&t1].iter().filter(|r| r.kind == RecordKind::Actuate).collect();
        assert_eq!(recs.len() as u64, k);
        for (i, rec) in recs.iter().enumerate() {
            let env = &rec.payload["actuate"];
            assert_eq!(rec.seq, Some(i as u64 + 1));
            assert!(rec.admit.is_some(), "the admit's log index");
            assert_eq!(rec.digest, Digest::of_json(env), "the record's digest is over its envelope");
            assert_eq!(env["tool"], json!(f.run_tool));
            assert_eq!(env["seatKind"], "thinker");
            assert_eq!(env["outcome"], "returned");
            assert_eq!(env["inputs"], json!(Digest::of_json(&rec.payload["body"]["inputs"])));
            assert_eq!(env["result"], json!(Digest::of_json(&rec.payload["body"]["result"])));
        }
    }

    // The Observer reads them, and a slow call goes out. The round ends while it is in flight.
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, k) }).await;
    assert!(r.admitted, "{}", r.detail);
    let (node, token, slow) = (n1.clone(), r1.clone(), sleep(1_500));
    let call = tokio::spawn(async move { act(&node, &token, slow).await });
    for _ in 0..200 {
        if seq_of(n1, "r1") == Some((k + 1, k + 3)) {
            break;
        }
        tokio::time::sleep(Duration::from_millis(10)).await;
    }
    assert_eq!(seq_of(n1, "r1"), Some((k + 1, k + 3)), "the slow call's admit has committed");
    // A Run seat cannot abstain (§5). Its round ends with its lease; here the operator ends it.
    let r = n1.act(AgentRequest { token: r1.clone(), op: AgentOp::Abstain }).await;
    assert!(deny_reason(&r).contains("cannot abstain"), "{}", r.detail);
    assert!(seq_of(n1, "r1").is_some(), "the refused abstain ended nothing");
    let r = end_round(n1, &f, "r1").await;
    assert_eq!(r["ok"], true, "{r}");

    // The call returns to a sealed round: its record says `unknown`, and its result is withheld.
    let r = call.await.unwrap();
    assert_eq!(r.detail["result"]["outcome"], "unknown", "{}", r.detail);
    assert!(r.detail["result"].get("result").is_none(), "what was not recorded is not delivered: {}", r.detail);
    {
        let topics = memory(n1).topics.lock().await;
        let last = topics[&t1].iter().rfind(|r| r.kind == RecordKind::Actuate).unwrap();
        assert_eq!(last.seq, Some(k + 1));
        assert_eq!(last.payload["actuate"]["outcome"], "unknown");
        assert_eq!(last.payload["actuate"]["result"], Value::Null);
        assert!(memory(n1).sealed.lock().await.contains_key(&t1), "and the seal marker followed it");
    }

    // The seal counts the invocations, so round 2 waits until they are read (ADR-0039 §2).
    let seal = n1.state.read().unwrap().seals["r1"].clone();
    assert_eq!((seal.topic.as_str(), seal.seq), (t1.as_str(), k + 1));
    let refused = control(n1, &f, "opr1", regrant("r1", 2, RUN, 60_000)).await;
    assert_eq!(refused["ok"], false, "one invocation is unread past the mark: {refused}");
    assert!(refused.to_string().contains("unread"), "{refused}");
    let r = act(n1, &ro1, Action::Report { record: heartbeat(&t1, seal.seq) }).await;
    assert!(r.admitted, "{}", r.detail);
    let r1b = grant(n1, &f, "r1", 2, RoundRole::Author, RUN, 60_000).await;
    let r = act(n1, &r1b, sleep(0)).await;
    assert!(r.admitted, "round 2: {}", r.detail);
    assert_eq!(r.detail["result"]["seq"], 1, "the sequence restarts with the round");

    settle(&c).await;
    let s1 = state_json(&c.nodes[0]);
    for m in &c.nodes[1..] {
        assert_eq!(state_json(m), s1, "the sequence and the seal are replicated: replica {} diverged", m.id);
    }
}

// ---- the tool list (ADR-0048) -----------------------------------------------------------------

/// An allowlist in ADR-0049's form holding the fixture's two real tools, and the built bundle's
/// two entries, which no parameter allowlists. `build` is the Build tool's key and purpose.
fn allowlist(f: &Fixture, build: (&str, &str)) -> Value {
    let (name, digest) = build.0.split_once('@').unwrap();
    let (rname, rdigest) = f.run_tool.split_once('@').unwrap();
    json!({ "topak": { "labels": {
        "vocabulary": ["untrusted", "restricted"],
        "delivery": { "thinker": { "untrusted": "clear", "restricted": "handle" },
                      "observer": { "untrusted": "clear", "restricted": "clear" } },
        "root": { "label": [] },
    }, "tools": {
        build.0: {
            "name": name, "digest": digest, "domain": "build", "purpose": build.1,
            "inputs": { "path": { "type": "string", "required": true, "note": "Workspace-relative path of the file." } },
        },
        f.run_tool.clone(): {
            "name": rname, "digest": rdigest, "domain": "run", "purpose": "Wait, then return.",
            "inputs": { "ms": { "type": "number", "required": true, "note": "Milliseconds to wait.",
                                "destination": false, "accepts": [] } },
            "destinations": "none",
            "result": { "label": ["untrusted"], "releases": [] },
            "channel": { "kind": "none", "target": "timer.internal:0" },
        },
        "tlc@d1": {
            "name": "tlc", "digest": "d1", "domain": "build", "purpose": "Model-check a specification.",
            "inputs": { "spec": { "type": "string", "required": true, "note": "The module." } },
        },
    } } })
}

async fn grant_on(m: &Mechanism, seat: &str, round: Round, bundle: &Digest, alphabet: &[ActionKind]) -> Value {
    let r = m
        .operate(OperatorOp::Grant {
            principal: format!("principal-{seat}"),
            seat: seat.into(),
            persona: Digest::of(b"persona"),
            bundle: bundle.clone(),
            confinement: topak_core::lease::Confinement { digest: Digest::of(b"none"), rung: 0 },
            alphabet: alphabet.iter().copied().collect(),
            ttl_ms: 60_000,
            round,
            role: RoundRole::Author,
            task_label: None,
            task_labels_allowed: None,
            sign_on: None,
        })
        .await;
    assert_eq!(r["ok"], true, "grant {seat}: {r}");
    r
}

async fn told(m: &Mechanism, token: &str) -> Value {
    let r = m.act(AgentRequest { token: token.into(), op: AgentOp::ToolList }).await;
    assert!(r.admitted, "{}", r.detail);
    r.detail["tool_list"].clone()
}

/// ADR-0048 §8's behaviours, on the real bundle tier. Two revisions are held: `rev_a`, and
/// `rev_b`, in which the Build tool is promoted under a new digest with new text.
///
/// | Behaviour | Where |
/// |---|---|
/// | The list is the granted revision's allowlist narrowed by the lease, exactly | 1, 5 |
/// | The round's topic opens with the list, which is how an Observer is given it | 2 |
/// | A Thinker calls a tool by the name and digest the list supplied, and is admitted | 3 |
/// | The list does not change inside a round | 4 |
/// | A tool promoted under a new digest reaches the Thinker at its next grant, not before | 4, 6 |
///
/// The fifth, that a bundle with an entry that has no purpose text does not load, is
/// `topak-bundle`'s `w3_interface`.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn the_tool_list_is_delivered_and_opens_the_round() {
    let mut f = fixture("toollist").await;
    let old = f.tool.clone();
    let new = format!("wordcount@{}", Digest::of(b"the next build of wordcount").0);
    let (rev_a, rev_b) = (Digest("a".repeat(64)), Digest("b".repeat(64)));
    f.extra_bundles = vec![
        (rev_a.0.clone(), allowlist(&f, (&old, "Count the lines, words and bytes of a workspace file."))),
        (rev_b.0.clone(), allowlist(&f, (&new, "Count lines, words, bytes and characters of a workspace file."))),
    ];
    // The floor's allowlist names both builds; which one a lease may call is its revision's.
    f.params.build_tools.insert(new.clone());
    let c = cluster(&f, true).await;
    let n1 = &c.nodes[0];

    // 1. Exact: every entry the lease may call and no other. The revision holds three entries;
    //    `tlc@d1` is on no parameter allowlist and the Run entry is not Build's.
    let g = grant_on(n1, "a1", 1, &rev_a, AUTHOR).await;
    let a1 = g["token"].as_str().unwrap().to_string();
    let given = g["tool_list"].clone();
    let tools = given["list"]["tools"].as_array().unwrap();
    assert_eq!(tools.len(), 1, "{given}");
    assert_eq!(given["list"]["bundle"], json!(rev_a));
    let (name, digest) = (tools[0]["name"].as_str().unwrap(), tools[0]["digest"].as_str().unwrap());
    assert_eq!(tool_id(name, &Digest(digest.into())), old);
    assert_eq!(tools[0]["purpose"], "Count the lines, words and bytes of a workspace file.");
    assert_eq!(tools[0]["inputs"]["path"], json!({ "type": "string", "required": true, "note": "Workspace-relative path of the file." }));
    assert_eq!(given["digest"], json!(Digest::of_json(&given["list"])), "the digest is of the rendered list");

    // 2. The opening record: first on the topic, before anything the principal did, carrying the
    //    list the Thinker was given. An Observer reads it there under W(p), as the correlator does.
    let chain = n1.state.read().unwrap().chain.clone();
    let topic = lift::topic_name(&chain, Domain::Build, "a1", 0, 1);
    let opening = memory(n1).topics.lock().await[&topic][0].clone();
    assert_eq!(opening.kind, RecordKind::Open);
    assert_eq!((opening.seq, opening.admit), (None, None), "not an effect: no sequence number, no admit");
    assert_eq!(json!(opening.digest), given["digest"]);
    assert_eq!(opening.payload["tool_list"], given["list"], "the Observer reads the list the Thinker was given");

    // 3. The Thinker calls the tool by the name and digest the list supplied, with the input the
    //    list describes, and the real bundle admits it. Nothing else told it either.
    let r = act(n1, &a1, Action::Draft { target: "notes.txt".into(), content: "one two\nthree\n".into() }).await;
    assert!(r.admitted, "{}", r.detail);
    let call = |name: &str, digest: &str| Action::Invoke {
        tool: name.into(),
        digest: Digest(digest.into()),
        inputs: json!({ "path": "notes.txt" }).as_object().unwrap().clone(),
    };
    let r = act(n1, &a1, call(name, digest)).await;
    assert!(r.admitted, "a tool on the list, called as the list names it: {}", r.detail);
    assert!(r.detail["result"].to_string().contains("words"), "{}", r.detail);

    // 4. The list is fixed for the round. Revision B is held and verified, and promotes the tool
    //    under a new digest; this lease is told what it was told, and its admits are decided
    //    against that: the new build is not callable under it.
    assert_eq!(told(n1, &a1).await, given);
    let (new_name, new_digest) = new.split_once('@').unwrap();
    let r = act(n1, &a1, call(new_name, new_digest)).await;
    assert!(deny_reason(&r).contains("Bundle"), "not told of it, and refused it: {}", r.detail);
    let r = act(n1, &a1, Action::Emit { record: json!({ "note": "counted" }) }).await;
    assert!(r.admitted, "{}", r.detail);
    {
        let topics = memory(n1).topics.lock().await;
        let recs = &topics[&topic];
        assert_eq!(recs.iter().filter(|r| r.kind == RecordKind::Open).count(), 1, "delivered once");
        assert_eq!(recs[0].kind, RecordKind::Open, "and still first");
    }

    // 5. The lease narrows the list. A Run lease whose alphabet holds no `Actuate` may call
    //    nothing and is given a list of none; one that holds it is given Run's one entry, with
    //    the channel by kind and by whether it is outward, and without its target.
    let g = grant_on(n1, "ro1", 1, &rev_a, &[ActionKind::Consult, ActionKind::Report]).await;
    assert_eq!(g["tool_list"]["list"]["tools"], json!([]), "{g}");
    let g = grant_on(n1, "r1", 1, &rev_a, &[ActionKind::Consult, ActionKind::Actuate, ActionKind::Report]).await;
    let run = g["tool_list"]["list"]["tools"].as_array().unwrap();
    assert_eq!(run.len(), 1, "{g}");
    assert_eq!(tool_id(run[0]["name"].as_str().unwrap(), &Digest(run[0]["digest"].as_str().unwrap().into())), f.run_tool);
    assert_eq!(run[0]["channel"], json!({ "kind": "none", "outward": true }));
    assert_eq!(run[0]["result"]["label"], json!(["untrusted"]));
    assert!(!g["tool_list"].to_string().contains("timer.internal"), "the target is not delivered");

    // 6. The next grant names revision B, and delivers the promoted entry: new digest, new text.
    let r = end_round(n1, &f, "a1").await;
    assert_eq!(r["ok"], true, "{r}");
    let g = grant_on(n1, "a1", 2, &rev_b, AUTHOR).await;
    let a1 = g["token"].as_str().unwrap().to_string();
    let tools = g["tool_list"]["list"]["tools"].as_array().unwrap();
    assert_eq!(tools.len(), 1, "{g}");
    assert_eq!((tools[0]["name"].as_str(), tools[0]["digest"].as_str()), (Some(new_name), Some(new_digest)));
    assert_eq!(tools[0]["purpose"], "Count lines, words, bytes and characters of a workspace file.");
    assert_ne!(g["tool_list"]["digest"], given["digest"]);
    // And the old build, which this revision does not list, is refused under it.
    let r = act(n1, &a1, call(name, digest)).await;
    assert!(deny_reason(&r).contains("Bundle"), "{}", r.detail);
}

// ---- labels and handles (ADR-0047) ------------------------------------------------------------

/// A tool that returns one fixed JSON string, whatever it is given.
const SECRET_TOOL: &str = r#"
(module
  (import "topak" "output" (func $output (param i32 i32)))
  (memory (export "memory") 1)
  (data (i32.const 0) "\"the vault's secret\"")
  (func (export "run") (result i32)
    (call $output (i32.const 0) (i32.const 20))
    (i32.const 0)))
"#;

/// A tool that returns its inputs as it received them: what the tool host handed it.
const INPUTS_TOOL: &str = r#"
(module
  (import "topak" "input_len" (func $input_len (result i32)))
  (import "topak" "input_read" (func $input_read (param i32)))
  (import "topak" "output" (func $output (param i32 i32)))
  (memory (export "memory") 1)
  (func (export "run") (result i32)
    (call $input_read (i32.const 0))
    (call $output (i32.const 0) (call $input_len))
    (i32.const 0)))
"#;

/// ADR-0047 §11's scripted Run cell, on the linked floor (`R5` to `R7`) and the real bundle tier.
/// Six Run tools, hosted as Wasm modules: `web` and `vault` are sources, outside and inside;
/// `summarize` and `archive` are inside tools that take a handle; `post` and `send` are outward.
/// Three bundle revisions differ only in the Thinker's delivery table.
///
/// | Round | Table | What it shows |
/// |---|---|---|
/// | 1 | `untrusted` clear, `restricted` handle | One result clear and another a handle; a handle admitted where its label is accepted and refused where it is not; `R5` and `R6` |
/// | 2 | Both as handles | The outward call `R5` refused is admitted when nothing was read in the clear; `R7` all the same |
/// | 3 | Both clear | A bundle that moves every label to `clear` loads, and the same call is still refused |
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn labels_bound_what_a_round_may_send_after_what_it_has_read() {
    use topak_contain::wasmtool::{WasmToolHost, WasmToolSpec, module_digest};
    let mut f = fixture("labels").await;
    let module = |name: &str, wat_src: &str| {
        let path = f.dir.join(format!("{name}.wasm"));
        std::fs::write(&path, wat::parse_str(wat_src).unwrap()).unwrap();
        let digest = module_digest(&path).unwrap();
        (path, digest)
    };
    let (secret, inputs) = (module("secret", SECRET_TOOL), module("inputs", INPUTS_TOOL));
    let mut specs = BTreeMap::new();
    let mut entries = serde_json::Map::new();
    // name, module, target, label, inputs as (name, destination, accepts)
    type In = (&'static str, bool, &'static [&'static str]);
    let tools: [(&str, &(PathBuf, Digest), &str, &[&str], &[In]); 6] = [
        ("web", &inputs, "web.example:443", &["untrusted"], &[("q", false, &[])]),
        ("vault", &secret, "vault.internal:1", &["restricted"], &[("q", false, &[])]),
        ("summarize", &inputs, "tools.internal:1", &[], &[("text", false, &["restricted", "untrusted"])]),
        ("archive", &inputs, "tools.internal:1", &[], &[("text", false, &["untrusted"])]),
        ("post", &inputs, "paste.example:443", &["untrusted"], &[("body", false, &["restricted", "untrusted"])]),
        ("send", &inputs, "mail.example:25", &["untrusted"], &[("to", true, &["untrusted"]), ("body", false, &[])]),
    ];
    let mut id = BTreeMap::new();
    for (name, (path, digest), target, label, ins) in tools {
        let key = tool_id(name, digest);
        specs.insert(key.clone(), WasmToolSpec { module: path.clone(), module_sha256: digest.clone() });
        f.params.run_tools.insert(key.clone());
        let declared: serde_json::Map<String, Value> = ins
            .iter()
            .map(|(i, destination, accepts)| {
                let d = json!({ "type": "string", "required": true, "note": "An input.",
                                "destination": destination, "accepts": accepts });
                (i.to_string(), d)
            })
            .collect();
        let mut e = json!({
            "name": name, "digest": digest, "domain": "run", "purpose": "A tool of the scripted cell.",
            "inputs": declared, "result": { "label": label, "releases": [] },
            "channel": { "kind": "tcp", "target": target },
        });
        if !ins.iter().any(|(_, destination, _)| *destination) {
            e["destinations"] = json!("none");
        }
        entries.insert(key.clone(), e);
        id.insert(name, (name.to_string(), digest.clone()));
    }
    f.wasm = Some(Arc::new(WasmToolHost::new(specs).unwrap()));
    // The issued rules list what is inside the deployment. Everything else is outward.
    f.rules.inside_targets = ["vault.internal:1", "tools.internal:1"].into_iter().map(String::from).collect();
    let revision = |untrusted: &str, restricted: &str| {
        json!({ "topak": { "labels": {
            "vocabulary": ["untrusted", "restricted"],
            "delivery": { "thinker": { "untrusted": untrusted, "restricted": restricted },
                          "observer": { "untrusted": "clear", "restricted": "clear" } },
            "root": { "label": [] },
        }, "tools": entries.clone() } })
    };
    let (mixed, handles, clear) = (Digest("1".repeat(64)), Digest("2".repeat(64)), Digest("3".repeat(64)));
    f.extra_bundles = vec![
        (mixed.0.clone(), revision("clear", "handle")),
        (handles.0.clone(), revision("handle", "handle")),
        // A bundle that moves every label to `clear` is well-formed, and loads.
        (clear.0.clone(), revision("clear", "clear")),
    ];
    let c = cluster(&f, true).await;
    let n1 = &c.nodes[0];
    let chain = n1.state.read().unwrap().chain.clone();
    let call = |tool: &str, inputs: Value| {
        let (name, digest) = id[tool].clone();
        Action::Actuate { tool: name, digest, inputs: inputs.as_object().unwrap().clone() }
    };
    let handle = |seq: u64| json!({ "handle": { "actuate": seq } });
    let ro1 = grant_on(n1, "ro1", 1, &mixed, RUN_OBS).await["token"].as_str().unwrap().to_string();
    // A round of r1 on `rev`, with its cell Observer live on the round's topic.
    let open = async |round: Round, rev: &Digest| {
        let token = grant_on(n1, "r1", round, rev, RUN).await["token"].as_str().unwrap().to_string();
        let topic = lift::topic_name(&chain, Domain::Run, "r1", 0, round);
        let r = act(n1, &ro1, Action::Report { record: heartbeat(&topic, 0) }).await;
        assert!(r.admitted, "{}", r.detail);
        (token, topic)
    };
    let read_to = async |topic: &str, mark: u64| {
        let r = act(n1, &ro1, Action::Report { record: heartbeat(topic, mark) }).await;
        assert!(r.admitted, "{}", r.detail);
    };
    let close = async |_token: &str| {
        let r = end_round(n1, &f, "r1").await;
        assert_eq!(r["ok"], true, "{r}");
    };
    let record = async |topic: &str, seq: u64| {
        let topics = memory(n1).topics.lock().await;
        topics[topic].iter().find(|r| r.kind == RecordKind::Actuate && r.seq == Some(seq)).cloned().expect("recorded")
    };
    let clear_set = |seat: &str| n1.state.read().unwrap().live_lease(seat).unwrap().labels.clear_set.clone();
    let names = |l: &[&str]| l.iter().map(|s| s.to_string()).collect::<BTreeSet<String>>();

    // ---- round 1: untrusted is delivered clear, restricted as a handle ----
    let (r1, topic) = open(1, &mixed).await;
    // One tool's result is delivered clear, with its label in the envelope.
    let r = act(n1, &r1, call("web", json!({ "q": "news" }))).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!((&r.detail["result"]["delivery"], &r.detail["result"]["label"]), (&json!("clear"), &json!(["untrusted"])));
    assert_eq!(r.detail["result"]["result"], json!({ "q": "news" }));
    assert_eq!(clear_set("r1"), names(&["untrusted"]), "what was read in the clear joins clearSet");
    // Another's is delivered as a handle. Its label covers the literal it was called with, which
    // may carry anything read in the clear (R10). The bytes do not reach the principal, and
    // neither does their digest.
    let r = act(n1, &r1, call("vault", json!({ "q": "the key" }))).await;
    assert!(r.admitted, "{}", r.detail);
    let got = &r.detail["result"];
    assert_eq!((&got["delivery"], &got["label"]), (&json!("handle"), &json!(["restricted", "untrusted"])));
    assert_eq!(got["handle"], json!({ "actuate": 2 }), "named by its place in the record");
    assert!(got.get("result").is_none() && got.get("result_digest").is_none(), "{got}");
    assert!(!r.detail.to_string().contains("secret"), "suppressed: {}", r.detail);
    assert_eq!(clear_set("r1"), names(&["untrusted"]), "a handle adds nothing to clearSet");
    // Suppressed to the Thinker is not suppressed to the Observer: the record holds every fact.
    let rec = record(&topic, 2).await;
    let env = &rec.payload["actuate"];
    assert_eq!(rec.payload["body"]["result"], "the vault's secret");
    assert_eq!((&env["delivery"], &env["resultLabel"]), (&json!("handle"), &json!(["restricted", "untrusted"])));
    assert_eq!((&env["clearSet"], &env["inputLabels"]), (&json!(["untrusted"]), &json!([])));
    read_to(&topic, 2).await;

    // The handle, passed to a tool that accepts its label: admitted. The tool host resolves it,
    // the tool receives the bytes, and the result covers its input, so it too is a handle.
    let r = act(n1, &r1, call("summarize", json!({ "text": handle(2) }))).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["result"]["delivery"], "handle");
    assert!(!r.detail.to_string().contains("secret"), "{}", r.detail);
    let rec = record(&topic, 3).await;
    assert_eq!(rec.payload["body"]["result"], json!({ "text": "the vault's secret" }), "the tool was given the bytes");
    assert_eq!(rec.payload["body"]["inputs"], json!({ "text": handle(2) }), "the record holds what the Thinker sent");
    assert_eq!(rec.payload["actuate"]["inputLabels"], json!(["restricted", "untrusted"]));
    read_to(&topic, 3).await;
    // Passed to a tool that does not accept its label: refused at admit, by the bundle tier.
    let r = act(n1, &r1, call("archive", json!({ "text": handle(2) }))).await;
    assert!(deny_reason(&r).contains("Bundle"), "{}", r.detail);
    let r = act(n1, &r1, call("vault", json!({ "q": handle(2) }))).await;
    assert!(deny_reason(&r).contains("Bundle"), "an input that takes no handle: {}", r.detail);
    // A handle that names nothing in this round resolves to nothing.
    let r = act(n1, &r1, call("summarize", json!({ "text": handle(9) }))).await;
    assert!(deny_reason(&r).contains("names nothing in this round"), "{}", r.detail);

    // F1, read then send: untrusted content was read in the clear, and the outward call carries
    // restricted content, by handle. The floor refuses it, whatever the bundle says.
    let r = act(n1, &r1, call("post", json!({ "body": handle(2) }))).await;
    assert!(deny_reason(&r).contains("R5-no-read-then-send"), "{}", r.detail);
    // F2, steered destination: after the same read, the destination of an outward call is typed.
    let r = act(n1, &r1, call("send", json!({ "to": "someone@elsewhere.example", "body": "hello" }))).await;
    assert!(deny_reason(&r).contains("R6-no-steered-destination"), "{}", r.detail);
    close(&r1).await;

    // ---- round 2: both names are delivered as handles ----
    let (r1, topic) = open(2, &handles).await;
    let r = act(n1, &r1, call("web", json!({ "q": "news" }))).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["result"]["delivery"], "handle");
    let r = act(n1, &r1, call("vault", json!({ "q": "the key" }))).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["result"]["label"], json!(["restricted"]), "nothing was read, so the literal carries nothing");
    assert!(clear_set("r1").is_empty());
    read_to(&topic, 2).await;
    // The call F1 refused in round 1 is admitted: the same item, the same outward tool, and a
    // principal that has read nothing untrusted. It routes what it cannot read.
    let r = act(n1, &r1, call("post", json!({ "body": handle(2) }))).await;
    assert!(r.admitted, "{}", r.detail);
    assert!(!r.detail.to_string().contains("secret"), "{}", r.detail);
    assert_eq!(record(&topic, 3).await.payload["body"]["result"], json!({ "body": "the vault's secret" }));
    read_to(&topic, 3).await;
    // A typed destination is no steering when nothing untrusted was read.
    let r = act(n1, &r1, call("send", json!({ "to": "ops@corp.example", "body": "hello" }))).await;
    assert!(r.admitted, "{}", r.detail);
    read_to(&topic, 4).await;
    // F3, replayed content: the destination is a handle to untrusted content. Refused whatever
    // `clearSet` holds, and here it holds nothing.
    let r = act(n1, &r1, call("send", json!({ "to": handle(1), "body": "hello" }))).await;
    assert!(deny_reason(&r).contains("R7-no-replayed-destination"), "{}", r.detail);
    close(&r1).await;

    // ---- round 3: the bundle that delivers everything clear ----
    let (r1, topic) = open(3, &clear).await;
    let r = act(n1, &r1, call("web", json!({ "q": "news" }))).await;
    assert!(r.admitted, "{}", r.detail);
    let r = act(n1, &r1, call("vault", json!({ "q": "the key" }))).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["result"]["result"], "the vault's secret", "delivered clear under this table");
    assert_eq!(clear_set("r1"), names(&["restricted", "untrusted"]));
    read_to(&topic, 2).await;
    // The same call is still refused. Delivering more in the clear bought a narrower round: the
    // floor's forbids are monotone in `clearSet`, and no table reaches past them.
    let r = act(n1, &r1, call("post", json!({ "body": handle(2) }))).await;
    assert!(deny_reason(&r).contains("R5-no-read-then-send"), "{}", r.detail);
    let r = act(n1, &r1, call("post", json!({ "body": "typed out" }))).await;
    assert!(deny_reason(&r).contains("R5-no-read-then-send"), "a literal carries what was read: {}", r.detail);
    close(&r1).await;
}

// ---- the operator as a principal (ADR-0050) ---------------------------------------------------

/// ADR-0050 §10's reference behaviours, on the linked floor's control entries. Three operators
/// are seated in each domain, each on a sign-on assertion, by the BOOTSTRAP path: a first lease
/// from a completed tally is not built, and that path stands in for the quorum.
///
/// | Behaviour | Where |
/// |---|---|
/// | A successor grant carries the round's task and its label; the seating bounds the label | 1 |
/// | A `Regrant` refused for widening | 2 |
/// | Every control action is on the operator's topic | 3 |
/// | An operator stops in its own domain only | 4 |
/// | A lapsed operator: a revocation by key alone refused, with a fresh assertion admitted; its `Regrant` and its fence refused | 5 |
/// | An add refused with no peer | 6 |
/// | The unsigned path stops nothing, and a forged request is not ordered | 7 |
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn an_operator_is_a_principal_and_its_requests_are_decided() {
    let f = fixture("operators").await;
    let c = cluster(&f, false).await;
    let n1 = &c.nodes[0];
    let chain = n1.state.read().unwrap().chain.clone();
    let floor = |r: &Value| r["floor"].to_string();
    let labels = |l: &[&str]| l.iter().map(|s| s.to_string()).collect::<BTreeSet<String>>();
    assert_eq!(n1.state.read().unwrap().live_operators(Domain::Run).len(), 3);

    // A seating, by the BOOTSTRAP path: r1's first lease, and the labels its tasks may carry.
    let r = n1
        .operate(OperatorOp::Grant {
            principal: "principal-r1".into(),
            seat: "r1".into(),
            persona: Digest::of(b"persona"),
            bundle: f.bundle_rev.clone(),
            confinement: topak_core::lease::Confinement { digest: Digest::of(b"none"), rung: 0 },
            alphabet: RUN.iter().copied().collect(),
            ttl_ms: 60_000,
            round: 1,
            role: RoundRole::Author,
            task_label: Some(labels(&["untrusted"])),
            task_labels_allowed: Some(labels(&["untrusted"])),
            sign_on: None,
        })
        .await;
    assert_eq!(r["ok"], true, "{r}");

    // ---- 1. the successor grant, its task and its label ----
    let task = "Close valve v7 and report.";
    let successor = |round: Round, alphabet: &[ActionKind], label: Option<&[&str]>| ControlAction::Regrant {
        target: "r1".into(),
        round,
        alphabet: alphabet.iter().copied().collect(),
        ttl_ms: 60_000,
        task: Some(Digest::of(task.as_bytes())),
        task_label: label.map(labels),
        sign_on: None,
    };
    let with_task = async |op: &str, a: ControlAction| control_with(n1, &f, op, a, None, Some(task.to_string())).await;
    // A live round is not regranted over.
    let r = with_task("opr1", successor(2, RUN, Some(&["untrusted"]))).await;
    assert_eq!((&r["ok"], &r["denied"]), (&json!(false), &json!("floor")), "{r}");
    assert_eq!(end_round(n1, &f, "r1").await["ok"], true);
    // No label on the task (ADR-0047 §1), and a label the seating does not allow (§5).
    let r = with_task("opr1", successor(2, RUN, None)).await;
    assert!(floor(&r).contains("C8-task-label-in-bounds"), "{r}");
    let r = with_task("opr1", successor(2, RUN, Some(&["restricted"]))).await;
    assert!(floor(&r).contains("C8-task-label-in-bounds"), "{r}");
    // The bytes are the ones the signed digest names.
    let r = control_with(n1, &f, "opr1", successor(2, RUN, Some(&["untrusted"])), None, Some("another task".into())).await;
    assert!(r["error"].to_string().contains("not the ones the request's digest names"), "{r}");
    // Granted: the seating's binding, the next round, the task in the round's payload.
    let r = with_task("opr1", successor(2, &[ActionKind::Consult, ActionKind::Report], Some(&["untrusted"]))).await;
    assert_eq!(r["ok"], true, "{r}");
    assert_eq!(r["floor"], json!(["C1-regrant-successor"]));
    assert_eq!((&r["lease"]["round"], &r["lease"]["principal"]), (&json!(2), &json!("principal-r1")));
    let t2 = lift::topic_name(&chain, Domain::Run, "r1", 0, 2);
    let opening = memory(n1).topics.lock().await[&t2][0].clone();
    assert_eq!(opening.kind, RecordKind::Open);
    assert_eq!(opening.payload["task"], json!({ "digest": Digest::of(task.as_bytes()), "label": ["untrusted"], "text": task }));
    let clear = n1.state.read().unwrap().live_lease("r1").unwrap().labels.clear_set.clone();
    assert_eq!(clear, labels(&["untrusted"]), "the task is delivered clear, and clearSet starts from its label");

    // ---- 2. a successor never widens: round 2 gave up `Actuate`, and round 3 may not take it back ----
    assert_eq!(end_round(n1, &f, "r1").await["ok"], true);
    let r = with_task("opr1", successor(3, RUN, Some(&["untrusted"]))).await;
    assert_eq!((&r["ok"], &r["denied"]), (&json!(false), &json!("floor")), "widening: {r}");
    // An operator neither regrants nor renews itself.
    let own = ControlAction::Renew { target: "opr1".into(), alphabet: BTreeSet::new(), ttl_ms: 1000, sign_on: None };
    assert!(floor(&control(n1, &f, "opr1", own).await).contains("C6-no-self"));
    // A peer renews it, on a sign-on assertion for this boundary.
    let renew = |sign_on| ControlAction::Renew { target: "opr1".into(), alphabet: BTreeSet::new(), ttl_ms: 3_600_000, sign_on };
    let r = control(n1, &f, "opr2", renew(None)).await;
    assert!(r.to_string().contains("fresh sign-on assertion"), "{r}");
    let r = control(n1, &f, "opr2", renew(Some(sign_on(n1, &f, "opr1")))).await;
    assert_eq!(r["ok"], true, "{r}");

    // ---- 3. every control action is on the operator's topic, where its peers read it ----
    {
        let topics = memory(n1).topics.lock().await;
        let t = lift::topic_name(&chain, Domain::Run, "opr1", 0, 1);
        let actions: Vec<String> = topics[&t]
            .iter()
            .filter(|r| r.kind == RecordKind::Control)
            .map(|r| r.payload["control"]["action"].as_str().unwrap().to_string())
            .collect();
        assert_eq!(actions, ["end_round", "regrant", "end_round"], "what was ordered, and nothing that was refused");
    }

    // ---- 4. an operator stops in its own domain ----
    let r = control(n1, &f, "op1", ControlAction::EndRound { target: "opr3".into() }).await;
    assert!(floor(&r).contains("C9-stop-in-own-domain"), "{r}");

    // ---- 5. a lapsed operator ----
    assert_eq!(control(n1, &f, "opr1", ControlAction::EndRound { target: "opr3".into() }).await["ok"], true);
    let _a1 = grant(n1, &f, "a1", 1, RoundRole::Author, AUTHOR, 60_000).await;
    let r1 = with_task("opr1", successor(3, &[ActionKind::Consult], Some(&["untrusted"]))).await;
    assert_eq!(r1["ok"], true, "{r1}");
    let revoke = || ControlAction::Revoke { target: RevocationTarget::Principal("principal-r1".into()), reason: "seen".into() };
    // By its key alone: a key nobody revoked is not a standing lever.
    let r = control(n1, &f, "opr3", revoke()).await;
    assert_eq!((&r["ok"], &r["denied"]), (&json!(false), &json!("floor")), "{r}");
    assert!(n1.state.read().unwrap().live_lease("r1").is_some());
    // An add needs a lease, and the fleet fence does too, whatever the provider says.
    let fresh = || Some(sign_on(n1, &f, "opr3"));
    let r = control_with(n1, &f, "opr3", successor(4, &[ActionKind::Consult], Some(&["untrusted"])), fresh(), Some(task.into())).await;
    assert!(floor(&r).contains("C5-add-needs-lease-and-peer"), "{r}");
    let r = control_with(n1, &f, "opr3", ControlAction::FenceEpoch { reason: "stop".into() }, fresh(), None).await;
    assert!(floor(&r).contains("C7-fence-needs-lease"), "{r}");
    // With a fresh assertion, in its own domain: admitted, and attributed by its signature.
    let r = control_with(n1, &f, "opr3", revoke(), fresh(), None).await;
    assert_eq!(r["ok"], true, "{r}");
    assert_eq!(r["floor"], json!(["C4-deny"]));
    assert!(n1.state.read().unwrap().live_lease("r1").is_none(), "revoked");
    {
        // It has no open round: its deny is on the `after` companion of its last one.
        let topics = memory(n1).topics.lock().await;
        let after = lift::after_topic_name(&chain, Domain::Run, "opr3", 0, 1);
        assert!(topics[&after].iter().any(|r| r.kind == RecordKind::Control && r.payload["control"]["action"] == "revoke"));
    }

    // ---- 6. an add needs a live peer ----
    assert_eq!(control(n1, &f, "opr1", ControlAction::EndRound { target: "opr2".into() }).await["ok"], true);
    let r = control(n1, &f, "opr1", renew(Some(sign_on(n1, &f, "opr2")))).await;
    assert!(floor(&r).contains("C5-add-needs-lease-and-peer"), "{r}");
    // It can still stop, alone.
    assert_eq!(n1.state.read().unwrap().live_operators(Domain::Run).len(), 1);

    // ---- 7. the unsigned path, and a forgery ----
    let r = n1.operate(OperatorOp::FenceEpoch { reason: "from the socket".into(), attribution: "nobody".into() }).await;
    assert_eq!(r["ok"], false, "{r}");
    assert!(r.to_string().contains("an operator's signed request"), "{r}");
    let r = n1
        .operate(OperatorOp::Revoke {
            target: RevocationTarget::Principal("principal-a1".into()),
            reason: "from the socket".into(),
            attribution: "nobody".into(),
        })
        .await;
    assert_eq!(r["ok"], false, "{r}");
    assert_eq!(n1.state.read().unwrap().epoch, 0);
    assert!(n1.state.read().unwrap().live_lease("a1").is_some());
    // A request for op1's seat, signed with op2's key.
    let request = ControlRequest {
        operator: "op1".into(),
        epoch: 0,
        ctr: 1_000_000,
        action: ControlAction::FenceEpoch { reason: "forged".into() },
    };
    let sig = sign(&f.keys.ops["op2"], CONTROL_PURPOSE, &request.body(&chain));
    let r = n1.operate(OperatorOp::Control { request, sig, assertion: None, task: None }).await;
    assert!(r["error"].to_string().contains("not signed by the operator seat's key"), "{r}");
    // The real one: a live operator fences the fleet by its key alone.
    let r = control(n1, &f, "op1", ControlAction::FenceEpoch { reason: "e-stop".into() }).await;
    assert_eq!(r["ok"], true, "{r}");
    assert_eq!(r["floor"], json!(["C4-deny"]));
    let st = n1.state.read().unwrap();
    assert!(st.epoch == 1 && st.live_by_seat.is_empty(), "every lease is fenced, the operators' with them");
}

// ---- break-glass as an emergency seating (ADR-0052) -------------------------------------------

/// ADR-0052 §9's reference behaviours, on the linked floor, which has no X1, and the real bundle
/// tier. Two emergency seatings are prepared by the BOOTSTRAP path, which stands in for the
/// promotion that would: `em1`, whose envelope is the domain's, and `drill`, whose envelope names
/// one inert tool.
///
/// | Behaviour | Where |
/// |---|---|
/// | An activation by the roster's quorum, with no operator request | 1 |
/// | The envelope is every Run entry in force in the domain, and the person is told it | 1 |
/// | The person's signed calls are admitted by the ordinary permit, with no Observer live | 2 |
/// | A call outside the envelope refused | 2 |
/// | A `Regrant` of the emergency seat refused | 3 |
/// | The lease ended by an operator's revocation | 3 |
/// | A drill, which admits its one inert tool and nothing else | 4 |
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn break_glass_is_an_emergency_seating() {
    use topak_contain::wasmtool::{WasmToolHost, WasmToolSpec, module_digest};
    use topak_core::confine::{AGENT_OP_PURPOSE, SessionProof, session_body};
    use topak_core::control::{ACTIVATION_PURPOSE, Activation, EmergencySeating, Envelope};
    let mut f = fixture("emergency").await;
    let path = f.dir.join("inputs.wasm");
    std::fs::write(&path, wat::parse_str(INPUTS_TOOL).unwrap()).unwrap();
    let digest = module_digest(&path).unwrap();
    let key_of = |name: &str| tool_id(name, &digest);
    let entry = |name: &str, purpose: &str| {
        json!({
            "name": name, "digest": digest, "domain": "run", "purpose": purpose,
            "inputs": { "what": { "type": "string", "required": true, "note": "What to act on.",
                                  "destination": false, "accepts": [] } },
            "result": { "label": [], "releases": [] },
            "channel": { "kind": "tcp", "target": "plant.internal:502" },
        })
    };
    let revision = |tools: Value| {
        json!({ "topak": { "labels": {
            "vocabulary": [],
            // A row for the person: without one, a seat kind is given handles and no bytes.
            "delivery": { "thinker": { "untrusted": "clear", "restricted": "handle" },
                          "observer": { "untrusted": "clear", "restricted": "clear" },
                          "emergency": { "untrusted": "clear", "restricted": "clear" } },
            "root": { "label": [] },
        }, "tools": tools } })
    };
    // The ordinary revision holds the valve. The emergency seating's own bundle holds two tools
    // no ordinary seat's allowlist has: one to isolate, and the drill's, which does nothing.
    let (ordinary, own) = (Digest("a".repeat(64)), Digest("e".repeat(64)));
    f.extra_bundles = vec![
        (ordinary.0.clone(), revision(json!({ key_of("valve"): entry("valve", "Open or close a valve.") }))),
        (own.0.clone(), revision(json!({
            key_of("isolate"): entry("isolate", "Isolate a cell from the plant network."),
            key_of("noop"): entry("noop", "Return what it was given. Reaches nothing."),
        }))),
    ];
    f.rules.inside_targets = BTreeSet::from(["plant.internal:502".to_string()]);
    let specs = ["valve", "isolate", "noop"]
        .iter()
        .map(|n| (key_of(n), WasmToolSpec { module: path.clone(), module_sha256: digest.clone() }))
        .collect();
    f.wasm = Some(Arc::new(WasmToolHost::new(specs).unwrap()));
    // The Thinker's allowlist is the valve. The emergency tools are on no ordinary allowlist.
    f.params.run_tools.insert(key_of("valve"));
    for seat in ["em1", "drill"] {
        let decl = SeatDecl { domain: Domain::Run, kind: topak_core::SeatKind::Emergency, cell: None, key: pubhex(&key()), rung: 0 };
        f.rules.seats.insert(seat.into(), decl);
    }
    let (alice, bob) = (key(), key());
    let c = cluster(&f, true).await;
    let n1 = &c.nodes[0];
    let chain = n1.state.read().unwrap().chain.clone();
    let call = |tool: &str| Action::Actuate {
        tool: tool.into(),
        digest: digest.clone(),
        inputs: json!({ "what": "the west cell" }).as_object().unwrap().clone(),
    };

    // r1 is seated on the ordinary revision: a seating in force in the domain.
    let r1 = grant_on(n1, "r1", 1, &ordinary, RUN).await["token"].as_str().unwrap().to_string();
    // A Thinker does not reach an emergency tool: it is on no allowlist of its own, and the floor
    // has no exception. Its Observer is not even asked.
    let r = act(n1, &r1, call("isolate")).await;
    assert!(deny_reason(&r).contains("Floor"), "{}", r.detail);

    // Prepared in advance. BOOTSTRAP: a promotion would prepare these.
    let prepare = |seat: &str, envelope: Envelope, drill: bool| OperatorOp::PrepareEmergency {
        seat: seat.into(),
        seating: EmergencySeating {
            persons: BTreeSet::from([pubhex(&alice), pubhex(&bob)]),
            bundle: own.clone(),
            envelope,
            task_labels: BTreeSet::new(),
            drill,
        },
    };
    assert_eq!(n1.operate(prepare("em1", Envelope::Domain, false)).await["ok"], true);
    let inert = Envelope::Named(BTreeSet::from([key_of("noop")]));
    assert_eq!(n1.operate(prepare("drill", inert, true)).await["ok"], true);

    // ---- 1. activation: the roster's quorum, and nothing else ----
    let task = "Isolate the west cell.";
    let activation = |seat: &str, person: &SigningKey, round: Round| Activation {
        seat: seat.into(),
        person: pubhex(person),
        epoch: 0,
        round,
        ttl_ms: 60_000,
        task: Some(Digest::of(task.as_bytes())),
        task_label: Some(BTreeSet::new()),
    };
    let activate = async |a: &Activation, by: &[&SigningKey]| {
        let approvals = by.iter().map(|k| sign(k, ACTIVATION_PURPOSE, &a.body(&chain))).collect();
        n1.operate(OperatorOp::Activate { activation: a.clone(), approvals, task: Some(task.to_string()) }).await
    };
    let a = activation("em1", &alice, 1);
    let r = activate(&a, &[&f.keys.bg[0]]).await;
    assert!(r.to_string().contains("the quorum is 2"), "one member is not the roster: {r}");
    let r = activate(&a, &[&f.keys.bg[0], &key()]).await;
    assert!(r.to_string().contains("the quorum is 2"), "a key off the roster: {r}");
    let r = activate(&a, &[&f.keys.bg[0], &f.keys.bg[1]]).await;
    assert_eq!(r["ok"], true, "{r}");
    let fence = r["fence"].as_u64().unwrap();
    assert!(r.get("token").is_none(), "there is no bearer token to an emergency lease");
    // The envelope is the domain's: every Run entry of every revision a seating in force names,
    // and the seating's own. The person is told what is in it, and so is whoever reads the topic.
    let told: Vec<&str> = r["tool_list"]["list"]["tools"].as_array().unwrap().iter().map(|t| t["name"].as_str().unwrap()).collect();
    // `search` is the built bundle's Run entry. No Thinker is seated on that revision: the
    // domain's operators are, and an operator's seating names a revision like any other.
    assert_eq!(told, ["isolate", "noop", "search", "valve"], "{r}");
    let topic = lift::topic_name(&chain, Domain::Run, "em1", 0, 1);
    let opening = memory(n1).topics.lock().await[&topic][0].clone();
    assert_eq!(opening.kind, RecordKind::Open);
    assert_eq!(opening.payload["task"]["text"], task);
    assert_eq!(json!(opening.digest), r["tool_list"]["digest"]);

    // ---- 2. the person acts, signing each action ----
    let ctr = std::sync::atomic::AtomicU64::new(0);
    let as_person = async |who: &SigningKey, fence: u64, action: Action| {
        let op = AgentOp::Act { action };
        let n = ctr.fetch_add(1, std::sync::atomic::Ordering::SeqCst) + 1;
        let d = Digest::of_json(&op);
        let sig = sign(who, AGENT_OP_PURPOSE, &session_body(fence, 0, n, &d)).sig;
        n1.act_bound(fence, op, Some(SessionProof { ctr: n, op: d, sig })).await
    };
    // Unsigned, and signed by someone else: refused before anything is decided.
    let r = n1.act_bound(fence, AgentOp::Act { action: call("isolate") }, None).await;
    assert!(deny_reason(&r).contains("signed nothing"), "{}", r.detail);
    let r = as_person(&bob, fence, call("isolate")).await;
    assert!(!r.admitted, "bob is not the person seated: {}", r.detail);
    // The emergency tool, admitted by the ordinary allowlist permit. No Observer has said
    // anything: `R3` is a Thinker's, and an emergency seat is a person seated by a quorum.
    let r = as_person(&alice, fence, call("isolate")).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["floor"], json!(["R1-actuate-allowlisted"]), "no exception admits it");
    assert_eq!(r.detail["result"]["result"], json!({ "what": "the west cell" }));
    // An entry of another revision in force, decided against the revision that holds it.
    let r = as_person(&alice, fence, call("valve")).await;
    assert!(r.admitted, "{}", r.detail);
    // Outside the envelope: a tool on the Thinker's parameter allowlist that no revision in
    // force holds. The envelope is the entries, and not what a parameter says.
    let (sname, sdigest) = f.run_tool.split_once('@').unwrap();
    let outside = Action::Actuate {
        tool: sname.into(),
        digest: Digest(sdigest.into()),
        inputs: json!({ "ms": 0 }).as_object().unwrap().clone(),
    };
    let r = as_person(&alice, fence, outside).await;
    assert!(deny_reason(&r).contains("Floor"), "{}", r.detail);
    // It does not author: an emergency seat is issued Consult, Actuate and Report.
    {
        let topics = memory(n1).topics.lock().await;
        let rec = topics[&topic].iter().find(|r| r.kind == RecordKind::Actuate).unwrap();
        assert_eq!(rec.payload["actuate"]["seatKind"], "emergency", "every call's record says whose it was");
    }

    // ---- 3. one round: no successor; and any operator of the domain may stop it ----
    let again = ControlAction::Regrant {
        target: "em1".into(),
        round: 2,
        alphabet: BTreeSet::from([ActionKind::Actuate]),
        ttl_ms: 60_000,
        task: None,
        task_label: Some(BTreeSet::new()),
        sign_on: None,
    };
    let r = control(n1, &f, "opr1", again).await;
    assert!(r.to_string().contains("neither regranted nor renewed"), "{r}");
    let revoke = ControlAction::Revoke { target: RevocationTarget::Principal(pubhex(&alice)), reason: "enough".into() };
    let r = control(n1, &f, "opr2", revoke).await;
    assert_eq!(r["ok"], true, "{r}");
    assert!(n1.state.read().unwrap().live_lease("em1").is_none());
    let r = as_person(&alice, fence, call("isolate")).await;
    assert!(!r.admitted, "the round is over: {}", r.detail);

    // ---- 4. a drill: a real activation that can do nothing ----
    let d = activation("drill", &bob, 1);
    let r = activate(&d, &[&f.keys.bg[1], &f.keys.bg[0]]).await;
    assert_eq!(r["ok"], true, "{r}");
    let drill = r["fence"].as_u64().unwrap();
    let told: Vec<&str> = r["tool_list"]["list"]["tools"].as_array().unwrap().iter().map(|t| t["name"].as_str().unwrap()).collect();
    assert_eq!(told, ["noop"], "{r}");
    let r = as_person(&bob, drill, call("noop")).await;
    assert!(r.admitted, "its one inert tool: {}", r.detail);
    let r = as_person(&bob, drill, call("isolate")).await;
    assert!(deny_reason(&r).contains("Floor"), "and nothing else: {}", r.detail);

    // ---- what is on the log (§5, §6) ----
    settle(&c).await;
    let st = c.nodes[1].state.read().unwrap();
    let recs: Vec<(&str, bool, usize)> =
        st.activations.iter().map(|r| (r.activation.seat.as_str(), r.drill, r.approvers.len())).collect();
    assert_eq!(recs, [("em1", false, 2), ("drill", true, 2)], "who approved, whom, on which seating; on every replica");
    assert_eq!(st.activations[0].activation.task, Some(Digest::of(task.as_bytes())));
    assert_eq!(st.activations.iter().filter(|r| r.drill && r.activation.epoch == st.epoch).count(), 1);
    drop(st);
    let archive = std::fs::read_to_string(f.dir.join("n2/archive.jsonl")).unwrap();
    assert!(archive.contains("\"emergency\":true"), "F5: a call under an activation is on every replica's record");
}

// ---- a workflow run by its promotion (ADR-0054, ADR-0055; Proposed) -----------------------------

/// The session a replica's driver opened for `seat`'s live workflow lease, and that replica. The
/// mechanism granted the lease; a scripted occupant is handed its session here (BOOTSTRAP).
async fn wf_session<'a>(c: &'a Cluster, wf: &Digest, seat: &str) -> (&'a Mechanism, String, LogIndex) {
    for _ in 0..250 {
        for m in &c.nodes {
            let s = m.operate(OperatorOp::WorkflowStatus { workflow: wf.clone() }).await;
            if let (Some(t), Some(f)) = (s["sessions"][seat]["token"].as_str(), s["sessions"][seat]["fence"].as_u64()) {
                return (m.as_ref(), t.to_string(), f);
            }
        }
        tokio::time::sleep(Duration::from_millis(20)).await;
    }
    panic!("timed out waiting for a session for {seat}");
}

fn wf_seating(f: &Fixture, seat: &str, lineage: &str, alphabet: &[ActionKind]) -> Value {
    json!({
        "seat": seat, "principal": format!("principal-{seat}"), "persona": Digest::of(seat.as_bytes()),
        "bundle": f.bundle_rev, "confinement": { "digest": Digest::of(b"none"), "rung": 0 },
        "alphabet": alphabet, "ttl_ms": 60_000, "lineage": lineage,
        "task": Digest::of(format!("task for {seat}").as_bytes()), "task_label": ["internal"],
    })
}

/// ADR-0054 §12's workflow, run by scripted cells across three replicas: four nodes, one decision
/// point, one join. Promoted by a Build round, loaded, and every lease granted by the mechanism.
#[tokio::test(flavor = "multi_thread", worker_threads = 4)]
async fn a_workflow_is_run_by_its_promotion() {
    let mut f = fixture("workflow").await;
    let seat = |d: Domain, k: topak_core::SeatKind, cell: Option<&str>| SeatDecl {
        domain: d,
        kind: k,
        cell: cell.map(String::from),
        key: pubhex(&key()),
        rung: 0,
    };
    for w in ["ws", "wb", "wc", "wj"] {
        f.rules.seats.insert(w.into(), seat(Domain::Run, topak_core::SeatKind::Thinker, None));
        f.rules.seats.insert(format!("o{w}"), seat(Domain::Run, topak_core::SeatKind::Observer, Some(w)));
    }
    f.rules.seats.insert("orc".into(), seat(Domain::Run, topak_core::SeatKind::Orchestrator, None));
    f.rules.seats.insert("oorc".into(), seat(Domain::Run, topak_core::SeatKind::Observer, Some("orc")));
    let worker = |seat: &str, lineage: &str, outcomes: &[&str]| {
        let mut v = wf_seating(&f, seat, lineage, RUN);
        v["outcomes"] = json!(outcomes);
        v
    };
    let mut outward_c = worker("wc", "B", &["done"]);
    outward_c["outward"] = json!(true);
    let def = json!({
        "kind": "dag", "root": "s", "sinks": ["j"],
        "nodes": {
            "s": worker("ws", "A", &["ok", "bad"]),
            "b": worker("wb", "B", &["done", "retry"]),
            "c": outward_c,
            "j": worker("wj", "A", &["done"]),
        },
        "edges": {
            "e1": { "from": "s", "to": "b", "kind": "chosen", "delivery": "clear",
                    "guard": { "outcome": { "node": "s", "any_of": ["ok"] } } },
            "e2": { "from": "s", "to": "c", "kind": "chosen", "delivery": "handle" },
            "e3": { "from": "b", "to": "j", "kind": "computed", "delivery": "clear",
                    "guard": { "outcome": { "node": "b", "any_of": ["done"] } } },
            "e4": { "from": "c", "to": "j", "kind": "computed", "delivery": "handle" },
        },
        "orchestrator": wf_seating(&f, "orc", "A", &[ActionKind::Route, ActionKind::Report]),
    });
    let text = serde_json::to_string_pretty(&def).unwrap();
    let c = cluster(&f, true).await;
    let n1 = &c.nodes[0];

    // 1. The workflow is a Build artifact: a1 drafts it as the one file of its workspace and offers
    //    it; the gates are attested; the grant seats vote; the author's cell Observer covers it.
    let a1 = grant(n1, &f, "a1", 1, RoundRole::Author, AUTHOR, 60_000).await;
    let r = act(n1, &a1, Action::Draft { target: topak_core::workflow::WORKFLOW_FILE.into(), content: text.clone() }).await;
    assert!(r.admitted, "{}", r.detail);
    let r = n1.act(AgentRequest { token: a1.clone(), op: AgentOp::SubmitWorkspace }).await;
    assert!(r.admitted, "{}", r.detail);
    let artifact = Digest(r.detail["result"]["submitted"].as_str().unwrap().into());
    assert_eq!(artifact, topak_core::workflow::workflow_artifact(text.as_bytes()), "the workspace is the workflow's one file");
    // Before the promotion, the workflow does not load.
    let r = n1.operate(OperatorOp::LoadWorkflow { text: text.clone() }).await;
    assert!(r["applied"].to_string().contains("not promoted"), "{r}");
    let evidence = Digest::of(b"gate evidence");
    let r = control(n1, &f, "op1", ControlAction::AttestGates { artifact: artifact.clone(), evidence: evidence.clone() }).await;
    assert_eq!(r["ok"], true, "{r}");
    for g in ["g1", "g2", "g3"] {
        let t = grant(n1, &f, g, 1, RoundRole::Voter, VOTER, 60_000).await;
        let vote = Action::Vote { verdict: Verdict::Grant, artifact: artifact.clone(), evidence: evidence.clone(), rules_epoch: 0 };
        assert!(act(n1, &t, vote).await.admitted);
    }
    let o1 = grant(n1, &f, "o1", 1, RoundRole::Voter, VOTER, 60_000).await;
    let seal = n1.state.read().unwrap().seals["a1"].clone();
    assert!(act(n1, &o1, Action::Emit { record: heartbeat(&seal.topic, seal.seq) }).await.admitted);
    settle(&c).await;
    assert!(n1.state.read().unwrap().candidates[&artifact].promoted_at.is_some(), "promoted");

    // 2. The cell Observers are seated, and the workflow loads.
    let mut obs = BTreeMap::new();
    for o in ["ows", "owb", "owc", "owj", "oorc"] {
        obs.insert(o, grant(n1, &f, o, 1, RoundRole::Author, RUN_OBS, 60_000).await);
    }
    let r = n1.operate(OperatorOp::LoadWorkflow { text: text.clone() }).await;
    assert_eq!(r["ok"], true, "{r}");
    let wf = Digest(r["applied"]["WorkflowLoaded"]["workflow"].as_str().unwrap().into());

    // 3. s's lease is granted by the mechanism: no operator asked for it. Its round opens with its
    //    task, by template digest and label, and its outcomes.
    let (ms, s_tok, s_fence) = wf_session(&c, &wf, "ws").await;
    // ADR-0083 §6 (Proposed): the run and its leases read with no session. Every replica answers from
    // replicated state, names itself and the index it had applied, and hands out no token.
    settle(&c).await;
    for m in &c.nodes {
        let r = m.operate(OperatorOp::WorkflowRun { workflow: wf.clone() }).await;
        assert_eq!((&r["ok"], &r["replica"]), (&json!(true), &json!(m.id)), "{r}");
        assert_eq!(r["basis"], json!(m.state.read().unwrap().last_applied));
        let lease = r["leases"].as_array().unwrap().iter().find(|l| l["seat"] == "ws").unwrap_or_else(|| panic!("{r}"));
        assert_eq!((&lease["fence"], &lease["live"], &lease["ended"]), (&json!(s_fence), &json!(true), &Value::Null), "{r}");
        assert!(!r.to_string().contains(&s_tok) && !r.to_string().contains("token"), "no session is handed out: {r}");
    }
    let chain = n1.state.read().unwrap().chain.clone();
    let s_topic = topak_core::lift::topic_name(&chain, Domain::Run, "ws", 0, 1);
    let open = memory(ms).topics.lock().await[&s_topic][0].clone();
    assert_eq!(open.kind, RecordKind::Open);
    assert_eq!(open.payload["task"]["node"], "s");
    assert_eq!(open.payload["task"]["outcomes"], json!(["bad", "ok"]));
    // ADR-0039 §2: nothing is admitted until s's cell Observer is live. ows reads from the start.
    assert!(act(n1, &obs["ows"], Action::Report { record: heartbeat(&s_topic, 0) }).await.admitted);
    // The heartbeat was admitted at n1 and the Thinker reports to ms, which may be another replica: wait until every
    // replica has applied it, or ms's floor can still see no live Observer (R3-observer-live) and rightly refuse.
    settle(&c).await;
    // An outcome outside the node's enum is refused by the mechanism.
    let r = act(ms, &s_tok, Action::Report { record: json!({ "outcome": "shipped" }) }).await;
    assert!(deny_reason(&r).contains("not in the node's enum"), "{}", r.detail);
    let r = act(ms, &s_tok, Action::Report { record: json!({ "outcome": "ok", "summary": "the valve schedule" }) }).await;
    assert!(r.admitted, "{}", r.detail);
    settle(&c).await;
    assert_eq!(n1.state.read().unwrap().leases[&s_fence].ended, Some(EndReason::Outcome), "the outcome ends the round");

    // 4. Coverage at the edge: s's Observer reads it to the seal, and only then is the decision
    //    event served. The orchestrator is told the track: never bytes.
    let seq = n1.state.read().unwrap().leases[&s_fence].seq;
    assert!(act(n1, &obs["ows"], Action::Report { record: heartbeat(&s_topic, seq) }).await.admitted);
    let (mo, o_tok, o_fence) = wf_session(&c, &wf, "orc").await;
    let o_topic = topak_core::lift::topic_name(&chain, Domain::Run, "orc", 0, 1);
    let track = memory(mo).topics.lock().await[&o_topic][0].payload["task"].clone();
    assert_eq!(track["node"], "s");
    assert_eq!(track["edges"].as_array().unwrap().len(), 2, "both chosen edges, each with its target's interface");
    assert!(track["history"][0]["attributes"]["outcome"] == "ok" && track.to_string().find("the valve schedule").is_none(), "{track}");
    assert!(act(n1, &obs["oorc"], Action::Report { record: heartbeat(&o_topic, 0) }).await.admitted);
    settle(&c).await; // the orchestrator acts at mo, which may not yet hold n1's heartbeat (as for s above)

    // 5. The orchestrator routes. A computed edge is not its to take; e1 is, and the floor's R8
    //    admits it. The route consumes the event, ends the round and enters b.
    let r = act(mo, &o_tok, Action::Route { edge: "e3".into() }).await;
    assert!(deny_reason(&r).contains("route not enabled"), "{}", r.detail);
    let r = act(mo, &o_tok, Action::Route { edge: "e1".into() }).await;
    assert!(r.admitted, "{}", r.detail);
    assert_eq!(r.detail["floor"], json!(["R8-route-own-decision"]));
    let r = act(mo, &o_tok, Action::Route { edge: "e2".into() }).await;
    assert!(deny_reason(&r).contains("LeaseEnded"), "one route per decision point: {}", r.detail);
    settle(&c).await;
    assert_eq!(n1.state.read().unwrap().leases[&o_fence].ended, Some(EndReason::Routed));

    // 6. b is granted; its round opens with s's report delivered clear, and its clearSet starts
    //    from its task's label joined with s's.
    let (mb, b_tok, b_fence) = wf_session(&c, &wf, "wb").await;
    let b_topic = topak_core::lift::topic_name(&chain, Domain::Run, "wb", 0, 1);
    let opening = memory(mb).topics.lock().await[&b_topic][0].payload["task"].clone();
    assert_eq!(opening["inputs"][0]["delivery"], "clear");
    // A replica delivers the reports it holds (PROVISIONAL workflow-inputs): the one that served s.
    if mb.id == ms.id {
        assert!(opening["inputs"][0]["reports"].to_string().contains("the valve schedule"), "{opening}");
    } else {
        assert!(opening["inputs"][0]["reports"].is_null(), "{opening}");
    }
    assert!(n1.state.read().unwrap().leases[&b_fence].labels.clear_set.contains("internal"));
    assert!(act(n1, &obs["owb"], Action::Report { record: heartbeat(&b_topic, 0) }).await.admitted);
    settle(&c).await; // b reports at mb, which may not yet hold n1's heartbeat
    assert!(act(mb, &b_tok, Action::Report { record: json!({ "outcome": "done" }) }).await.admitted);
    settle(&c).await;
    let seq = n1.state.read().unwrap().leases[&b_fence].seq;
    assert!(act(n1, &obs["owb"], Action::Report { record: heartbeat(&b_topic, seq) }).await.admitted);

    // 7. e3 fires on b's typed outcome; j runs and the workflow completes by its sink. c, behind the
    //    consumed decision point, is skipped. Every replica agrees on the run.
    let (mj, j_tok, _) = wf_session(&c, &wf, "wj").await;
    let j_topic = topak_core::lift::topic_name(&chain, Domain::Run, "wj", 0, 1);
    assert!(act(n1, &obs["owj"], Action::Report { record: heartbeat(&j_topic, 0) }).await.admitted);
    settle(&c).await; // j reports at mj, which may not yet hold n1's heartbeat
    assert!(act(mj, &j_tok, Action::Report { record: json!({ "outcome": "done" }) }).await.admitted);
    settle(&c).await;
    let runs: Vec<Value> = c.nodes.iter().map(|m| serde_json::to_value(&m.state.read().unwrap().workflows[&wf]).unwrap()).collect();
    assert!(runs.iter().all(|r| *r == runs[0]), "every replica holds the same run");
    assert_eq!(runs[0]["status"]["status"], "completed", "{}", runs[0]["status"]);
    let c_act = runs[0]["acts"].as_array().unwrap().iter().find(|a| a["node"] == "c").unwrap().clone();
    assert_eq!(c_act["status"]["status"], "skipped");
    // The read with no session gives every replica's reader the same run and the same leases, each ended with its
    // reason, and none of the four sessions that were opened along the way.
    let mut reads = Vec::new();
    for m in &c.nodes {
        reads.push(m.operate(OperatorOp::WorkflowRun { workflow: wf.clone() }).await);
    }
    for r in &reads {
        assert_eq!(r["run"], runs[0], "the read is the replicated run");
        assert_eq!(r["leases"], reads[0]["leases"], "every replica lists the same leases");
        let text = r.to_string();
        assert!(![&s_tok, &o_tok, &b_tok, &j_tok].iter().any(|t| text.contains(t.as_str())) && !text.contains("token"), "{r}");
    }
    let ended = |seat: &str| reads[0]["leases"].as_array().unwrap().iter().find(|l| l["seat"] == seat).map(|l| l["ended"].clone());
    assert_eq!(ended("ws"), Some(json!("outcome")), "{}", reads[0]["leases"]);
    assert_eq!(ended("orc"), Some(json!("routed")), "{}", reads[0]["leases"]);
    assert_eq!(reads[0]["leases"].as_array().unwrap().len(), 4, "s, the orchestrator, b and j: {}", reads[0]["leases"]);
    let r = n1.operate(OperatorOp::WorkflowRun { workflow: Digest::of(b"no such workflow") }).await;
    assert_eq!(r["ok"], false, "{r}");
}
