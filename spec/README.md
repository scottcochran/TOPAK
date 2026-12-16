# Specifications

TLA+ modules checked in TLC at small constants, each with the mutations that must fail and the reachability
witnesses that must be violated. **TLC's results are evidence, not proofs** (every checkpoint's §8); since G8 the
invariants of thirteen modules are also proved, under named hypotheses, by the proof modules below (ADR-0046), and
neither is a claim about the running reference. A module cited by digest
in an accepted record is frozen; a change is a successor module (`RulesFloorNV_rev5`, `Lease_A1`). Results files are
hand-assembled TLC output with a dated name and never change; the two generators regenerate one from a row list.
`tools/tla2tools.jar` is the checker, tracked for its digest, which results files print from 2026.09.30 on.

| Module | Record | Driver | Results | Cited by digest in |
|---|---|---|---|---|
| `RulesFloorBase.tla`, `RulesFloorNV.tla` | ADR-0026 §6 | `RulesFloorNV-run.sh` | `RulesFloorNV-results-2026.09.15.txt` | ADR-0026 |
| `RulesFloorNV_rev5.tla` | ADR-0026 R1; ADR-0024 rev 5 | `RulesFloorNV_rev5-run.sh` | `RulesFloorNV-rev5-results-2026.09.23.txt` | ADR-0026, ADR-0033 |
| `NonComposition.tla` | ADR-0013 §4 | `NonComposition-run.sh` | `NonComposition-results-2026.09.23.txt` | ADR-0013 |
| `Anchor.tla`, `BreakGlass.tla` | ADR-0029 §5 (two of the five bootstrap modules) | `bootstrap-run.sh` | `bootstrap-results-2026.09.23.txt` | ADR-0029 |
| `Lease.tla` | ADR-0031 §8 | `lease-run.sh` | `Lease-results-2026.09.23.txt`, `-25.txt` | ADR-0031 |
| `Lease_A1.tla` | ADR-0031 A1 | `Lease_A1-run.sh` | `Lease_A1-results-2026.09.28.txt` | ADR-0031 |
| `FloorComposition.tla`, `FloorRouting.tla` | ADR-0030 §9 | `floor-run.sh` | `FloorComposition-results-2026.09.24.txt` | ADR-0030, ADR-0033 |
| `Confinement.tla` | ADR-0034 §7, A1 | `confinement-run.sh`; `confinement-gen-results.sh` with a row list | `Confinement-results-2026.09.25.txt`, `-28.txt`, `-30.txt` | ADR-0034 |
| `Seats.tla` | ADR-0037 §9 | `seats-run.sh` | `Seats-results-2026.09.29.txt` | ADR-0037 |
| `Observers.tla` | ADR-0038 §8 | `observers-run.sh` | `Observers-results-2026.09.29.txt` | ADR-0038 |
| `Coupling.tla` | ADR-0039 §8 | `coupling-run.sh` | `Coupling-results-2026.09.29.txt` | ADR-0039 |
| `RunCoupling.tla` | ADR-0042 §8 | `runcoupling-run.sh` | `RunCoupling-results-2026.09.29.txt` | ADR-0042 |
| `RunSeats.tla` | ADR-0043 §8 | `runseats-run.sh` | `RunSeats-results-2026.09.29.txt` | ADR-0043 |
| `Emergency.tla` | ADR-0052 §9 (Proposed) | `emergency-run.sh`; `emergency-gen-results.sh` with a row list | `Emergency-results-2026.10.04.txt` | ADR-0052 |
| `BreakGlass_A1.tla` | ADR-0029 §5; ADR-0026 A2 (pending); ADR-0052 §9 (Proposed). Successor to `BreakGlass.tla` where it models X1 | `a1-run.sh` with `BreakGlass_A1-rows.txt` | `BreakGlass_A1-results-2026.10.05.txt` | none yet |
| `NonComposition_A1.tla` | ADR-0013 §4, A1 (pending); ADR-0052 §9 (Proposed). Successor to `NonComposition.tla` where it models X1 | `a1-run.sh` with `NonComposition_A1-rows.txt` | `NonComposition_A1-results-2026.10.05.txt` | none yet |
| `ToolList.tla` | ADR-0048 §8 (Proposed) | `toollist-run.sh`; `toollist-gen-results.sh` with a row list | `ToolList-results-2026.10.04.txt` | ADR-0048 |
| `Operators.tla` | ADR-0050 §10 (Proposed) | `operators-run.sh`; `operators-gen-results.sh` with a row list | `Operators-results-2026.10.04.txt` | ADR-0050 |
| `Correlator.tla` | ADR-0051 §10 (Proposed) | `correlator-run.sh`; `correlator-gen-results.sh` with a row list | `Correlator-results-2026.10.04.txt` | ADR-0051 |
| `Labels.tla` | ADR-0047 §11 (Proposed) | `labels-run.sh`; `labels-gen-results.sh` with a row list | `Labels-results-2026.10.03.txt`, `-2026.10.04.txt` | ADR-0047 |
| `Coupling_live.tla` | ADR-0039 §2; A12 (Theory of Operation §13); the liveness plan, Tier 1 item 1 (CR-37). Extends `Coupling.tla` without editing it: four leads-to properties, under fairness on the Observer's actions (A12), on the Thinker's `Admit` and on the grants, and two liveness mutations | `live-gen-results.sh` with `Coupling_live-rows.txt` | `Coupling_live-results-2026.10.07.txt` | none yet |
| `Emergency_live.tla` | ADR-0039 A2; ADR-0052 §9 (provisional, B34); the liveness plan, Tier 0. Extends `Emergency.tla` without editing it: the emergency call split into its admit and its refusal, two `ENABLED` invariants, two mutations | `live-gen-results.sh` with `Emergency_live-rows.txt` | `Emergency_live-results-2026.10.07.txt` | none yet |
| every module a `-deadlock` script checks, unmutated, at its results files' constants (`Operators` at two operators only) | the liveness plan's note on TLC's `-deadlock` flag ("Why it's worth the cost") | `deadlock-audit.sh` | `deadlock-audit-results-2026.10.07.txt`, `-2026.11.10.txt`, `-2026.11.20.txt`, `-2026.11.20-larger.txt`, `-2026.11.20-A1.txt` | none yet |
| `defects/*.tla`: the fourteen listings of `proof-certification.md` §8 as files, thirteen prover modules and the TLC model `BinderDefectTLC.tla` | ADR-0046 A2; ADR-0045 A3 (the prover's two unsound cases, Batch 37). The reproductions ADR-0046's ratification condition ran from the document, as files; reported upstream 2026.10.18 as tlaplus/tlapm#309 and #310 (ADR-0046 A3, ADR-0045 A4, Batch 39) | `defects/defects-run.sh`, from `spec/` | `defects/defects-results-2026.10.22.txt`; with `CaseOverlap`, `defects/defects-results-2026.12.15.txt` | none; §8's text is the record |
| `Workflow.tla` | ADR-0054 §12 (Proposed) | `workflow-run.sh`; `workflow-gen-results.sh` with `Workflow-rows.txt` | `Workflow-results-2026.10.08.txt` | ADR-0054 |
| `Workflow_A1.tla` | ADR-0054 §9 (Proposed), a draft the record does not yet carry. Successor to `Workflow.tla`: a fenced epoch fails the workflow, the property `FenceFailsWorkflow` (over `ENABLED Settle`), the mutation `M_FENCERUNS` (the frozen rule) and the witness `NeverFailedByFence`. Not yet proved | `workflow-run.sh`; `workflow-gen-results.sh` with `Workflow_A1-rows.txt`, both with `MODULE=Workflow_A1` | `Workflow_A1-results-2026.11.20.txt` | none yet |
| `Mesh.tla` | ADR-0055 §11 (Proposed) | `mesh-run.sh`; `mesh-gen-results.sh` with `Mesh-rows.txt` | `Mesh-results-2026.10.07.txt` | ADR-0055 |
| `Federation.tla` | ADR-0059 §9 (Proposed) | `live-gen-results.sh` with `Federation-rows.txt` | `Federation-results-2026.11.10.txt` | none yet |
| `Membership.tla` | ADR-0061 §7 (Proposed) | `live-gen-results.sh` with `Membership-rows.txt` | `Membership-results-2026.11.10.txt` | none yet |
| `Intent.tla` | ADR-0060 §7, ADR-0062 §11 (Proposed) | `live-gen-results.sh` with `Intent-rows.txt` | `Intent-results-2026.11.10.txt` | none yet |
| `Alone.tla` | ADR-0062 §11 (Proposed) | `live-gen-results.sh` with `Alone-rows.txt` | `Alone-results-2026.11.10.txt` | none yet |
| `Outstanding.tla` | ADR-0063 §8 (Proposed) | `live-gen-results.sh` with `Outstanding-rows.txt` | `Outstanding-results-2026.11.10.txt` | none yet |
| `PlaneClock.tla` | ADR-0064 §8, ADR-0062 §11 (Proposed) | `live-gen-results.sh` with `PlaneClock-rows.txt` | `PlaneClock-results-2026.11.10.txt` | none yet |
| `Peer.tla` | ADR-0065 §9 (Proposed) | `live-gen-results.sh` with `Peer-rows.txt` | `Peer-results-2026.11.10.txt` | none yet |
| `Release.tla` | ADR-0066 §7 (Proposed) | `live-gen-results.sh` with `Release-rows.txt` | `Release-results-2026.11.10.txt` | none yet |
| `FloorComposition.tla`, `Coupling.tla`, `RunCoupling.tla` | ADR-0046 §5 (the premise-table corrections) | `premise-corrections-results.sh` | `premise-corrections-results-2026.10.02.txt` | ADR-0046 |
| `Mechanism.tla` | ADR-0045 T-0045-28; ADR-0033 A5 | `mechanism-trace-run.sh` on traces the reference records; `mechanism-trace-results.sh` regenerates the file; `trace2tla.py` converts | `Mechanism-trace-results-2026.09.30.txt`, `-2026.10.01.txt`, `-2026.10.02.txt`, `-2026.10.02b.txt`, `-2026.10.05.txt` (labels, operators and the emergency seating, all Proposed; X1 retired) | Pinned, not frozen: the operational model moves with the code |
| `Paxos.tla` | ADR-0033 §2 (row P), §3 and finding 9; Theory of Operation §11.3. An operational model of the reference's replica (`topak-paxos`), one step per call of `handle` | `live-gen-results.sh` with `Paxos-rows.txt`; the larger runs with `Paxos-larger-rows.txt` and `Paxos-kept-rows.txt`, which are not in `modules.tsv` | `Paxos-results-2026.11.14.txt`; `Paxos-larger-results-2026.11.14.txt`. `Paxos-kept-rows.txt` has no results file yet | none yet. Pinned, not frozen: it moves with the code |
| `PaxosTrace.tla` | ADR-0033 finding 9; the stage-one replay `Mechanism.tla` is for the admit path, for the consensus log | `paxos-trace-run.sh` on traces the reference's simulation records; `paxos-trace-results.sh` regenerates the file; `paxos-trace2tla.py` converts | `Paxos-trace-results-2026.11.14.txt` | none yet |
| `DualCoupling.tla` | ADR-0081 §9 (Proposed). Coupling to every declared cell Observer, with two seats of which one may be a colluder; the mutation `M_ANYONE` is ADR-0039 §2 as accepted | `live-gen-results.sh` with `DualCoupling-rows.txt` | `DualCoupling-results-2026.12.02.txt` | none yet |
| `Planting.tla` | ADR-0080 §10 (Proposed). Planted records in a watcher's reading, the reading's numbers and map, settlement with a grace, and the fold `planted-past`; twelve properties and fourteen mutations | `live-gen-results.sh` with `Planting-rows.txt` | `Planting-results-2026.12.02.txt` | none yet |
| `NormFold.tla` | ADR-0086 §10 and ADR-0085 §9 (both Proposed). The fold that keeps a seat's flags, in the seat's grants, to a horizon, and the rule that reads them; sixteen properties and seventeen mutations, of which three are the illustration of 2026.12.13 and two are what ADR-0086 said before the module (a further record dropped, the horizon applied only at a grant) | `live-gen-results.sh` with `NormFold-rows.txt`; the runs at three records with `NormFold-larger-rows.txt`, which is not in `modules.tsv` | `NormFold-results-2026.12.15.txt`; `NormFold-larger-results-2026.12.15.txt`; the module before its correction: `NormFold-results-2026.12.14.txt`, `NormFold-larger-results-2026.12.14.txt` | none yet |
| `NormFoldNorms.tla` | ADR-0086 §2 and §10, ADR-0085 §8 (both Proposed). Extends `NormFold.tla` in the form of the gov-tla repository's `GovernmentNorms.tla`: four norms the mechanism does not impose, two on the seat and two on a watcher, the act each forbids, and every property run with the norm and without it, in eight settings | `live-gen-results.sh` with `NormFoldNorms-rows.txt` | `NormFoldNorms-results-2026.12.15.txt`; over the fold before its correction: `NormFoldNorms-results-2026.12.14.txt` | none yet |

**The consensus log (2026.11.14).** `Paxos.tla` is the message-level module Theory of Operation §11.3 puts over
`Voting`, and the one ADR-0033's finding 9 asks to model proposer retry. It is written from `replica.rs`, one
operator per function and in the same order of effects, so that `PaxosTrace.tla` can replay the reference's recorded
runs through the operators TLC checks. Its mutations: `M_IGNOREPROMISED` and `M_BELOWPROMISE` are the code's two;
`M_NOPERSIST` is a host that restarts a replica without its durable state (ADR-0033 §3); `M_REQUEUE` is the first
implementation's re-queue on step-down, which breaks `NoAmplification` (a value sits in no more fresh slots than it
was handed in, plus the forwards of it the network duplicated) and no safety property. Its results are two files,
both from `live-gen-results.sh` with the same defaults: `Paxos-rows.txt` (in `modules.tsv`; about seven minutes) and
`Paxos-larger-rows.txt` (`Safe` at two values, and with one value handed in twice), the second outside `modules.tsv`
because a row is millions of states. A third rows file, `Paxos-kept-rows.txt` (what `M_BELOWPROMISE` and `M_NOPERSIST`
keep at two values), has no results: its first row did not finish in two hours at one worker, so what those two
mutations keep is checked at one value only (`m-below-kept`, `m-nopersist-kept`), and at two values for
`M_IGNOREPROMISED` (`m-ignore-kept-2`). What every row bounds: three replicas, and one round in which replicas 1 and 3 may stand, so two leaders
at most. Not checked: a second round, five replicas, and, unmutated, a crash together with a second value. No proof module, and
`proof-sync.sh` says why: the safety argument is `Voting`'s, which is not written as a module. `paxos-trace-results.sh`
runs `topak-paxos`'s simulation with `TOPAK_TRACE_DIR` set and replays each recorded run: the unmutated code's runs
match the module event for event; a run of each mutation of the code (or of the simulated host) matches the module
under the same mutation up to the event at which the property that mutation breaks is violated, and does not match
the module under `Mut = "none"`. The host in those runs is the simulation's, not `topak-node`'s driver and WAL.

**Liveness (2026.10.07).** `Coupling_live.tla` and `Emergency_live.tla` extend frozen modules, as a proof module does,
and add what they cannot state: fairness, leads-to properties, and invariants over `ENABLED`. Under every `Mut` of
the module it extends, each one's `NextL` is that module's `Next`, and under its own mutations a restriction of it,
so the state graphs and the safety results carry over (the proof modules below prove it). `live-gen-results.sh
<Module> <rows> "<title>"` regenerates either results file from a row list: a row is `name mut spec kind property
expected [CONST=value ...] [states=N]`, `kind` being `INVARIANT`, `PROPERTY` (TLC's liveness checker) or `DEADLOCK`
(the deadlock check on); each section ends with its verdict and whether it is the expected one, and the driver exits
non-zero otherwise. It runs TLC on one worker with a fixed fingerprint function, so that a liveness counterexample
is the same on every run. TLC's deadlock check is not a liveness check: in both modules every state has a
successor, so it reports nothing even under the mutation that stalls the next round for good. `deadlock-audit.sh`
asks the converse question of every module a `-deadlock` script checks: at the constants its results files use
(`Operators` at two operators only; three are beyond TLC), unmutated, every state with no successor is at a bound the
module imposes, and 28 of its 48 lines have none. No stray deadlock was found. The 2026.11.20 runs add `Mesh`,
`Workflow` and `Paxos` (its three largest sets of constants, up to 4,414,419 states, in the `-larger` file), which the earlier runs did not cover, and the Paxos trace replay among the scripts that are
not model-checking runs; since then the audit's first step is TLC's own deadlock check rather than an invariant over
`ENABLED`, which is the same question at the cost of the module's own run. In `Workflow` a workflow can be left
running at its end: a finding, or the one fence, closes every edge into the sink, and `Settle` has no case for nothing
left to run, as `Mesh`'s has. The line's bound names that stall, which the module's header calls safe; ADR-0054 §9
fails a workflow when the epoch is fenced, where the module fails only the nodes running at the fence.
`Workflow_A1.tla` (2026.11.20, a draft) makes a fenced epoch a cause `Settle` fails the workflow for; its line in
`deadlock-audit-results-2026.11.20-A1.txt` has every terminal state at the fence with the workflow settled, and no
stall. A fence that failed the workflow in its own step was tried first and dropped: no grant could then be refused
after a fence, so `NeverRefusedAtGrant` held and `M_GRANTANYEPOCH` no longer broke `GrantUnderPromotion`. `Workflow_A1_proof.tla` proves it
(below): `Workflow_proof` over the new module, whose steps citing `Settle` needed no change, and `FenceFailsWorkflow`
from `FencedPromoted` (a fenced epoch was promoted), its `ENABLED` expanded in the one step that proves it, by
Isabelle. That step fails under `M_FENCERUNS` and without `FencedPromoted` (a scratch run, not an artefact). It
certifies, with that one obligation left to Isabelle. `proof-scan-results-2026.11.20.txt` scans it: no capture, the
renamed run the same, and 24 SMT queries with an opaque constant under a binder, 22 of them `Workflow_proof`'s and two
`NextFencedPromoted`'s (a frame step and its primed goal), none an `ENABLED`.

## TLAPS proofs

Thirteen modules also have deductive proofs, checked with the TLA+ Proof System (2026.10.02). Each proof module
extends a frozen module without editing it and proves the invariants that module states, for every value of its
constants that the named assumptions admit. A proof is bounded by its assumptions and the prover rather than by
constants, so it is a different kind of evidence from a TLC row. Mutations and reachability witnesses are
behaviours and stay with TLC; each proof module instead carries a lemma per mutation saying why it must fail. Where
a module has several mutations, each theorem takes as hypothesis only the mutations that break it, so the hypotheses
restate the "Breaks under" column of `theorem-premise-binding.md`, and a combined `SafeAlways` takes `Mut = "none"`.
ADR-0046 (Accepted 2026.10.02, Batch 25) declares the method, names the prover a trusted-base row (T-0045-31) and
cites every proof module and results file by digest; those are frozen from its ratification. The checkpoints' §8
describe the formal layer as TLC-checked until the next checkpoint is cut.

**Certified runs (2026.10.04).** `proof-cert.sh <Module>_proof > <Module>-proof-cert-results-<date>.txt` reruns a
proof module with Z3 replaced by `smt-checked` (cvc5 with proof production, each proof accepted by the ethos checker
the floor gates use before `unsat` is forwarded) and with Zenon's proofs checked by Isabelle, and accounts for every
obligation by the route that discharged it. Seventeen of the first twenty proof modules certify; `RulesFloorNV_rev5`,
`Confinement` and `Confinement_A1` do not, and their results files say why. The two added on 2026.10.05,
`BreakGlass_A1_proof` and `NonComposition_A1_proof`, certify (`-proof-cert-results-2026.10.05.txt`), which makes
nineteen of twenty-two. The two added on 2026.10.07, `Emergency_live_proof` and `Coupling_live_proof`, certify
(`Emergency_live-proof-cert-results-2026.10.07.txt`, `Coupling_live-proof-cert-results-2026.10.08.txt`), which makes
twenty-one of twenty-four; the first proves both its `ENABLED` invariants through Isabelle. Writing it found a defect in the prover's translation, and a review of the record a second: a term the prover does
not translate, an `ENABLED` or `\cdot` not expanded or a temporal formula, becomes a constant that drops any
variable bound around it, quantifiers being moved out of temporal bodies first; and every term it abstracts, and
every atom it hands LS4, is named by 20 bits of a hash it does not check, of a print that does not tell a bound
variable from a constant of its name, so that two terms can be one. Either way a false statement can prove and
certify, by the second through `PTL` too (`proof-certification.md` §8). `proof-scan.sh` says where to look for the
first in every proof module, checks every module for a collision of the hash by a run over renamed sources, and
reads every obligation as tlapm prints it for a capture (`proof-scan-results-2026.10.08.txt`); with a reading of
each step it lists, no proof module rests on either. §10 has the rules that avoid the first and a capture:
untranslated terms behind hidden definitions, and no definition expanded at an argument that names one of its bound
variables. Both are recorded against T-0045-31 (ADR-0046 A2, with ADR-0045 A3, ratified in Batch 37).

**A third case (2026.12.15).** Where two guards of a `CASE` hold, TLA+ makes the value a choice between their arms; this
build hands SMT the first true arm, and a false statement can prove and certify from that. `proof-scan.sh` looks for it
in its section 5: it lists each `CASE` whose guards it cannot see to be exclusive, three of 49 (in `Workflow`,
`Workflow_A1` and `Mesh`), and runs each proof module that reaches one again with the choice left open. No proof module
rests on the case (`proof-scan-results-2026.12.15b.txt`). §10 has the rule: no two guards of a `CASE` hold together.
ADR-0046 A4 and ADR-0045 A7, both pending, would record it. Upstream has fixed it in a later build, and has fixed
other soundness defects that are not yet read against the proofs here (§8). `smt-checked-selftest.sh` checks the
wrapper against a dishonest solver. **`proof-certification.md` is the method**: what is checked and by what, how the
wrapper binds a proof to its query, how to read and reproduce a results file, what stays trusted, and how to write
proofs that certify. `proof-method.md` §5a has the first assessment.

**The reproducers as files (2026.10.22).** `defects/` holds the thirteen modules §8 inlines, byte for byte: twelve
prover modules (`EnabledUnderBinder`, `TemporalUnderBinder`, `CdotUnderBinder`, `CombineUnderBinder`, `BoxNorm`,
`HiddenDef`, `HiddenBox`, `ConjBox`, `NameCollision`, `EnabledCollision`, `CaptureName`, `CapturePTL`) and the TLC
model `BinderDefectTLC`. *2026.12.15:* a fourteenth, `CaseOverlap`, is the third case, and extends only `TLAPS`. §8 says to put them in a copy of `spec/`; in `defects/` they are one level down from the
modules they extend (`Emergency_live`, `Emergency_live_proof`), so the prover needs the parent on its search path
and TLC needs to run from `spec/`. `defects/defects-run.sh > defects/defects-results-<date>.txt`, from `spec/`,
does the three steps ADR-0046's ratification condition names and compares each outcome with §8: `tlapm -I ..
--toolbox 0 0` on each prover module, reporting the backend that closed each lemma; `proof-cert.sh defects/<Module>`
on each, which must certify eleven and not `HiddenDef` or `HiddenBox`; and TLC on `defects/BinderDefectTLC.tla` for
each of the eight statements, which must be violated. By hand: `../tools/tlapm -I .. --toolbox 0 0 <Module>.tla`
from `defects/`; `./proof-cert.sh defects/<Module>` and `../tools/tlc -config <cfg> defects/BinderDefectTLC.tla`
from `spec/`. The results file prints every module's digest and the prover's, and exits non-zero if any outcome
differs from §8. These modules state what must not be true of a proof and are extended by nothing; `proof-sync.sh`
and `proof-scan.sh` do not look at them. The first two cases are reported upstream as tlaplus/tlapm#309 and #310
(2026.10.18), with reproducers in `scottcochran/TLAPS-issues`; ADR-0046 A3 (Batch 39) records the report.
The third was reported there by another user, as tlaplus/tlapm#304.

`tools/tlapm` wraps the prover, which `tools/install-tlaps.sh` installs beside it (not tracked). `proof-results.sh
<Module>_proof` checks one proof module and prints its results file, with the digest of every module in the EXTENDS
chain and of the prover binary; `$TLAPM` overrides the binary, and the proof cache is removed when it finishes.
**The prover is pinned in `tools/TLAPS-PIN`** (2026.10.03, G9 item 73): the commit and binary digest every results
file cites, measured by the checkpoint manifests where the binary cannot be. The wrapper refuses a binary that does
not match it unless `TLAPM_UNPINNED=1` is set, and `proof-sync.sh` reports a results file that cites another prover.
The `1.6.0-pre` release tag is rebuilt by its upstream: on 2026.10.03 both assets carried commit `bfa9468`, not the
`7824dab` the results cite, so a fresh install does not yield the pinned prover; the pin file records both.

| Proof module | Over | Record | Theorems | Assumptions | Results |
|---|---|---|---|---|---|
| `RulesFloorNV_rev5_proof.tla` | `RulesFloorNV_rev5.tla` | ADR-0026 R1, R2, R5, R7, R9; ADR-0024 rev 5 | `P1_Unanimity` to `P9_NoSoloGrant`, each under the entry it rests on; the module's three ASSUMEs as theorems | `Active ⊆ AllEntries` | `RulesFloorNV_rev5-proof-results-2026.10.02.txt` |
| `NonComposition_proof.tla` | `NonComposition.tla` | ADR-0013 §4 | `NC1`, `NC2` | none | `NonComposition-proof-results-2026.10.02.txt` |
| `Anchor_proof.tla` | `Anchor.tla` | ADR-0029 §5 | `FloorPreserved`, `EpochMonotone` | `Active ⊆ AllEntries`, `MaxEpoch ∈ Nat` | `Anchor-proof-results-2026.10.02.txt` |
| `BreakGlass_proof.tla` | `BreakGlass.tla` | ADR-0029 §5; ADR-0026 R7 | `BreakGlassNeverChangesAuthority` | `Active ⊆ AllEntries`, `"R7" ∈ Active` | `BreakGlass-proof-results-2026.10.02.txt` |
| `FloorRouting_proof.tla` | `FloorRouting.tla` | ADR-0030 §9 | `NoWideningWithoutIssuance`, `FloorNeverVacuous` | none | `FloorRouting-proof-results-2026.10.02.txt` |
| `FloorComposition_proof.tla` | `FloorComposition.tla` | ADR-0030 §1, §4, §5 | all five: `AdmitImpliesFloorPermit`, `FloorErrorIsDeny`, `BundleRefusalHonored`, `BundleCannotWriteFloorInputs`, `EnvelopeHolds` | none | `FloorComposition-proof-results-2026.10.02.txt` |
| `Seats_proof.tla` | `Seats.tla` | ADR-0037 §9 | `OnlyThinkersAuthor`, `OneSeatPerPrincipal` | none | `Seats-proof-results-2026.10.02.txt` |
| `Observers_proof.tla` | `Observers.tla` | ADR-0038 §8 | `DenyByAnyOf`, `ReachIsBounded` | none | `Observers-proof-results-2026.10.02.txt` |
| `RunSeats_proof.tla` | `RunSeats.tla` | ADR-0043 §8 | `OnlyThinkersActuate`, `ObserversConsultAndReport`, `NoNameCrossesDomains` | none | `RunSeats-proof-results-2026.10.02.txt` |
| `Coupling_proof.tla` | `Coupling.tla` | ADR-0039 §8 | `NoAdmitWithoutLiveObserver`, `UnreadBounded`, `CorrelatorNeverGates`, for every K, R and MaxRound | `K, R, MaxRound ∈ Nat` | `Coupling-proof-results-2026.10.02.txt` |
| `RunCoupling_proof.tla` | `RunCoupling.tla` | ADR-0042 §8; ADR-0041 §2 | all five, including the `ENABLED` invariant `ConsultNeverCoupled`, for every K, R and MaxRound | `K, R, MaxRound ∈ Nat` | `RunCoupling-proof-results-2026.10.02.txt` |
| `Emergency_proof.tla` | `Emergency.tla` | ADR-0052 §9 (Proposed) | all six: a roster quorum behind every emergency lease, one round, a person as holder, no admit by an exception, the Thinker still coupled, every activation recorded | none | `Emergency-proof-results-2026.10.04.txt` |
| `BreakGlass_A1_proof.tla` | `BreakGlass_A1.tla` | ADR-0029 §5; ADR-0026 A2 (pending) | `EmergencyNeverChangesAuthority`, under `Mut # "M_SCOPE"` and `Mut = "M_KIND" => "R7" \in Active` | none: unlike its predecessor's, it does not assume R7 is in force | `BreakGlass_A1-proof-results-2026.10.05.txt` |
| `NonComposition_A1_proof.tla` | `NonComposition_A1.tla` | ADR-0013 §4, A1 (pending) | `NC1`, `NC2`, under none of the three mutations | none | `NonComposition_A1-proof-results-2026.10.05.txt` |
| `Labels_proof.tla` | `Labels.tla` | ADR-0047 §11 (Proposed) | all ten, the floor's minimum (`NoReadThenSend`, `NoSteeredDestination`) among them, and the step property `ClearSetOnlyGrows`, for every `MaxSeq` | `MaxSeq ∈ Nat` | `Labels-proof-results-2026.10.04.txt` |
| `ToolList_proof.tla` | `ToolList.tla` | ADR-0048 §8 (Proposed) | all five: `ToolListIsExact`, `ToldMatchesDecided`, `ListFixedForRound`, `OpeningRecordFirst`, `OpenedListIsTold` | none | `ToolList-proof-results-2026.10.04.txt` |
| `Operators_proof.tla` | `Operators.tla` | ADR-0050 §10 (Proposed) | all thirteen, including the `ENABLED` invariant `DenyAlwaysAvailable`, for every set of operators and every round bound | none | `Operators-proof-results-2026.10.04.txt` |
| `Correlator_proof.tla` | `Correlator.tla` | ADR-0051 §10 (Proposed) | all eight, including the `ENABLED` invariant `LagNeverGates`, for every set of Thinkers, shared targets and correlators and every bound | none | `Correlator-proof-results-2026.10.04.txt` |
| `Lease_A1_proof.tla` | `Lease_A1.tla` | ADR-0031 §4, A1 | all four: `LeaseAuthorityMonotone`, `NoActionUnderFencedEpoch`, `Rung0NeverContained`, `RevokedStaysStopped` | none | `Lease_A1-proof-results-2026.10.02.txt` |
| `Confinement_proof.tla` | `Confinement.tla` | ADR-0034 §7, A1 | all four: `ContainedMeansConfined`, `NoSilentDowngrade`, `ContestedStopped`, `FreshAppraisal`, for every rung at once | `Declared ∈ 0..3` | `Confinement-proof-results-2026.10.02.txt` |
| `Emergency_live_proof.tla` | `Emergency_live.tla`, extending `Emergency_proof.tla` | ADR-0039 A2; ADR-0052 (provisional, B34) | the two `ENABLED` invariants `EmergencyNeverCoupled` and `EmergencyCallsWithoutObserver`, under `Mut \notin {"M_EMCOUPLE", "M_EMCOUPLE2"}`; `SpecL => Spec` under every `Mut`, and with it `Emergency_proof`'s six for `SpecL`, each under its own hypothesis, and `SafeAlwaysL` under `Mut \in {"none", "M_EMCOUPLE", "M_EMCOUPLE2"}`; for every round bound | none | `Emergency_live-proof-results-2026.10.07.txt` |
| `Coupling_live_proof.tla` | `Coupling_live.tla`, extending `Coupling_proof.tla` | ADR-0039 §2 | `SpecL => Spec` under every `Mut`, and with it `Coupling_proof`'s three for `SpecL`, each under its own hypothesis, and `SafeAlwaysL` under `Mut \in {"none", "M_HBLIVE", "M_HBCOUPLED"}`, for every K, R and MaxRound. Not the four leads-to properties: they are owed, and TLC checks them (`Coupling_live-results-2026.10.07.txt`) | `K, R, MaxRound ∈ Nat` (`Coupling_proof`'s, restated) | `Coupling_live-proof-results-2026.10.08.txt` |
| `Federation_proof.tla` | `Federation.tla` | ADR-0059 §9 (Proposed) | all five: `CharterNarrows`, `LeaseWithinChain`, `HavocPlaneBounded`, `BudgetConserved` (an honest subtree), `AnyPlaneFences` | `RootBudget, MaxEpoch ∈ Nat` | `Federation-proof-results-2026.11.10.txt`, `Federation-proof-cert-results-2026.11.10.txt` |
| `Membership_proof.tla` | `Membership.tla` | ADR-0061 §7 (Proposed) | `OneSuccessor`, as `StepInSchedule`, `StepAtFloor`, `StepByQuorum`, `AtMostOneSuccessor` | none | `Membership-proof-results-2026.11.10.txt`, `Membership-proof-cert-results-2026.11.10.txt` |
| `Intent_proof.tla` | `Intent.tla` | ADR-0060 §7, ADR-0062 §11 (Proposed) | all four: `EveryEffectHasAnIntent`, `EveryEffectHasALease`, `IntentNarrows`, `AutonomousAddsNothing` | `SeatingBudget, MaxCount ∈ Nat` | `Intent-proof-results-2026.11.10.txt`, `Intent-proof-cert-results-2026.11.10.txt` |
| `Alone_proof.tla` | `Alone.tla` | ADR-0062 §11 (Proposed) | `AlonePermitsNothing`, `ExpiryGrantsNothing`, and the `ENABLED` invariants `LocalNeverWaits` and `TerminalNeverWaits` | `MaxBeacon ∈ Nat` | `Alone-proof-results-2026.11.10.txt`, `Alone-proof-cert-results-2026.11.10.txt` |
| `Outstanding_proof.tla` | `Outstanding.tla` | ADR-0063 §8 (Proposed) | `EffectsAfterHonest`, `EffectsAfterPerGovernor`, `HavocPlaneBoundedInEffects`, `SealedIsSpent`, `CountExact`, with no clock in the module | `MaxCount ∈ Nat` | `Outstanding-proof-results-2026.11.10.txt`, `Outstanding-proof-cert-results-2026.11.10.txt` |
| `PlaneClock_proof.tla` | `PlaneClock.tla` | ADR-0064 §8, ADR-0062 §11 (Proposed) | `NoGrantPastExpiry` under the named `ClockPremise`, `EntryEndsAtExtent` by the governor's own clock, `NoStretchUnlessSlow` | the constants' types; `ClockPremise`, a premise about time, so a declared bound and not a safety theorem | `PlaneClock-proof-results-2026.11.10.txt`, `PlaneClock-proof-cert-results-2026.11.10.txt` |
| `Peer_proof.tla` | `Peer.tla` | ADR-0065 §9 (Proposed) | `PeerAddsNothing`, `NarrowsInReceived`, `ReceivedIsUntrusted`, `SendWithinTopics` | none | `Peer-proof-results-2026.11.10.txt`, `Peer-proof-cert-results-2026.11.10.txt` |
| `Release_proof.tla` | `Release.tla` | ADR-0066 §7 (Proposed) | `IrreversibleIsAPersons`, as four clauses, `ConflictIsAFinding`, `OrderedInContact`, and the `ENABLED` invariant `ReleaseNeverCoupled` | `MaxActs, MaxTick, FreshT ∈ Nat` | `Release-proof-results-2026.11.10.txt`, `Release-proof-cert-results-2026.11.10.txt` |
| `Workflow_proof.tla` | `Workflow.tla` | ADR-0054 §12 (Proposed) | all ten, each under the mutations that break it and no others. The proof needs no state constraint, so it covers what `Workflow-rows.txt`'s `M_REWRITE` remainder row checks only under `CapLog` | none | `Workflow-proof-results-2026.11.11.txt`, `Workflow-proof-cert-results-2026.11.11.txt` |
| `Workflow_A1_proof.tla` | `Workflow_A1.tla` | ADR-0054 §9, §12 (Proposed; A1 drafted, not yet in the record) | `Workflow_proof`'s ten, each under the mutations that break it and no others, and A1's `ENABLED` invariant `FenceFailsWorkflow` under `Mut # "M_FENCERUNS"`; `SafeAlways`, now eleven, under `Mut = "none"`. As for `Workflow_proof`, no state constraint | none | `Workflow_A1-proof-results-2026.11.20.txt`, `Workflow_A1-proof-cert-results-2026.11.20.txt` |
| `Mesh_proof.tla` | `Mesh.tla` | ADR-0055 §11 (Proposed) | all seven, each under the mutations that break it and no others, at the module's own mesh and budget `N = 6`, for every length of log. The proof needs no state constraint, so it covers what `Mesh-rows.txt`'s `M_ORCHFREE` and `M_TRACKER` remainder rows check only under `CapOnePast` | none | `Mesh-proof-results-2026.11.11.txt`, `Mesh-proof-cert-results-2026.11.11.txt` |
| `DualCoupling_proof.tla` | `DualCoupling.tla` | ADR-0081 §9 (Proposed) | all four, including the `ENABLED` invariant `CorrelatorNeverGates`, for every K, R and MaxRound, every set of declared seats and every honest subset. `CorrelatorNeverGates` is not proved under `M_ANYONE` or `M_FASTER`, where TLC has it hold at two seats | `K, R, MaxRound ∈ Nat`; `Honest ⊆ Declared` | `DualCoupling-proof-results-2026.12.02.txt`, `DualCoupling-proof-cert-results-2026.12.02.txt` |
| `Planting_proof.tla` | `Planting.tla` | ADR-0080 §10 (Proposed) | all twelve, including the `ENABLED` invariant `NothingHereGates`, for every K, R, G, MMiss and MaxPlants and every kind of the two watchers. `MapKeepsTheBound` is not proved under `M_COUNT`, nor `NothingHereGates` under `M_RAWMARK`, where TLC has each hold | `K, R, G, MMiss, MaxPlants ∈ Nat` | `Planting-proof-results-2026.12.02.txt`, `Planting-proof-cert-results-2026.12.02.txt` |
| `NormFold_proof.tla` | `NormFold.tla` | ADR-0086 §10, ADR-0085 §9 (Proposed) | all fifteen invariants and the action property `AFindingAdmittedStands`, each under the mutations that break it and no others, for every horizon and bound, at the module's own table | `MaxGrant ∈ Nat \ {0}`; `MaxRaise, MaxSkip, H ∈ Nat`; the module's load check on the horizon | `NormFold-proof-results-2026.12.15.txt`, `NormFold-proof-cert-results-2026.12.15.txt` |
| `NormFoldNorms_proof.tla` | `NormFoldNorms.tla` | ADR-0086 §2 and §10 (Proposed) | the refinement `NormSpec => Spec` whatever norms are in force and under every mutation; the nine invariants and two action properties, each norm a hypothesis where the property rests on it. `ATabooBreachBarsTheSeat` is proved under every mutation but four, which the module's rows do not run | as `NormFold_proof.tla` | `NormFoldNorms-proof-results-2026.12.15.txt`, `NormFoldNorms-proof-cert-results-2026.12.15.txt` |

**The command-chain overlay's eight modules** (2026.11.10, ADR-0059 to ADR-0066, Proposed) were written from the ratification conditions of those records and proposal §10 of `derived/topak-federated-c2-design-proposal-2026.11.10b.md`. Each is checked, proved and certified as a pair of results files above; `proof-scan-results-2026.11.10.txt` scans the eight proof modules and `deadlock-audit-results-2026.11.10.txt` audits their `-deadlock` runs. `OneSuccessor` is in `Membership.tla` where proposal §10 lists it under `Federation`, since it shares no state with the charter chain. Each module's header states what it found against its record, and the R1 row of each of ADR-0059 to ADR-0066 (2026.11.10) cites its modules and results files by digest and says how the record took the findings.

`Workflow_proof` and `Mesh_proof` (2026.11.11) discharge the "proofs" item of ADR-0054 §12 and ADR-0055 §11. Both certify, with no obligation left to Zenon or Isabelle; `proof-scan-results-2026.11.11.txt` scans the two modules, and each flipped hypothesis failed in the lemma of the property it guards (a scratch run, not an artefact). The modules are small and fixed, as their headers say: what is proved is these modules, not fan-out, joins or more than one decision point.

`NormFold_proof` and `NormFoldNorms_proof` (2026.12.15) discharge the proof ADR-0086 §10 owed. Both certify; `proof-scan-results-2026.12.15.txt` scans the two modules. `NormFoldNorms_proof` takes a norm as a hypothesis, as a mutation is taken, in the form of the gov-tla repository's `GovernmentNorms_proof.tla`. Each flipped hypothesis failed (a scratch run, not an artefact). The fold's `Absorb` was first written as a `CASE` two of whose guards could hold together, where TLA+ does not say which arm is meant; tlapm 7824dab took the first and certified the step, and the image's newer build refused it (ADR-0086, finding 12). Write the guards of a `CASE` so that no two can hold.

The thirteen of 2026.10.02 are cited by digest in ADR-0046, and frozen. **`proof-method.md`** records how they were written, the patterns they
share, the prover's habits, and a dated assessment of why they were cheap and where that stops.

### The modules in Lean 4

`lean/` (2026.10.05) re-encodes sixteen of the modules above as transition systems in Lean 4 and proves their
`*_proof.tla` theorems by induction on reachable states: `Seats`, `Observers`, `RunSeats`, `FloorRouting`,
`NonComposition`, `Anchor` and `BreakGlass`, with `RulesFloorBase`; `FloorComposition` (2026.10.06), which
`mechanism/lean/` proves the code's admit decision refines, step for step; `Seats`, which a model of
`State::apply`'s seat and lease arms in `mechanism/lean/` is proved to refine at the module's constants, with the
reference's recorded traces replayed through that model; `Coupling`, whose `UnreadBounded` is proved of a second
model of `apply` on the first, directly and not by refinement; and the parameterized ones, `Coupling` for
every K, R and MaxRound, `Lease_A1` for every epoch and fence bound, `RulesFloorNV_rev5` with its cardinalities
computed, and `Confinement` and `Confinement_A1` as one encoding under a flag, for every rung; and `Emergency`
with `Emergency_live` as one encoding (2026.10.06), for every `MaxRound`, with the unobserved emergency call that
`Emergency_proof` dropped proved of the frozen module's `Next`. `RulesFloorNV_rev5`, `Confinement` and
`Confinement_A1` are the modules the certified TLAPS run does not certify (`proof-certification.md`); in Lean every step of
them is kernel-checked, and the arithmetic the TLAPS proofs hand to SMT is `omega`. What this adds to the TLAPS proofs is the
temporal step: proof-method.md §5a counts 74 LS4 obligations, "holds initially, every step keeps it, so it
holds always", that the certified run checks with nothing; in Lean that step is an induction the kernel checks.
What it costs is a new premise, that the Lean encoding is the TLA+ module; a Lean theorem is of the encoding,
not of the frozen text, and the newest `lean/TopakSpec-results-<date>.txt` binds each encoding to the digest of the
module it transcribes. ADR-0053 (Batch 36) declares the method and makes the Lean kernel trusted-base row
T-0045-37, pinned in `tools/LEAN-PIN`. Every results file ends with a kernel replay (`tools/lean-report.sh`), because
`#print axioms` alone misses a declaration added past the kernel (`proof-method.md` §5b). `lean/README.md` has the
theorem table, the encoding conventions, and a mutation check; `lean/results.sh` regenerates the results file, byte
for byte; `tools/lean-sync.sh` is this package's `proof-sync.sh`, and covers `mechanism/lean/` and `floor/lean/` too.
Three encodings, `Seats`, `FloorComposition` and `Emergency` (with `Emergency_live`, at `MaxRound = 2`), are also
checked rather than only read: `lean/graph-check.sh` (`Seats`, `FloorComposition`) and `lean/graph-check-emergency.sh`
(`Emergency`, `Emergency_live`) have TLC dump each module's whole state graph under every `Mut` (`Emergency_live` under
`none` and its own two) and check, through a mirror proved equal to the encoding, that the two reach the same states
by the same steps with the same property values (ADR-0053 R6). Each writes its own results series,
`lean/GraphCheck-results-<date>.txt` and `lean/GraphCheckEmergency-results-<date>.txt`.

## Practice

What the modules, the runs and the proofs are expected to do, in the order a property passes through them. The
first item is what made the proofs cheap (`proof-method.md` §5); the rest are the checks, from the cheapest to the
most expensive, each with the kind of evidence it gives.

1. **Write the specification so its properties are local.** State a property as a flag the violating action would
   set, or as an append-only set of records the property quantifies over; put every mechanism check as a guard on
   the action that needs it. Keep domains finite and literal (two principals, three seats, kinds as record
   literals). Give each module one `Mut` switch, one guard per mutation, and a `Never…` witness for every claim that
   something is reachable. Carry a type invariant. Keep actions shallow: a guard, one `EXCEPT`, `UNCHANGED` for the
   rest. Leave constants unconstrained in the module and bound them in the run script. State no liveness unless the
   record claims it, and then write its fairness as conditions on actions, each named for whose obligation it is,
   with a row that drops each one: `Coupling_live.tla` does so for ADR-0039 §2's claim that the stall ends
   (2026.10.07). A liveness property also needs a variant and a WF1-shaped proof; for `Coupling_live` it is owed.
2. **Model-check at small constants** (every `*-run.sh`): every mutation fails its property, every witness is
   violated, `Safe` holds. This is non-vacuity and discrimination (ADR-0026 §6). The results file is dated, prints
   the jar's digest, and is regenerated by a generator script where one exists; it is never edited.
3. **Model-check separately at practical constants**: the same scripts with the values the records name as
   placeholders (ADR-0039 §1's table: `K = 8`, `R = 64`; three rounds; two epochs), into a results file suffixed
   `-medium`. A row that does not finish is recorded as such, with the time allowed. Not yet done for any module;
   the small-constant rows are the only exhaustive evidence so far.
4. **Simulate at large bounds, as time allows** (`simulate-run.sh`): TLC in `-simulate` mode, random behaviours to
   a depth, at constants exhaustive checking cannot reach. "No error sampled" is not a check and is never cited as
   one; the results file says `simulate` in its header with the depth, trace count and seed.
5. **Validate the reference's traces** (`Mechanism.tla`, `mechanism-trace-run.sh`): every recorded behaviour of the
   running code replayed through an operational model of `apply`, step for step. Drift detection, not a refinement
   (ADR-0045 T-0045-28). Since 2026.11.14 the consensus log has the same (`PaxosTrace.tla`, `paxos-trace-run.sh`),
   over the replicas of a simulated run.
6. **Prove the invariants** (`*_proof.tla`, `proof-results.sh`): each under the mutations that break it and the
   module's named assumptions, for every constant those admit. `proof-method.md` is the method; ADR-0046
   is the declaration. A proof replaces no mutation row: the existential claims stay with TLC.
7. **Keep the proofs in step** (`proof-sync.sh`): a proof results file names the digest of every module in the
   proof's EXTENDS chain as proved; the script compares them with the tree and lists base modules without a proof.
   A frozen module changes only as a successor module, and a successor gets its proof in the same commit. Proofs
   are not merged into the modules they prove: a base module is frozen by digest, TLC runs it without the prover's
   library, and the proof carries hypotheses the module must not (`proof-method.md` §7).
8. **Regenerate, never hand-edit.** Every results file comes from a script with the digests it prints; a hand
   edit is the one change a results file never takes.

**`theorem-premise-binding.md`** is the table ADR-0045 §3 owes: for every property above, the trusted-base rows,
degeneracy parameters and declared gaps it rests on, with the reference's inventory computed in its last column. **`theorem-premise-binding.json`** is the same table as a Boolean matrix with the parameter and gap
premises as columns; `inventory.py` evaluates a declaration against either, and `inventory.py --check` keeps the two in
step. Since 2026.10.06 `inventory.py` also evaluates **derived premises**, a named OR of premise sets, so that a theorem
proved twice is voided only when both routes are lost (ADR-0053 R7). The binding has carried them since ADR-0053's
ratification (Batch 36), which merged `theorem-premise-binding-ADR-0053.json` into it; `premise-routes.sh` shows what
they change for five declarations (`premise-routes-results-2026.10.06b.txt`; the 2026.10.06 file is the run before
the merge; `-2026.10.08.txt` is the same run, with the same verdicts, against `lean/GraphCheck-results-2026.10.07.txt`,
which names no `Emergency` file, since `Emergency`'s graph check has its own series; it also names `ADR-0045.md` at
the digest its A3 and E1 gave it as drafted, and `-2026.10.08b.txt` is the same again at their ratification in Batch
37).

**`specification-graph.json`** is the specification graph ADR-0057 proposes (Proposed): the records' clauses, the
modules, proof modules and Lean encodings, the floor and its stages, and the reference's crates as nodes, with typed
and pinned edges between them, ADR-0053's derived premises re-expressed over the edges' premises, and T-0045-28 as a
derived premise of every theorem. `specification-graph.py build` builds it from the tree and the results files above
and keeps an edge's pins until `--repin` names it, which is the review. `specification-graph.py check` reports the
stale edges, the clauses no model reads, the guarantees stated twice, and the four lists (`corpus-pins.sha256`, the
binding's `check` columns, `manifests/index.tsv`, the sync scripts) read against the graph. It also computes, through
`inventory.py`, the inventory at every grade, and compares it at grade *trusted* with `inventory.py`'s and with
`premise-routes.sh`'s (`specification-graph-results-2026.11.07.txt`; `-2026.11.17.txt`, after Batch 40 and the ten modules added since). `clauses.py` splits a record into the clauses
that are pinned (ADR-0057 §7).

Every `*-run.sh` and `simulate-run.sh` finds the jar at `../tools/tla2tools.jar` or `$TLA_JAR`; from `spec/` no
export is needed. TLC writes its metadata under `/tmp/tlc_<name>`.
