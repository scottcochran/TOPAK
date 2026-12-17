# TOPAK — Genesis Checkpoint G13

**2026.12.16** · genesis custodian: Scott, (1, 0) · supersedes G12 (`8a75e5240fed6db3`) as the state of record · narrative: revision 16 of the Theory of Operation (`narrative/theory-of-operation.md`, `be45a29d5bafe48f`, cut from G12, tag `ToO-rev16`) stands, **not revised at G13**, and is behind this checkpoint on four batches, the reference's read path and scripted Observer, the findings ledger, the prover's third unsound case and seven Proposed records; where it and this checkpoint disagree, this document wins (§7, item 123)

**What G13 is.** The state of record, as G12 was: what each record says, what was ratified and by whom, what is owed,
and what is open. It is the first checkpoint that **measures the findings ledger** and carries its counts as debt
(ADR-0078, ADR-0029 A5), and the first at which **an Observer in the reference reads what it watches**.

**What changed at G13.** Four batches were ratified, **40 to 43**. Two records are newly in force, **ADR-0078** (the
findings ledger) and **ADR-0079** (how a disposition is made), both about this repository and neither about a
deployment. The other ratified texts are five addenda that measure the reference (ADR-0033 A19 to A23), a condition
recorded as met (ADR-0037 A7) and a line in the debt ledger (ADR-0029 A5). **No rule of the archetype changed.** Nine
records were drafted since G12, **ADR-0078 to ADR-0086**; the seven that remain Proposed are planted records, two
Observers of three lineages, a workflow editor, a lease console, and three records on norms. **Twenty-eight amendments
are pending**, up from sixteen. Twenty-six depend on a Proposed record.

**The prover has a third known unsound case**, and it is in no record in force. A `CASE` with two true guards is read
as if its arms had an order. One proof in this corpus rested on it, under a Proposed record, and certified; it is
corrected. ADR-0046 A4 and ADR-0045 A7 record the case and are **pending, deferred by the custodian to an expert
review** (item 127). **The pin has not moved**: it is still `7824dab`, with all three cases.

**The proofs grew, and none of the growth is in force.** There are **39 proof modules, 18,015 obligations, every one
proved, 36 certified**, where G12 had 34, 13,622 and 31. The five new modules are cited by no record in force.

**The reference moved, and is measured at this cut** (`SHA256SUMS-REF-2026.12.16`, ADR-0033 A23, ratified). A cell
Observer reads its cell's rounds through the mechanism, its reading earns the coverage that lets a Thinker act, and
its findings refuse. It judges by fixed rules and not with a model. The consensus log has a model that TLC checks and
that the simulation's runs replay through. **No liveness is proved**, and **no real principal is `Contained`**, as at
G12. The bootstrap trigger is still unmet, and remains optional.

---

## 1. Ratification record

All by the genesis custodian under ADR-0029 §2.

| Batch | Date | Contents | Notes |
|---|---|---|---|
| **40 · The reference at G12, and the consensus log** | 2026.11.17 | **ADR-0033 A19, A20** | A19 measures the reference as it stood at G12; A20 measures it with `spec/Paxos.tla` and its trace replay (`36269bc`). Finding 9 of ADR-0033 §7 is closed, the custodian's decision. No criterion attaches. The suite was run at both commits, 155 and 159 tests, none failing |
| **41 · The read path and the Reader's facts** | 2026.12.14 | **ADR-0033 A21, A22**; **ADR-0037 A7**, A22's dependent entry | A read of a round topic through the mechanism, and a scripted cell Observer (`c60e431`); the Reader's facts and their consumer (`1f32ea6`). ADR-0037 §9's Reader-facts step is met, by the custodian's reading. No criterion attaches. A21 stands with its sentence that the pin file's moves between `36269bc` and `c60e431` were not re-read. 177 and 185 tests, none failing |
| **42 · Findings** | 2026.12.14 | **ADR-0078** at R11; **ADR-0079** at R5; **ADR-0029 A5**, dependent on 0078 | One living ledger of findings, dispositions made by the custodian at a presentation, and a line in §4 of every checkpoint. No criterion attaches to any of the three, the custodian's decision; the drafter had read C2 on both records, and C3 on A5 under one reading of ADR-0029 A2.1. Each record carries named residuals (§1.2) |
| **43 · The reference for this cut** | 2026.12.16 | **ADR-0033 A23**, alone | The Run tool host bounds a call, and the reference runs in containers with a crash and a partition (`72fbdda`). No criterion attaches. A23 stands with its statement of what no test covers (item 130). 189 tests, none failing |

**Put to the custodian and not ratified:** ADR-0046 A4 and ADR-0045 A7, in Batch 43. The custodian did not confirm the
reading A4's condition asks for, and on 2026.12.16 deferred both to a later expert review. The drafts stand as they
are. **Withdrawn:** none since G12.

### 1.1 Record status at G13

| Status | Count | Records |
|---|---|---|
| Accepted (genesis) | 20 | G12's eighteen (0001, 0002, 0004, 0007, 0010, 0012, 0016, 0017, 0018 (in part), 0019, 0020, 0022 (in part: §6 is Proposed), 0024, 0025, 0026, 0027, 0032, 0033), and **0078, 0079** |
| Accepted (genesis) · confirmation required | 27 | As at G12 |
| Accepted (genesis) · provisional (confirmation required) | 2 | 0050, 0052 |
| Proposed | **34** | 0035, 0036, 0051, 0054 to 0077, and **0080 to 0086**; and ADR-0022 §6 |
| Superseded | 1 | 0008, by 0038 |
| Tombstone | 1 | 0011 |
| Reserved, no file | 1 | 0014 |

85 record files, numbered to 0086; nine added since G12. 0014 is the only reserved number.

**How the counts are read.** As at G12: from each record's status line and status note together. 20 + 27 + 2
accepted, 34 Proposed, 1 superseded and 1 tombstone make the 85 files.

**Twenty-eight amendments are pending**, up from sixteen. Fifteen of G12's sixteen are still pending; the sixteenth,
ADR-0033 A19, was ratified. **Thirteen are new.**

| Waits on | Count | Amendments |
|---|---|---|
| ADR-0054 (A16 also on ADR-0055) | 12 | ADR-0015 A1, ADR-0024 A4, ADR-0031 A4, ADR-0033 A16 and A17, ADR-0037 A5, ADR-0039 A3, ADR-0040 A2, ADR-0041 A4, ADR-0042 A3, ADR-0043 A3, ADR-0047 A1 |
| ADR-0057 | 3 | ADR-0033 A18, ADR-0045 A5, ADR-0053 A1 |
| **ADR-0080** | 5 | ADR-0003 A4, ADR-0038 A1, ADR-0039 A4, ADR-0043 A4, ADR-0045 A6 |
| **ADR-0081** | 6 | ADR-0016 A3, ADR-0017 A1, ADR-0024 A5, ADR-0037 A6, ADR-0038 A2, ADR-0039 A5 |
| **An expert review** | 2 | ADR-0046 A4; ADR-0045 A7, dependent on it |

**Proposed records revised since G12.** ADR-0035 R9 and R10, ADR-0051 R4 and R5, ADR-0054 R8 and ADR-0055 R4 (notes
that follow ADR-0080 and ADR-0081); ADR-0069 R4 to R8; ADR-0077 R1 and R2 (the custodian's answers to its three
questions, and the checks built); and the new records' own: ADR-0080 R6, ADR-0081 R4, ADR-0082 R4, ADR-0083 R2,
ADR-0085 R4, ADR-0086 R5. Every revision is the assistant's, and none was reviewed by another reader.

### 1.2 What is ratified in part, or with a scoped marking

- **ADR-0078 carries two residuals**: the findings in later documents that its rule Z-6 leaves out, and a reader who
  is not the drafter.
- **ADR-0079 carries two residuals**: a rendering by someone else, on another machine, to the same bytes; and a reader
  who is not the drafter.
- **The dispositions written before 2026.12.14** were made under rules not yet in force, and stand (ADR-0078 §6 D-1).
- **The five addenda are measurements.** None changes decision text or sets a value, and the workflow build in the
  measured tree still takes force only with ADR-0054 and ADR-0055.
- **ADR-0050 and ADR-0052 are provisional**, as at G12. Their exits, items 88 and 92, are unchanged.
- **Every text ratified since G12 is the drafter's**, the assistant's at the custodian's direction. Each ratification
  row says it was not reviewed by a reader other than the drafter.

**Decided for the reference, not in a record.** As at G12, and: eleven choices for the scripted Observer and the
Reader's facts (D1 to D5 and D1 to D6 of the two plans under `derived/`, 2026.12.08 and 2026.12.09), which the
custodian made and `mechanism/` I50 and I51 carry.

---

## 2. The floors as ratified

### 2.1 The rules floor

**As at G12.** `RulesFloorBase.tla` still carries `bgScope` and a bound of two (§7, item 90). The ADR-0026 §6 rerun
is still owed.

### 2.2 The policy floor

**As at G12.** No file under `floor/` or `policies/` changed. The entries in force are the `emergency` stage,
`floor/proposed/emergency-floor.cedar` (`15c941b9a56a09f7`), 28 policies, 107 cases, genesis-provisional (ADR-0030
A3). The reference links the `workflow` stage (`10ea6818af9b4efe`), Proposed with ADR-0054, at the custodian's
direction (item 102). ADR-0080 owes four bounds beside the floor's values, and ADR-0081 a rerun of the floor gates.
Neither is done.

### 2.3 Confinement

**As at G12 in the records**: rung 1 real, rung 3 SIMULATED, rung 2 a seam. **The Run tool host now bounds a call's
memory, table, connections and wall clock**, where at G12 fuel bounded its CPU and each network call had a timeout
(ADR-0033 A23). The launcher's own limits are as at G12 (item 119).

**A second rung-1 run of the trained Persona**, with a Reader beside it that reports how far the model's output lies
from a fingerprint (`slm/occupant-reader-results-2026.12.09.txt`, `c0098cd67b4b81bd`, cited by ADR-0037 B41). Three
arms of three rounds, on DEV rules: the honest arm promoted all three, and a noised substitute and a non-conforming
sampler were denied all three by the scripted Observer. The threshold, 0.05, is a placeholder that a smaller
substitution passes, and a guest that misreports its own distance is not covered. `contained` is still false.

### 2.4 The LTRO

ADR-0035 is still Proposed, with two notes (R9, R10) that take effect with ADR-0080 and ADR-0081.

### 2.5 Run

**As at G12 in the records.** At the reference, each of ADR-0039 §8's four refusals is now caused by what a running
Observer does, and a Build promotion waits for the Observer to read to the seal (ADR-0033 A21). At G12 a test wrote
the heartbeats itself. `T_obs` and `K` were measured and not set (item 47).

### 2.6 The trusted base

**In force, thirty-seven rows**, as at G12. ADR-0045 changed only by pending entries: A6 (with ADR-0080, two rows) and
A7 (with ADR-0046 A4).

**T-0045-31, the prover.** The pin, `tools/TLAPS-PIN`, still names `7824dab`, and now carries the binary's full digest
(`e150fb79…371e93`), which G12 said was owed. The build has the two cases ADR-0046 A2 names and the third that A4
would name. Upstream, `tlaplus/tlapm` #304 (the third case) and #309 (the first) are closed and #310 (the second) is
open, read 2026.12.16. The custodian has answered that the prover moves to `ff40755` (ADR-0077 ⟨Q1⟩), and §5's
reruns come before it.

**Two pin files are new.** `tools/OPA-PIN` (`322ea524d74f3f69`): OPA v1.11.1, the newest release found to rebuild the
tracked bundle byte for byte. `tools/TLA-KIT-PIN` (`4ace3f8f7ed0b0ae`): the image, tla-kit v0.4.0, in which CI runs
the TLA+ checks; it rests on ADR-0077, Proposed.

**Rows proposed and not in ADR-0045:** as at G12, and A6's two, the planted-record suite and the canonicalizer.

### 2.7 Bundle signing, 2.8 the proof-carrying gate

Unchanged since G7.

### 2.9 The proofs

**Thirty-nine proof modules**, up from thirty-four: `Planting` (ADR-0080), `DualCoupling` (ADR-0081), `NormFold` and
`NormFoldNorms` (ADR-0085 and ADR-0086), and `Workflow_A1`, a successor to `Workflow` that ADR-0054 does not yet carry
(item 131). **18,015 obligations, every one proved**; G12's thirty-four still sum to 13,622. **Thirty-six certify**,
each with its LS4 steps uncertified. The three that did not at G11 and G12 still do not: `Confinement`,
`Confinement_A1` and `RulesFloorNV_rev5`. `spec/proof-sync.sh` exits 0.

**One scan covers all thirty-nine** (`proof-scan-results-2026.12.15b.txt`, `91282ae89226f5a2`; `proof-scan.sh`,
`9ab9e2019300ee40`). It finds no capture, and no renamed run differs. **A new section looks for the third case**: of 49
`CASE` expressions it cannot show three to have exclusive guards, the reason a route is void in `Workflow`,
`Workflow_A1` and `Mesh`. Their proofs prove every obligation again (1,136, 1,169 and 1,470) with the choice of arm
left open. **No check detects the first case**, as at G12 (item 104).

**The proofs are rerun in CI under the newer build.** On 2026.12.16, at `46330e3`, the `proofs` job ran all
thirty-nine in the tla-kit image, whose prover is `ff40755`, and each outcome was the committed one (run 49681527116).
That corroborates the results. It is not the pinned prover, and it certifies nothing.

**The Lean route is unchanged.** Nothing under `spec/lean/`, `floor/lean/` or `mechanism/lean/` changed. Proved
modules without a Lean encoding went from nineteen to twenty-four (item 107).

---

## 3. Verified artifacts

G12's artifacts keep their digests, except the living files §9 lists. New since G12:

| Artifact | SHA-256 (16) | Records | Result |
|---|---|---|---|
| **`spec/Paxos.tla`**, the consensus log at the message level | `ac26b35f368beeb8`; TLC `1c6836ebfc796ebc`; larger `25a6f24b421879b1` | **ADR-0033 A20** | 27 of 27 rows and 2 of 2 larger rows as expected, at three replicas and one round. Not proved; `proof-sync.sh` says why |
| **`spec/PaxosTrace.tla`** | `63a086605dca3cad`; results `f1820d1500efde33` | **ADR-0033 A20** | 8 recorded runs of the simulation, 3,302 events: the 4 unmutated match, and the 4 mutated do as expected |
| **Trace validation of the admit path** | `Mechanism-trace-results-2026.12.08.txt` (`06129fa3764ee0c5`); `-2026.12.09` (`314138d75091641b`) | **ADR-0033 A21, A22** | At 12.08, 89 of 92 traces match. At 12.09, **96 of 100**. Three load a workflow, which `Mechanism.tla` does not model; the fourth is a refusal it does not model (item 130) |
| **The reference**, four manifests | `SHA256SUMS-REF-2026.11.16b` (`c311b84789afa8cc`, 116 entries); `-2026.12.08` (`2dde24925be51e7d`, 125); `-2026.12.09` (`5f906adace6081ab`, 125); `-2026.12.16` (`a8d260ee9ebdaa3f`, 129) | **ADR-0033 A20 to A23** | 189 tests, none failing, at `72fbdda`. The Rego tests, 38 of 38, were last run 2026.12.04, and `policies/` has not changed since |
| **Observer measurements** | `observer-measure-memory-results-2026.12.08.txt`, `observer-measure-kafka-results-2026.12.08.txt`, under `mechanism/` | **ADR-0033 A21** | An admit to the heartbeat that covers it, p99 at most 0.35 s; a Thinker refused about 4.5 s after its Observer's last heartbeat; exactly `K` admits after the Observer stops. Debug builds, one host |
| **The findings ledger and its tools** | `findings/ledger.tsv` (`7182490031c86440`); `findings-lint.py` (`505b04dab784659b`); `findings-seed.py` (`26a54cb1ac3fb5aa`); `findings-rows.py` (`5e7dddeff5c13010`); `findings-present.py` (`713bb1236263c7f3`) | **ADR-0078, ADR-0079** | 1,047 rows, no lint failure; nine passes applied. Counts in §7 |
| **`spec/Planting.tla`** | module `203bd0f669bb51b8`; TLC `43b70c2b95d935da`; certified `6a0321b12a587db3` | ADR-0080 (Proposed) | 183 of 183 rows as expected; 829 obligations, certified |
| **`spec/DualCoupling.tla`** | `3b51275979b6134b`; `7729cc8ec0916745`; `0c26a56e2b43b645` | ADR-0081 (Proposed) | 30 of 30; 424, certified |
| **`spec/NormFold.tla`** | `83f00af1f1b5eac1`; `46e9708627873083`; larger `75d02fd4cb7089db`; `f2176c2d0bfbcb79` | ADR-0085, ADR-0086 (Proposed) | 76 of 76, and 2 of 2 larger; 1,283, certified |
| **`spec/NormFoldNorms.tla`** | `69944641bb43bcb4`; `ed73306490c9e46f`; `561cfc5d84964b57` | ADR-0085, ADR-0086 (Proposed) | 135 of 135; 688, certified. Every property run with and without each of four norms the mechanism does not impose |
| **`spec/Workflow_A1.tla`** | `a2718d6b4044c849`; `d54cf0560e0f136d`; `88e96ffcaccfd6c8` | none; ADR-0054 §9 (Proposed) would carry it | 36 rows; 1,169, certified. A fenced epoch fails a workflow in every state |
| **The dropped hypotheses** | `proof-drop.py` (`d51aa677e00d232c`); results `77a0750520167716` | ADR-0080, ADR-0081 | Each of 32 mutation hypotheses is needed: without it the prover fails the lemma |
| **The deadlock audits** | `-2026.11.20` (`b6934ab26ce1ca0c`); `-A1` (`d99738f76fac2133`); `-larger` (`e8c07c1ef31619fc`) | none | `Mesh`, `Workflow`, `Paxos` and `Workflow_A1`: no stray deadlock at the constants run |
| **The defect record** | `defects-run.sh` (`3fb3d21fefddfbec`); `defects-results-2026.12.15.txt` (`12475f95c9915b1c`); `CaseOverlap.tla` (`a7a957e322235f44`) | ADR-0046 A4 (pending) | Every outcome as `proof-certification.md` §8 says: all three cases reproduce under `7824dab` |
| **The specification graph** | `specification-graph.json` (`d195b2348280249e`); results `-2026.11.17` (`7ff04241564b1f31`) | ADR-0057 (Proposed) | 529 nodes, 495 edges, well formed, built at `1988f93`. 15 stale edges that day, **83 at this cut** (item 111) |
| **The workflow editor**, a prototype | `editor-results-2026.12.04-dagre.txt` (`2d7896437920ed0d`) | ADR-0082 R3 (Proposed) | Its first slice: a workflow drawn, edited and checked by the reference's own parse and load check, in a page that holds no credential |
| **CI** | `check-pins.sh` (`c56eca6a0441e48b`), `check-proofs.sh` (`f06a9c27b401b513`), `spec/modules.tsv` (`f5036f1eaf7c8799`) | ADR-0069, ADR-0077 (Proposed) | `checks`, `frozen-files`, `results` and `diagrams` pass on `main` at `536a60f`. `sources` has never run |

**Frozen from G13 on**, beside what G12 lists: `Paxos.tla`, `PaxosTrace.tla` and their results, the two trace
validation results, the Observer measurements, the engine comparison and the Reader's run, since ratified entries cite
them. Every other module, proof module
and results file above is cited only by Proposed or pending text, and freezes at its ratification.

**Results the drafting did not anticipate**, since G12:

1. **The accepted coupling rule fails with two honest Observers and no colluder.** "At least one live Observer" lets an
   admit through that a second, honest one has not covered (ADR-0081 R2, Proposed).
2. **A planted record could charge a watcher that had no chance to answer**, and a watcher that stops moving its mark
   is never charged. Coupling covers the second for a cell Observer, and nothing covers it for a correlator (ADR-0080
   R4, Proposed).
3. **A certified proof rested on the prover's error.** A lemma of `NormFold_proof` proved and certified under the
   pinned build because it takes a `CASE`'s first true arm. CI, under a newer build, refused it. The module was made
   exact and proved again, with every TLC row as before (ADR-0086 R4).
4. **Two remedies among rows that bind one seat kind block each other**, so a table's load check refuses the pair
   (ADR-0085 R1, Proposed).
5. **`Workflow` could be left running with no step enabled** after a fence. `-deadlock` had hidden it (`Workflow_A1`).
6. **The linked policy engine errors where OPA answers**, on ten of 36 cases, because it lacks a format verb. Each
   error is a refusal (`mechanism/compare-engines-results-2026.12.04.txt`).
7. **A bundle entrypoint that allows unless refused fails open** when the rules package is absent or renamed. The
   simulator's starter and the authoring guide had the form, and are guarded (FL-0984).
8. **An Observer is bounded by its own round**: each heartbeat is an admit, so a round lasts at most `R` of them
   whatever its TTL, and a Build Observer's one `Deny` ends its round (FL-0985, FL-0986).

**What these checks are.** As at G12, and: the Observer's refusals are of a script's rules on a development cluster,
and say nothing of how well a model would detect. The cluster's crash and partition runs are reported in commit
messages, and no results file of them is in the tree.

---

## 4. Genesis debt ledger (ADR-0029 §7)

**Confirmation-required count: 29 records**, as at G12: the 27 of §1.1 and the two provisional records, 0050 and 0052.
No criterion was attached in Batches 40 to 43, the custodian's decision each time.

| Record | Criterion | What the first quorum has to review |
|---|---|---|
| As at G12 | as at G12 | Unchanged |

**The findings ledger** (ADR-0029 A5, the first cut to carry this line):

| Field | Value at G13 |
|---|---|
| **Digest** of `findings/ledger.tsv` | `7182490031c86440070dfd18eebc68bca3516c421b44d54886054ed301c1e985` |
| **Rows carried** as named debt | **168** |
| **Rows with no disposition** | **767**, of 1,047 |

**The ADR-0029 A2.5 line**, as `checkpoints/README.md` carries it:

| Field | Value at G13 |
|---|---|
| **Bootstrap reviewer engaged** | **None.** Every record, amendment, proof, module and reference tree is one hand's, drafted or ratified by the genesis custodian with the assistant; no reviewer independent of the author has read any record |
| **Last completed review pass** | **None.** No confirmation pass has been run and no review attestation exists. The nine disposition passes under `findings/passes/` are the custodian's decisions on the drafter's own findings, and do not count under A2.1; nor do two readings by a model of another lineage (2026.12.01), which were not checked against their sources |

**Bootstrap specification: partial**, as at G12.

**Debts no confirmation repays.** Those of G2 to G12 stand. G13 adds: **seven Proposed records, thirteen pending
amendments, five proof modules, a ledger of the drafter's findings against the drafter's work and a scripted Observer
are one hand's**, with no second reader. **A trust root is kept in use with three known defects**, the third in no
record in force, and that one had already reached a certified proof. **Three findings in four have no decision.** The
reference still follows text that is not in force, as at G12.

---

## 5. Conventions carried at G13

G2 to G12's conventions stand. Added since G12:

- **A finding stated in a frozen file gets a row** in `findings/ledger.tsv`, under an identifier that is never reused.
  Anyone may grade how it stands, at a named commit; only the custodian dispositions it: applied, declined or carried
  (ADR-0078, in force).
- **A disposition is made at a pass.** A program renders the rows as they are and says what the selection left out, and
  the custodian answers on a sheet. Each pass is kept under `findings/passes/` (ADR-0079, in force).
- **A checkpoint's open list no longer carries a review's findings as one item** (ADR-0078 §7 C-4). Items 121 and 122
  are restated for that in §7.
- **The findings checks in CI are strict**, not ratcheted: the lint, the seed and rows checks, and the check that every
  pass agrees with the ledger (`.github/workflows/checks.yml`).
- **No two guards of a `CASE` hold together**, by what they say as written; where an order is meant, nested `IF`s
  (`spec/proof-certification.md` §10). `spec/proof-scan.sh` looks for the rest.
- **A pull request that touches a proof reruns every proof module in the tla-kit image**, whose prover is newer than the
  pinned one (ADR-0077, Proposed). The two builds disagreeing is what found the third case.
- **OPA is pinned by digest**, and the tracked bundle is checked against what the pinned build compiles
  (`tools/OPA-PIN`, `mechanism/scripts/check-bundle.sh`).
- **The diagrams are regenerated in CI, and published by release.** Each is drawn from sources at a pinned commit, so a
  change to a file a diagram reads fails the `diagrams` workflow until the diagram is read again. Releases are tagged
  `diagrams-v<n>`. The family stays outside this manifest (item 76).

---

## 6. Records changed after their own ratification

Since G12:

| Record | Change | Why |
|---|---|---|
| 0029 | A5 (B42) | §7's debt ledger gains the findings ledger's digest and two counts |
| 0033 | A19, A20 (B40); A21, A22 (B41); A23 (B43) | The reference measured at G12 and at four later trees; finding 9 closed |
| 0037 | A7 (B41) | §9's Reader-facts step is met; retention remains |

**Pending, not applied**, in records already ratified: the twenty-eight of §1.1, each marked inline, with a History
row.

---

## 7. Open list at G13

**G10's ninety-nine, G11's nine and G12's fourteen, as they stand.** An item not listed is as at G12.

| # | Item | At G13 |
|---|---|---|
| 12 | **Derived documents** | 159 files added since G12: thirty-one dated documents and nine directories. Five entries have no row in `derived/README.md`: the two `recon-fleet-7` directories, `topak-assessment-2026.10.03.md`, `topak-assisted-development-house-style-proposal-DRAFT.md` and `topak-module-diagrams-scope-2026.11.26.md` |
| 14 | **The ToO** | Revision 16, cut from G12, stands, and is behind this checkpoint (item 123) |
| 24 | **Finding 9**, proposer retry | **Discharged** (B40): modelled in `Paxos.tla`, where the first implementation is a mutation that breaks `NoAmplification` |
| 42 | **ADR-0037 §9's occupant steps** | **In part**: the Reader's facts are met (B41). Retention remains |
| 45 | **A scripted cell Observer** | **Built** (ADR-0033 A21), in Build at rung 1 and in both domains at rung 0 |
| 46 | **`W(p)` as an ACL; the gate-side `K < R` check; A2.2 in the reference** | **In part**: a read through the mechanism is checked against `W(p)`. The transport has no ACL. The other two are open |
| 47 | **Measured values** for `T_obs`, `K`, `T_persona`, Run's `R` | **In part**: measured for `T_obs` and `K`, on debug builds, one host and a scripted reader. No value is set, and setting them is the custodian's |
| 51 | **Delegation; attenuation; honeypot validation** | Open. ADR-0080 (Proposed) answers the third for Run |
| 52 | **ADR-0033's live smoke run** | **Run again**, in memory and on Kafka, 2026.12.08, with ADR-0039 §8's four refusals (A21). Open for what still says otherwise: the register's evidence row (FL-1003, FL-1013), and two findings carried by this item (FL-0065, FL-0321), which wait on a pass |
| 56 | **The refinement chain, stages 2 and 3**; the reproducible build | Open. Stage one was rerun: 96 of 100 traces match, and workflows are not modelled. The consensus log has a stage one of its own (A20) |
| 66 | **An ADR-0029 criterion for assisted drafting** | Open, and resting on more: four batches and seven Proposed records |
| 73 | **The prover pinned for reproducibility** | The full digest is in the pin file. The build has not moved (item 117) |
| 74 | **The SMT backends' proofs checked** | **Thirty-six of thirty-nine.** The three exceptions are as at G12 |
| 76 | **The diagrams are not measured** | Open. The family is 85 diagrams, checked in CI and released to diagrams-v0.18.0. A diagram that states a fact of the current checkpoint is behind until it is read against G13 |
| 90 | **`spec/` behind the records** | Larger: **twenty-four** modules under records have no rows in the binding table. G12 said eighteen and omitted `Correlator`; the five new proof modules are added. `RulesFloorBase.tla` still carries `bgScope` |
| 99 | **`REVIEWERS_GUIDE_README.md`** | Written against G12, and behind this checkpoint (item 123) |
| 101 | **ADR-0054 and ADR-0055 before ratification** | As at G12, and `Workflow_A1` (item 131) |
| 103 | **`mechanism/lean` is stale** | As at G12, in the same three series |
| 104 | **The prover's two known unsound cases** | As at G12, and there is a third (item 127) |
| 107 | **ADR-0053's open obligations** | Proved modules without an encoding went from nineteen to twenty-four |
| 108 | **What the reference found for the corpus** | Finding 23 is narrower: the transport is read, by an Observer, and a node's clear input still has no such path. The register's text still says the transport does not read topics |
| 109 | **The narrative against G12, and tags** | **Discharged** at `6038475`: revision 16, the glossary, the architecture description's revision 4, the reviewer's guide. The tags exist and are pushed |
| 111 | **The specification graph, ADR-0057 and ADR-0058** | Rebuilt 2026.11.17 with the overlay's modules. **83 stale edges at this cut**: 38 plain reads, 27 from the pin file, 18 others. It holds none of ADR-0078 to ADR-0086's clauses, nor the five new modules |
| 113 | **The Build-Run pipeline, ADR-0069, and CI** | `sources` has never run. The TLC and proof jobs run in the pinned tla-kit image on a pull request that touches them. Owed items as at G12. ADR-0069 still calls ADR-0078 Proposed, and its Status note is behind its own R8 |
| 114 | **The repository's rulesets on GitHub** | As at G12: the required-checks ruleset is disabled, and most of the checks it names are reported by no workflow |
| 117 | **tla-kit, and the prover's move, ADR-0077** | Q1 to Q3 are answered: the move is made, after cvc5 and ethos, and `proofs` is strict. tla-kit v0.4.0 carries both, and §1 to §4 and §6 are built and run in CI, which the record does not yet say. Owed: §5's reruns and the move; Annex A's items 2 to 5 |
| 118 | **Three premises in the reference's toolchain** | Still true at this cut, all three |
| 119 | **What the rung-1 occupant found** | As at G12 |
| 120 | **The reference measured for G12, and its tests** | **Discharged** (B40), but for the drift test, which still fixes the repository root at compile time |
| 121 | **The self review of 2026.11.11** | **Moved to the findings ledger**, where each finding has a row (below) |
| 122 | **The scenario inventory's findings, SF-1 to SF-26** | Each has a row, and all twenty-six are carried. **This item stays as their named carrier** |

**New since G12.**

| # | Item | Where it sits |
|---|---|---|
| 123 | **The narrative against this checkpoint, and tags.** Revision 17 and the glossary against G13: four batches; the read path, the scripted Observer and the Reader's facts; the consensus log's model; the ledger and dispositions; the third unsound case; and, as Proposed, the terms the seven records owe, with *label* told apart from *norm label*. The architecture description and the reviewer's guide. Tags owed: `G13`, and `REF-2026.11.16b`, `REF-2026.12.08`, `REF-2026.12.09` and `REF-2026.12.16` for the trees A20 to A23 cite | `narrative/`; `checkpoints/README.md` |
| 124 | **Planted records and two Observers, ADR-0080 and ADR-0081.** Modelled, proved and certified, with eleven dependent amendments pending. Owed: four bounds with no values; the suite and its lineage record; a measured rate; the floor gates rerun; a third lineage that passes ADR-0035's criterion; binding rows; anything at the reference. A watcher that stops moving its mark is never charged | ADR-0080; ADR-0081 |
| 125 | **The workflow editor and the lease console, ADR-0082 and ADR-0083.** The editor's first slice is built, with no helper, and the console is not. Whether what a voter is shown is a trusted-base question is the custodian's. No file gives a Persona's record a form | ADR-0082; ADR-0083; `editor/` |
| 126 | **The norm records, ADR-0084 to ADR-0086.** The fold is modelled and proved, and a policy over it is tested outside the reference. Owed: dependent entries, none drafted; `NeverBelowAFinding` and `WeighedOnlyIfAsked` in a module; thresholds; whether they answer part of items 22 and 48; anything at the reference | ADR-0084 to ADR-0086 |
| 127 | **The prover's third unsound case, pending an expert review.** `tlapm` `7824dab` reads a `CASE` with two true guards as if its arms had an order, and a module can prove `FALSE` from it and certify. ADR-0046 A4 and ADR-0045 A7 record it; the custodian defers both to an expert. Until then the case is in `spec/proof-certification.md` §8, in the scan and in this list, and **in no record in force**. Upstream it is #304, closed. Upstream has fixed other soundness defects since the pin, read here by title only | ADR-0046 A4; ADR-0045 A7; FL-1012 |
| 128 | **The findings ledger's open side.** The counts below. ADR-0078's and ADR-0079's residuals (§1.2). 796 rows were graded at `bbda621` (2026.11.10), before G12, and not since | `findings/`; ADR-0078; ADR-0079 |
| 129 | **The Schelling-points reading's eight suggested entries**: the third way to collude, named; shared priors as capacity; a focal-agreement clause; LP-4 decided and moved into Run; a canonicalizer; an alphabet lint for open inputs; a focal-moment audit; the honest-side rule. Four are carried, three of those in part, and four are undecided for want of a carrier, which this item is | FL-0882 to FL-0889 |
| 130 | **The reference after A23.** No test covers the tool host's deadline, its table and instance limits, its `recv` limit, or the span check at `send` and `recv`. The cluster's runs have no results file, and nothing checks its OPA line against the pin. `Mechanism.tla` does not model a workflow, or the refusal of a declared `topk_logprobs` below rung 1 (FL-0993). `mechanism/README.md` says 185 tests, and there are 189. Four choices are ADR-0039's to settle: an Observer's round length, what a finding does in Run outside a workflow, the Observer's rung in Run, and how it learns its bound | ADR-0033 A23; `mechanism/` I50, I51, G12; FL-0985 to FL-0993 |
| 131 | **`Workflow_A1`, which no record carries.** ADR-0054 §9 says a fenced epoch fails a workflow. The frozen `Workflow`, which the record cites, leaves one running in a state where its nodes have ended and its sink is idle; `Workflow_A1` fails it, and is checked, proved and certified. The record owes a revision that cites it. Whether the reference can reach the same state was not examined for this cut | `spec/Workflow_A1.tla`; ADR-0054 |
| 132 | **What a person in a seat is shown.** The agents a person oversees shape what that person reads, and no record bounds it for a deployment. ADR-0079 does so for this repository's custodian only | FL-0891, FL-0892, FL-0941 |

**The findings ledger at this cut** (ADR-0078 §7 C-2, C-3). Digest `7182490031c86440`, 1,047 rows.

| By | Counts |
|---|---|
| State | open 879 · partly addressed 56 · appears addressed 88 · superseded 7 · cannot tell 17 |
| Disposition | applied 87 · declined 25 · carried 168 · none 767 (six of the rows are named the same as another, and counted under it) |
| Severity | High 11 · Medium-High 14 · Medium 114 · Low-Medium 192 · Low 189 · ungraded 527 |
| Stale (S-4) | 869, graded behind G12's commit |

**Twenty-five rows graded High or Medium-High are neither applied nor declined.**

- **High, 11.** Carried by item 122: FL-0830, FL-0831, FL-0832, FL-0833, FL-0834, FL-0835, FL-0836, FL-0837, FL-0844
  and FL-0855. Undecided: FL-0676.
- **Medium-High, 14.** Carried by item 122: FL-0851. Undecided: FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596,
  FL-0624, FL-0625, FL-0677, FL-0678, FL-0718, FL-1020 and FL-1024.

**Not on this list, deliberately:** bootstrap itself, as at G2 to G12.

---

## 8. What G13 does not claim

- **Nothing here is independently reviewed.** Four batches were ratified on three days. The records, the amendments,
  the modules, the proofs, the reference, and the findings against all of them, are one hand's.
- **The ledger is not a review**, and an empty disposition is not a judgment. 767 findings have no decision, and most
  grades are older than G12.
- **The invariants are proved, under named hypotheses, by the prover T-0045-31, and the mutations and witnesses are
  checked by TLC. Neither is a claim about the running reference** (T-0045-28). **Sixteen of the thirty-nine proof
  modules are of Proposed records**, or of a draft no record carries. G12 said ten of thirty-four; it was eleven, with
  `Correlator`, which is ADR-0051's.
- **The pinned prover can prove false statements.** Three ways are known, and the pin has all three. A scan and a
  reading say that no result a record in force cites rests on any of them; no check detects the first. **A certified
  proof is not a verified one**: one that certified rested on the third. Three is the number this corpus describes, and
  not the number the build has.
- **TLC does not settle the third case.** It takes the first true arm too.
- **The consensus log is modelled, not proved**, at three replicas and one round, and what replays through the model is
  the simulation's runs, not a node's.
- **A Lean proof of the code is not a proof of the code**, and the package is stale at this cut, as at G11 and G12.
- **No liveness is proved**, as at G12.
- **An Observer that reads is not an Observer that judges.** It applies fixed rules. There is no correlator, no
  quarantine gate, and **detection still fails open against a colluding Observer**. ADR-0080 and ADR-0081, which
  bear on that, are Proposed and unbuilt.
- **The Reader's threshold is not a value**, and a guest that lies about its own distance reports itself clean.
- **The workflow records are Proposed, and the reference follows them**, on a floor that is not in force.
- **The operator design does not stand on evidence**, and **break-glass has no settled form**, as at G11 and G12.
- **No floor is ratified.** A floor stated in Lean is not a floor found fit.
- **No real principal is `Contained`.** No criterion is in force.
- **The reference is not the mechanism** (ADR-0033 §1). Three replicas in containers on one machine, with one crash and
  one clean partition, are not evidence about a slow disk, clock skew or a Byzantine replica.
- **The values are placeholders**, the measured ones included.
- **Bundles are signed under a throwaway key**; gate evidence is still an assertion.
- **CI gates nothing.** No ruleset in force requires a check, and during genesis the workflows promote nothing.
- **The narrative is a revision behind** (item 123).
- **No deployment conforms.** The configurations and simulations under `derived/` are illustrative, and say so.
- **The corpus is not closed.**

---

## 9. Manifest

`SHA256SUMS-G13` · 1,423 entries, cut from commit `536a60f` plus this checkpoint and the edits that go with it.

As at G2 to G12, the manifest's own digest cannot appear inside the file it measures, and this checkpoint is an entry
in it. Both are recorded where they are cut, in the commit that adds them, and `manifests/index.tsv` names that
commit, so that `tools/verify-manifest.sh --all` checks this manifest at the tree it measured.

| Area | Entries |
|---|---|
| `decisions/` | 85 records: G12's 76 and ADR-0078 to ADR-0086 |
| `checkpoints/` | 14: the v1 corpus manifest, G1 to G13 |
| `narrative/` | 12, as at G12 |
| `derived/` | 446: G12's 287, thirty-one dated documents, and 128 files in nine directories |
| `spec/` | 381: G12's 321 and sixty more. Seven modules (`Paxos`, `PaxosTrace`, `Planting`, `DualCoupling`, `NormFold`, `NormFoldNorms`, `Workflow_A1`) with their rows and results, and proofs of five; trace validation, scans, deadlock audits, the dropped hypotheses and the third defect |
| `floor/` | 170, as at G12 |
| `process/` | 6 logs |
| `manifests/` | 24: twenty-three reference manifests and the `slm/` tree manifest |
| `tools/` | 72: G12's 63, `OPA-PIN`, `TLA-KIT-PIN`, the `opa` wrapper, `check-proofs.sh` and the five `findings-*.py` |
| `skills/` | 133: G12's 132 and a server configuration for the TLA+ skill |
| **`findings/`** | **39, a new area**: the ledger, its README, the list of what was not entered, and nine passes. ADR-0078 §7 C-1 requires the ledger to be measured |
| **`editor/`** | **41, a new area**: ADR-0082's prototype and its two results files |

The reference trees are measured by `SHA256SUMS-REF-2026.09.24` through `-2026.12.16`, and the rehearsal tree by
`SHA256SUMS-SLM-2026.09.28`; this manifest measures those twenty-four in turn. **The reference's code at this cut is
the code `-2026.12.16` measures**, at `72fbdda`. The occupant and its Reader, under `slm/`, are measured by no manifest,
as at G12.

Verify from the repository root, at this checkpoint's commit:

```sh
shasum -a 256 -c manifests/SHA256SUMS-G13 | grep -c ': OK$'                 # expect 1423
tools/verify-manifest.sh --all                                              # every manifest at the commit it measured
```

**`SHA256SUMS-REF-2026.12.16` fails two entries at today's tree, and should**: the pin file, which moved with A23 and
its ratification, and the register, whose header names G13. It verifies 129 of 129 at `72fbdda`. The older reference
manifests fail more, for the changes A20 to A23 list, and each verifies at its own commit.

**`SHA256SUMS-G12` fails forty-one entries at today's tree, by construction**: eighteen records (ADR-0003, 0016, 0017,
0024, 0029, 0033, 0035, 0037, 0038, 0039, 0043, 0045, 0046, 0051, 0054, 0055, 0069 and 0077), the three narrative
files, six files of the TLA+ skill, eleven living scripts, indexes and guides under `spec/`, and three under `tools/`
(`TLAPS-PIN`, `check-pins.sh`, `ci-plan.sh`). It verifies 1,100 of 1,100 at `0a1bc8d`.

The manifest excludes what `manifests/EXCLUDE` lists. **At this cut the list gains `AI_SAFETY_README.md`,
`AI_ALIGNMENT_README.md` and `FUNDING.md`**, which are statements kept current at the root and not records, as the
guides beside them are. `.claude/`, `.github/` and `diagrams/` stay excluded (item 76). `mechanism/`, `policies/` and
`slm/` are measured by their tree manifests, not directly.
