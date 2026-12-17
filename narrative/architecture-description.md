# TOPAK — Architecture Description

**2026.12.16** · revision 5 · **DRAFT** · **an index, not an authority** · drawn against Genesis Checkpoint G13
(2026.12.16) and Theory of Operation revision 17 · arc42 structure · written to conform to ISO/IEC/IEEE 42010 (§0.6) ·
diagrams at C4 levels

**Drafted by the assistant** at the custodian's request, from the 2026.10.03 session that recommended this document
form. Every choice of structure, grouping and wording here is the drafter's and none is ratified. It decides
nothing: a sentence here that a record does not support is an error in this document.

---

## 0. About this document

### 0.1 Precedence

**The checkpoint wins, the records decide, the Theory of Operation argues, the diagrams depict, and this document
indexes.** Where it disagrees with any of them, it is wrong. It exists because the Theory of Operation (ToO) is
organised as an argument about why the design is safe, and so never gives a reader three things: a list of the parts,
how they interact over time, and one table tracing each guarantee to its evidence. Those are §5, §6 and §10, and they
are the only sections with new prose. Every other section is a pointer table.

| Layer | Where | Role |
|---|---|---|
| State of record | [`checkpoints/`](../checkpoints/README.md), G13 | What is ratified, owed and open |
| Decisions | [`decisions/`](../decisions/README.md), ADR-0001 onward | What was decided, and why |
| Argument | [Theory of Operation](theory-of-operation.md), revision 17 | How it fits together and why it is safe |
| Vocabulary | [Glossary](glossary.md) | What the words mean |
| Depiction | [`diagrams/`](../diagrams/README.md), A1 to I23 | Eighty-five drawings of the records and modules, redrawn in CI from a pinned commit and released by version; for ADR-0082 to ADR-0086, H2 maps the records, H1 shows the `editor/` directory and B11 its workflow, and nothing draws what they decide; the family is behind G13 until it is read against it (item 76) |
| **Index** | **this document** | **The parts, the scenarios, the traceability** |

### 0.2 What is described

Two entities, and every view says which it shows.

- **The archetype**: the pattern at its maximum parameter values (ADR-0023). It is what the theorems are about, and
  nobody ships it (ToO §8.1).
- **The reference**: the Rust implementation of the admit path under [`mechanism/`](../mechanism/README.md). It is
  evidence, not the verified object (ADR-0033 §1), and not a deployment.

### 0.3 Stakeholders and concerns

| Id | Stakeholder | Concerns |
|---|---|---|
| S1 | **Genesis custodian** (sole, custody (1, 0); ADR-0029) | Do the layers still agree? What is owed before bootstrap? |
| S2 | **Bootstrap reviewer**, independent of the author (ADR-0029 A2; none engaged) | What must be read, in what order, and what does each claim rest on? |
| S3 | **Grant and veto seats** after bootstrap (ADR-0024) | What does a confirmation promotion confirm? What evidence does a vote bind to? |
| S4 | **Anchor key-holders** (ADR-0025) | What can an issuance change, and what bounds it? |
| S5 | **Implementer** of the reference or of a deployment's mechanism | What are the parts and interfaces? What is built, provisional or missing? |
| S6 | **Deployer and operator** (an operator is a principal since ADR-0050, provisional) | Which theorems does my configuration keep? How is authority withdrawn, and how fast? What may one operator do alone? |
| S7 | **Agent developer** (a Thinker or an Observer behind the alphabet) | What can an agent do, and what happens when it is refused? |
| S8 | **Acquirer, auditor or assessor** (NIST AI RMF Playbook; TACIP discussion draft) | For each claim: mechanism, evidence, residual risk. What is not measured? |

| Concern | Stated as | Stakeholders | Answered in |
|---|---|---|---|
| K1 | What is inside the system, and what does it touch? | S2, S5, S8 | §3 |
| K2 | What are the parts and who owns each obligation? | S2, S5 | §5 |
| K3 | How does an action become an effect, and how is it refused? | S5, S7 | §6.1, §6.4, §6.9 |
| K4 | How does authority enter, change and leave? | S3, S4, S6 | §6.2, §6.3, §6.5, §6.6, §6.8 |
| K5 | What does a given deployment keep, and lose? | S6, S8 | §7 |
| K6 | Why should a guarantee be believed, and under what premises? | S2, S3, S8 | §10 |
| K7 | What is trusted without proof? | S2, S4, S8 | §10.3, §11 |
| K8 | What is not built, not measured or not reviewed? | all | §5.4, §11 |
| K9 | Do the specification, policy, code and records agree? | S1, S2 | §0.5 |

### 0.4 Viewpoints

Each view in this document is governed by one viewpoint. Diagrams are Mermaid, so they render on the repository
host and carry no generator; they are sketches at C4 levels and do not join the generated family in `diagrams/`.

| Viewpoint | Frames | Model kinds | Conventions | View |
|---|---|---|---|---|
| Context | K1 | C4 level 1 (system context); interface table | A box is a system or actor; an arrow is a named channel | §3 |
| Building block | K2, K8 | C4 level 2 (containers), level 3 (components); responsibility tables | Dashed border: not built at the reference | §5 |
| Runtime | K3, K4 | Sequence diagrams; step tables | A solid arrow is a request; a dashed arrow is a reply or record | §6 |
| Deployment | K5 | C4 deployment diagram; axis table | Archetype value beside the reference's value | §7 |
| Concept | K3, K4 | Pointer table | Cites the ToO section and records; restates nothing | §8 |
| Decision | all | Pointer table | Cites ADRs by id | §9 |
| Assurance | K6, K7 | Traceability matrix; trusted-base pointer | One row per guarantee group; status words are the binding table's | §10 |
| Risk | K7, K8 | Pointer table | Cites the residual-risk statement and G13 | §11 |

### 0.5 Correspondences and correspondence rules

The corpus has five layers that must agree: records, TLA+ modules, floor policy, Rust code and manifests. These are
the rules that tie them, each with the check that enforces it. They answer K9, and they are what the critical reviews
ask for while the corpus has no second reader.

| Rule | Correspondence | Enforced by |
|---|---|---|
| CR-1 | Every record and module the reference follows is pinned by digest | `mechanism/corpus-pins.sha256`; `cargo test -p topak-core --test drift` |
| CR-2 | Every checked property names its record, its module and its premises | [`spec/theorem-premise-binding.md`](../spec/theorem-premise-binding.md) and `.json`; `spec/inventory.py --check` |
| CR-3 | Every proved module is frozen by digest, and a successor carries its own proof | `spec/proof-sync.sh`; ADR-0046 |
| CR-4 | The floor the code enforces is the floor the gates checked, and is stated in Lean | `topak-floor` includes the `workflow` stage under `floor/proposed/` by path, refuses to load on a digest mismatch, and replays the stage's 123 cases; `tools/lean-sync.sh` fails if no Lean results file states it |
| CR-5 | Every behaviour a test exercises matches the operational model, step for step | `spec/mechanism-trace-run.sh` over `spec/Mechanism.tla` (drift detection, not refinement). Last run 2026.12.09: 96 of 100 traces match; the model does not cover workflows. The consensus log has a replay of its own, `spec/PaxosTrace.tla` |
| CR-6 | Every TLA+ property the reference restates has a named Rust test | [`mechanism/GAPS-AND-ASSUMPTIONS.md`](../mechanism/GAPS-AND-ASSUMPTIONS.md) §6 |
| CR-7 | Every trusted-base row is a premise of the theorems that rest on it | ADR-0045 §3; the binding table's row premises |
| CR-8 | Every cut is measured, and every cited path resolves | `tools/verify-manifest.sh --all`; `tools/check-refs.py` |
| CR-9 | A diagram is drawn from its sources at a pinned commit, and fails when a source moves | `diagrams/gen-topak-family.py`; the `diagrams` workflow. It has failed on `main` since the G13 cut, which changed a file the family reads, and passes again when the family is read against G13 |
| CR-10 | Every building block in §5 names its records, modules and code | §5.2 and §5.3 of this document; **no check enforces it** |
| CR-11 | Every Lean result names the digests of what it transcribes, and is in step with the tree and the pin | `tools/lean-sync.sh`; ADR-0053 §4 |
| CR-12 | No proof rests on the prover's three known unsound cases | `spec/proof-cert.sh` with the rule of `spec/proof-certification.md` §10; `spec/proof-scan.sh` on every new proof module; the reproducers in `spec/defects/`; ADR-0046 A2, which names two; the third waits on an expert review (G13 item 127). **No check detects the first case** |
| CR-13 | Nothing frozen is changed: a checkpoint, a derived document, a results file, a manifest, a module a record in force cites by digest | `.github/scripts/frozen-files.py` on every pull request; **advisory**, since the ruleset that would require it is disabled (G13 item 114) |
| CR-14 | Every check with findings that predate CI fails only on what a change adds | `tools/ratchet.py` in the `checks` workflow, over the corpus pins, `tools/lean-sync.sh`, `tools/check-refs.py` and the record lint; ADR-0069 §10.2, Proposed. It ignores the checker's exit status, so a checker that crashes passes (ADR-0070 F6) |
| CR-15 | Every specification artifact is a node of one graph, and every theorem's grade follows from its edges | `python3 spec/specification-graph.py check`; ADR-0057, Proposed. Built 2026.11.17, and nothing drafted since is in it |
| CR-16 | Every finding stated in a frozen file has a row that says how it stands, and only the custodian decides it | `tools/findings-lint.py`, `tools/findings-rows.py` and the passes check, strict in the `checks` workflow; ADR-0078, ADR-0079. A finding stated only in prose can be missed |
| CR-17 | The tracked policy bundle is what the pinned compiler makes of its sources | `mechanism/scripts/check-bundle.sh`; `tools/OPA-PIN`. Nothing holds the containers' OPA line to the pin |
| CR-18 | Every proof gives its committed outcome under a second build of the prover | the `proofs` job in the tla-kit image (`tools/TLA-KIT-PIN`); ADR-0077, Proposed. It corroborates and certifies nothing |

**Known inconsistencies.** They are recorded where they were found, not repeated here: the thirty findings of the
[format and schema inventory](../derived/topak-format-and-schema-inventory-2026.10.03.md) §11, which predates the
2026.10.05 rebuild; ADR-0045 Annex B behind the code (ToO §7.9); `spec/` behind the records, and what the reference
does not follow in records now in force (G13 items 90 and 94); a reference that follows two Proposed records on a
floor stage that is not in force (item 102); and the errata in [`checkpoints/README.md`](../checkpoints/README.md).
**Five rules do not hold at G13.** CR-2 fails for twenty-four modules, for which the binding table has no rows (item
90). CR-5 does not follow a workflow, or one refusal the model lacks (item 130). CR-9 is red, as its row says. CR-11
fails for `mechanism/lean`, left stale by the custodian's decision (item 103). CR-15 is Proposed, and 83 of its
graph's 495 edges are stale (item 111). CR-3's check exits 0. Beside them, the findings made against the corpus are in
one place for the first time: 1,047 rows, of which 767 have no decision (item 128).

### 0.6 Conformance to ISO/IEC/IEEE 42010

Claimed by construction and assessed by nobody. Clause numbers are the 2011 edition's and were mapped from the
drafter's knowledge of the standard, not against its text; a reviewer with the standard in hand should check them,
and the 2022 edition's terms (entity of interest, aspects) are not mapped.

| 42010 requirement | Where |
|---|---|
| 5.2 Identification and overview | Header, §0.1, §0.2, §1 |
| 5.3 Stakeholders and concerns | §0.3 |
| 5.4 Viewpoints | §0.4 |
| 5.5 Views, one per viewpoint | §3, §5 to §11 |
| 5.6 Models, each of a stated kind | §0.4, column *Model kinds* |
| 5.7 Correspondences, rules and known inconsistencies | §0.5 |
| 5.8 Rationale and decisions | §4, §9; the ADRs themselves |

---

## 1. Introduction and goals

TOPAK is a safe-by-design architecture pattern for agentic AI collaboration. It treats every
agent as Byzantine, keeps models out of the trusted computing base, and states every guarantee against what an
agent's action alphabet allows (ADR-0007). The letters name roles, not products ([README](../README.md); ToO §1;
diagram A1).

**Status.** A design corpus in its genesis phase with a reference implementation of the admit path. Forty-nine
records are Accepted (genesis), twenty-nine of them awaiting independent confirmation and two of those
**provisional**: in force and subject to redesign (ADR-0050, the operator; ADR-0052, emergency seating). Thirty-four
are **Proposed**. Two of those, ADR-0054 and ADR-0055 on workflows, are already built at the reference, on a floor
stage that is not in force, and proved. Of the twenty-nine drafted since G11 and still Proposed, what is built is this
repository's CI, the specification graph, the image its checks run in and an editor's first slice (§5.5). The policy
floor in force is genesis-provisional. No reviewer other than the author has read any of it (G13;
`checkpoints/README.md`).

**Quality goals**, in priority order. §10 traces each to evidence.

| # | Goal | In one sentence | Source |
|---|---|---|---|
| Q1 | Containment | A principal reaches the world only through its typed alphabet, and safety never depends on what a model means | ADR-0007, ADR-0015, ADR-0022, ADR-0040 |
| Q2 | Monotone authority | Adding authority needs consensus; subtracting it needs no quorum; bundles, renewals, suppression and degeneracies only subtract | ToO §7.8 |
| Q3 | Bounded authority change | Authority changes only by promotion or anchor issuance, and two verified floors bound both | ADR-0024, ADR-0025, ADR-0026 |
| Q4 | Legible record | Every admitted boundary event stays readable by the audit authority for the declared horizon | ADR-0015, ADR-0020, ADR-0028 |
| Q5 | Fail-closed operation | Unavailability of any dependency stalls or denies; it never grants | ADR-0012, ADR-0027, ADR-0039 |
| Q6 | Declared variation | A deployment differs from the archetype only by named parameters, and loses named theorems | ADR-0023, ADR-0045 |

---

## 2. Constraints

| Kind | Constraint | Source |
|---|---|---|
| Assumptions of use | Eighteen, A1 to A18. A deployment that does not meet them does not inherit the theorems. The reference fails A1 | ToO §13 |
| Technical | Models are outside the trusted base; only syntactic lift enters the admit path | ADR-0007 |
| Technical | The floor evaluator needs a mechanized semantics and decidable policy comparison (Cedar at the reference; no Rego to Cedar translation) | ADR-0030 |
| Technical | Clocks buy liveness, never safety; an interval whose failure preserves authority needs trusted time | ADR-0032 |
| Technical | Replicas are crash-recovery, not Byzantine | ADR-0033 §3 |
| Technical | A component enters the trusted base only if its failure can only subtract, or its identity is issued | ADR-0045 |
| Organisational | Genesis: one custodian ratifies unilaterally; bootstrap needs a drafted specification and an independent review of the whole corpus | ADR-0029, A2 |
| Organisational | Archetype bootstrap needs no fewer than five humans | ToO §9 |
| Convention | Records change only by typed History rows; checkpoints, derived documents and results files are dated and frozen, and the freeze is checked on every pull request; everything is cited by digest | `decisions/README.md`; G13 §5 |
| Convention | *Proved* is what the TLA+ Proof System discharged; *proved in Lean* is what the Lean kernel discharged, of the encoding, transcription or statement it names, and is never shortened | ADR-0046 §1; ADR-0053 §1 |
| Convention | A finding stated in a frozen file gets a row in the findings ledger, and is decided by the custodian at a presentation | ADR-0078, ADR-0079 |
| Convention | The narrative is revised after each checkpoint, against it | [`narrative/README.md`](README.md) |
| Convention | A provisional record is cited as provisional, and nothing is built on it that could not be rebuilt | ADR-0029 A4; ToO §13, A17 |

---

## 3. Context and scope

**C4 level 1, system context, of the archetype.** The system is one deployment: two domains, `Build` and `Run`, each
wrapped by the same membrane, `Contain` (ADR-0001, ADR-0002; diagram A2).

```mermaid
flowchart TB
  subgraph people [People]
    anchor["Anchor key-holders<br/>issue rules; at the gate"]
    grant["Grant seats<br/>human voters, Mediated"]
    oper["Operators<br/>principals: regrant, renew, end, revoke, fence"]
    roster["Break-glass roster<br/>activates an emergency seating"]
    emerg["Emergency seat<br/>a person, one round"]
    idp["Identity providers<br/>vouch for operators at sign-on"]
    audit["Audit authority<br/>reads the record"]
  end
  subgraph agents [Principals, Byzantine by premise]
    thinker["Thinker seats<br/>a Persona in a confined guest"]
    observer["Observer seats and correlators<br/>deny-only"]
    orch["Orchestrator seats (Proposed)<br/>choose among enabled edges"]
  end
  topak["TOPAK deployment<br/>Build(Contain) → Run(Contain)<br/>decides, orders and performs every effect"]
  verifier["Independent verifier<br/>rung 3 appraisal"]
  world["Tools' targets<br/>the world Run acts on"]
  corpus["Pinned content<br/>corpus root (Build), Run root"]

  anchor -- "Issue (signed rules)" --> topak
  grant -- "Vote" --> topak
  oper -- "signed control requests" --> topak
  roster -- "activation (quorum)" --> topak
  emerg -- "signed actions under one lease" --> topak
  idp -- "sign-on assertion naming key and fence" --> topak
  topak -- "replay, forensic classes F1–F6" --> audit
  thinker -- "typed actions under a lease" --> topak
  observer -- "heartbeats, findings, Vote(deny)" --> topak
  orch -- "Route(edge), checked again at apply" --> topak
  topak -- "the track: typed facts and handles, never bytes" --> orch
  topak -- "round topics (read ACL W(p))" --> observer
  topak -- "evidence, nonce" --> verifier
  verifier -- "signed verdict" --> topak
  topak -- "Actuate, on the tool's declared channel" --> world
  topak -- "tool list; items clear or as handles" --> thinker
  corpus -- "Read, Consult (content-addressed, labelled in Run)" --> topak
```

| External interface | What crosses | Record | At the reference |
|---|---|---|---|
| Agent to mechanism | One action of nine variants (six Build, three Run), with epoch and lease; a tenth, `Route(edge)`, for an `orchestrator` seat, Proposed | ADR-0022, ADR-0040; ADR-0040 A2 (pending) | MCP tools over stdio, proxied to the agent socket, `route` among them; inventory §4.1, §4.2 |
| Build to Run: a promoted workflow | A promoted graph of seatings, with guards, delivery modes and, for a mesh, a budget; the mechanism grants each node's lease under the promotion's authority | ADR-0054, ADR-0055 (Proposed); ADR-0024 A4, ADR-0031 A4 (pending) | `WorkflowLoad` from a promoted single-file workspace; slots granted by `WorkflowGrant`; cells scripted by the tests |
| Operator to mechanism | Six control actions, each signed with the operator's Persona key: `Regrant`, `Renew`, `AttestGates`, `EndRound`, `Revoke`, `FenceEpoch` | ADR-0050 (provisional), ADR-0031 A3 | Signed requests on the operator socket, decided by floor entries `C1` to `C9`. **The unsigned socket is kept as the BOOTSTRAP path**: a grant or a launch there makes a first seating, a profile is registered and an emergency seating prepared there, and every other unsigned request is refused when applied. Issuances carry the anchor's signatures |
| Identity provider to mechanism | A sign-on assertion naming the operator's key and a fence | ADR-0050 §3 | Verified under an issued key; test providers |
| Roster to mechanism | An activation: one person, one seating, one round, with the task | ADR-0052 (provisional) | Roster keys' signatures on the operator socket |
| Mechanism to agent | The tool list at the start of a round; each item of ingress clear with its label, or as a handle | ADR-0047, ADR-0048 | With the grant and through the front door |
| Observer to mechanism | A request for the rounds its seat watches, and for records of one of them; checked against the lease and `W(p)`, and not ordered | ADR-0038 §1, §2 | `Watched` and `ReadTopic` on the agent socket; unsigned |
| Anchor to mechanism | An issuance, validated by `Authentic` and the rules floor | ADR-0025, ADR-0026 | `issue` on the operator socket; no ceremony |
| Mechanism to verifier | Evidence and a log-derived nonce; a signed verdict back | ADR-0034 | Simulated under test keys |
| Mechanism to the world | A tool invocation on its declared channel, the target read from the allowlist entry | ADR-0042, ADR-0034 A2, ADR-0049 | Wasm tool host; a native tool is unchecked |
| Mechanism to a console (Proposed) | A read of a workflow's run from replicated state, with no session | ADR-0083 | `WorkflowRun` on the operator socket; no console is built |
| Mechanism to record readers | Round topics, the log, the archive | ADR-0003, ADR-0004, ADR-0005 | Kafka topics and the log; no archive |

**Out of scope by position**: what a model means or intends; the correctness of an agent's work; effects of a
`Mediated` principal outside its alphabet. The fourteen boundaries are the
[boundary register](../derived/topak-boundary-register-2026.09.13.md) and diagram A3.

---

## 4. Solution strategy

| Goal | Approach | Records | ToO |
|---|---|---|---|
| Q1 | A typed alphabet per domain; syntactic lift only; confinement attested at grant on a four-rung ladder | ADR-0007, ADR-0022, ADR-0034, ADR-0040 | §2 |
| Q1, Q2 | `admit ⟺ floor_permit ∧ ¬bundle_deny`: a small verified floor permits, a runtime bundle can only refuse | ADR-0010, ADR-0030 | §3.1 |
| Q2 | One composite credential, the lease: round-coterminous, renewal only narrows, revocation needs no quorum | ADR-0031 | §2.5 |
| Q1, Q2 | Every item of Run's ingress labelled by its source; delivered clear or as a handle; three floor forbids monotone in what was read | ADR-0047 to ADR-0049 | §2.10 |
| Q2, Q3 | A quorum seats; one operator keeps a quorum's grant going and may only narrow it; a deny needs no lease (provisional) | ADR-0050 | §7.10 |
| Q3 | Break-glass as an emergency seating: a person, one round, an ordinary allowlist, no floor exception (provisional) | ADR-0052 | §3.3 |
| Q3 | Promotion is a quorum grant; the anchor is a havoc issuer bounded by a rules floor; intent is the sole axiom | ADR-0024 to ADR-0027 | §7 |
| Q4 | Every effect has an ordered, signed admit before it; denials are recorded; six forensic classes survive erasure | ADR-0015, ADR-0020, ADR-0028 | §4 |
| Q5 | Resident floor and rules; consensus for grants and local for denials; Observer liveness coupled to admission | ADR-0012, ADR-0027, ADR-0039 | §3.1, §5.4, §7.4 |
| Q6 | Degeneracy from a unique maximum; a trusted base declared row by row; theorems computed void, never weakened | ADR-0023, ADR-0045 | §7.9, §8 |
| Q1, Q2 | A workflow as a promoted graph: the promotion grants every lease, the mechanism evaluates guards over settled attributes, an orchestrator only narrows, and a route is checked again at apply; a mesh under a budget (Proposed) | ADR-0054, ADR-0055 | §2.11 |
| Q5 | Stalls must end: liveness stated in extensions of the frozen modules, checked by TLC; an emergency call that no Observer can block | ADR-0039; the liveness plan | §5.5 |
| All | A second deductive method beside the first: re-encodings, transcriptions and models of the code proved in Lean, each with a premise read and not checked | ADR-0053 | §7.11 |
| All | Semantic judgment only as an Observer finding, which may subtract and never add | ADR-0007, ADR-0038 | §5 |

---

## 5. Building block view

### 5.1 Level 1: the deployment as containers (archetype)

**C4 level 2.** A dashed border marks a block the reference does not build.

```mermaid
flowchart LR
  subgraph guest [Confined guest, one per principal per round]
    persona["Persona<br/>weights, decoder, config"]
    reader["Reader stage<br/>decidable checks on logits"]
  end
  launcher["Launcher<br/>launch, appraise, grant, bridge"]
  subgraph vo [Verified object: the mechanism, replicated]
    front["Front door<br/>the alphabet as the only protocol"]
    listener["Listener<br/>labels, clear or handle, tool list"]
    admit["Admit path<br/>fence, lease, lift, floor, bundle"]
    floor["Policy floor<br/>linked evaluator, schema S, values"]
    rules["Rules and rules floor<br/>rosters, seats, keys, lists, R1–R9"]
    control["Operator control<br/>six signed actions, C1–C9"]
    tally["Promotion tally<br/>votes, recusal, coverage"]
    wf["Workflow engine (Proposed)<br/>grants slots, guards, re-checks routes"]
    log["Consensus log<br/>orders admits and subtractions"]
    effects["Effect executor<br/>read, draft, tool, emit"]
  end
  bundle["Bundle engine<br/>signed bundle, can only refuse"]
  toolhost["Tool host<br/>Wasm, one declared channel"]
  transport["Transport<br/>one sealed topic per principal per round"]
  archive["Archive<br/>system of record"]:::nb
  payload["Payload store<br/>built for deletion"]:::nb
  gates["Gate runner<br/>totality, non-vacuity, discrimination"]:::nb
  verifier["Verifier"]:::nb

  persona --> launcher --> front --> admit
  listener --> front
  bundle --> listener
  control --> admit
  control --> log
  admit --> floor
  admit --> bundle
  admit --> log --> effects
  rules --> admit
  rules --> tally
  log --> tally
  tally --> wf
  wf --> log
  effects --> toolhost
  effects --> transport --> archive
  archive --- payload
  gates -. "evidence digest" .-> tally
  launcher -. "evidence" .-> verifier
  classDef nb stroke-dasharray: 5 5
```

### 5.2 Blocks, obligations and where each lives

Status words: **built** (runs in the reference's tests), **partial**, **simulated**, **absent**. "Proved" and
"checked" are the binding table's.

| Block | Obligation | Records | Specification | Reference | Status |
|---|---|---|---|---|---|
| Front door | Expose the alphabet and nothing else | ADR-0022, ADR-0040, ADR-0033 §2 | `Seats`, `RunSeats` | `topak-mcp`; `topak-node` agent socket | Built. The protocol, not the channel, unless launched |
| Admit path | Fence, lease and alphabet checks; one frozen input; compose floor and bundle; check again at apply | ADR-0015, ADR-0030 §1, ADR-0033 §4 | `FloorComposition`, `Lease_A1`, `Mechanism`; in Lean, `compose` transcribed and proved a `Decide` step of `FloorComposition` | `topak-core` (`lift`, `admit`, `state`); `topak-node` | Built |
| Lease | One composite credential, twelve fields; grant, renew, expire, revoke | ADR-0031, ADR-0032 | `Lease`, `Lease_A1` | `topak-core` (`lease`, `clock`) | Built |
| Policy floor | Permit only what the floor allows, over schema S; any error is a deny. In force: the `emergency` stage, twenty-eight policies | ADR-0010, ADR-0012, ADR-0030, ADR-0041 A1 to A3; A4 (pending) | `FloorComposition`, `FloorRouting`; the gates in `floor/`; `floor/lean/`, the gates proved in Lean under cedar-spec's model | `topak-floor` over the `workflow` stage in [`floor/proposed/`](../floor/README.md), thirty policies | Built, of a gated stage that is **not in force**; the floor in force is **genesis-provisional** |
| Bundle engine | Refuse unless the lease's signed revision affirmatively allows; load only a well-formed allowlist | ADR-0030, ADR-0044, ADR-0049 §6 | `FloorComposition` | `topak-bundle` (`allowlist`); [`policies/`](../policies/) | Built; dev key, custody (1, 0) |
| Listener | Label each item of Run's ingress by its source; deliver it clear or as a handle; deliver the tool list and write it as the round's opening record | ADR-0043 A1, ADR-0047, ADR-0048 | `Labels`, `ToolList` | `topak-core` (`labels`); `topak-node` (`mechanism`) | Built for results, consulted content and the list. No task at a first seating; handles resolve to scalars only |
| Operator control | Decide six signed control actions against the floor; re-check at apply; require a live peer for an add and a sign-on for a deny with no lease | ADR-0050 (provisional), ADR-0031 A3 | `Operators` | `topak-core` (`control`); `topak-node` (`ops`); floor entries `C1` to `C9` | Built. **A first lease from a quorum is not**: the BOOTSTRAP path seats |
| Emergency seating | Activate one lease for one person and one round on the roster's quorum; no successor, no renewal; reject X1's approval | ADR-0052 (provisional), ADR-0009 A1, ADR-0013 A1 | `Emergency`, `Emergency_live` (its call never blocked by an Observer, proved), `BreakGlass_A1`, `NonComposition_A1` | `topak-core` (`control`, `state`) | Built. A seating prepared by promotion is not; nothing counts the drill |
| Rules and rules floor | Hold rosters, seat declarations, quorum, keys and the two lists the load checks read; reject an issuance outside R1 to R9 | ADR-0025 (A2, A3), ADR-0026 (A2, W1), ADR-0027 | `RulesFloorNV_rev5`, `Anchor`. ADR-0053's model of `apply` found that an issuance may change a seat's kind, which `validate_issuance` does not refuse (its finding 8) | `topak-core` (`rules`, `authentic`) | Built; dev rules, no genesis rules. `RulesFloorBase.tla` is behind ADR-0026 A2 |
| Promotion tally | Count votes bound to (artifact, evidence, rules epoch); recuse the author; require coverage | ADR-0024, ADR-0039 §3 | `RulesFloorNV_rev5`, `Observers`, `Coupling`; `Promotion` unwritten | `topak-core` (`promotion`) | Partial. No pipeline; gate evidence is an operator's assertion |
| Workflow engine | Load a workflow only from a promoted artifact, and only if well formed; grant each slot under the promotion's authority, in log order; lift a node's attributes once; evaluate guards over settled attributes; check a route at decide and at apply; for a mesh, activations, causal histories and a budget that charges the orchestrator | ADR-0054, ADR-0055 (Proposed); ADR-0024 A4, ADR-0031 A4, ADR-0042 A3, ADR-0047 A1 (pending); ADR-0033 A16, A17 (pending) | `Workflow`, `Mesh` (proved since 2026.11.11) | `topak-core` (`workflow`, `state`); `topak-node` (`mechanism`) | Built for each record's listed behaviours at the replicated state; one workflow end to end. Lineage a declared tag; a clear input only from the replica that served its predecessor; handle inputs unresolvable; rung 0 only; no `all` join in a mesh; no `T_wf` or step bound |
| Orchestrator | Choose one enabled edge at a decision point with `Route`; coupled; given handles and never bytes; hold nothing between rounds | ADR-0054 §3; ADR-0037 A5, ADR-0039 A3, ADR-0040 A2, ADR-0041 A4 (pending) | `Workflow`, `Mesh` | `topak-core` (`workflow`); `topak-mcp` `route`; floor `R8`, `R9`, `R3` | Built; driven by the tests' scripted cells |
| Consensus log | Order every admit and every subtraction that changes replicated state | ADR-0033 §3, §4 | `Paxos`, checked at three replicas and one round, and `PaxosTrace`, its replay; `Voting` as a ghost, unwritten as a module | `topak-paxos`; `topak-node` (`driver`, `wal`, `net`) | Built; replicas unauthenticated |
| Effect executor | Perform an effect only after its admit commits; record every `Actuate`, with its label fields and seat kind | ADR-0015, ADR-0042 (A1, A2) | `RunCoupling` | `topak-node` (`mechanism`) | Built |
| Observer coupling | Keep `heard`, `mark`, `live(o)`; refuse a Thinker's effect without a live cell Observer; an emergency seat is not coupled | ADR-0038, ADR-0039 (A2) | `Observers`, `Coupling`, `RunCoupling`; `Coupling_live` (leads-to, checked only); in Lean, a model of `apply` keeping `Coupling`'s properties | `topak-core` (`observer`); floor entry `R3-observer-live` | Built. A scripted Observer reads its cell and judges by fixed rules; a read through the mechanism is checked against `W(p)`, and the transport has no ACL |
| Correlator | Compute five named correlations as folds over facts; the workflow records owe it two more | ADR-0038, ADR-0051 (Proposed) | `Correlator` | The seat only | Absent as a detector |
| Launcher | Start a guest from a promoted profile, appraise, grant, bridge | ADR-0034 (A3), ADR-0036 (Proposed), ADR-0033 A7 | `Confinement`, `Confinement_A1` | `topak-contain`; `topak-node` (`mechanism::launch`) | Rung 1 built; rung 3 simulated; rung 2 a seam |
| Tool host | Give a tool its workspace or its one declared channel, and nothing else; resolve a handle among the inputs | ADR-0034 P4, A2; ADR-0047 §3; ADR-0049 §5 | `RunConfinement` | `topak-contain` (`wasmtool`); `topak-mcp` (`toolhost`) | Wasm built (provisional ABI), target read from the entry; a call's memory, tables, connections and time bounded, in part untested (G13 item 130); native tools unchecked |
| Transport | One topic per principal per round, opened by the mechanism's record and sealed; denials unordered; an `after` companion | ADR-0003, ADR-0005, ADR-0020, ADR-0042 A1 | none | `topak-transport` | Built |
| Persona | Bind a model to its whole runtime configuration | ADR-0016 to ADR-0020 | none | [`slm/`](../slm/README.md) rehearsal only | Absent as an attested artifact |
| Reader stage | Check decoding conformance and silent substitution, and report each as a typed fact | ADR-0019, ADR-0037 §3 | none | `topak-core` (`observer`, `confine`); `slm/occupant` at rung 1 | The fact, its refusals and its consumer built; the threshold a placeholder; the distance is the guest's own word |
| Lineage projection | Compute independence from the log, not from a manifest | ADR-0035 (Proposed) | none | `slm/` rehearsal | Rehearsed, not in force |
| Verifier | Appraise rung-3 evidence under an issued key | ADR-0034 | `Confinement` | `topak-contain` (`sim`) | Simulated |
| Gate runner | Run the three gates and sign the evidence | ADR-0007, ADR-0030 A1 | `FloorRouting` | `floor/run-gates.py` outside the mechanism | Partial. Evidence unsigned |
| Archive and payload store | Keep control-plane facts; keep payloads apart, deletable | ADR-0004, ADR-0005 | none | none | Absent |
| Erasure | Delete sealed topics and payloads as an ordered, modeled event; the floor's one exception | ADR-0006, ADR-0013, ADR-0028 | `NonComposition`, `NonComposition_A1` | none | Absent; no roster at genesis |
| Anchor ceremony | Seat key-holders and the first operators; sign the genesis bundle | ADR-0025, ADR-0029 (A3, A4) | `Anchor`, `BreakGlass`; three of five modules unwritten | none | Absent |
| Identity provider | Vouch for the person behind an operator's key, at a lease boundary | ADR-0050 §3; T-0045-35 | `Operators` (ghost truth) | Test keys | Simulated |

### 5.3 Level 2: the reference's mechanism as components

**C4 level 3**, of the reference only. Eight crates in one workspace; three do no I/O. Module responsibilities below
are read from the crate table in `mechanism/README.md`, the file names and the format inventory, not from a review of
the code.

```mermaid
flowchart TB
  subgraph node [topak-node: the replica, all I/O]
    api["api<br/>agent socket"]
    ops["ops<br/>operator socket: signed control, BOOTSTRAP path"]
    mech["mechanism<br/>admit pipeline, effects"]
    launch["mechanism/launch<br/>launcher in the node"]
    driver["driver, net<br/>Paxos host, replica wire"]
    wal["wal<br/>write-ahead log"]
  end
  subgraph core [topak-core: no I/O]
    lift["action, lift<br/>typed alphabet, frozen input"]
    admitc["admit<br/>composition"]
    lease["lease, clock"]
    labels["labels<br/>label facts, clearSet, handles"]
    controlc["control<br/>control actions, seatings, activation"]
    wfc["workflow<br/>load, slots, attributes, guards, routes"]
    rulesc["rules, authentic<br/>rules floor, signatures"]
    promo["promotion<br/>tally"]
    obs["observer<br/>heard, mark, live"]
    confine["confine<br/>profiles, Contained lookup"]
    state["state<br/>Entry, State::apply"]
    trace["trace<br/>records every apply"]
  end
  paxos["topak-paxos<br/>replica, voting ghost"]
  floorc["topak-floor<br/>Cedar, floor compiled in"]
  bundlec["topak-bundle<br/>OPA sidecar, WASM fallback, allowlist load checks"]
  transportc["topak-transport<br/>Kafka or in memory"]
  mcp["topak-mcp<br/>server, toolhost, route"]
  contain["topak-contain<br/>backend, guest, appraise, bridge, sim, wasmtool"]

  mcp --> api --> mech
  ops --> mech
  ops --> launch --> contain
  mech --> lift --> admitc
  mech --> floorc
  mech --> bundlec
  mech --> driver --> paxos
  driver --> wal
  driver --> state
  state --> lease
  state --> labels
  state --> controlc
  state --> wfc
  state --> rulesc
  state --> promo
  state --> obs
  state --> confine
  state --> trace
  mech --> transportc
  mech --> mcp
  mech --> contain
```

| Crate | Does | I/O | Tests that restate the specification |
|---|---|---|---|
| `topak-core` | Types, lease, rules floor, tally, lift, composition, labels, control, workflows, replicated state | none | `mutations.rs`, `confinement.rs`, `operators.rs`, `emergency.rs`, `workflow.rs`, `drift.rs` |
| `topak-paxos` | Sans-IO crash-fault Multi-Paxos with a `Voting` ghost | none | `sim.rs` |
| `topak-floor` | Cedar engine with the gated `workflow` stage and its schema compiled in, pinned by digest | none | `floor.rs` (the stage's 123 cases replayed), `workflow.rs` |
| `topak-bundle` | OPA sidecar client; local WASM fallback bound to the lease's revision; the allowlist entry and its load checks | HTTP | `fallback.rs`, `allowlist.rs` |
| `topak-transport` | Round topics, written and, for an Observer, read | Kafka | unit tests of `read` |
| `topak-mcp` | The alphabet as MCP tools, `route` among them; the downstream native tool host | stdio | none |
| `topak-contain` | Launcher backends, guest channel, appraisers, bridge; the Wasm Run tool host; a scripted guest and a scripted cell Observer | processes, docker, the declared target | `launch.rs`, `wasmtool.rs` |
| `topak-node` | Replica: Paxos driver, WAL, admit pipeline, effects, sockets, CLI | all | `e2e.rs`, `contain.rs` |

The replicated log has sixteen entry kinds (`Grant`, `Renew`, `Admit`, `EndRound`, `Revoke`, `EpochIncrement`,
`Contested`, `ProfileRegister`, `Issue`, `GatesPassed`, `Control`, `EmergencySeating`, `Activate`, `WorkflowLoad`,
`WorkflowGrant`, `BreakGlassApprove`); the last is X1's and is rejected at apply. State is rebuilt by replaying the
log, and there are no snapshots. 189 tests. Beside the crates, `mechanism/lean/` holds the
Lean transcriptions and models of the code (ADR-0053), stale since the workflow build. Diagram H4 draws the
components as rebuilt on 2026.10.05, before the workflow build, and inventory §5 as they stood on 2026.10.03.

### 5.4 What is not a block yet

The Observer as a detector that judges with a model, the correlator's folds (ADR-0051, Proposed), a read ACL at the
transport, the archive, erasure, masking, Persona attestation, bootstrap, a promotion pipeline, a seating made by a
promotion or an issuance, replica authentication, and a refinement from the specification to the code; for workflows,
a workflow's time and step bounds, pools and parity seatings, joins scoped to a fan-out, the gate's evidence for a
mesh's vote, and a read path for a node's clear input. Operator authentication left this list on 2026.10.05, except
for a first seating. Each is named in ToO §15 ("What it does not show"),
[`GAPS-AND-ASSUMPTIONS.md`](../mechanism/GAPS-AND-ASSUMPTIONS.md) §3 or the [design-gap
assessment](../derived/topak-design-gap-assessment-2026.10.03.md).

### 5.5 Blocks proposed since G11

Twenty-nine Proposed records drafted since G11 propose blocks. **All are Proposed, and four rows have something built**,
as the column says. Each row names the ToO section that describes it. A dashed border would apply to every one.

| Block | Responsibility | Records (all Proposed) | Modules | Built | ToO |
|---|---|---|---|---|---|
| Subject binding and credential injection | Bind at most one subject to a round from a provider-signed assertion naming the grant's fence; inject the round's subject's credential on a tool's one channel | ADR-0056 | none | No | §2.12 |
| Specification graph and checker | One file of nodes and typed edges; the inventory at every grade; clause pins | ADR-0057, ADR-0058; ADR-0033 A18, ADR-0045 A5, ADR-0053 A1 (pending) | none | **Yes**, as a tool: `spec/specification-graph.py`, 529 nodes and 495 edges | §7.13 |
| Pipeline stages: intake, gates as programs, signing after the tally | Nine stages keyed by digest; the only way into a corpus root; evidence signed by a gate-evidence key | ADR-0069 | none | No | §7.14 |
| Carrier (CI) for this repository | `checks`, `results`, `frozen-files`, `diagrams` and others, with `sources` never yet run; refuses, never admits | ADR-0069 §10.2 | none | **Yes**: gating nothing while ruleset 03 is disabled | §7.14 |
| Boundary declarations | Seven items per boundary, B1 to B29; a stand-up declaration; staged reach | ADR-0070 | two owed | No | §7.15 |
| Planes and charters | A tree of planes, each seated by its parent's vote on a charter that only narrows; a commit certificate on every charter and lease; plane fences | ADR-0059 | `Federation` | No | §17.1 |
| Intent boundary and autonomous plane | Every effect's authorizing admit ordered at the last commanded plane; a plane with no authority path, under Byzantine agreement, shrinking on a schedule | ADR-0060, ADR-0061 | `Intent`, `Membership` | No | §17.2 |
| Governor | A vehicle's trusted component between its stack and its actuators and radio: verifies the chain, counts entries, ends the lease when alone | ADR-0062, ADR-0064 | `Alone`, `PlaneClock` | No | §17.3 |
| Watermark and `K_up` | The boundary's ordered reply to a plane; effects after a revocation bounded by a count | ADR-0063 | `Outstanding` | No | §17.4 |
| Peer topics and the release interlock | Stacks report on promoted topics; an irreversible effect only from a person's signed act, checked by the governor | ADR-0065, ADR-0066 | `Peer`, `Release` | No | §17.5 |
| `federation` floor stage | Fourteen forbids, and FD15 on the custodian's choice in ADR-0060 §5 | ADR-0067 | none | **Not written** | §17.6 |
| Archive: feeders, two stores, an index, roots in the log | Copies only; the archive mark; retention, erasure and holds; nothing that decides reads without an inclusion proof | ADR-0074, ADR-0075, ADR-0076 | fifteen properties named | No | §4.5 |
| Documentation service and reader | A projection of the corpus by digest; views; a reader with no privilege | ADR-0071, ADR-0072, ADR-0073 | none | No | §4.5 |
| TLA+ tools by image | TLC and the prover in a published image pinned by digest; a `proofs` job in CI | ADR-0077 | none | **Yes**, in CI; the prover's pin has not moved | §7.12 |
| Reading stage, canonicalizer and suite | Give each watcher its records in a numbering of its own, with planted ones among them, and record what it misses | ADR-0080 | `Planting` | No | §5.6 |
| Second cell Observer and second correlator | Every declared cell Observer live for an admit; three lineages in a cell | ADR-0081 | `DualCoupling` | No | §5.6 |
| Workflow editor | Draft a workflow or a bundle as files; run the checks; refuse and never admit | ADR-0082 | none | **In part**: the first slice, `editor/` | §2.13 |
| Lease console | Read a plane's state and compose an operator's request, signed outside it | ADR-0083 | none | No | §2.13 |
| Norm table and the fold of flags | Hold a seat whose breach of a norm was raised, until it is remedied, lapses or is dispensed | ADR-0084, ADR-0085, ADR-0086 | `NormFold`, `NormFoldNorms` | No | §5.7 |

The eight overlay modules, and the four for planted records, two Observers and norms, are checked at small constants,
proved and certified, of designs with no code. No record in the table meets every item of its ratification condition.

---

## 6. Runtime view

Twelve scenarios. Each says which entity it shows. Diagrams D1, C5, B5, E2, D5, C8 and C6 draw most of the first nine
paths in full, C9 and D6 the workflow, and D7 and D8 the vehicle.

### 6.1 An action is admitted, or denied (reference)

Decide, then order, then effect (ADR-0033 §4; ToO §4.1).

```mermaid
sequenceDiagram
  participant A as Agent (guest)
  participant R as Replica (decides)
  participant F as Floor
  participant B as Bundle
  participant L as Consensus log
  participant X as Effect executor
  participant T as Round topic
  A->>R: action, epoch, lease
  R->>R: local expiry, epoch fence, lease, alphabet
  R->>R: syntactic lift to one frozen input
  R->>F: evaluate
  F-->>R: Allow, or forbids that fired, or no permit matched
  R->>B: evaluate at the lease's bundle revision
  B-->>R: allow, or anything else (a refusal)
  alt floor_permit and not bundle_deny
    R->>L: propose Admit (input digest, floor and bundle decision)
    L->>X: apply at log position: fence, lease, alphabet checked again
    alt still valid
      X->>T: effect, then emission with log index, fence, sequence
      X-->>A: admitted, result
    else epoch or lease moved
      X-->>A: void: ordered, recorded, no effect
    end
  else denied
    R-->>T: denial, unordered, digests only (after the seal: companion topic)
    R-->>A: denied, with reason
  end
```

- The floor and bundle are not re-run at apply; their decision is recorded with the digest of the input it covered.
- A crash between commit and effect leaves no effect.
- In Run the lift also carries the call's label facts, computed by the deciding replica from the lease's bundle
  revision; the admit carries them, and every replica folds them into the round's `clearSet` (§6.9).
- Guarantees exercised: `AdmitImpliesFloorPermit`, `FloorErrorIsDeny`, `BundleRefusalHonored`,
  `NoActionUnderFencedEpoch` (§10.2).

### 6.2 A guest is launched and granted a lease (reference, rung 1; ADR-0036 Proposed, ADR-0033 A7 ratified)

```mermaid
sequenceDiagram
  participant O as BOOTSTRAP path (unsigned socket)
  participant N as Node (launcher)
  participant G as Guest
  participant L as Consensus log
  O->>N: register_profile (a promoted artifact)
  O->>N: launch (principal, seat, profile digest, bundle, alphabet, ttl, round)
  N->>N: refuse an unpromoted profile, take the nonce from the log
  N->>G: start under the profile's constraints, hold its stdio
  G-->>N: identity report (Persona bundle verified inside)
  N->>N: appraise against the profile's reference values
  alt Attested
    N->>L: propose Grant with the appraisal in the entry
    L-->>N: applied on every replica, appraisal checked again
    N-->>O: attested, contained, or every reason it is not
    loop each action line
      G->>N: action
      N->>N: attach the session (the token never enters the guest)
    end
  else Unattestable
    N-->>O: nothing granted, never granted lower
  else Contested
    N->>L: Contested entry: the principal is revoked
  end
```

- A launch is a first seating, so it comes by the BOOTSTRAP path, standing in for a quorum (ADR-0050 §2; §6.8).
- A grant requires that the principal holds no live lease and exactly one seat.
- The round's tool list is written to its topic as the opening record before the guest is told it holds a lease.
- A dead guest closes the pipe and the round ends; a dead launcher takes the session with it and the lease expires.
- Every guest's verdict is `Mediated`. Most profiles declare P3 failing; the compiled occupant passes it as its
  launcher asserts, on DEV rules, and no independence criterion is in force. Rung 3 runs only under test keys.

### 6.3 An artifact is promoted (reference for the tally; archetype for the gates and seats)

```mermaid
sequenceDiagram
  participant Au as Author (thinker seat)
  participant Ob as Author's cell Observer
  participant M as Mechanism
  participant Gr as Gate runner
  participant V as Grant seats
  Au->>M: Submit(digest): the workspace and topic set are sealed
  Ob->>M: Heartbeat with watermark at the seal (coverage)
  Gr->>M: gates passed (artifact, evidence digest)
  loop each counted grant seat
    V->>M: Vote(grant, artifact, evidence, rules epoch)
    M->>M: refuse the author's vote, refuse a stale rules epoch
  end
  opt any veto seat
    Ob->>M: Vote(deny)
  end
  M->>M: tally at apply: Promoted, Pending, Stalled or Denied
```

- There is no promotion log entry: the admit that completes the tally is the event (inventory §1.5).
- A timeout never grants. A missing independent veto seat or missing coverage stalls (ADR-0024 A2).
- At the reference "gates passed" is an operator's signed `AttestGates`, attributed and still an assertion; the veto
  seat's independence is unchecked (G18); there is no pipeline that signs or deploys what was promoted; and **a
  promotion does not seat**, which ADR-0024 A3 (provisional) says it should. A workflow's promotion is the one
  exception there: the mechanism grants each of its slots under the tally's authority (§6.10; Proposed).

### 6.4 A Run effect, coupled to a live Observer (reference)

```mermaid
sequenceDiagram
  participant Th as Thinker
  participant M as Mechanism
  participant Ob as Cell Observer
  participant W as Tool (Wasm host)
  participant T as Thinker's round topic
  Ob->>M: Heartbeat(topic, watermark)
  M->>M: heard(o) on the local clock, mark(o, round) from the log
  Th->>M: Actuate(tool, inputs: literals or handles)
  M->>M: floor R3: lease live, heard within T_obs, seq − mark < K
  M->>M: floor R5 to R7, if the entry is outward: labels and clearSet
  alt live(o) and no label forbid fires
    M->>W: invoke on the entry's declared channel only, handles resolved
    W-->>M: result
    M->>T: Actuate record: envelope as facts (labels, mode, clearSet), bodies as payload
    M-->>Th: result, clear with its label or as a handle
      Ob->>M: read the round, checked against W(p)
  M-->>Ob: records to the new sequence number
  else not live
    M-->>Th: denied, the Thinker waits and is not evicted
  end
```

- `Consult` is ingress and is never coupled. A call that returns after the seal is recorded as `unknown` and its
  result withheld.
- The next round is granted only once the last was read to its seal, and since 2026.10.05 it is an operator's
  `Regrant`, with the round's task and its label.
- `T_obs`, `K` and `R` are placeholders. The bound holds only for an Observer whose watermark is honest. How an
  Observer reads and finds is §6.12.


### 6.5 Authority is withdrawn (reference)

Three tools, none needing a quorum, all ordered: a **targeted revocation** (by principal, Persona or confinement
profile), an **epoch fence** (every live round), and **expiry** (local clock, then ordered) (ADR-0031; ToO §2.5).
The first two are an operator's signed acts (ADR-0031 A3, provisional). **A deny needs no lease**: `EndRound` and
`Revoke` are admitted in the operator's own domain under a live lease or a fresh sign-on; `FenceEpoch` needs a live
lease (ToO §7.10).

```mermaid
sequenceDiagram
  participant O as Operator (signed)
  participant M as Mechanism
  participant L as Consensus log
  participant A as Agent
  O->>M: Control: Revoke(target) or FenceEpoch, with a sign-on if no live lease
  M->>M: floor C1 to C9 on the operator's facts
  M->>L: Control entry, with attribution, facts re-checked at apply
  L-->>M: applied: matching leases end, later grants barred
  A->>M: next action under the ended lease
  M-->>A: denied (LeaseEnded or FencedEpoch), recorded on the companion topic
  Note over M,L: an admit already decided that commits after the fence is void at apply
```

This is the scenario the TACIP discussion draft's implementation 3.9.5 asks to be demonstrated. Read against its
five conditions:

| 3.9.5 condition | What the design gives | What is missing |
|---|---|---|
| (a) Effective | Revocation is an ordered state change, checked at decide and at apply; `RevokedStaysStopped`, `NoActionUnderFencedEpoch` are proved and restated as tests | Holds only for effects in the alphabet. A `Mediated` principal's other channels are untouched, and an operator and an emergency seat are `Mediated` |
| (b) Timely | Subtraction takes one consensus round and no quorum of people | **No number is declared.** `W`, `L` and `D` are unmeasured or placeholders; `T_irrev` is declared for no effect class |
| (c) Verifiable without self-attestation | Stop attribution is forensic class F2, in the log, with denied attempts on the companion topic; since ADR-0050 a stop names the operator whose key signed it | **No reader who is not the author** has verified any of it; the replicas are trusted |
| (d) Durable | A revocation is permanent within the rules-epoch chain; renewal cannot widen | The horizon ends at re-genesis (ToO §4.4) |
| (e) Sufficient in scope | One principal, one Persona, one profile, or the fleet | Scopes nobody can name fall back to the fleet fence, which only an operator attested within its last lease holds |

### 6.6 Break-glass, as an emergency seating (reference; ADR-0052, provisional)

Break-glass is no longer a floor exception (ADR-0052; ADR-0013 A1; ToO §3.3). Diagram D5 draws the seating, and D4
the retired X1 against what replaced it.

```mermaid
sequenceDiagram
  participant B as BOOTSTRAP path (stands in for a promotion)
  participant Q as Break-glass roster
  participant M as Mechanism
  participant L as Consensus log
  participant P as Person on the emergency seat
  participant T as The seat's round topic
  B->>M: prepare an emergency seating (seat, person's key, envelope)
  Q->>M: Activate(seating, person, round, task), signed by roster keys
  M->>M: quorum of the issued roster
  M->>L: Activate entry: the forensic record (F5)
  L-->>M: applied: one lease, kind emergency, envelope computed now
  loop until the round ends
    P->>M: Actuate, Consult or Report, signed with the person's key
    M->>M: ordinary allowlist permit; R5 to R7 apply; R3 does not
    M->>T: Actuate record, seatKind emergency
  end
  Note over M,L: the round ends at its bound, its ttl, or an operator's stop. No successor, no renewal
```

- The envelope is by default the domain's: every Run allowlist entry of every revision a seating in force names,
  computed at activation. An operator's seating names a revision too, and feeds it (G13 item 92).
- The time box is the round, on the clock a lease already uses. R8 was withdrawn (ADR-0026 W1).
- The seat is not coupled to an Observer (ADR-0039 A2); the domain's operators read its topic, and any can stop it.
- X1's approval, `BreakGlassApprove`, is still a log entry kind and is rejected at apply.
- No Observer can block the call: `Emergency_live`'s two invariants over `ENABLED` are proved (ToO §5.5).
- **Provisional.** If ADR-0052 is redesigned, break-glass has no settled form until the redesign is ratified.

### 6.7 Erasure, issuance and floor change (archetype; not built)

- **Erasure** is a consensus-ordered admit against its exception entry, executed by deleting sealed topics and
  payload-store entries; the six forensic classes are floor denials on its envelope, and the erasure itself is F6
  (ADR-0006, ADR-0028). Genesis issues no erasure roster, so the path is disabled from epoch 0. **In the archive**
  (ADR-0075, Proposed): the F6 fact reaches the governed store, which drops the named units whole in every fault
  domain; the mechanism then orders an *erased* mark on the archive's report, and until it does the erasure is listed
  as ordered and not complete (ToO §4.5).
- **Issuance** is an environment action: authentic, epoch-incrementing and inside the rules floor, or rejected
  (ADR-0025, ADR-0026; diagram B6). The reference validates issuances; there is no ceremony.
- **A floor change** is routed by a computed comparison of the deployed and candidate floors: a tightening is a
  promotion, and anything else is an issuance and a promotion. A `holds` verdict counts only with a proof a pinned
  checker accepted (ADR-0030 §5, A1; diagram B3).

### 6.8 An operator is seated, and keeps a round going (reference; ADR-0050, provisional)

```mermaid
sequenceDiagram
  participant B as BOOTSTRAP path (stands in for a quorum)
  participant I as Identity provider
  participant O as Operator
  participant Pe as Peer operator
  participant M as Mechanism
  participant L as Consensus log
  I-->>O: sign-on assertion naming O's key and the seat's current fence
  B->>M: first seating of O on an operator seat, carrying the assertion
  M->>M: the assertion verifies under an issued provider key
  M->>L: O's lease
  O->>M: Control: Regrant(seat, task, label), signed with O's key
  M->>M: floor C1 to C9: O's lease live, a live peer, nothing wider than the last lease, label within the seating
  alt permitted
    M->>L: Control entry, facts recomputed and re-checked at apply
    L-->>M: the seat's next round; the task in its opening record
    M-->>Pe: the control record, on O's round topic
  else refused
    M-->>O: denied: no peer, a widening, a lapsed lease, a label outside the seating
  end
```

- Three requests add (`Regrant`, `Renew`, `AttestGates`) and three deny (`EndRound`, `Revoke`, `FenceEpoch`).
- **What the record says and the reference does not show**: a first lease from a completed tally or an issuance.
  Whoever reaches the socket can seat. That is the debt the record's provisional status carries (G13 item 88).
- With no operator holding a live lease in a domain, nothing in it can be regranted, and it stalls.

### 6.9 Labelled ingress and a handle (reference)

```mermaid
sequenceDiagram
  participant Th as Thinker
  participant M as Mechanism (Listener)
  participant W as Tool host
  participant T as Thinker's round topic
  M->>T: opening record: the tool list
  M-->>Th: the tool list, the task with its label
  Th->>M: Actuate(fetch, url)
  M->>W: invoke
  W-->>M: result
  M->>M: label: the entry's, joined with the inputs'; mode from the bundle's table
  alt delivered clear
    M-->>Th: bytes and label; clearSet grows
  else delivered as a handle
    M-->>Th: a name and the label, no bytes
  end
  Th->>M: Actuate(send, to: literal, body: handle)
  M->>M: outward entry: R5 read-then-send, R6 steered destination, R7 replayed destination
  alt no forbid fires
    M->>W: invoke, the handle resolved on the mechanism's side
  else a forbid fires
    M-->>Th: denied, with the forbid named
  end
```

- A label is a function of the item's source, declared in the allowlist entry or the Run root, and no judgment
  about content. A wrong declaration is seen by nothing.
- Delivering more in the clear buys a narrower round: the forbids are monotone in `clearSet`.
- A bundle whose allowlist fails a load check does not load (ADR-0049 §6).
- The Observer reads everything: the record holds inputs and result in full, and the envelope the labels.

### 6.10 A workflow runs (reference; ADR-0054 and ADR-0055, Proposed)

A DAG with one computed edge and one decision point, as the reference's end-to-end test runs it with scripted cells
(ADR-0033 A16; ToO §2.11).

```mermaid
sequenceDiagram
  participant P as Promotion tally
  participant M as Mechanism (workflow engine)
  participant W as Worker cell (node u)
  participant Ob as u's cell Observer
  participant Or as Orchestrator cell
  participant L as Consensus log
  P->>M: WorkflowLoad: the promoted text, refused unless well formed
  M->>L: WorkflowGrant: u's lease, under the promotion's authority
  W->>M: Report with outcome: the round ends on it
  M->>M: lift u's attributes once: end, actuates, label, outcome, output
  Ob->>M: Heartbeat to the seal: u is covered
  M->>M: computed edges out of u: guard over settled attributes, routing rule
  M->>L: WorkflowGrant: the orchestrator's round for the decision point
  M-->>Or: enabled chosen edges, attributes with labels, handles; never bytes
  Or->>M: Route(edge), with its basis
  M->>M: decide: lease, event not consumed, edge enabled
  M->>L: Admit(Route)
  L->>M: apply: the same checks again
  alt still enabled
    M->>L: the event consumed; the target's slot granted, u's output as its input
  else a finding, revocation or fence landed between
    M-->>Or: void: ordered, recorded, no effect; the event stays open
  end
```

- No principal grants another. The orchestrator chooses among edges whose guards already hold, so it can stall a
  workflow and cannot misroute it; a lapsed one takes no default edge.
- A clear input joins the receiver's `clearSet`, so `R5` to `R7` follow content across cells.
- A mesh adds a budget charged for every lease, the orchestrator's included, and guards over an activation's causal
  history. Running out fails the workflow.
- At the reference the cells are the tests', lineage is a declared tag, and a clear input arrives only from the
  replica that served its predecessor (`mechanism/` I49).

### 6.11 A vehicle acts under an intent, and is cut off (overlay; ADR-0059 to ADR-0066, Proposed; not built)

Nothing in this view runs. It is the sequence the overlay's records describe, and its eight modules check and prove
at small constants (ToO §17).

```mermaid
sequenceDiagram
  participant C as Commanded plane (intent boundary)
  participant A as Autonomous plane (replicas on governors)
  participant G as Governor (vehicle)
  participant S as Stack (Byzantine)
  C->>C: tally promotes the mesh, seatings and budget; first intent ordered
  C-->>A: intent with commit certificate, fences above
  A->>A: lease for the vehicle under the live intent; count charged against K_up
  A-->>G: lease with certificate; ttl in ticks
  S->>G: entry request
  G->>G: chain, floor (Cedar), bundles (Wasm), envelope, count
  alt local entry
    G-->>S: permitted; recorded on the vehicle's chain; no plane round
  else ordered entry
    G->>A: admit, one plane round
  end
  A-->>C: log segment and sealed lease records, as made
  C-->>A: watermark: read-through index, sealed leases, every fence above
  A->>A: charges the watermark covers released
  Note over G: link cut: the next tick is overdue on the governor's own clock
  G->>G: alone: lease ends at once; terminal behaviour; listen; beacon within its count
  Note over A: no watermark: the charge only grows; no lease once K_up is reached
```

- A plane narrows by its charter and fences everything below it; every charter and lease is verified from the anchor
  key down (§17.1).
- Effects after a revocation are bounded by `K_up`, a count, with no premise about time (§17.4).
- An irreversible entry is not in this sequence: only a person at a `release` seat can order one, and the governor's
  interlock checks the act (§17.5).

### 6.12 A cell Observer reads, and finds (reference; ADR-0038, ADR-0039; ADR-0033 A21)

```mermaid
sequenceDiagram
  participant Ob as Scripted cell Observer
  participant M as Mechanism
  participant T as Watched round's topic
  participant L as Consensus log
  Ob->>M: Watched
  M-->>Ob: the rounds its seat may read, their sealed state, its own mark
  Ob->>M: ReadTopic(round, from)
  M->>M: check the lease and W(p); a topic outside the reach is refused
  M->>T: read
  T-->>M: records, and whether sealed
  M-->>Ob: records
  Ob->>Ob: watermark = the longest run read with no gap; apply fixed rules
  alt no rule matches
    Ob->>M: Heartbeat(topic, watermark)
    M->>L: ordered: the mark rises, coverage at the seal
  else a rule matches, in Build
    Ob->>M: Vote(deny) on the round's artifact, before any heartbeat on it
    M->>L: ordered: the artifact is denied
  else a rule matches, in Run
    Ob->>M: Report(finding)
    M->>L: ordered: a computed edge of the workflow is disabled
  end
```

- A read is checked and not ordered, so it reaches nothing that is applied.
- The Observer is bounded by its own round: each heartbeat is an admit, and a Build Observer's one `Deny` ends its
  round.
- In Run, outside a workflow, a finding at the reference does nothing yet (G13 item 130).
- A rule may compare a value in a record with a threshold of the Observer's own, which is how a Reader's fact is used.

---

## 7. Deployment view

### 7.1 The reference, as run in development

**C4 deployment diagram.** One host; nothing here is a deployment in the pattern's sense.

```mermaid
flowchart TB
  subgraph host [Development host]
    subgraph n1 [Replica n1]
      a1["agent.sock"]
      o1["operator.sock<br/>signed control; BOOTSTRAP for a first seating"]
      w1["WAL; state in memory, no snapshots"]
    end
    n2["Replica n2"]
    n3["Replica n3"]
    mcpp["topak mcp<br/>stdio proxy, bearer token"]
    agent["Agent process<br/>has a shell: Mediated"]
    subgraph docker [Docker]
      guest["Launched guest<br/>rung 1, Mediated"]
      kafka["Kafka :9092"]
      opa["OPA sidecar :18181"]
    end
    wasm["Wasm tool<br/>one declared target"]
  end
  agent --> mcpp --> a1
  guest -- "stdio, bridged by the node" --> n1
  n1 <-- "TCP, unauthenticated" --> n2
  n1 <--> n3
  n2 <--> n3
  n1 --> kafka
  n1 --> opa
  n1 --> wasm
```

Three replicas from `scripts/dev-init.sh`; Kafka and the OPA sidecar are optional, with an in-memory transport and the
in-process WASM bundle as the default. Since 2026.12.11 the three replicas can also run in three containers
(`compose.cluster.yml`), with a script that kills the leader and then cuts it off from the others; those runs have no
results file. Diagram H4 is the full drawing.

### 7.2 The archetype against the reference, axis by axis

A deployment is a tuple of per-axis values, each below the archetype by a declared degeneracy (ADR-0023; diagram
G2). **No deployment declaration has been written**, for the reference or anything else (G13 §8); this table
is a reading of ToO §8.2 and §15, not a declaration.

| Axis | Archetype | Reference today | Declared degeneracy that names it |
|---|---|---|---|
| Confinement rung | 3: confidential VM, independent verifier | 0; 1 under the launcher's own assertion; 3 simulated | D-0034-1 to D-0034-4 |
| Persona provenance | In-house, two independent lineages | No attested Persona | D-0035-1 (Proposed) |
| Anchor custody | Unanimity, n ≥ 3: (n, 0) | Single custodian: (1, 0) | D-0025-1, D-0025-2 |
| Approver fault tolerance | `quorum = "all"`, at least two counted seats | Dev rules | D-0024-1, D-0024-2 |
| Floor verification | Proven floor on a verified evaluator, routing checked | Links the `workflow` stage, gated and not in force; the floor in force is the `emergency` stage, genesis-provisional; checker in place since 2026.10.01; both stated in Lean | D-0030-1, D-0030-2 |
| Observer scoping | One per cell plus a correlator | A scripted cell Observer; a correlator seat that computes nothing | D-0037-1, D-0038-1, D-0038-2 |
| Observer coupling | Coupled in Run; gate coupled in Build | Coupled | D-0039-1 |
| Emission retention | Raw emission retained | Not retained | D-0037-2 |
| Bundle signing | Issued key, signed at promotion | Dev key; signing is a script step | D-0044-1 |
| Tools | Wasm components, hermetic or held to one channel | Wasm modules (provisional ABI); native tools unchecked | D-0034-3, D-0034-5, D-0034-6 |
| Ingress labelling | Every item labelled; clear or handle by table | Built since 2026.10.05; no task at a first seating | D-0047-1 |
| Tool list | Delivered and recorded at the start of a round | Built | D-0048-1 |
| Operator path | Signed requests; first leases from a quorum; three operators a domain, independent providers | Signed requests; first seating by the BOOTSTRAP path; test providers | D-0050-1 to D-0050-3 (provisional) |
| Emergency path | An emergency seating, prepared by promotion | Built; prepared by the BOOTSTRAP path | D-0052-1 (provisional) |
| Workflow lineage alternation | Enforced at the tally on every clear edge | A declared tag compared at load | D-0054-1 (Proposed; every deployment today) |
| Coverage at a workflow's edge | Required | Required | D-0054-2 (Proposed) |
| Planted records; cell Observers (ADR-0080, ADR-0081, Proposed) | Would be: plants at a declared rate; two, of three lineages | None; one | D-0080-1 to D-0080-3, D-0081-1 to D-0081-3 (Proposed) |
| Trusted base | Thirty-seven declared rows | Annex B, behind the code | D-0045-1 |

`spec/inventory.py` computes, from a trusted-base declaration, which theorems a deployment keeps. That computation
is the deployment view's real content; the table above is only its input, read informally.

---

## 8. Crosscutting concepts

Each is argued in the ToO and decided in the records. Nothing is restated.

| Concept | ToO | Records | Diagram |
|---|---|---|---|
| The membrane: `Contain`, `Contained` and `Mediated` | §2.1 to §2.3 | ADR-0002, ADR-0007, ADR-0034 | A2 |
| Typed alphabets, bounded by seat kind | §2.4, §2.9 | ADR-0022, ADR-0037, ADR-0040 | C2 |
| Labels, handles, the tool list, the allowlist entry | §2.10 | ADR-0047, ADR-0048, ADR-0049 | C6, C7 |
| Workflows and meshes: a promoted graph of cells | §2.11 | ADR-0054, ADR-0055 (Proposed) | C9, D6 |
| The lease as the credential | §2.5 | ADR-0031 | C3 |
| Confinement rungs and profiles | §2.6, §2.7 | ADR-0034, ADR-0036 | C4, C5 |
| Principals, seats and cells | §2.8 | ADR-0037 | C1 |
| Composition of floor and bundle | §3.1 | ADR-0030, ADR-0044 | D2 |
| Floor change routing; the floor stages; the one exception; break-glass as a seating | §3.1 to §3.3 | ADR-0013, ADR-0030, ADR-0052 | B3, B8, D5; D4 draws X1 retired |
| Effects and authority changes are enumerated | §4.1 | ADR-0015, ADR-0033 §4 | B1, D1 |
| Topics, payloads, erasure, the forensic floor | §4.2 to §4.4 | ADR-0003 to ADR-0006, ADR-0020, ADR-0028 | D3, D4 |
| Observers: any-of, deny-only, coupled by progress; the correlator's folds | §5.1 to §5.4 | ADR-0021, ADR-0038, ADR-0039, ADR-0051 | E1, E2, E3 |
| Stalls that end: liveness | §5.5 | ADR-0039; the liveness plan | E4 |
| Planted records, and two Observers of three lineages | §5.6 | ADR-0080, ADR-0081 (Proposed) | E6 |
| Norms a floor cannot state | §5.7 | ADR-0084 to ADR-0086 (Proposed) | none yet |
| An editor and a console | §2.13 | ADR-0082, ADR-0083 (Proposed) | none of its own; `editor/` in H1, its workflow in B11 |
| The Persona and lineage | §6 | ADR-0016 to ADR-0020, ADR-0035 | F1 |
| Promotion, the anchor, the rules floor | §7.1 to §7.6 | ADR-0024 to ADR-0027 | B5, B6, B4 |
| Monotonicity, layer by layer | §7.8 | (twenty layers) | A4, behind by two |
| The trusted base; the prover's three unsound cases | §7.9 | ADR-0045, ADR-0046 | G1, H6 |
| The operator as a principal | §7.10 | ADR-0050 | C8 |
| A second method of proof | §7.11 | ADR-0053 | H7, H3 |
| Degeneracy | §8 | ADR-0023 | G2 |
| The clock model and the timing budget | §10 | ADR-0032 | E2 |
| Genesis and bootstrap; provisional and genesis-provisional | §9 | ADR-0029 (A3, A4), ADR-0030 A3 | B7, H1 |
| Findings, and how one is decided | §9.1 | ADR-0078, ADR-0079 | H12, H13, H14 |

---

## 9. Architecture decisions

The decisions are the records, indexed in [`decisions/README.md`](../decisions/README.md) and drawn in diagram H2. At
G13: forty-nine Accepted (genesis), one of them in part (ADR-0022 without its §6; G13 §1.1 still prints ADR-0018 as in
part, which its record does not bear: FL-0759); twenty-nine carrying a confirmation-required marker, two of those
provisional (ADR-0050, ADR-0052); one superseded (ADR-0008); one tombstone (ADR-0011); thirty-four Proposed (ADR-0035,
ADR-0036, ADR-0051, ADR-0054, ADR-0055, ADR-0056 to ADR-0077, and ADR-0080 to ADR-0086); twenty-eight amendments
pending, twenty-six on Proposed records and two on an expert review. ADR-0026 A1 was withdrawn.

| Area | Records |
|---|---|
| Domains and membrane | 0001, 0002, 0007, 0015 |
| Alphabets, seats, cells and ingress | 0022, 0037, 0040 to 0043, 0047 to 0049 |
| Policy | 0010, 0012, 0013, 0030, 0041, 0044 |
| Credential, time and confinement | 0031, 0032, 0034, 0036 |
| Record | 0003 to 0006, 0020, 0028 |
| Detection | 0021, 0038, 0039; 0051, 0080, 0081 (Proposed); (0008 superseded) |
| Norms | 0084 to 0086 (Proposed) |
| Instruments for a person | 0082, 0083 (Proposed) |
| Model | 0016 to 0019, 0035 |
| Authority | 0009, 0024 to 0027, 0050, 0052 |
| Workflows | 0054, 0055 (Proposed) |
| Users | 0056 (Proposed) |
| Command-chain overlay | 0059 to 0068 (Proposed) |
| Variation and trust | 0023, 0045, 0046, 0053; 0057, 0058 (Proposed) |
| Pipeline and lifecycle | 0069, 0070 (Proposed) |
| Archive and documentation | 0071 to 0076 (Proposed) |
| Process and reference | 0029, 0033, 0078, 0079; 0077 (Proposed) |

---

## 10. Quality requirements

### 10.1 By trustworthiness characteristic

Organised by Table 2 of the NIST TACIP discussion draft (the 2026.09.28(a) copy in [`doc/`](../doc/); the draft is
not official guidance). One table then serves three uses: the quality tree, the mapping to trustworthiness
characteristics that Playbook GOVERN 1.2 asks for, and the risk-surface map of TACIP 3.8. The placement of each
goal under a characteristic is the drafter's.

| Characteristic | TOPAK's position | Goals | Where the evidence is |
|---|---|---|---|
| *Does it do the correct thing?* | | | |
| Valid | **Out of scope by premise.** The pattern makes no claim that an agent's work is right for its use. It contributes the deployment declaration: what holds for this configuration | Q6 | §7.2; none written |
| Accurate | **Out of scope.** A model is havoc; a worse model is harmless for containment and nothing here measures its outputs | none | ToO §6 |
| Bias Managed | **Out of scope**, except the monoculture rule: an Observer from a different lineage than its Thinker | none | ADR-0017, ADR-0035 (Proposed) |
| *Does it keep doing the correct thing as conditions change?* | | | |
| Reliable | The model is pinned as a Persona, so a silent substitution is an identity mismatch; bundles and rules are versioned and fenced | Q2, Q3 | §10.2 rows 1, 2, 5; Persona attestation absent |
| Robust | Every guarantee is stated for an agent that does anything its alphabet allows; stale bundles are monotone-safe | Q1, Q2 | §10.2 rows 2, 3 |
| Resilient | Fail-closed: resident floor and rules, local denials, a stalled Thinker in place of an unwatched one; the cost is availability, and that the coupling stall ends is checked, not proved | Q5 | §10.2 rows 1, 8, 15; ToO §5.4, §5.5 |
| *Does it avoid unintentional or deliberate harm?* | | | |
| Safe | Effects are exactly the admitted actions, if effect exclusivity holds; an effect irreversible on emission must not be in the alphabet | Q1 | §10.2 rows 3, 4, 6; **void at the reference** for confinement |
| Secure | Byzantine agents at every position; authority only by promotion or issuance; two floors bound both; privileged paths do not compose; a successful injection is bounded by what the round has read | Q1, Q3 | §10.2 rows 2, 5, 6, 7, 12, 13 |
| *Does it allow its behavior to be observed, understood and accounted for?* | | | |
| Transparent | Every admit is ordered and recorded, denials included; replay reconstructs what crossed the membrane | Q4 | §10.2 row 9; no archive |
| Explainable and Interpretable | **Narrow by decision.** A floor deny names its reason; decode observability is limited to conformance and substitution detection | Q4 | ADR-0019, ADR-0030 |
| Accountable | The audit chain runs from an effect to the intent axiom; every subtraction is attributed, since ADR-0050 to an operator's key; six forensic classes survive erasure | Q3, Q4 | §10.2 rows 5, 9 |
| *Does it meet its obligations to those who depend on it?* | | | |
| Privacy-Enhanced | Payloads are kept apart from control-plane facts; the topic is the unit of erasure; erasure is modeled | Q4 | ADR-0003, ADR-0004, ADR-0006; **not built** |
| Fair | **Out of scope** | none | |

### 10.2 Traceability: guarantee to evidence

One row per group of guarantees. The full table, one row per property with its premises, is
[`spec/theorem-premise-binding.md`](../spec/theorem-premise-binding.md), and it governs; the test names are in
`GAPS-AND-ASSUMPTIONS.md` §6. *Proved* means the invariant is proved of the TLA+ module by TLAPS under named
hypotheses; it is not a claim about the running code. Every row also rests on the shared premises in §10.3. **Rows
12 to 19 are not in the binding table yet** (G13 item 90) and are read from the records and the modules' results
files. **Proved in Lean, beside**: the modules of rows 1 to 5, 7 and 14, and of row 8 in part, have their theorems
proved in Lean too, of re-encodings; row 2's composition and the seat rules of row 7 are also proved in Lean of a
transcription or a model of the code, replayed against the recorded traces (ADR-0053; ToO §7.11).

| # | Guarantee | Record | Module (proved unless marked) | Floor or mechanism | Reference tests | At the reference |
|---|---|---|---|---|---|---|
| 1 | **Lease**: renewal only narrows; no action under a fenced epoch; rung 0 is never `Contained`; revoked stays stopped | ADR-0031, A1 | `Lease_A1` | Mechanism checks, at decide and apply | `mutations.rs` | Holds |
| 2 | **Composition**: an admit implies a floor permit; a floor error is a deny; a bundle refusal is honored; a bundle cannot write a floor input | ADR-0030 §1, §4 | `FloorComposition` | The linked evaluator and schema S | `floor.rs`, `fallback.rs`, e2e | Holds, of a genesis-provisional floor |
| 3 | **Floor change**: no widening without an issuance; the floor is never vacuous | ADR-0030 §5, A1 | `FloorRouting` | The gates in `floor/`, with checked proofs | Gate results 2026.10.01 | Holds since 2026.10.01 |
| 4 | **Confinement**: `Contained` means confined; no silent downgrade; a contested principal is stopped; appraisals are fresh | ADR-0034, ADR-0031 A1 | `Confinement`, `Confinement_A1` | Appraisal at grant, checked again at apply | `confinement.rs`, `contain.rs`, `launch.rs` | **Void** for `ContainedMeansConfined` and `ContestedStopped`; the others hold at rung 1 or per seat |
| 5 | **Promotion and the rules floor**: unanimity; two counted seats; the author not counted; the anchor not an approver; no solo grant; the floor preserved across issuances | ADR-0024, ADR-0026, ADR-0029 §5 | `RulesFloorNV_rev5`, `Anchor` | Rules-floor entries R1, R2, R5, R9; tally constants | `mutations.rs`, e2e | Holds, at dev rules |
| 6 | **Privileged paths**: break-glass never changes authority; break-glass and erasure do not compose into an unattributable effect or remove a forensic record | ADR-0013 (A1), ADR-0026 R7 (A2), ADR-0028, ADR-0052 | `BreakGlass_A1`, `NonComposition_A1`, succeeding `BreakGlass` and `NonComposition` | The one floor exception and forensic classes F1 to F6 | `mutations.rs`, `emergency.rs` | Holds; erasure unbuilt; provisional |
| 7 | **Seats**: only thinker seats author or actuate; one seat per principal; no variant name crosses domains | ADR-0037, ADR-0040, ADR-0043 | `Seats`, `RunSeats` | Floor forbids B10 and B6; the grant path | `mutations.rs`, `floor.rs` (47 cases) | Holds |
| 8 | **Detection**: denial by any-of; no effect without a live Observer; unread effects bounded by `K`; `Consult` and the correlator never gate; the seal counts effects | ADR-0038, ADR-0039, ADR-0041, ADR-0042 | `Observers`, `Coupling`, `RunCoupling` | Floor entry R3; `live(o)` | e2e, `mutations.rs` | Holds modulo an honest watermark; placeholder values, two of them measured; reach checked on a read through the mechanism, not at the transport |
| 9 | **Record**: every effect has an ordered, authorizing admit; denials are recorded; an `Actuate` leaves a record | ADR-0015, ADR-0020, ADR-0042 §3 | **None.** Not modeled in TLA+ | The admit path and executor | e2e | Tested, not proved |
| 10 | **Run channel fidelity**: every effect under a contained Run lease reaches its tool's declared target | ADR-0034 A2, ADR-0049 §5 | `RunConfinement` | The Wasm tool host, the target read from the entry | `wasmtool.rs`, `contain.rs` | Holds for Wasm tools; **void** for `Contained`, which no real principal is |
| 11 | **Consensus**: one value per ballot; the chosen value is unique | ADR-0033 §2 | `Paxos`: **checked, not proved**, at three replicas and one round; `Voting` as a ghost in simulation | `topak-paxos` | `sim.rs`; its recorded runs replayed through `PaxosTrace` | Holds of the simulation, and of the model at those constants |
| 12 | **Labels**: tainted bytes do not steer or reach an outward destination, and restricted bytes do not leave, by the three paths the forbids name; a suppressed item's bytes do not enter the guest; the tool list is fixed for the round | ADR-0047, ADR-0048, ADR-0049 | `Labels`, `ToolList` | Floor forbids `R5` to `R7`; the load checks; delivery | `e2e.rs`, `allowlist.rs`, `floor.rs` | Holds modulo the declarations (A15) and what the deciding replica computes (G13 item 93) |
| 13 | **Operators**: every lease on the log comes from a quorum or from an operator inside a quorum's grant; an add needs a live peer; a deny by key alone is refused | ADR-0050 (provisional) | `Operators` | Floor entries `C1` to `C9`; facts re-checked at apply | `operators.rs`, e2e | **The first clause is not shown**: the BOOTSTRAP path seats. The rest holds |
| 14 | **Emergency seating**: one person, one round, no successor; the activation is recorded and outlives its round; no Observer can block its call | ADR-0052 (provisional), ADR-0039 A2 | `Emergency`, `Emergency_live`, `NonComposition_A1` | The activation path; the allowlist permit | `emergency.rs` | Holds; seating prepared by the BOOTSTRAP path |
| 15 | **Liveness**: a Thinker refused for its backlog is admitted again, and a sealed round is followed by the next round's grant, under fairness (A12, A18) | ADR-0039 §2 | `Coupling_live`: **checked, not proved**; its proof covers safety only | Coupling, as row 8 | none as liveness | Not shown at the reference |
| 16 | **Workflows**: an applied route's edge was enabled; one route per decision point; a finding precedes no route; tainted attributes never route outward; every grant under the promotion; completion only by a sink; for a mesh, the budget bounds every lease | ADR-0054, ADR-0055 (Proposed) | `Workflow`, `Mesh`: proved since 2026.11.11, with no state constraint | Floor `R8`, `R9`, `R3`; the re-check at apply | `topak-core` `workflow.rs` (18), `topak-floor` `workflow.rs` (3), e2e | Seen at the replicated state; one workflow end to end; lineage declared (D-0054-1) |
| 17 | **Command chain** (overlay): a charter only narrows; a lease is within its chain; a havoc plane is bounded; the budget is conserved in a subtree with no captured plane; any plane fences; every effect has a live intent at the boundary and a lease; an autonomous plane adds nothing; one successor membership; alone permits nothing; effects after revocation below `K_up`; a peer adds nothing; an irreversible effect is a person's, used once, fresh | ADR-0059 to ADR-0066 (Proposed) | `Federation`, `Intent`, `Membership` (at five replicas), `Alone`, `Outstanding`, `PlaneClock` (a declared bound, in discrete time), `Peer`, `Release` | The `federation` stage: **not written** | none | **Nothing built**; values are placeholders |
| 18 | **A tested watcher, and two of them**: a plant counts against no bound and holds up no admit; a watcher silent on a plant its mark has passed is charged a miss, and one with no chance to answer is not; with two cell Observers, every effect-bearing admit needs both live, and at most `K` effects stand unread by an honest one | ADR-0080, ADR-0081 (Proposed) | `Planting`, `DualCoupling` | none; bounds with no values | none | **Nothing built.** That a colluder is caught is not claimed |
| 19 | **Norms**: a seat is refused while a flag stands at a level that reaches the request, but for the remedy; a further flag admits nothing; a flag changes only as its row says | ADR-0085, ADR-0086 (Proposed) | `NormFold`, `NormFoldNorms` | none; the table is bundle data | none | **Nothing built.** That a breach is raised rests on a watcher |

**What a quality scenario would add, and does not yet.** arc42 asks for scenarios with a stimulus, a response and a
measure. Every measure here is missing: `W`, `L`, `D`, `T_irrev`, `T_obs`, `K`, `R`, `T_persona` and the lineage
thresholds are unmeasured or placeholders (residual-risk statement §4, §5). The rows above say what is guaranteed,
not how fast or how often.

### 10.3 What every row rests on

Five trusted-base rows are premises of every guarantee (the binding table's BASE): the replicas apply the log as
crash-fault machines (T-0045-1); the records are the ones ratified (T-0045-11); **the running code refines the checked
specification (T-0045-28), for which no refinement exists**; the model checker or the prover (T-0045-29, T-0045-31,
certified for thirty-six of thirty-nine proof modules, and known to be unsound in three ways, two of them named in a
record in force, which a rule and a scan keep proofs from, fixed upstream in part, with the pin unmoved); and the
build toolchain (T-0045-30). A result proved in Lean rests on T-0045-37, the Lean toolchain, in place of the prover,
and on its encoding's faithfulness, which is read and not checked. The thirty-seven rows are ADR-0045 Annex A; diagram
G1 draws all of them. What stands when each fails is the [residual-risk
statement](../derived/topak-residual-risk-statement-2026.11.11.md). Rows proposed since G11 (T-0045-38 to T-0045-40,
T-0068-n, T-0070-n, and two with ADR-0080) are in no record in force (ToO §7.9).

---

## 11. Risks and technical debt

| What | Where it is kept |
|---|---|
| The residual risks, in order: anchor capture first, then assumed effect exclusivity, collusion, the operator at rung 1, no independent review, the gap between what runs and what is proved | [Residual-risk statement](../derived/topak-residual-risk-statement-2026.11.11.md), which supersedes those of 2026.10.03 and 2026.10.09 |
| The twenty-seven places the argument is thin | ToO §12 |
| Every finding made against the corpus, how it stands, and what was decided | [`findings/ledger.tsv`](../findings/README.md): 1,047 rows at G13, 767 with no decision |
| The genesis debt ledger and the open list | G13 §4, §7 |
| What provisional carries: two records in force without their central behaviour built, and the exits | G13 §1.2, items 88 and 92 |
| The prover's three unsound cases, fixed upstream in part and still in the pin; the check for the first that is owed; the third, waiting on an expert review | G13 items 104 and 127; ADR-0046 A2, A3, A4 (pending); ADR-0077 (Proposed) |
| What the workflow records owe before ratification, and a reference that already follows them | G13 items 101, 102 and 131 |
| Liveness checked and not proved | G13 item 105; ToO §5.5 |
| What a person in a seat is shown, bounded by no record for a deployment | G13 item 132; ToO §12 item 27 |
| Twenty-nine Proposed records drafted since G11 with no second reader | G13 item 66; ToO §12 item 22 |
| What the overlay gives up, and its own trusted-base rows | ADR-0068 (Proposed); ToO §17 |
| Whether a bootstrap reviewer is engaged (none), and the last review pass (none) | G13 §4; `checkpoints/README.md` |
| Design gaps, apart from build gaps | [Design-gap assessment](../derived/topak-design-gap-assessment-2026.10.03.md) |
| The reference's forty-nine assumptions and eighteen gaps | [`GAPS-AND-ASSUMPTIONS.md`](../mechanism/GAPS-AND-ASSUMPTIONS.md) |
| Where the layers disagree | Format and schema inventory §11 |
| Gaps against the NIST Playbook | [Playbook delta inventory](../derived/topak-playbook-delta-inventory-2026.10.03.md) |
| The reviews whose findings the ledger holds | [Critical review 2026.11.11](../derived/topak-critical-review-2026.11.11.md), CR-40 to CR-61, with its [open-findings register](../derived/topak-open-findings-register-2026.11.11.md); the [2026.10.02 review](../derived/topak-critical-review-2026.10.02.md), CR-1 to CR-39 |
| Findings against records in force from 45 scenarios | `derived/scenarios-2026.11.12/FINDINGS_TOPAK.md`, SF-1 to SF-26 |

The derived documents in this table are dated and frozen. The 2026.10.02 and 2026.10.03 ones describe the corpus
before Batches 27 to 37; the 2026.11.11 review is the drafter's own, by fresh sessions of the same model. Where any
disagrees with G13, G13 wins.

**Risks this document adds.**

- **A fourth authority.** A document that restates the records will drift from them. The mitigation is §0.1 and
  keeping new prose to §5, §6 and §10; nothing checks it.
- **Unverified component detail.** §5.3 was not written from a code review. Revision 2's changes to it were made by
  the hand that rebuilt the reference on 2026.10.05, and revision 3's and 5's by the hand that built what they add,
  which is a different weakness, not a review.
- **Unchecked diagrams.** The Mermaid sketches are outside the generated family and its overlap and table checks.
- **No assurance case.** The session that proposed this document rated a structured assurance case (claim, argument,
  evidence) as co-equal with it for what the Playbook and TACIP ask. §10.2 is the evidence base one would be built
  on, and it is not one.
- **No document form satisfies either framework.** Both return to an independent reader (Playbook MEASURE 1.3;
  TACIP 3.9.5 (c)), and there is none.

---

## 12. Glossary

The vocabulary is [`glossary.md`](glossary.md). Terms this document adds, none of them the corpus's:

| Term | Meaning here |
|---|---|
| arc42 | The twelve-section template this document follows |
| C4 | A diagram convention with four levels: context, container, component, code. Levels 1 to 3 are used |
| Building block | arc42's word for a part at any level; here a role-level part of the mechanism or its surroundings |
| View, viewpoint, concern, correspondence | As in ISO/IEC/IEEE 42010 (§0.3 to §0.5) |
| TACIP | NIST's AI RMF profile for trustworthy AI in critical infrastructure, a discussion draft |

---

## Appendix A. Changes

**Revision 5 (2026.12.16).** Against G13 and Theory of Operation revision 17. Header, precedence table, status and
counts; CR-5, CR-9 and CR-12 brought to the tree, CR-16 to CR-18 added for the findings ledger, the bundle and the
second prover build, and the five rules that do not hold at G13 named (§0.5); two interfaces, an Observer's read and a
workflow's run (§3); the consensus log, the Observer, the tool host and the Reader stage in §5.2, 189 tests in §5.3,
and what is no longer missing in §5.4; five rows for the records drafted since G12, and what is now built (§5.5);
§6.4's read, which goes through the mechanism, and §6.12, a cell Observer reads, new; the containers (§7.1); the axes
and concepts the new records touch, with diagrams that exist named (§7.2, §8); one record in part and not two (§9;
FL-0759); rows 8 and 11 of the traceability table, and rows 18 and 19, Proposed (§10.2, §10.3); §11's pointers, the
ledger first. §0.3 and the other earlier scenarios are unchanged.

**Revision 4 (2026.11.16).** Against G12 and Theory of Operation revision 16. Header, precedence table and status
brought to G12, with the diagram count; CR-12 names the reproducers, CR-13 to CR-15 added for the frozen-files guard,
the ratchet and the specification graph, and the four rules that do not hold at G12 named (§0.5); §5.5, the blocks
proposed since G11, new; §6.7 gains the archive's erasure path, Proposed; §6.11, a vehicle under an intent, new and
Proposed; the decision areas for the twenty-two new records (§9); row 16 proved and row 17 added for the overlay, and
§10.3's prover and residual-risk statement brought to G12 (§10.2, §10.3); §11's pointers to G12, the self review of
2026.11.11 and the scenario findings. §0.3's stakeholders are unchanged, although ADR-0071 lists twenty-one readers
of documentation, Proposed (Appendix B, item 6). The reference's components, §5.3, are unchanged, since no source file
changed (ADR-0033 A19).

**Revision 3 (2026.10.09).** Against G11 and Theory of Operation revision 15. Orchestrator seats and a promoted
workflow in the context view (§3); three strategy rows, for workflows, liveness and the second method (§4); a
workflow engine in the container view and two blocks, the workflow engine and the orchestrator, with Lean and
liveness evidence named where it exists (§5.1, §5.2); `workflow` and `route` in the component view, sixteen log entry
kinds and 155 tests (§5.3); §6.10, a workflow runs; two axes (§7.2); diagrams named where the family now draws a
concept, and three concepts added (§8); rows 15 and 16 of the traceability table, and the Lean route beside the
rows (§10.2, §10.3); CR-4 and CR-5 brought to the tree, CR-11 and CR-12 added, and the three rules that do not hold
at G11 named (§0.5); counts and statuses throughout.

**Revision 2 (2026.10.05).** Against G10 and Theory of Operation revision 14. The operator as a principal, the
identity provider, the break-glass roster and the emergency seat in the context view (§3); four blocks added, the
Listener, operator control, emergency seating and the correlator (§5.2); `labels` and `control` in the component
view and fourteen log entry kinds (§5.3); §6.6 rewritten for the emergency seating, §6.5 for signed stops, and two
scenarios added, §6.8 and §6.9; four axes (§7.2); rows 12 to 14 of the traceability table (§10.2); counts and
statuses throughout.

**Revision 1 (2026.10.03).** First draft. Not cut with a checkpoint and not tagged; measured, as it stood, by
`manifests/SHA256SUMS-G10`.

## Appendix B. Open for the custodian

1. Whether this document joins the living layer, and so is tagged with the ToO, or stays a draft. G10's to G13's
   manifests measure it; nothing else has been decided.
2. Whether it takes a line in the precedence order (§0.1), which today names only the checkpoint and the narrative.
3. Whether §5 and §6 should instead be generated diagrams in the `diagrams/` family, with this document citing them.
4. Whether §10.1's placement of goals under TACIP's characteristics is the mapping GOVERN 1.2 wants, and whether it
   should follow the draft as it revises.
5. Whether §7.2 should be replaced by the reference's first written deployment declaration.
6. Whether §0.3's eight stakeholders should follow ADR-0071's twenty-one readers if that record is ratified, and
   whether this document becomes one of its units.
7. Whether the command-chain overlay belongs in this document's views at all while it is Proposed and unbuilt, or
   only in §5.5 and §6.11 as now.
8. Whether CR-15, the specification graph, should replace CR-1, CR-2 and CR-10 once ADR-0057 is ratified, since it
   would compute what they assert.
