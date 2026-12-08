# A scripted cell Observer for the reference: plan

Drafted 2026.12.08 by the assistant at the custodian's request, read against `main` at `ba4d4db`. A plan, not a
record: it decides nothing. Five choices in it are the custodian's (§3); each carries the drafter's recommendation.

## 1. Why, and what it closes

The reference couples Run admits to a live cell Observer (ADR-0039 §2) and shows all four refusals ADR-0039 §8 asks
for (`observer_liveness_couples_run_admits` in `mechanism/crates/topak-node/tests/e2e.rs`). But every heartbeat in
those tests is written by the test. **The watermark is asserted by code that never read the topic it vouches for**,
and the mechanism has no way for anything to read a round topic: the transport only writes
(`mechanism/crates/topak-transport/src/lib.rs`). So the coupling has been shown against an Observer that does not
exist.

A scripted cell Observer is an occupant with no model, in the shape of ADR-0036's (as
`mechanism/crates/topak-contain/src/bin/topak-demo-guest.rs` is for a Thinker), that reads its Thinker's round topic,
earns its watermark from what it read, sends heartbeats on a timer and issues findings by a fixed script. It
discharges or narrows these:

| Where | What is owed | What this plan does |
|---|---|---|
| `mechanism/GAPS-AND-ASSUMPTIONS.md` G12 | "No Observer or correlator judges anything" | Narrows it: a producer of findings and deny votes beyond tests. Judgment stays scripted |
| GAPS I27, *next* column | "A scripted cell Observer beside the rehearsal" | Discharges it |
| GAPS I8 | "`W(p)` as a topic read ACL is not realized" | Realizes it, if D1 is taken as recommended |
| ADR-0039 open obligations | Measured values for `T_obs` and `K` "once an Observer runs" | Produces the measurements. Setting the values stays the custodian's |
| ADR-0039 finding 3 | How Observer rounds are laid out against a Thinker's | Forces an answer (D3) |
| ADR-0037 §9, Reader facts | A scripted cell Observer that reads Reader facts and issues a finding | Builds the consumer; the Reader's producer is a later step (§7) |

## 2. Scope

**In:** a read path for round topics, checked against `W(p)`; the scripted Observer binary; its round layout; earned
heartbeats; scripted findings in both domains; wiring into `mechanism/scripts/dev-init.sh` and
`mechanism/scripts/smoke.py`; a measurement harness; traces replayed through the existing models; the GAPS entries,
the README, an ADR-0033 addendum and the diagram knock-on.

**Out**, each for the reason given:
- **Judgment by a model.** The script is deterministic. It shows that coupling works with a real reader, not how
  good detection is.
- **The correlator** (ADR-0038 §3). It reads a fact set across cells, a separate build.
- **The quarantine gate** (ADR-0039 finding 1). It is undecided.
- **What a Run finding does outside a workflow.** ADR-0007 says findings become denies, quarantines or evictions;
  today a finding only disables a workflow edge (I49 (a)). Giving it consequences needs a record.
- **Two cell Observers per cell** (ADR-0081, Proposed) and **the reading** (ADR-0080, Proposed). Both are only
  parameterized for here (the number of Observers per cell, and where the read path's lookup reads), not built.

## 3. Decisions for the custodian before the build

**D1. Where the Observer reads from.**
- **(a) A mechanism op** (recommended): a read request on the agent socket and the guest channel, answered from the
  transport and allowed only when the session's lease is on an `observer` seat in `W(p)` for the topic's principal
  `p`: the cell's Observer, or a correlator of the domain. It realizes I8, works with the in-memory transport (so
  `cargo test` and `dev-init.sh` exercise it), and is one path for rung 0 and rung 1.
- (b) The Observer reads Kafka directly. `W(p)` stays the transport's configuration, as today, nothing in the
  mechanism checks it, and the in-memory transport cannot be read from outside the process.

**D2. Whether a read is an admit.**
- **(a) No admit**, as `ToolList` is not (recommended). A read has no effect; the heartbeat that follows it is the
  admitted fact, and it is the one the coupling reads. Replicated state does not change, so the traces and the
  Lean replay should match unchanged (§5, step 7), which is a check that the read path stayed off `apply`.
- (b) An admitted, ordered read. Every read becomes auditable from the log, at the cost of a Paxos round per read and
  a new arm of `apply` that `spec/Mechanism.tla` and `mechanism/lean/Topak/CouplingModel.lean` must model first.

**D3. How the Observer's rounds are laid out** (ADR-0039 finding 3). One principal holds one live lease
(ADR-0031 §2), so an Observer cannot overlap its own rounds. Marks persist per seat (ADR-0039 R1), so a gap between
its rounds loses only heartbeat freshness: the Thinker's `Actuate` and `Report` are refused for `R3-observer-live`
until the next heartbeat.
- **(a) Long Observer rounds with renewals**, the next round seated by the bootstrap operator path as `dev-init.sh`
  does today, **and the gap accepted as a fail-closed stall and measured** (recommended).
- (b) Treat the gap as a defect and draft a record for overlapping Observer rounds. Larger, and premature before the
  measurements say how long the gap is.

**D4. What the script judges.** Deterministic rules from a script file. Recommended set:
- a match on a record's kind, a tool name or a payload key (for the tests and the smoke run);
- an injected finding at a given sequence number (for the refusal tests);
- later, a Reader fact over a threshold (§7).

A rule that fires acts by the domain's means: in **Build**, `Vote(deny)` on the artifact at the gate (cell Observers
are on the veto roster, ADR-0038 §6); in **Run**, the finding record `{"finding": {"topic": …}}` sent as a `Report`,
whose form is still PROVISIONAL (finding-record).

**D5. How the Observer is seated.**
- **Both** (recommended): at rung 1 through the launcher, with a `model.json` as the demo guest has, which is the
  shape ADR-0039 §8 names; and at rung 0 as a plain socket client, for `dev-init.sh` and the smoke run.
- Rung 1 only. Closer to the record, but the dev loop then needs the launcher for every run.

## 4. What exists to build on

- The heartbeat and finding schemas: `mechanism/crates/topak-core/src/observer.rs`.
- Marks, seals, `live(o)` and the cross-round grant condition: `state.rs` (I27).
- Seats with a `cell`: `SeatDecl` in `mechanism/crates/topak-core/src/rules.rs`; `dev-init.sh` already declares `o1`
  watching `a1`, `ro1` watching `r1`, and a correlator.
- Topic names are computable from the chain, domain, seat, epoch and round (`topic_name` in
  `mechanism/crates/topak-core/src/lift.rs`).
- The scripted Thinker, the guest channel and the launcher (`topak-contain`).
- The trace replays: `spec/mechanism-trace-run.sh` and `mechanism/lean/coupling-replay.sh`.

## 5. Steps

Each step ends with `cargo test --workspace --release` green.

1. **Read the records the code will cite**: ADR-0003 at its ACL clause [0003.3], ADR-0036 §3 (the occupant),
   ADR-0038 §1 and §2, ADR-0039 §1, §2 and §8. All four are already in `mechanism/corpus-pins.sha256`; any other
   record the code comes to cite must be pinned, or the drift test fails.
2. **Transport read.** A read from a topic starting at a sequence number, returning the records and whether the
   seal marker has been reached: for `Memory`, and for Kafka through `rskafka`'s fetch. Unit tests for `Memory`. Kafka has no
   test of its own today and is exercised by `dev-init.sh --kafka` and the smoke run; the read is exercised there too.
3. **The read op and topic discovery** (D1 (a), D2 (a)). Two requests: one returns the watched Thinker's current
   round topic and its sealed rounds with their final sequences (from replicated state); one reads a topic from a
   sequence number. Both are refused unless the session holds a live lease on an `observer` seat in `W(p)`.
   Refusal tests: a Thinker asking; an Observer of another cell; an expired lease; a cross-domain correlator. And
   one allowed: a correlator reading any cell in its domain.
4. **The occupant**, a new binary beside `topak-demo-guest` in `topak-contain`, with a script argument as the demo
   guest has. Its loop: find the watched topic; read from its watermark; apply the rules; set the watermark to the
   highest sequence it was actually given; heartbeat every `h` ms with `h < T_obs`; at a seal, read to the seal,
   heartbeat the seal's sequence and move to the next round. **Honest by construction**: a test asserts that no
   heartbeat carries a watermark above what the read op returned.
5. **Findings** (D4). Build: a promotion denied by the scripted Observer's own `Vote(deny)`. Run: a workflow edge
   disabled by its finding: the existing consumer, and the first producer that is not a test.
6. **Wiring and the four refusals again, with a real reader.** `dev-init.sh` starts one Observer per declared cell.
   A new e2e test and a `smoke.py` case show ADR-0039 §8's four refusals, each now caused by the Observer's
   behaviour and not by a hand-written heartbeat: **stale** (the Observer is killed), **backlog over `K`** (a script
   flag that delays reading), **no Observer lease** (it is never started), **round `r+1` while `r` is unread** (it
   stops before the seal). Plus one Build promotion that stalls for coverage until the Observer reads to the seal.
7. **The evidence chain.** Record traces with `TOPAK_TRACE_DIR` and replay them through `spec/Mechanism.tla` and the
   Lean coupling model. Under D2 (a) both should match with no model change. A mismatch means the read path touched
   `apply`, and is a finding.
8. **Measurement.** A harness records, per heartbeat and per admit: read latency, the lag from emit to read, the
   backlog `seq − mark` at each admit, the gap between Observer rounds (D3), and refusals by reason. It writes a
   dated results file under `mechanism/`. The numbers are evidence for ADR-0039's open obligation and are not the
   values: `floor/genesis-values.json` keeps its placeholders until the custodian sets them.
9. **Records and docs.**
   - GAPS: I8 (the read ACL realized), I27's *next* column, G12 narrowed, a new I50 for the read path and the
     occupant, with every PROVISIONAL tag the code carries.
   - `mechanism/README.md`: the run lines.
   - An ADR-0033 addendum (A21) with a REF manifest (the cutting-manifests and drafting-records skills).
   - Findings ledger rows for anything found on the way.
10. **The diagram knock-on.** `mechanism/GAPS-AND-ASSUMPTIONS.md` is read by 26 diagram sources and
    `mechanism/README.md` by 8 (`grep` over `diagrams/topak/src`), among them E1 (observer topology) and E2 (liveness
    coupling), which will need amending for G12 and I27. PIN_LINKS moves in the same PR, and a release follows.

Steps 2 and 3 are independent of D3 to D5 and can start as soon as D1 and D2 are settled.

## 6. What this will not show

- **Detection quality.** The script is honest and simple by construction.
- **Collusion.** The watermark is still the Observer's own assertion, and a colluding Observer still empties the `K`
  bound (ADR-0039 §5). This plan makes the honest case real; it does not touch the dishonest one.
- **Kafka at load.** One broker in `docker-compose.yml`; the read path's behaviour under partition and lag is
  measured at that scale only.
- **Liveness.** The stall from an Observer gap is measured, not proved to end (the Tier 1 item 1 of
  `derived/topak-liveness-2026.10.07.md`).

## 7. After this

1. **The Reader rehearsal** (ADR-0037 §9): the guest emits the conformance verdict and the distance as facts on the
   Thinker's topic, and the scripted Observer's third rule reads them. It needs a Persona declaring `topk_logprobs`;
   the only file that names it is `slm/serve/profile-host-rung0.json`.
2. **A correlator** on the same read path (ADR-0038 §3).
3. **Two Observers per cell**, if ADR-0081 is ratified: the count is a parameter from step 6 on.
