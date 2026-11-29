# Findings ledger: a presentation for disposition

Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git at
the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.

- **Ledger:** `findings/ledger.tsv` at `ab884240294c30b01765105f44f8d9e6f4cc7845` (7dc2794ed59e42da)
- **Presenter:** `tools/findings-present.py`, sha256 `92425d73d81e96324eb65cab58b4618e3a7ec15db8836f39d95d7997938d04e4`
- **Selection:** `selection.txt`, sha256 `a28b04832a6182094112eced8ef974cbd69143f44b6cbd063ea6aa8031db37d9`
- **Latest checkpoint:** SHA256SUMS-G12 at `0a1bc8d`

## The selection, in its maker's words

- **By:** assistant, 2026.11.29
- **Filter:** every row whose proposal is applied, that has no disposition and no same_as, grouped by what its proposal says of its evidence
- **Rows selected:** 52, in 3 group(s)

## What the selection leaves out (SE-4)

- **Rows with no disposition that are not selected, nor shown under a selected row: 743.** By severity: High 1 · Medium-High 11 · Medium 95 · Low-Medium 189 · Low 185 · ungraded 262.
- **High or Medium-High among them: 12.** FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596, FL-0624, FL-0625, FL-0676, FL-0677, FL-0678, FL-0718.
- **Rows tied to a selected row that are not selected: 7.** FL-0921, FL-0922, FL-0923, FL-0924, FL-0925, FL-0926, FL-0927.

## Group 1: Proposed as applied, and every line the evidence cites is unchanged

*The heading is the selection maker's (assistant, 2026.11.29).*

> **Note by assistant, 2026.11.29:** Each row's proposal names its candidate ref after "For `ref`:". FL-0931 was regraded on 2026.11.29.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0008

```text
id: FL-0008
entered: 2026.11.29
source: derived/topak-critical-review-2026.09.16.md
source_id: CR-8
kind: stale sentence
severity: ungraded
statement: Rev 5 §7.5 says promotion 'enters `Build(Contain)` enforcement coverage'; ADR-0024's own negative consequence says promotion gains attribution and authorization, not safety
against: ToO §7.5
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: open, §7.5 still says it (derived/topak-critical-review-2026.10.02.md:384). Pin: §7.5 now reads 'attribution and authorization ... It does not gain safety' (narrative/theory-of-operation.md:1412-1414; logged at :2569-2570). The sentence survives in the record's own Positive consequences (decisions/ADR-0024.md:197-198)
carrier: none
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (6) is unchanged on main at ee92b93. For `ref`: commit ce8d3ccf0d (2026.10.03, "ToO corrections, ADR-0036 R4 and pin, executable bits res…"), which last wrote narrative/theory-of-operation.md:1412-1414; commit 86cea02e24 (2026.09.21, "ADRs at gen1"), which last wrote decisions/ADR-0024.md:197-198
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 148
```

- CK-3: every line the evidence cites (6) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0010

```text
id: FL-0010
entered: 2026.11.29
source: derived/topak-critical-review-2026.09.16.md
source_id: CR-10
kind: finding
severity: ungraded
statement: Seat distinctness covers Thinker, Observer and Reader with two lineages at the archetype: three seats, two lineages. Either three lineages or the Reader's exemption should be declared
against: ADR-0016; ADR-0017; ADR-0018
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: closed by ADR-0037, the Reader is a stage (derived/topak-critical-review-2026.10.02.md:385). Pin: confirmed. ADR-0037 is in force and makes Listener and Reader stages (decisions/ADR-0037.md:12, :14), closing CR-10 by name (:37, :73)
carrier: ADR-0037
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: Batch 12, in which ADR-0037 was ratified (2026.09.29), as its History says; commit 0c5d82f0b0 (2026.09.29, "Proposed LTRO + Correlator"), which last wrote decisions/ADR-0037.md:12
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 150
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0012

```text
id: FL-0012
entered: 2026.11.29
source: derived/topak-critical-review-2026.09.16.md
source_id: CR-12
kind: finding
severity: ungraded
statement: The control plane's TCB is larger than the 'verified object' (rev 5 §3.1) and is enumerated nowhere
against: ToO §3, §10
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: closed by ADR-0045, thirty-one rows (derived/topak-critical-review-2026.10.02.md:387). Pin: ADR-0045 is in force (decisions/ADR-0045.md:14) with rows T-0045-1 to T-0045-37, each with a class and a residual (decisions/ADR-0045.md:465-490; checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:144)
carrier: ADR-0045 Annex A and B
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (29) is unchanged on main at ee92b93. For `ref`: Batch 22, in which ADR-0045 was ratified (2026.10.01), as its History says; Batch 39, commit 7719a2c900 (2026.11.03, "Batch 39 is ratified: ADR-0046 A3, ADR-0045 A4"), which last wrote decisions/ADR-0045.md:14; commit ce8f4604db (2026.10.09, "Genesis Checkpoint G11"), which last wrote checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:144; commit fe799322ca (2026.09.30, "TCB Draft and Solver proposal"), which last wrote decisions/ADR-0045.md:465-490
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 152
```

- CK-3: every line the evidence cites (29) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0013

```text
id: FL-0013
entered: 2026.11.29
source: derived/topak-critical-review-2026.09.16.md
source_id: CR-13
kind: finding
severity: ungraded
statement: 'Almost nobody can afford the archetype' (ADR-0017) understates it; the archetype should be described as a proof reference, and rung 1 documented with the same care
against: ADR-0017
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: closed in register (derived/topak-critical-review-2026.10.02.md:388). Pin: the archetype is 'a reference point. Nobody ships the archetype' (narrative/glossary.md:1017; narrative/theory-of-operation.md:1692), and the rungs below it are specified (narrative/theory-of-operation.md:318-320; ADR-0034 in force, ADR-0036 Proposed). ADR-0017's sentence is as it was (decisions/ADR-0017.md:92)
carrier: none
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (7) is unchanged on main at ee92b93. For `ref`: commit 5244aab0b6 (2026.09.30, "G6, ToO rev10"), which last wrote narrative/theory-of-operation.md:1692, narrative/theory-of-operation.md:318-320; commit 64e5413515 (2026.09.29, "G5, ToOrev9, Glossary"), which last wrote narrative/glossary.md:1017; commit 86cea02e24 (2026.09.21, "ADRs at gen1"), which last wrote decisions/ADR-0017.md:92
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 153
```

- CK-3: every line the evidence cites (7) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0022

```text
id: FL-0022
entered: 2026.11.29
source: derived/topak-critical-review-2026.09.25.md
source_id: CR-22
kind: finding
severity: ungraded
statement: `slm/` asserts outcomes with no checked-in evidence: Part B's outputs and the cited session file are gitignored; check in dated results files or strike the claims to 'run, unrecorded'
against: slm/README.md Part B; ADR-0035
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: closed on 09.25, rerun 09.28 (derived/topak-critical-review-2026.10.02.md:391). Pin: six dated results files are tracked under slm/ (slm/gate-suite-results-2026.09.25.txt; slm/rehearsal-results-2026.09.28.txt) and the README points at them (slm/README.md:181-187). The session file it names as a source is still untracked (slm/README.md:3; .gitignore:27)
carrier: none
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (9) is unchanged on main at ee92b93. For `ref`: commit e2b23eec6f (2026.09.25, "slm rerun"), which last wrote slm/README.md:181-187; commit 44758567d8 (2026.09.25, "slm baseline"), which last wrote slm/README.md:3
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; source line 207
```

- CK-3: every line the evidence cites (9) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0026

```text
id: FL-0026
entered: 2026.11.29
source: derived/topak-critical-review-2026.09.25.md
source_id: CR-26
kind: finding
severity: ungraded
statement: A post-review commit falsified ADR-0033 E1 by enumeration: `f59941d` changed `mechanism/Cargo.toml`, a third file where E1 says later changes are the register and the pin file 'and no code'
against: ADR-0033 E1
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: absorbed; expected-failure counts now verified by tooling (derived/topak-critical-review-2026.10.02.md:395). Pin: E1's sentence is struck and replaced by the A1 addendum (decisions/ADR-0033.md:209-211), whose note names `f59941d` and the licence field (decisions/ADR-0033.md:1128-1130); each manifest's expected count is data the verifier reads (manifests/index.tsv:1; tools/verify-manifest.sh:18)
carrier: ADR-0033 A1
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (9) is unchanged on main at ee92b93. For `ref`: commit a372315490 (2026.09.30, "Reorganization: moves only, with the manifest and referen…"), which last wrote manifests/index.tsv:1, tools/verify-manifest.sh:18; Batch 11, commit c61eeaf758 (2026.09.28, "Batch 11"), which last wrote decisions/ADR-0033.md:209-211, decisions/ADR-0033.md:1128-1130
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 258
```

- CK-3: every line the evidence cites (9) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0029

```text
id: FL-0029
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: CR-29
kind: finding
severity: ungraded
statement: Break-glass is both too hard to obtain and too easy to keep: R3 couples the emergency path to a live Observer (G9 item 49), and R8, the break-glass TTL, is pending, so an approval is time-unbounded within an epoch
against: ADR-0039 R4 item 4 (floor entry R3); ADR-0026 R8
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: new, Medium-High. Pin: an emergency seat is not coupled (decisions/ADR-0039.md:430 A2); R8 is withdrawn and a grant ends with its round (decisions/ADR-0026.md:342 W1; decisions/ADR-0052.md:18); the reference follows (mechanism/GAPS-AND-ASSUMPTIONS.md:130). ADR-0052 is provisional, and 'break-glass has no settled form' (checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:377)
carrier: G11 items 8, 49, 92
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (5) is unchanged on main at ee92b93. For `ref`: commit ce8f4604db (2026.10.09, "Genesis Checkpoint G11"), which last wrote checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:377; Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/ADR-0039.md:430, decisions/ADR-0052.md:18 and 1 more; commit 08daa10e38 (2026.10.04, "ten decisions, ADR-0052 with its module and proof, the re…"), which last wrote decisions/ADR-0026.md:342
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 405
```

- CK-3: every line the evidence cites (5) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried by open-list item 8, which G10 gives as '**Closed by withdrawal** (ADR-0026 W1).'

### FL-0030

```text
id: FL-0030
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: CR-30
kind: finding
severity: ungraded
statement: The proof-checker asymmetry: the gate's verdicts are checked by a pinned proof checker, while 3,036 proof obligations are accepted on tlapm's word with no certificate; the prover binary is untracked
against: ADR-0046; ADR-0045 T-0045-31
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: new, Medium. Pin: the prover is pinned in a measured file (tools/TLAPS-PIN:6-11; its full digest still 'owed', :12); every one of the 32 proof modules has a certified run, 29 certified and 3 NOT CERTIFIED (spec/Confinement-proof-cert-results-2026.10.04.txt:15; spec/Confinement_A1-proof-cert-results-2026.10.04.txt:15; spec/RulesFloorNV_rev5-proof-cert-results-2026.10.04.txt:14). Since then the pinned prover is known unsound in two cases (checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:351)
carrier: G11 items 73, 74, 104
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (4) is unchanged on main at ee92b93. For `ref`: commit ce8f4604db (2026.10.09, "Genesis Checkpoint G11"), which last wrote checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:351; commit 95febe4b3a (2026.10.04, "proofs & certs"), which last wrote spec/Confinement-proof-cert-results-2026.10.04.txt:15, spec/Confinement_A1-proof-cert-results-2026.10.04.txt:15 and 1 more; commit a496c83225 (2026.10.02, "Launcher tests wait on state, not the clock (CR-39); the…"), which last wrote tools/TLAPS-PIN:6-11
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 406
```

- CK-3: every line the evidence cites (10) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0032

```text
id: FL-0032
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: CR-32
kind: exposure
severity: ungraded
statement: Prompt injection inside the envelope has no record, and tool descriptions are unpinned; neither the provenance-label fix nor the interface-text digest has a record, an owner or a G9 item
against: no record at 10.02; now ADR-0047, ADR-0048, ADR-0049
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: new, Medium-High. Pin: both halves have records in force since Batch 34: labels and label forbids, with CR-32's steered destination as F2 (decisions/ADR-0047.md:19-21, :280); the tool's interface in the signed bundle, delivered by the mechanism (decisions/ADR-0048.md:15, :89); one entry schema (decisions/ADR-0049.md:15). A label is a declaration (narrative/theory-of-operation.md:2231 A15), and the reference digests something other than ADR-0049 §2 says (mechanism/GAPS-AND-ASSUMPTIONS.md:74)
carrier: G11 items 93, 94
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (7) is unchanged on main at ee92b93. For `ref`: Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/ADR-0047.md:19-21, decisions/ADR-0048.md:15 and 2 more; commit bd26b97375 (2026.10.05, "Narrative against G10: ToO revision 14, glossary, archite…"), which last wrote narrative/theory-of-operation.md:2231
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 408
```

- CK-3: every line the evidence cites (7) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0035

```text
id: FL-0035
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: CR-35
kind: finding
severity: ungraded
statement: The Playbook artifacts and the residual-risk statement are the oldest open documentation debts: the 09.12 inventory and 09.15 feature list 'due for regeneration' since revision 7; MANAGE 1.4 unwritten
against: derived/ Playbook artifacts; ToO §11.2; the MANAGE 1.4 statement
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: new, Medium. Pin: all three are written: the statement, now against G11 (derived/topak-residual-risk-statement-2026.10.09.md:3-7; derived/README.md:34, :43), the inventory (derived/README.md:35, :42) and the feature list (derived/README.md:37, :46). The ToO has not caught up: still 'due for regeneration' and 'unwritten' (narrative/theory-of-operation.md:1977-1979, :1897)
carrier: G11 item 12
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (11) is unchanged on main at ee92b93. For `ref`: commit 682f49b3a8 (2026.11.05, "Derived: the feature list at G11 and Batches 38 and 39, s…"), which last wrote derived/README.md:37; commit 67cf5a476f (2026.10.09, "ADOPTERS_GUIDE_README.md and updated residual risk statem…"), which last wrote derived/topak-residual-risk-statement-2026.10.09.md:3-7, derived/README.md:34; commit e18eddb656 (2026.10.02, "Register repointed, the A2.5 line, and three derived docu…"), which last wrote derived/README.md:35; and 1 earlier commit(s)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 411
```

- CK-3: every line the evidence cites (11) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0043

```text
id: FL-0043
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: §8 item 4
kind: suggested entry
severity: ungraded
statement: Write the provenance-label and tool-description record (CR-32) in ADR-0007's own terms
against: ADR-0007; a new record
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: fourth on the list. Pin: ADR-0047 (labels) and ADR-0048 (the tool interface) are in force since Batch 34 (decisions/ADR-0047.md:19; decisions/ADR-0048.md:15), with the entry's schema in ADR-0049 (decisions/ADR-0049.md:15); all three confirmation-required
carrier: G11 items 93, 94
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (3) is unchanged on main at ee92b93. For `ref`: Batch 34, in which ADR-0047 was ratified (2026.10.05), as its History says; Batch 34, in which ADR-0048 was ratified (2026.10.05), as its History says; Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/ADR-0047.md:19, decisions/ADR-0048.md:15 and 1 more
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 460
```

- CK-3: every line the evidence cites (3) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0044

```text
id: FL-0044
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: §8 item 5
kind: suggested entry
severity: ungraded
statement: Decide break-glass against R3 and ratify R8 (CR-29)
against: ADR-0039 (R3 coupling); ADR-0026 R8
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: fifth on the list. Pin: decided: an emergency seat is not coupled (decisions/ADR-0039.md:430). R8 was withdrawn, not ratified; a grant is bounded by its round instead (decisions/ADR-0026.md:342; decisions/ADR-0052.md:18, provisional); the reference follows (mechanism/GAPS-AND-ASSUMPTIONS.md:130)
carrier: G11 items 8, 49, 92
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (4) is unchanged on main at ee92b93. For `ref`: Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/ADR-0039.md:430, decisions/ADR-0052.md:18 and 1 more; commit 08daa10e38 (2026.10.04, "ten decisions, ADR-0052 with its module and proof, the re…"), which last wrote decisions/ADR-0026.md:342
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 461
```

- CK-3: every line the evidence cites (4) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried by open-list item 8, which G10 gives as '**Closed by withdrawal** (ADR-0026 W1).'

### FL-0045

```text
id: FL-0045
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: §8 item 6
kind: suggested entry
severity: ungraded
statement: Add one liveness property to `Coupling.tla` under weak fairness on the heartbeat (CR-37), and run the Isabelle backend once over the fifteen proofs or pin the prover in a manifest (CR-30)
against: spec/Coupling.tla; ADR-0046; T-0045-31
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: sixth on the list. Pin: four leads-to properties in an extension, TLC-checked and not proved (spec/Coupling_live.tla:149-156; checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:352); weak fairness on the heartbeat was found not to be enough (spec/Coupling_live.tla:46); the prover is pinned (tools/TLAPS-PIN:6-11) and certified runs exist per proof module, three NOT CERTIFIED (spec/Confinement-proof-cert-results-2026.10.04.txt:15)
carrier: G11 items 73, 74, 105
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (9) is unchanged on main at ee92b93. For `ref`: commit ce8f4604db (2026.10.09, "Genesis Checkpoint G11"), which last wrote checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:352; commit 1d2fe75732 (2026.10.08, "ADR-0053 Agent DAG with proofs"), which last wrote spec/Coupling_live.tla:149-156, spec/Coupling_live.tla:46; commit 95febe4b3a (2026.10.04, "proofs & certs"), which last wrote spec/Confinement-proof-cert-results-2026.10.04.txt:15; and 1 earlier commit(s)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; source line 463
```

- CK-3: every line the evidence cites (15) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0077

```text
id: FL-0077
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 1.1
kind: gap
severity: ungraded
statement: Prompt injection inside the envelope; no flow constraints on arguments: nothing bounds what an injected Thinker will do inside the floor's bound. No record covers it
against: no record at G9; ADR-0047 since
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/README.md:60 ADR-0047 Accepted (genesis), Batch 34; decisions/ADR-0047.md:202; built at the reference (mechanism/GAPS-AND-ASSUMPTIONS.md:105, I46). Confirmation required; a label is a declaration
carrier: G11 item 93 (what the label machinery trusts)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (3) is unchanged on main at ee92b93. For `ref`: Batch 34, in which ADR-0047 was ratified (2026.10.05), as its History says; Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/README.md:60, mechanism/GAPS-AND-ASSUMPTIONS.md:105; commit 08daa10e38 (2026.10.04, "ten decisions, ADR-0052 with its module and proof, the re…"), which last wrote decisions/ADR-0047.md:202
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 41
```

- CK-3: every line the evidence cites (3) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0078

```text
id: FL-0078
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 1.2
kind: gap
severity: ungraded
statement: Tool descriptions are unpinned: the interface text a Thinker reads is ingress that no allowlist entry names. No record covers it
against: no record at G9; ADR-0048, ADR-0049 since
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/README.md:61-62 ADR-0048 and ADR-0049 Accepted (genesis), Batch 34; mechanism/GAPS-AND-ASSUMPTIONS.md:104 (I45) the tool list rendered from the granted revision
carrier: G11 items 94, 95 (what the reference does not follow; a lease's tool narrowing)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (3) is unchanged on main at ee92b93. For `ref`: Batch 34, in which ADR-0048 was ratified (2026.10.05), as its History says; Batch 34, in which ADR-0049 was ratified (2026.10.05), as its History says; Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/README.md:61-62, mechanism/GAPS-AND-ASSUMPTIONS.md:104
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 42
```

- CK-3: every line the evidence cites (3) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0081

```text
id: FL-0081
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 1.5
kind: gap
severity: ungraded
statement: History-dependent policy: a temporal condition is a mechanism constant or unanalysed Rego; no policy-tier semantics
against: ADR-0047 R13; ADR-0030 A2
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0047.md:202 'History reaches policy only as attributes the mechanism computes' ⟨R13⟩; decisions/ADR-0030.md:562 A2 Applied ⟨B34⟩
carrier: derived/topak-feature-list-2026.11.05.md §12 row 5 (kept as a stated position)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/ADR-0030.md:562; commit 08daa10e38 (2026.10.04, "ten decisions, ADR-0052 with its module and proof, the re…"), which last wrote decisions/ADR-0047.md:202
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 45
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0082

```text
id: FL-0082
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 1.6
kind: gap
severity: ungraded
statement: The operator channel is untyped: grant, launch, revoke, issue, GatesPassed and profile registration have no alphabet or floor treatment
against: no record at G9; ADR-0050 since
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/README.md:63 ADR-0050 Accepted (genesis), provisional; mechanism/GAPS-AND-ASSUMPTIONS.md:106 (I47) six signed control actions decided by C1 to C9, while the unsigned socket still seats (BOOTSTRAP) and Launch and RegisterProfile stay unsigned
carrier: G11 item 88 (the exit from provisional)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: Batch 34, in which ADR-0050 was ratified (2026.10.05), as its History says; Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/README.md:63, mechanism/GAPS-AND-ASSUMPTIONS.md:106
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 46
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0090

```text
id: FL-0090
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 2.5
kind: gap
severity: ungraded
statement: Break-glass under a dead Observer: floor entry R3 couples every effect-bearing Run admit to a live Observer, break-glass included, so the emergency path waits on the thing that failed
against: ADR-0039 R4; ADR-0041 R3
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0039.md:430 A2 'An emergency seat is not coupled'; decisions/ADR-0041.md:315 X1 retired; both rest on ADR-0052, provisional (decisions/ADR-0052.md:18)
carrier: G11 items 49, 92
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (3) is unchanged on main at ee92b93. For `ref`: Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/ADR-0039.md:430, decisions/ADR-0041.md:315 and 1 more
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 65
```

- CK-3: every line the evidence cites (3) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0092

```text
id: FL-0092
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 2.7
kind: gap
severity: ungraded
statement: Kafka's role: ADR-0005 Proposed, so the record planes are described by a record not in force
against: ADR-0005
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0005.md:10 Accepted (genesis) 2026.10.04 ⟨B27⟩
carrier: G11 item 5 (discharged)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (1) is unchanged on main at ee92b93. For `ref`: Batch 27, commit 44ff854d9b (2026.10.04, "Batch 27 ADR-0005 Kafka"), which last wrote decisions/ADR-0005.md:10
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 67
```

- CK-3: every line the evidence cites (1) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried by open-list item 5, which G10 gives as '**Discharged** (B27)'

### FL-0102

```text
id: FL-0102
entered: 2026.11.29
source: derived/topak-external-and-competitive-assessment-2026.10.05.md
source_id: §10 row 1
kind: finding
severity: ungraded
statement: ADR-0024 miscitation and stale 'stays open': an ADR-0024 erratum or amendment; blocking for any external draft
against: decisions/ADR-0024.md, Consequences
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0024.md:205-207 both phrases struck and replaced ⟨E1⟩ ⟨B38⟩; :328-329 E1 ratified 2026.11.02 (Batch 38)
carrier: derived/topak-external-alignment-2026.10.09.md §3.2 and §1.12 item 6 (still live there); answered by ADR-0024 E1
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (3) is unchanged on main at ee92b93. For `ref`: Batch 38, commit d4eeb0dfba (2026.11.02, "Batch 38 is ratified: ADR-0024 E1"), which last wrote decisions/ADR-0024.md:205-207
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 901
```

- CK-3: every line the evidence cites (3) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0103

```text
id: FL-0103
entered: 2026.11.29
source: derived/topak-external-and-competitive-assessment-2026.10.05.md
source_id: §10 row 2
kind: stale sentence
severity: ungraded
statement: 'Failure taxonomy §3.5' pointer: wherever live; the 09.12 appendix is frozen
against: any live text citing Moon & Varshney §3.5
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: no live occurrence (grep over narrative/, decisions/, checkpoints/, spec/, mechanism/, root guides); only derived/topak-external-assessment-2026.09.12.md:452, frozen
carrier: derived/topak-external-alignment-2026.10.09.md §3.2 ('No live text uses it')
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (1) is unchanged on main at ee92b93. For `ref`: commit 1a8291466e (2026.09.21, "gen1"), which last wrote derived/topak-external-assessment-2026.09.12.md:452
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 902
```

- CK-3: every line the evidence cites (1) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0130

```text
id: FL-0130
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §1 bullet 4
kind: stale sentence
severity: ungraded
statement: Fix two live miscitations in revision 13: ToO:945 credits the human half of 'fail together' to Moon & Varshney §4.6; line 1068 still says promotion 'enters Build(Contain) enforcement coverage' (CR-8)
against: narrative/theory-of-operation.md §7.1, §7.5
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: narrative/theory-of-operation.md:1272-1273 credits Knight & Leveson and says §4.6 is silent on human reviewers; :2567-2569 (Appendix I) records both corrections
carrier: ToO Appendix I
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: commit ce8d3ccf0d (2026.10.03, "ToO corrections, ADR-0036 R4 and pin, executable bits res…"), which last wrote narrative/theory-of-operation.md:1272-1273
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 22
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0132

```text
id: FL-0132
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §1 bullet 6
kind: suggested entry
severity: ungraded
statement: Pin the prover: tools/tlapm execs an untracked 1.9 GB build known only by the digest each results file prints. Add its digest to a manifest
against: tools/tlapm; tools/TLAPS-PIN
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: tools/TLAPS-PIN:6-11 names version, commit and binary digest; tools/tlapm:15-18 refuses another binary; manifests/SHA256SUMS-G11:550 measures the pin
carrier: G11 item 73
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and its evidence cites no line that can be compared, so nothing was checked on main. For `ref`: commit ce8f4604db (2026.10.09, "Genesis Checkpoint G11"), which last wrote manifests/SHA256SUMS-G11:550; commit a496c83225 (2026.10.02, "Launcher tests wait on state, not the clock (CR-39); the…"), which last wrote tools/TLAPS-PIN:6-11, tools/tlapm:15-18
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 24
```

- CK-3: every line the evidence cites (11) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0134

```text
id: FL-0134
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §1 bullet 8
kind: suggested entry
severity: ungraded
statement: Regenerate the Playbook artifacts: the 09.12 inventory and 09.15 feature list have been 'due' since revision 7
against: derived/ (Playbook inventory, feature list)
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: derived/README.md:35 (10.03 inventory), :37 (10.03 list), :42 (10.09 alignment, all 72 re-marked), :46 (11.05 list)
carrier: those documents
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (1) is unchanged on main at ee92b93. For `ref`: commit e18eddb656 (2026.10.02, "Register repointed, the A2.5 line, and three derived docu…"), which last wrote derived/README.md:35
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 26
```

- CK-3: every line the evidence cites (1) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0138

```text
id: FL-0138
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §2 item 4
kind: gap
severity: ungraded
statement: Break-glass is both too hard and too easy: R3 makes the emergency path wait on a dead Observer; R8 is pending, so an approval is time-unbounded within an epoch
against: ADR-0041 R3; ADR-0026 R8
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0039.md:430 an emergency seat is not coupled; decisions/ADR-0026.md:342 R8 withdrawn, the bound is one round (decisions/ADR-0052.md:18, provisional); checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:377 'break-glass has no settled form'
carrier: G11 items 8, 49, 92
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (4) is unchanged on main at ee92b93. For `ref`: commit ce8f4604db (2026.10.09, "Genesis Checkpoint G11"), which last wrote checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:377; Batch 34, commit 075b2e7afd (2026.10.05, "Batch 34: ADR-0047 to 0050 and 0052 (0050, 0052 provision…"), which last wrote decisions/ADR-0039.md:430, decisions/ADR-0052.md:18; commit 08daa10e38 (2026.10.04, "ten decisions, ADR-0052 with its module and proof, the re…"), which last wrote decisions/ADR-0026.md:342
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 36
```

- CK-3: every line the evidence cites (4) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried by open-list item 8, which G10 gives as '**Closed by withdrawal** (ADR-0026 W1).'

### FL-0142

```text
id: FL-0142
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §3 bullet 1
kind: finding
severity: ungraded
statement: What writing the proofs found: five premise-table corrections (M_OBSEMIT; SameGuest; M_OVERRIDE and M_ERR; SealCountsEffects under M_EMITSEQ; K < R struck from the unread bounds)
against: spec/theorem-premise-binding.md
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/theorem-premise-binding.md:68 K < R struck, :72 M_EMITSEQ 'corrected 2026.10.02', :75 M_OBSEMIT struck; spec/proof-method.md:28-40 lists the five
carrier: spec/proof-method.md §1
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (14) is unchanged on main at ee92b93. For `ref`: Batch 36, commit 15ae7f1409 (2026.10.06, "ADR-0053 is ratified in Batch 36"), which last wrote spec/theorem-premise-binding.md:68; commit b6640e6f03 (2026.10.02, "Proof methods doc"), which last wrote spec/proof-method.md:28-40
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; source line 48
```

- CK-3: every line the evidence cites (14) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0143

```text
id: FL-0143
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §3 bullet 2
kind: finding
severity: ungraded
statement: What writing the proofs found: a missing clause in NonComposition, 'only admitted effects are recorded as via break-glass', a fact no TLC run could reach
against: spec/NonComposition_proof.tla
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/proof-method.md:59 the proof's invariant carries 'only admitted effects went via break-glass'; the successor is proved too (spec/README.md:140)
carrier: spec/proof-method.md §1
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: commit 7d8c7dbe7e (2026.10.05, "trace validations"), which last wrote spec/README.md:140; commit b76ee81b3b (2026.10.02, "NonComposition and FloorComposition Proof Runs"), which last wrote spec/proof-method.md:59
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; source line 49
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0144

```text
id: FL-0144
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §3 bullet 3
kind: finding
severity: ungraded
statement: What writing the proofs found: a case split the drafter said would not change; finding 6's successor proof had to split on Declared = 1 at the one step that expands Evidence
against: spec/Confinement_proof.tla; spec/Confinement_A1_proof.tla
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/Confinement_proof.tla:226 CASE Declared = 1; spec/Confinement_A1_proof.tla:30 says where the successor differs. A recorded observation; nothing was owed on it
carrier: checkpoints/topak-genesis-checkpoint-G9-2026.10.02.md §3
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: commit 6cb155ab9b (2026.10.02, "Confinement Proof Run"), which last wrote spec/Confinement_proof.tla:226; commit c536e219e8 (2026.10.02, "topak contain wrapper"), which last wrote spec/Confinement_A1_proof.tla:30
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; source line 50
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0145

```text
id: FL-0145
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §3 bullet 4
kind: finding
severity: ungraded
statement: What writing the proofs found: unnamed module ASSUMEs are not used by the prover; the genesis facts in Anchor and BreakGlass are now lemmas, RulesFloorNV_rev5's three ASSUMEs proved with witnesses
against: spec/Anchor_proof.tla; spec/BreakGlass_proof.tla; spec/RulesFloorNV_rev5_proof.tla
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/Anchor_proof.tla:36 and spec/BreakGlass_proof.tla:29 LEMMA GenesisEntries; spec/proof-method.md:19-21; spec/README.md:127 'the module's three ASSUMEs as theorems'
carrier: spec/proof-method.md §1
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (6) is unchanged on main at ee92b93. For `ref`: commit d39ca5688a (2026.10.02, "Initial Anchor Proof Run"), which last wrote spec/Anchor_proof.tla:36; commit f5764a7fe4 (2026.10.02, "Anchor, BreakGlass, and FloorRouting Proof Runs"), which last wrote spec/BreakGlass_proof.tla:29; commit b6640e6f03 (2026.10.02, "Proof methods doc"), which last wrote spec/proof-method.md:19-21; and 1 earlier commit(s)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; source line 51
```

- CK-3: every line the evidence cites (6) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0226

```text
id: FL-0226
entered: 2026.11.29
source: derived/topak-federated-c2-proposal-assessment-2026.11.10.md
source_id: F1
kind: finding
severity: ungraded
statement: No interval has a stated origin: a remote checker can start an interval only at something it observes; if it is receipt, the link adversary moves the window; the release act is the worst case
against: the proposal's first revision; now ADR-0059 to ADR-0068
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0064.md:72-77 every interval counts from a named tick; decisions/ADR-0066.md:78-81; spec/PlaneClock.tla:68 M_RECEIPT; spec/Release.tla:72 M_LATEFIRST (all Proposed; R-4 qualifies it)
carrier: proposal 10b §15 (:1216, answered); ADR-0064 §3; ADR-0066 §4
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (12) is unchanged on main at ee92b93. For `ref`: commit 1a22a72fdf (2026.11.10, "Proposed: ADR-0059 to ADR-0068, the command-chain overlay"), which last wrote decisions/ADR-0064.md:72-77; commit baddd63fa1 (2026.11.10, "proof results and adr draft updates"), which last wrote decisions/ADR-0066.md:78-81, spec/PlaneClock.tla:68 and 1 more
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 233
```

- CK-3: every line the evidence cites (12) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0227

```text
id: FL-0227
entered: 2026.11.29
source: derived/topak-federated-c2-proposal-assessment-2026.11.10.md
source_id: F2
kind: finding
severity: ungraded
statement: 'Loss only subtracts' is inexact, and a stack may choose to be alone: nothing says which side of the governor the radio is on
against: the proposal's first revision; now ADR-0059 to ADR-0068
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0062.md:58 the governor holds the radio; :127 alone 'permits no actuation'; decisions/ADR-0068.md:78 T-0068-11 restated
carrier: proposal 10b §15 (:1217, answered); ADR-0062 §1, §5
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: commit 1a22a72fdf (2026.11.10, "Proposed: ADR-0059 to ADR-0068, the command-chain overlay"), which last wrote decisions/ADR-0062.md:58, decisions/ADR-0068.md:78
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 267
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0230

```text
id: FL-0230
entered: 2026.11.29
source: derived/topak-federated-c2-proposal-assessment-2026.11.10.md
source_id: §6 suggested entry 1
kind: suggested entry
severity: ungraded
statement: State each interval's origin (F1): a holder's request with a nonce for a lease, a handed-up nonce or log index for an intent, a governor's challenge for a release act; reword TM2's bound
against: the proposal's first revision; now ADR-0059 to ADR-0068
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0064.md:72-75 named ticks in place of nonces; decisions/ADR-0066.md:137 the governor's challenge 'Not taken'; decisions/ADR-0068.md:46 TM2 reworded
carrier: ADR-0064 §3; ADR-0066 §4
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (6) is unchanged on main at ee92b93. For `ref`: commit 1a22a72fdf (2026.11.10, "Proposed: ADR-0059 to ADR-0068, the command-chain overlay"), which last wrote decisions/ADR-0064.md:72-75, decisions/ADR-0066.md:137 and 1 more
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 336
```

- CK-3: every line the evidence cites (6) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0235

```text
id: FL-0235
entered: 2026.11.29
source: derived/topak-federated-c2-proposal-assessment-2026.11.10.md
source_id: §6 suggested entry 6
kind: suggested entry
severity: ungraded
statement: Say in TM1 that a stack may make its own vehicle alone, and say in §11 which side of the governor the link's endpoint is on (F2)
against: the proposal's first revision; now ADR-0059 to ADR-0068
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0062.md:58 the radio is on the governor's side, 'so a stack cannot make its own vehicle alone'; decisions/ADR-0068.md:89 A-0068-1
carrier: ADR-0062 §1
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: commit 1a22a72fdf (2026.11.10, "Proposed: ADR-0059 to ADR-0068, the command-chain overlay"), which last wrote decisions/ADR-0062.md:58, decisions/ADR-0068.md:89
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 345
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0238

```text
id: FL-0238
entered: 2026.11.29
source: derived/topak-federated-c2-swarm-trust-assessment-2026.11.10.md
source_id: Z1
kind: finding
severity: ungraded
statement: One path for information between vehicles, and no rate for it: the grain of an entry, a declared peer channel, and what an Observer on another vehicle reads and over what, are owed
against: the proposal's first revision; now ADR-0059 to ADR-0068
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0065.md:44-58 peer topics; decisions/ADR-0062.md:105 the extent; :175 the governors' radios carry the round's payloads to the Observer (Proposed)
carrier: proposal 10b §15 (:1219, answered); ADR-0062, ADR-0065
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (13) is unchanged on main at ee92b93. For `ref`: commit 1a22a72fdf (2026.11.10, "Proposed: ADR-0059 to ADR-0068, the command-chain overlay"), which last wrote decisions/ADR-0065.md:44-58, decisions/ADR-0062.md:105
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 243
```

- CK-3: every line the evidence cites (13) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0242

```text
id: FL-0242
entered: 2026.11.29
source: derived/topak-federated-c2-swarm-trust-assessment-2026.11.10.md
source_id: §6 suggested entry 1
kind: suggested entry
severity: ungraded
statement: State the grain of an entry for a vehicle, and what carries a round's payloads to an Observer on another vehicle (Z1); decide whether a declared peer channel between stacks is allowed
against: the proposal's first revision; now ADR-0059 to ADR-0068
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0062.md:105 extent; :175 payloads over the governors' radios; decisions/ADR-0065.md:60-68 a send is a Report to a declared topic
carrier: ADR-0062 §4, §8; ADR-0065
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (8) is unchanged on main at ee92b93. For `ref`: commit 1a22a72fdf (2026.11.10, "Proposed: ADR-0059 to ADR-0068, the command-chain overlay"), which last wrote decisions/ADR-0062.md:105, decisions/ADR-0065.md:60-68
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 363
```

- CK-3: every line the evidence cites (8) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0270

```text
id: FL-0270
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Should: Layers
kind: suggested entry
severity: ungraded
statement: Should: name each node's layer; add layers as needed
against: ADR-0057 §1
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/specification-graph.json:56 every node carries a layer; spec/specification-graph-results-2026.11.07.txt:4 (five of the ten layers hold no node)
carrier: ADR-0057 R1 (§14; Proposed)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: commit 7af24223f7 (2026.11.10, "specification graph"), which last wrote spec/specification-graph.json:56, spec/specification-graph-results-2026.11.07.txt:4
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 126
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0272

```text
id: FL-0272
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Should: Edges
kind: suggested entry
severity: ungraded
statement: Should: typed edges, each a premise, in one graph
against: ADR-0057 §3, §4, §8
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/specification-graph-results-2026.11.07.txt:3 and :5, 435 typed and pinned edges in spec/specification-graph.json; built at 9749dfa, it holds no node for ADR-0059..0068 or the eight overlay modules (grep -c: 0)
carrier: ADR-0057 R1 (§14; Proposed)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (1) is unchanged on main at ee92b93. For `ref`: commit 7af24223f7 (2026.11.10, "specification graph"), which last wrote spec/specification-graph-results-2026.11.07.txt:3
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 128
```

- CK-3: every line the evidence cites (1) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0273

```text
id: FL-0273
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Should: Grades
kind: suggested entry
severity: ungraded
statement: Should: inventory at each grade
against: ADR-0057 §5
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/specification-graph-results-2026.11.07.txt:107-109 'The inventory at every grade', each theorem with its grade and route
carrier: ADR-0057 R1 (§14; Proposed)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (3) is unchanged on main at ee92b93. For `ref`: commit 7af24223f7 (2026.11.10, "specification graph"), which last wrote spec/specification-graph-results-2026.11.07.txt:107-109
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 129
```

- CK-3: every line the evidence cites (3) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0275

```text
id: FL-0275
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Should: Twice-stated guarantees
kind: suggested entry
severity: ungraded
statement: Should: twice-stated guarantees listed with their type
against: ADR-0057 §6
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/specification-graph-results-2026.11.07.txt:70-74 lists the operator's envelope C1 to C9 with the type of each edge
carrier: ADR-0057 R1 (§14; Proposed)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (5) is unchanged on main at ee92b93. For `ref`: commit 7af24223f7 (2026.11.10, "specification graph"), which last wrote spec/specification-graph-results-2026.11.07.txt:70-74
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 131
```

- CK-3: every line the evidence cites (5) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0277

```text
id: FL-0277
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Should: Replay coverage
kind: suggested entry
severity: ungraded
statement: Should: stale and missing edges reported
against: ADR-0057 §8
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/specification-graph-results-2026.11.07.txt:9 'Stale edges: 8 of 435'; :52 clauses with no edge but the reference's own reading; :76 modules no theorem is checked in
carrier: ADR-0057 R1 (§14; Proposed)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (1) is unchanged on main at ee92b93. For `ref`: commit 7af24223f7 (2026.11.10, "specification graph"), which last wrote spec/specification-graph-results-2026.11.07.txt:9
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 133
```

- CK-3: every line the evidence cites (1) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0293

```text
id: FL-0293
entered: 2026.11.29
source: derived/topak-external-alignment-2026.10.09.md
source_id: §1.12 item 2
kind: suggested entry
severity: ungraded
statement: GOVERN 4.3, MANAGE 4.3, MEASURE 2.7's sharing clause: report the prover's two cases upstream; the one item here the custodian has decided against (item 104)
against: ADR-0046 A2; G11 item 104
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0046.md:473-479 'reported 2026.10.18 by the custodian, as tlaplus/tlapm#309 … and #310' (A3, Batch 39)
carrier: ADR-0046 A3; ADR-0045 A4 (Batch 39)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (7) is unchanged on main at ee92b93. For `ref`: Batch 39, commit 7719a2c900 (2026.11.03, "Batch 39 is ratified: ADR-0046 A3, ADR-0045 A4"), which last wrote decisions/ADR-0046.md:473-479
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 269
```

- CK-3: every line the evidence cites (7) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0294

```text
id: FL-0294
entered: 2026.11.29
source: derived/topak-external-alignment-2026.10.09.md
source_id: §1.12 item 3
kind: suggested entry
severity: ungraded
statement: MANAGE 1.4, MEASURE 1.1, GOVERN 4.2: a residual-risk statement against G11 (§1.6)
against: derived/topak-residual-risk-statement-2026.10.03.md
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: derived/topak-residual-risk-statement-2026.10.09.md:3-7 written against G11 and superseding the 10.03 statement (it predates Batch 39)
carrier: derived/README.md (index)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (5) is unchanged on main at ee92b93. For `ref`: commit 67cf5a476f (2026.10.09, "ADOPTERS_GUIDE_README.md and updated residual risk statem…"), which last wrote derived/topak-residual-risk-statement-2026.10.09.md:3-7
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 272
```

- CK-3: every line the evidence cites (5) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0297

```text
id: FL-0297
entered: 2026.11.29
source: derived/topak-external-alignment-2026.10.09.md
source_id: §1.12 item 6
kind: suggested entry
severity: ungraded
statement: ADR-0024's miscitation (Part III): its Consequences read 'fail together (Moon & Varshney §4.6; Knight & Leveson)'; blocking for any external draft, and still live
against: decisions/ADR-0024.md Consequences
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0024.md:205-206 struck and corrected inline; :328-329 E1 ratified 2026.11.02 (Batch 38)
carrier: ADR-0024 E1 (Batch 38)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and every line its evidence cites (2) is unchanged on main at ee92b93. For `ref`: Batch 38, commit d4eeb0dfba (2026.11.02, "Batch 38 is ratified: ADR-0024 E1"), which last wrote decisions/ADR-0024.md:205-206
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 276
```

- CK-3: every line the evidence cites (2) is unchanged at ab884240294c
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0931

```text
id: FL-0931
entered: 2026.11.29
source: derived/topak-adr-skills-comparison-2026.11.18.md
source_id: §8 suggested entry 4
kind: suggested entry
severity: ungraded
statement: For the open-findings register's next regeneration: SK-1 to SK-7.
against: the corpus at large (the item names no place)
state: appears addressed
checked_at: 02f3715d481fc41ad615e9133a9c3af680585d0f
evidence: findings/ledger.tsv:922-928: SK-1 to SK-7 are rows FL-0921 to FL-0927; regraded 2026.11.29 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.29): SK-1 to SK-7 are rows FL-0921 to FL-0927 of this ledger. For `ref`: commit 5fe7095c3c (2026.11.29, "ADR-0078 (Proposed): findings are kept in one living ledger…"), which entered them
disposition: 
disposed: 
ref: 
same_as: 
note: source line 317; the source names SK-1 (FL-0921), SK-2 (FL-0922), SK-3 (FL-0923), SK-4 (FL-0924), SK-5 (FL-0925), SK-6 (FL-0926), SK-7 (FL-0927)
```

- CK-3: every line the evidence cites (7) is unchanged at ab884240294c
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0921 (open, not dispositioned, not selected); FL-0922 (open, not dispositioned, not selected); FL-0923 (open, not dispositioned, not selected); FL-0924 (open, not dispositioned, not selected); FL-0925 (open, not dispositioned, not selected); FL-0926 (open, not dispositioned, not selected); FL-0927 (open, not dispositioned, not selected)

## Group 2: Proposed as applied, and lines the evidence cites have changed since the review's pin

*The heading is the selection maker's (assistant, 2026.11.29).*

> **Note by assistant, 2026.11.29:** The proposals say to read these before accepting: a line their evidence cites has changed since the grading.

**Group line (DS-4):** not offered: 5 row(s) with a warning (FL-0031, FL-0042, FL-0127, FL-0128, FL-0131).

### FL-0031

```text
id: FL-0031
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: CR-31
kind: stale sentence
severity: ungraded
statement: The state of record is a revision behind its own narrative, on the day both were cut: G9 says revision 12 stands and four tags do not exist; revision 13 and the tags exist; `README.md` still points at G8
against: G9 header and item 79; README.md
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: new, Low-Medium. Pin: the G9 erratum is recorded (checkpoints/README.md:52) and G10 corrected item 79 (checkpoints/topak-genesis-checkpoint-G10-2026.10.05.md:353); README points at G11 and revision 15 (README.md:20-21). The class continues under CR-25: G11 predates Batches 38 and 39 and ADR-0056 to 0068, and the index still says 'as of ... G11' (decisions/README.md:3)
carrier: checkpoints/README.md errata; G11 item 100
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and 2 of the 5 lines its evidence cites have changed since the pin; read before accepting. For `ref`: commit a77d226932 (2026.10.09, "Narrative against G11: ToO revision 15, glossary, archite…"), which last wrote README.md:20-21; commit 029a31b66a (2026.10.05, "Genesis Checkpoint G10"), which last wrote checkpoints/topak-genesis-checkpoint-G10-2026.10.05.md:353; commit e18eddb656 (2026.10.02, "Register repointed, the A2.5 line, and three derived docu…"), which last wrote checkpoints/README.md:52; and 1 earlier commit(s)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 407
```

- CK-3: **warning.** 2 of the 5 lines the evidence cites have changed since bbda6211a32a
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried by open-list item 100, which G12 gives as '**Discharged** at `a77d226`: revision 15'

### FL-0042

```text
id: FL-0042
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: §8 item 3
kind: suggested entry
severity: ungraded
statement: Write the residual-risk statement (CR-35) from the text that already exists
against: the MANAGE 1.4 statement (derived/)
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: third on the list. Pin: written twice, the current one against G11 (derived/topak-residual-risk-statement-2026.10.09.md:3-7; derived/README.md:34, :43). The ToO still calls it unwritten (narrative/theory-of-operation.md:1897)
carrier: derived/README.md; derived/topak-feature-list-2026.11.05.md §16 (the stale ToO sentence)
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and 1 of the 7 lines its evidence cites have changed since the pin; read before accepting. For `ref`: commit 67cf5a476f (2026.10.09, "ADOPTERS_GUIDE_README.md and updated residual risk statem…"), which last wrote derived/topak-residual-risk-statement-2026.10.09.md:3-7, derived/README.md:34; commit 5244aab0b6 (2026.09.30, "G6, ToO rev10"), which last wrote narrative/theory-of-operation.md:1897
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; source line 459
```

- CK-3: **warning.** 1 of the 7 lines the evidence cites have changed since bbda6211a32a
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0127

```text
id: FL-0127
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §1 bullet 1
kind: stale sentence
severity: ungraded
statement: Repoint the register. README.md:20 still names revision 12 and G8; G9 item 79 says four tags do not exist, and they all exist on origin, as does ToO-rev13 (CR-31)
against: README.md; G9 item 79
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: README.md:20-21 names revision 15 and G11; checkpoints/README.md:52 records the G9 erratum. README.md:20 now cites tag ToO-rev15, which `git tag` in this clone does not list
carrier: G11 item 79 (corrected at G10); item 100 for today's tags
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and 3 of the 4 lines its evidence cites have changed since the pin; read before accepting. For `ref`: commit a77d226932 (2026.10.09, "Narrative against G11: ToO revision 15, glossary, archite…"), which last wrote README.md:20-21, README.md:20; commit e18eddb656 (2026.10.02, "Register repointed, the A2.5 line, and three derived docu…"), which last wrote checkpoints/README.md:52
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 19
```

- CK-3: **warning.** 3 of the 4 lines the evidence cites have changed since bbda6211a32a
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0128

```text
id: FL-0128
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §1 bullet 2
kind: suggested entry
severity: ungraded
statement: Add the ADR-0029 A2.5 ledger line: whether a bootstrap reviewer is engaged and the digest of the last review pass. Writing 'none, none' is honest
against: checkpoint §4 (ADR-0029 A2.5)
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:257-262 carries both fields, each 'None'; checkpoints/README.md:54-65 keeps the line
carrier: G11 §4
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and 1 of the 15 lines its evidence cites have changed since the pin; read before accepting. For `ref`: commit ce8f4604db (2026.10.09, "Genesis Checkpoint G11"), which last wrote checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:257-262; commit e18eddb656 (2026.10.02, "Register repointed, the A2.5 line, and three derived docu…"), which last wrote checkpoints/README.md:54-65
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 20
```

- CK-3: **warning.** 1 of the 15 lines the evidence cites have changed since bbda6211a32a
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0131

```text
id: FL-0131
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §1 bullet 5
kind: suggested entry
severity: ungraded
statement: Write the residual-risk statement: it discharges MANAGE 1.4, MEASURE 2.6, GOVERN 4.2 and the T_irrev declaration at once
against: derived/ (a new statement)
state: appears addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: derived/README.md:34 (10.03 statement) and :43 (10.09 statement, current); narrative/theory-of-operation.md:1897 still says it 'is unwritten'
carrier: derived/topak-feature-list-2026.11.05.md §16 (ToO §10 row) for the stale sentence
proposed: applied (assistant, 2026.11.29): the annex graded it appears addressed at the pin, and 1 of the 2 lines its evidence cites have changed since the pin; read before accepting. For `ref`: commit 67cf5a476f (2026.10.09, "ADOPTERS_GUIDE_README.md and updated residual risk statem…"), which last wrote derived/README.md:34; commit 5244aab0b6 (2026.09.30, "G6, ToO rev10"), which last wrote narrative/theory-of-operation.md:1897
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 23
```

- CK-3: **warning.** 1 of the 2 lines the evidence cites have changed since bbda6211a32a
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

## Group 3: Proposed as applied because the source's own commit made the change

*The heading is the selection maker's (assistant, 2026.11.29).*

> **Note by assistant, 2026.11.29:** S-1 to S-3 of the shortest-path document; the fixes were checked in the reference's scripts on main.

**Group line (DS-4):** not offered: 3 row(s) with a warning (FL-0932, FL-0933, FL-0934).

### FL-0932

```text
id: FL-0932
entered: 2026.11.29
source: derived/topak-shortest-path-to-poc-2026.11.26.md
source_id: S-1
kind: finding
severity: ungraded
statement: `smoke.py` stopped at its first print with `KeyError: 'note'`
against: smoke.py
state: appears addressed
checked_at: d0d2bcafac6ca577130dcf2bfbb9210954d4db32
evidence: the source says its own commit made the change (line 100): The script prints `because`; not checked by a second reader
carrier: none
proposed: applied (assistant, 2026.11.29): the source's own commit, d0d2bca, made the change, and on main at ee92b93 `smoke.py` reads no `note` key and prints `because`. For `ref`: commit d0d2bcafac (2026.11.26, "Reference dev scripts: the two-command smoke path runs as…"), the source's own commit
disposition: 
disposed: 
ref: 
same_as: 
note: source line 100
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0933

```text
id: FL-0933
entered: 2026.11.29
source: derived/topak-shortest-path-to-poc-2026.11.26.md
source_id: S-2
kind: finding
severity: ungraded
statement: `dev-init.sh` failed, silently, on a machine with no Docker daemon
against: build-bundle.sh; dev-init.sh
state: appears addressed
checked_at: d0d2bcafac6ca577130dcf2bfbb9210954d4db32
evidence: the source says its own commit made the change (line 101): `build-bundle.sh` reuses a tarball already present under the revision it computes. `dev-init.sh` shows the build's output when the build fails; not checked by a second reader
carrier: none
proposed: applied (assistant, 2026.11.29): the source's own commit, d0d2bca, made the change, and on main at ee92b93 `build-bundle.sh` reuses a tarball already under the revision, and `dev-init.sh` prints the build's output when it fails. For `ref`: commit d0d2bcafac (2026.11.26, "Reference dev scripts: the two-command smoke path runs as…"), the source's own commit
disposition: 
disposed: 
ref: 
same_as: 
note: source line 101
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0934

```text
id: FL-0934
entered: 2026.11.29
source: derived/topak-shortest-path-to-poc-2026.11.26.md
source_id: S-3
kind: finding
severity: ungraded
statement: A second `smoke.py` was refused at the grant, or met a replica that was not yet listening
against: state.rs; smoke.py
state: appears addressed
checked_at: d0d2bcafac6ca577130dcf2bfbb9210954d4db32
evidence: the source says its own commit made the change (line 102): The script takes the next round the seat has not had, puts the round in the draft so each run submits a new artifact, and waits until every replica answers `status` and one leads; not checked by a second reader
carrier: none
proposed: applied (assistant, 2026.11.29): the source's own commit, d0d2bca, made the change, and on main at ee92b93 `smoke.py` takes the next round the seat has not had and waits on each replica's `status`. For `ref`: commit d0d2bcafac (2026.11.26, "Reference dev scripts: the two-command smoke path runs as…"), the source's own commit
disposition: 
disposed: 
ref: 
same_as: 
note: source line 102
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
