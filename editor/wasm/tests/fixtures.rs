//! The editor's fixtures come from the reference's own test support, and this test keeps them there.
//!
//! `dag()`, `mesh(n)` and `rules()` are `mechanism/crates/topak-core/tests/support/wf.rs`'s: ADR-0054 §12's
//! workflow and ADR-0055 §11's mesh. Each case below is one of those, or one of those with a single
//! planted defect. For every case the native `inspect` is run and its report is the expected answer
//! the page's WebAssembly build is compared with (`editor/tests/check.test.mjs`).
//!
//! `TOPAK_EDITOR_WRITE_FIXTURES=1 cargo test` writes `editor/fixtures/`. Without it the test fails if
//! the files on disk are not what it would write, so a change to the reference's checks or to its
//! support shows up here and not in the page.

#[path = "../../../mechanism/crates/topak-core/tests/support/wf.rs"]
mod wf;

use std::collections::BTreeMap;
use std::path::PathBuf;

use serde_json::{Value, json};
use topak_editor_check::{inspect, inspect_json};

fn pretty(v: &Value) -> String {
    serde_json::to_string_pretty(v).unwrap() + "\n"
}

fn cases() -> Vec<(&'static str, String)> {
    let mut cyclic = wf::dag();
    cyclic["edges"]["e5"] = json!({ "from": "j", "to": "b", "kind": "computed", "delivery": "handle" });
    let mut no_budget = wf::mesh(4);
    no_budget.as_object_mut().unwrap().remove("budget");
    let mut no_orchestrator = wf::dag();
    no_orchestrator.as_object_mut().unwrap().remove("orchestrator");
    let mut undeclared = wf::dag();
    undeclared["nodes"]["b"]["seat"] = json!("nobody");
    let mut one_lineage = wf::dag();
    one_lineage["nodes"]["b"]["lineage"] = json!("A");
    let mut overlay = wf::mesh(4);
    overlay["nodes"]["w"]["lease"] = json!({ "count": 4, "ttl_ticks": 20 });
    vec![
        ("dag", pretty(&wf::dag())),
        ("mesh", pretty(&wf::mesh(4))),
        ("defect-cycle-in-dag", pretty(&cyclic)),
        ("defect-mesh-without-budget", pretty(&no_budget)),
        ("defect-chosen-edge-no-orchestrator", pretty(&no_orchestrator)),
        ("defect-seat-not-declared", pretty(&undeclared)),
        ("defect-clear-edge-one-lineage", pretty(&one_lineage)),
        ("defect-overlay-field", pretty(&overlay)),
        ("defect-not-json", "{ \"kind\": \"dag\", ".to_string()),
    ]
}

/// What the support module's digests are digests of, so that the editor's pickers have names to show
/// (ADR-0082 §3 W-3). `seating` in the support module computes each of these.
fn book() -> Value {
    use topak_core::Digest;
    let mut out = vec![
        json!({ "digest": Digest::of(b"bundle"), "kind": "bundle", "label": "the test support's bundle" }),
        json!({ "digest": Digest::of(b"none"), "kind": "confinement", "label": "no confinement profile (rung 0)" }),
    ];
    for seat in ["ws", "wb", "wc", "wj", "ww", "wx", "orc"] {
        out.push(json!({ "digest": Digest::of(seat.as_bytes()), "kind": "persona", "label": format!("persona of {seat}") }));
        out.push(json!({
            "digest": Digest::of(format!("task for {seat}").as_bytes()), "kind": "task", "label": format!("task for {seat}"),
        }));
    }
    Value::Array(out)
}

fn dir() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../fixtures")
}

#[test]
fn the_fixtures_are_the_references_and_the_reports_are_as_written() {
    let rules = pretty(&serde_json::to_value(wf::rules()).unwrap());
    let mut files: BTreeMap<String, String> = BTreeMap::from([("rules.json".to_string(), rules.clone())]);
    let mut expected = serde_json::Map::new();
    for (name, text) in cases() {
        expected.insert(name.to_string(), serde_json::from_str(&inspect_json(&text, &rules)).unwrap());
        files.insert(format!("{name}.workflow.json"), text);
    }
    // One case with no rules: parsed, canonical, and no load check run.
    expected.insert("dag-without-rules".into(), serde_json::from_str(&inspect_json(&pretty(&wf::dag()), "")).unwrap());
    files.insert("expected.json".into(), pretty(&Value::Object(expected)));
    files.insert("digests.json".into(), pretty(&book()));

    let write = std::env::var("TOPAK_EDITOR_WRITE_FIXTURES").is_ok();
    if write {
        std::fs::create_dir_all(dir()).unwrap();
    }
    for (name, text) in &files {
        let path = dir().join(name);
        if write {
            std::fs::write(&path, text).unwrap();
        } else {
            let on_disk = std::fs::read_to_string(&path).unwrap_or_else(|e| panic!("{}: {e}", path.display()));
            assert_eq!(&on_disk, text, "{name} is stale: TOPAK_EDITOR_WRITE_FIXTURES=1 cargo test rewrites it");
        }
    }
}

#[test]
fn the_two_reference_workflows_load_and_each_defect_is_reported() {
    let rules = pretty(&serde_json::to_value(wf::rules()).unwrap());
    let by: BTreeMap<&str, String> = cases().into_iter().collect();
    let report = |name: &str| inspect(&by[name], &rules);

    for name in ["dag", "mesh"] {
        let r = report(name);
        assert!(r.parsed && r.checked, "{name}: {r:?}");
        assert_eq!(r.errors, Vec::<String>::new(), "{name}");
    }
    let has = |name: &str, what: &str| {
        let r = report(name);
        assert!(r.checked && r.errors.iter().any(|e| e.contains(what)), "{name}: wanted {what:?}, got {:?}", r.errors);
    };
    has("defect-cycle-in-dag", "the graph has a cycle and the workflow is a dag");
    has("defect-mesh-without-budget", "a mesh does not load without a budget");
    has("defect-chosen-edge-no-orchestrator", "a chosen edge and no orchestrator");
    has("defect-seat-not-declared", "seat nobody is not declared");
    has("defect-clear-edge-one-lineage", "joins one lineage on both ends");

    // The overlay's `lease` field is refused at parse, as recon-fleet-7 found.
    let r = report("defect-overlay-field");
    assert!(!r.parsed && !r.checked && r.parse_error.as_deref().is_some_and(|e| e.contains("lease")), "{r:?}");
    assert!(!report("defect-not-json").parsed);

    let r = inspect(&by["dag"], "");
    assert!(r.parsed && !r.checked && r.rules_error.is_some() && r.errors.is_empty());
}

#[test]
fn the_canonical_bytes_are_a_fixed_point_with_the_digest_shown() {
    let rules = pretty(&serde_json::to_value(wf::rules()).unwrap());
    for (name, text) in cases().into_iter().filter(|(n, _)| !n.contains("overlay") && !n.contains("not-json")) {
        let first = inspect(&text, &rules);
        let canon = first.canonical.clone().unwrap();
        let again = inspect(&canon, &rules);
        assert_eq!(again.digest, first.canonical_digest.clone().unwrap(), "{name}: saved bytes have the digest shown");
        assert_eq!(again.canonical.as_deref(), Some(canon.as_str()), "{name}: saving twice changes nothing");
        assert_eq!(again.errors, first.errors, "{name}: the same file, read back, checks the same");
        assert_ne!(first.digest, again.digest, "{name}: a pretty-printed file and its canonical form differ in bytes");
    }
}
