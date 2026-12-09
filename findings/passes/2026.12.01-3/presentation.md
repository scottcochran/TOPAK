# Findings ledger: a presentation for disposition

Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git at
the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.

- **Ledger:** `findings/ledger.tsv` at `a52eda077a13c7577d51821fedd25bcf49b07397` (181550d8e9482f1f)
- **Presenter:** `tools/findings-present.py`, sha256 `713bb1236263c7f3454b756b3b80ad683939a8d37d83d3ac9a7ecffbc04cd6f2`
- **Selection:** `selection.txt`, sha256 `32b73ce20b797985072c627ae0d6208e36c0113538a131486d5cf66179ae888f`
- **Latest checkpoint:** SHA256SUMS-G12 at `0a1bc8d`

## The selection, in its maker's words

- **By:** assistant, 2026.12.01
- **Filter:** every undecided row that already has a carried proposal (written 2026.11.30, shown in pass 2026.11.30-1 and left undecided there), with its carrier looked up again on main at a52eda0
- **Rows selected:** 35, in 3 group(s)

## What the selection leaves out (SE-4)

- **Rows with no disposition that are not selected, nor shown under a selected row: 665.** By severity: High 1 · Medium-High 11 · Medium 85 · Low-Medium 179 · Low 178 · ungraded 211.
- **High or Medium-High among them: 12.** FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596, FL-0624, FL-0625, FL-0676, FL-0677, FL-0678, FL-0718.
- **Rows tied to a selected row that are not selected: 3.** FL-0188, FL-0229, FL-0306.

## Group 1: Taken back on 2026.11.29, second look

*The heading is the selection maker's (assistant, 2026.12.01).*

> **Note by assistant, 2026.12.01:** FL-0327 is proposed carried by gaps rows I48 and G10. What stays owed is a mark on row I9 itself.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0327

```text
id: FL-0327
entered: 2026.11.29
source: mechanism/GAPS-AND-ASSUMPTIONS.md
source_id: I9
kind: stale sentence
severity: ungraded
statement: Break-glass: roster keys sign approvals scoped to (seat, epoch); quorum k is issued; approvals lapse at the next epoch.
against: mechanism/ break-glass
state: superseded
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: mechanism/crates/topak-core/src/state.rs:1044 a BreakGlassApprove entry is Rejected; same file :107 I48 X1 is retired and an activation grants one lease; :130 G10 'this row's stand-in no longer exists here'. I9 itself is unmarked
carrier: GAPS I48, G10
proposed: not accepted (the custodian, 2026.11.29, in session): the assistant had proposed declined; the gaps register is a living file, and its row I9 is still there and unmarked, so declining would leave the stale row untracked. Second look (assistant, 2026.11.30): carried, by the carrier this row names: gaps register rows I48, G10, there on main; the register has changed since the pin, so read its rows. I48 and G10 state the retirement; what stays owed is a mark on row I9 itself, which is an edit under mechanism/ and so moves the reference manifest (FL-0734 is the same debt, found by the annex). For `ref`: the debt its carrier names: gaps register rows I48, G10, there on main; the register has changed since the pin, so read its rows; what stays owed is a mark on row I9 itself
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 70
```

- CK-3: every line the evidence cites (1) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

## Group 2: Proposed carried: the carrier names the finding's debt

*The heading is the selection maker's (assistant, 2026.12.01).*

> **Note by assistant, 2026.12.01:** Every carrier was looked up again on 2026.12.01: no item named is closed in any cut to G12, every record is there, ADR-0033 A18 and ADR-0045 A5 are still Pending.

**Group line (DS-4):** not offered: 3 row(s) with a warning (FL-0079, FL-0095, FL-0104).

### FL-0015

```text
id: FL-0015
entered: 2026.11.29
source: derived/topak-critical-review-2026.09.16.md
source_id: CR-15
kind: gap
severity: ungraded
statement: ADR-0009's 'must never justify data-plane autonomy in irreversible domains' has no mechanism behind it: nothing in the alphabet types reversibility
against: ADR-0009; ADR-0032 §4
state: partly addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: open; T_irrev declared for no effect class (derived/topak-critical-review-2026.10.02.md:389). Pin: the sentence stands with nothing in force behind it (decisions/ADR-0009.md:47); the entry schema in force has five parts and no effect class (decisions/ADR-0049.md:64); T_irrev is still declared for no class (derived/topak-residual-risk-statement-2026.10.09.md:348). A Proposed overlay, not the archetype, adds an `effect` part and a release seat (decisions/ADR-0062.md:82; decisions/ADR-0066.md:11, :45)
carrier: ToO §13 A10; derived/topak-residual-risk-statement-2026.10.09.md §5; ADR-0066 (Proposed)
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0066, unchanged since the pin. For `ref`: the debt its carrier names: ADR-0066, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 155
```

- CK-3: every line the evidence cites (6) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0038

```text
id: FL-0038
entered: 2026.11.29
source: derived/topak-critical-review-2026.10.02.md
source_id: CR-38
kind: gap
severity: ungraded
statement: The forensic record and TACIP's root-cause requirement pull in opposite directions; a deployment under TACIP would need a declared position on 8.2, and ADR-0023's schema has no field for it
against: ADR-0020; ADR-0004; ADR-0023 §6
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: 10.02: new, Low-Medium. Pin: confirmed. ADR-0023 §6 has fields 6a, 6b and 6c and no such field (decisions/ADR-0023.md:47-51); no record states the position (grep 'root-cause' over decisions/ finds decisions/ADR-0020.md:80-83 and decisions/ADR-0019.md:21 only); later documents say it has no home (derived/topak-external-alignment-2026.10.09.md:346-347; derived/topak-feature-list-2026.11.05.md:422 'nothing in any record')
carrier: derived/topak-feature-list-2026.11.05.md F2.60; derived/topak-residual-risk-statement-2026.10.09.md:242; G11 item 64
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 64, not closed in any cut to G12 (last stated at G10). For `ref`: the debt its carrier names: open-list item 64, not closed in any cut to G12 (last stated at G10)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 415
```

- CK-3: every line the evidence cites (10) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0076

```text
id: FL-0076
entered: 2026.11.29
source: derived/topak-format-and-schema-inventory-2026.10.03.md
source_id: finding 30
kind: finding
severity: ungraded
statement: Nothing records T_irrev, W, L or D, in a record's values, the values file or the reference. The budget is a form (ADR-0032 §4); there is no field for a deployment to write the numbers into
against: ADR-0032 §4; floor/genesis-values.json
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: no T_irrev in floor/*.json or mechanism/crates (grep); decisions/ADR-0032.md:149 and :159 still owe the effect classes and their T_irrev; decisions/ADR-0023.md does not mention T_irrev (grep)
carrier: ADR-0032 open obligations; derived/topak-residual-risk-statement-2026.10.09.md §5; ToO A10
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0032, unchanged since the pin. For `ref`: the debt its carrier names: ADR-0032, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 923
```

- CK-3: every line the evidence cites (1) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0079

```text
id: FL-0079
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 1.3
kind: gap
severity: ungraded
statement: Delegation, chains and attenuation: a principal cannot create a subordinate, so there is no chain to bound. Needs a record that models delegation or states its prohibition as the position
against: no record; ADR-0037, ADR-0031
state: partly addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0054.md:70 and :378 state the prohibition as the position, in a Proposed record (decisions/README.md:67); narrative/theory-of-operation.md:598 says so under a Proposed heading
carrier: G11 items 51, 101; derived/topak-feature-list-2026.11.05.md §12 row 3
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list items 51, 101, not closed in any cut to G12 (last stated at G9, G12). For `ref`: the debt its carrier names: open-list items 51, 101, not closed in any cut to G12 (last stated at G9, G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 43
```

- CK-3: **warning.** 1 of the 3 lines the evidence cites have changed since bbda6211a32a
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0094

```text
id: FL-0094
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 3.2
kind: gap
severity: ungraded
statement: No refinement to code: every property for a running deployment is conditional on T-0045-28; trace validation is stage one; no reproducible build fixes what was traced (T-0045-30)
against: ADR-0045 T-0045-28, T-0045-30
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0045.md:337-339 stage 1 only, stages 2 and 3 and the reproducible build owed; checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:331 stage one behind the tree
carrier: G11 item 56; derived/topak-feature-list-2026.11.05.md §12 row 1
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 56, not closed in any cut to G12 (last stated at G12). For `ref`: the debt its carrier names: open-list item 56, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 76
```

- CK-3: every line the evidence cites (4) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0095

```text
id: FL-0095
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 3.3
kind: gap
severity: ungraded
statement: Observer collusion: every liveness fact is the Observer's own heartbeat and watermark, so one that lies about keeping up is indistinguishable. Rows 1.4 and 2.3 are the two covers and neither is in force
against: ADR-0039 §5; ToO A13
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: narrative/theory-of-operation.md:2229 A13; both covers still Proposed (decisions/README.md:48 ADR-0035, :64 ADR-0051); checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:382
carrier: G11 §8; G11 items 20 and 97; derived/topak-feature-list-2026.11.05.md §12 row 16
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list items 20, 97, not closed in any cut to G12 (last stated at G10, G11). For `ref`: the debt its carrier names: open-list items 20, 97, not closed in any cut to G12 (last stated at G10, G11)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 77; carrier reworded 2026.11.30 (assistant) so the lint can look its items up, nothing added or dropped; was: G11 §8, items 20 and 97; derived/topak-feature-list-2026.11.05.md §12 row 16
```

- CK-3: **warning.** 1 of the 3 lines the evidence cites have changed since bbda6211a32a
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0097

```text
id: FL-0097
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 4.1
kind: exposure
severity: ungraded
statement: Replicas are crash-fault, not Byzantine: a compromised replica can propose an admit no floor evaluated; mutual authentication stops impersonation only
against: ADR-0045 §6; ADR-0033 §3
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: mechanism/GAPS-AND-ASSUMPTIONS.md:62 (I1); narrative/theory-of-operation.md:2146; mechanism/crates/topak-node/src/net.rs:6 replica frames unauthenticated; ADR-0061's Byzantine plane is a Proposed overlay (decisions/README.md:74)
carrier: G11 item 23; derived/topak-feature-list-2026.11.05.md §12 row 12
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 23, not closed in any cut to G12 (last stated at G9). For `ref`: the debt its carrier names: open-list item 23, not closed in any cut to G12 (last stated at G9)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 88
```

- CK-3: every line the evidence cites (4) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0101

```text
id: FL-0101
entered: 2026.11.29
source: derived/topak-design-gap-assessment-2026.10.03.md
source_id: 4.5
kind: exposure
severity: ungraded
statement: Rung 1 trusts the host, by construction; both rung-1 profiles declare a failing conjunct and say so
against: ADR-0036; ADR-0034
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: mechanism/GAPS-AND-ASSUMPTIONS.md:121 (G1) a host process 'confines nothing, and its profile says so'; decisions/ADR-0036.md:11 Proposed
carrier: G11 item 1; derived/topak-feature-list-2026.11.05.md §12 row 19
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 1, not closed in any cut to G12 (last stated at G12). For `ref`: the debt its carrier names: open-list item 1, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 92
```

- CK-3: every line the evidence cites (2) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0104

```text
id: FL-0104
entered: 2026.11.29
source: derived/topak-external-and-competitive-assessment-2026.10.05.md
source_id: §10 row 3
kind: suggested entry
severity: ungraded
statement: Delegation: prohibition as position, or an attenuation model. New record; ADR-0037, ADR-0031. High
against: new record; ADR-0037; ADR-0031
state: partly addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0054.md:70 and :378 take the prohibition as the position, Proposed (decisions/README.md:67); narrative/theory-of-operation.md:598
carrier: G11 items 51, 101; derived/topak-feature-list-2026.11.05.md §12 row 3
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list items 51, 101, not closed in any cut to G12 (last stated at G9, G12). For `ref`: the debt its carrier names: open-list items 51, 101, not closed in any cut to G12 (last stated at G9, G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 903
```

- CK-3: **warning.** 1 of the 3 lines the evidence cites have changed since bbda6211a32a
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0105

```text
id: FL-0105
entered: 2026.11.29
source: derived/topak-external-and-competitive-assessment-2026.10.05.md
source_id: §10 row 4
kind: suggested entry
severity: ungraded
statement: Floor-fitness test text: ADR-0030 A3; ADR-0029 §5 step 6. High, carried since 09.12
against: ADR-0030 A3; ADR-0029 §5 step 6
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0030.md:17-18 'It does not give it a test'; decisions/ADR-0029.md:128 'this record does not say how a reviewer tests that'
carrier: G11 item 87; derived/topak-feature-list-2026.11.05.md §12 row 14
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 87, not closed in any cut to G12 (last stated at G10). For `ref`: the debt its carrier names: open-list item 87, not closed in any cut to G12 (last stated at G10)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 904
```

- CK-3: every line the evidence cites (3) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0147

```text
id: FL-0147
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §3 bullet 6
kind: exposure
severity: ungraded
statement: Exposed about the proofs: same hand, one day. Fifteen modules, 3,036 obligations, every hypothesis derived from the mutations by the author of both; G9's honest reporting is a report, not a review
against: spec/ proof modules; ADR-0046
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:261 no reviewer engaged, :83-85 every text since G10 the drafter's; thirty proof modules now listed (spec/README.md:127-156)
carrier: G11 §4, §8; G11 item 66
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 66, not closed in any cut to G12 (last stated at G12). For `ref`: the debt its carrier names: open-list item 66, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 56; carrier reworded 2026.11.30 (assistant) so the lint can look its items up, nothing added or dropped; was: G11 §4, §8, item 66
```

- CK-3: every line the evidence cites (31) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0151

```text
id: FL-0151
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §3 bullet 10
kind: exposure
severity: ungraded
statement: Exposed about the proofs: proved of the modules, not of the reference; ContainedMeansConfined and ContestedStopped are void at the reference; Mechanism.tla is a trace replay, unproved by design
against: ADR-0045 T-0045-28; ADR-0045 Annex B
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:366-367 'Neither is a claim about the running reference'; decisions/ADR-0045.md:337; no Mechanism_proof.tla among spec/*_proof.tla (ls)
carrier: G11 item 56, §8
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 56, not closed in any cut to G12 (last stated at G12). For `ref`: the debt its carrier names: open-list item 56, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 60
```

- CK-3: every line the evidence cites (3) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0154

```text
id: FL-0154
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §12 row 2
kind: exposure
severity: ungraded
statement: Nothing is independently reviewed, and there is no information barrier: every text since G10 was drafted by the assistant with the code in view; no criterion covers assisted drafting
against: ADR-0029 A2; G11 §4, §8
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:363; decisions/ADR-0057.md:390 all 31 modules' edges up are read by the drafter (2026.11.07); decisions/ADR-0068.md:131 reader item with no state
carrier: G11 item 66; the reader item of every record ADR-0057 to ADR-0068
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 66, not closed in any cut to G12 (last stated at G12); ADR-0057, ADR-0068, unchanged since the pin. For `ref`: the debt its carrier names: open-list item 66, not closed in any cut to G12 (last stated at G12); ADR-0057, ADR-0068, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 1040
```

- CK-3: every line the evidence cites (3) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0164

```text
id: FL-0164
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §12 row 12
kind: exposure
severity: ungraded
statement: The replicas are crash-recovery, and the transport is unauthenticated: a compromised replica forges admits; mutual authentication is delegated and unbuilt
against: ADR-0045 T-0045-1; ADR-0033 §3
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0045.md:358 T-0045-1 'Crash-fault only'; narrative/theory-of-operation.md:2146 item 9 (ADR-0059 §5, Proposed, asks Byzantine agreement of an exposed plane only)
carrier: ToO §12 item 9; ADR-0045 T-0045-1 residual
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0045, unchanged since the pin. For `ref`: the debt its carrier names: ADR-0045, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 1050
```

- CK-3: every line the evidence cites (2) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0167

```text
id: FL-0167
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §12 row 15
kind: exposure
severity: ungraded
statement: The prover is unsound in two known ways, and no check detects the first; reported upstream and unfixed as of 2026.11.03
against: ADR-0046 A2, A3; T-0045-31
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0046.md:473-480 reported 2026.10.18 as tlaplus/tlapm#309 and #310, 'neither is fixed as of 2026.11.03', the check for the first case 'owed as before'
carrier: G11 item 104; ADR-0046 A3 (Batch 39)
proposed: carried (assistant, 2026.11.30): by the carrier this row names: open-list item 104, not closed in any cut to G12 (last stated at G12); ADR-0046, unchanged since the pin. For `ref`: the debt its carrier names: open-list item 104, not closed in any cut to G12 (last stated at G12); ADR-0046, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 1053
```

- CK-3: every line the evidence cites (8) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0261

```text
id: FL-0261
entered: 2026.11.29
source: derived/topak-sdd-alternatives-assessment-2026.11.06.md
source_id: §4 suggested entry 1
kind: suggested entry
severity: ungraded
statement: JSON Schema nodes for the lease, the allowlist entry and the tool result, with a Specmatic-shaped check in the mechanism's tests; gives ADR-0057 §9's 'when a record next touches it' a date
against: ADR-0057 §9 (Proposed)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/specification-graph-results-2026.11.07.txt:4 'interface 0' nodes; no *.schema.json is tracked outside derived/ (git ls-files); decisions/ADR-0057.md:216-217 still 'when a record next touches it'
carrier: ADR-0057 §9 (no date); ADR-0058 open obligations
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0057, ADR-0058, unchanged since the pin. For `ref`: the debt its carrier names: ADR-0057, ADR-0058, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 68
```

- CK-3: every line the evidence cites (3) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0266

```text
id: FL-0266
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §9 question 1
kind: question
severity: ungraded
statement: Is the order of edge types total? Executed against generated, and proved of a reading against replayed, are the doubtful pairs (ADR-0057 finding 4)
against: ADR-0057 §3
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0057.md:354-356 finding 4 stands as written; :403 the custodian's reading of the order is owed
carrier: ADR-0057 finding 4 and open obligations
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0057, unchanged since the pin. For `ref`: the debt its carrier names: ADR-0057, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 166
```

- CK-3: every line the evidence cites (3) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0274

```text
id: FL-0274
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Should: Drift
kind: suggested entry
severity: ungraded
statement: Should: clause pins
against: ADR-0057 §7; ADR-0033 §7
state: partly addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/clauses.py pins clauses inside the graph; mechanism/corpus-pins.sha256:1 is still one line per file; decisions/ADR-0033.md:1171 A18 pending, 'No run'
carrier: ADR-0033 A18 (pending); ADR-0057 §7
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0033, ADR-0057 (ADR-0033 changed since the pin, so read its entry); ADR-0033 A18 is still Pending in its History. For `ref`: the debt its carrier names: ADR-0033, ADR-0057 (ADR-0033 changed since the pin, so read its entry); ADR-0033 A18 is still Pending in its History
disposition: 
disposed: 
ref: 
same_as: 
note: basis: pending; source line 130
```

- CK-3: every line the evidence cites (2) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0276

```text
id: FL-0276
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Should: Model to code
kind: suggested entry
severity: ungraded
statement: Should: T-0045-28 as a derived premise with every route
against: ADR-0057 §4; ADR-0045 §3
state: partly addressed
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/specification-graph.json:11206 reaches-code(…) premises; decisions/ADR-0057.md:368-374 two edges that reach the code are not counted as routes; decisions/ADR-0045.md:25 A5 pending
carrier: ADR-0057 findings 7 and 8; ADR-0045 A5 (pending)
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0045, ADR-0057, unchanged since the pin; ADR-0045 A5 is still Pending in its History. For `ref`: the debt its carrier names: ADR-0045, ADR-0057, unchanged since the pin; ADR-0045 A5 is still Pending in its History
disposition: 
disposed: 
ref: 
same_as: 
note: basis: pending; source line 132
```

- CK-3: every line the evidence cites (9) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0279

```text
id: FL-0279
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Could: Guarantees
kind: suggested entry
severity: ungraded
statement: Could: GSN export
against: ADR-0057 §11
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0057.md:235 still under 'Could (not decided here)'; no GSN artifact is tracked (git grep outside derived/ hits record text only)
carrier: ADR-0057 §11 (could, not decided)
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0057, unchanged since the pin. For `ref`: the debt its carrier names: ADR-0057, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 127
```

- CK-3: every line the evidence cites (1) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0283

```text
id: FL-0283
entered: 2026.11.29
source: derived/topak-specification-graph-2026.11.06.md
source_id: §6 Could: Model to code
kind: suggested entry
severity: ungraded
statement: Could: Aeneas extraction; Verus or Kani locally
against: ADR-0057 §11; mechanism/lean
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0057.md:240; 'Aeneas', 'Verus' and 'Kani' occur outside derived/ only in record, narrative and diagram text (git grep), in no tool, pin or script
carrier: ADR-0057 §11 (could, not decided)
proposed: carried (assistant, 2026.11.30): by the carrier this row names: ADR-0057, unchanged since the pin. For `ref`: the debt its carrier names: ADR-0057, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 132
```

- CK-3: every line the evidence cites (1) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

## Group 3: Proposed carried in part: the carrier cell itself limits the cover

*The heading is the selection maker's (assistant, 2026.12.01).*

> **Note by assistant, 2026.12.01:** The carrier is live, and the cell says it covers part of the finding or a fact beside it. The part the cell says is "nowhere" has no other carrier.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0069

```text
id: FL-0069
entered: 2026.11.29
source: derived/topak-format-and-schema-inventory-2026.10.03.md
source_id: finding 23
kind: finding
severity: ungraded
statement: Erase exists in schema S, the floor (X2, F) and the gates, and nowhere else; Rules.erasure_roster is never read. Three S attributes are read by no policy (Lease.rulesEpoch, Tool.digest, VoteCtx.epoch)
against: floor/genesis.cedarschema; floor/genesis-floor.cedar; mechanism/crates/topak-core/src/rules.rs
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: floor/genesis.cedarschema:112 Erase, :33 Tool.digest, :55 Lease.rulesEpoch, :71 VoteCtx.epoch; floor/genesis-floor.cedar:54 and :129 read context.epoch for Emit and Report only, :74 context.rulesEpoch; no Erase in mechanism/crates; mechanism/crates/topak-core/src/rules.rs:104 erasure_roster, set None in tests only
carrier: GAPS G11 (erasure unbuilt); the three unread attributes nowhere
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: gaps register row G11, there on main; the register has changed since the pin, so read its rows. The carrier cell itself limits the cover, so read it before deciding: "GAPS G11 (erasure unbuilt); the three unread attributes nowhere". For `ref`: the debt its carrier names, in part: gaps register row G11, there on main; the register has changed since the pin, so read its rows
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; source line 896
```

- CK-3: every line the evidence cites (3) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0136

```text
id: FL-0136
entered: 2026.11.29
source: derived/topak-assessment-2026.10.03.md
source_id: §2 item 1
kind: gap
severity: ungraded
statement: No second reader: the pending A2, A7 and A8 have their code, modules, proofs, mutation tests and traces from the same hand in one day. Nothing in the repository can close it
against: ADR-0029 A2; the corpus
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:261-262 reviewer engaged 'None', last pass 'None'; decisions/ADR-0024.md:329 (Batch 38) 'Not reviewed by a reader other than the drafter'
carrier: G11 §4 (A2.5 line), §8; G11 item 66; not an open-list item of its own
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: open-list item 66, not closed in any cut to G12 (last stated at G12). The carrier cell itself limits the cover, so read it before deciding: "G11 §4 (A2.5 line), §8; G11 item 66; not an open-list item of its own". For `ref`: the debt its carrier names, in part: open-list item 66, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 33; carrier reworded 2026.11.30 (assistant) so the lint can look its items up, nothing added or dropped; was: G11 §4 (A2.5 line), §8, item 66; not an open-list item of its own
```

- CK-3: every line the evidence cites (3) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0169

```text
id: FL-0169
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §12 row 17
kind: exposure
severity: ungraded
statement: A stall replaces escalation, and nothing alerts a person
against: ADR-0039 §2; ToO §5.4
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: narrative/theory-of-operation.md:2203 item 21, 'The design's answer to failure is to stall'; no 'alert', 'escalat' or 'notif' anywhere in the file (grep -i)
carrier: derived/topak-residual-risk-statement-2026.10.09.md §1.14; G11 item 105 in part
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: open-list item 105, not closed in any cut to G12 (last stated at G11). The carrier cell itself limits the cover, so read it before deciding: "derived/topak-residual-risk-statement-2026.10.09.md §1.14; G11 item 105 in part". For `ref`: the debt its carrier names, in part: open-list item 105, not closed in any cut to G12 (last stated at G11)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 1055
```

- CK-3: every line the evidence cites (1) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0249

```text
id: FL-0249
entered: 2026.11.29
source: derived/topak-openai-math-tranche-2026.10.10.md
source_id: §5 suggested entry 1
kind: suggested entry
severity: ungraded
statement: ADR-0053, open obligations: name Comparator's lean4export + external-kernel route as the candidate for 'an independent kernel for the replay', beside lean4lean; record the axiom allowlist per package
against: ADR-0053 open obligations
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/ADR-0053.md:456 names lean4lean only; 'Comparator' and 'lean4export' occur nowhere outside derived/ (git grep -i)
carrier: G11 item 107 (the independent kernel; not Comparator)
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: open-list item 107, not closed in any cut to G12 (last stated at G12). The carrier cell itself limits the cover, so read it before deciding: "G11 item 107 (the independent kernel; not Comparator)". For `ref`: the debt its carrier names, in part: open-list item 107, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; source line 158
```

- CK-3: every line the evidence cites (1) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0253

```text
id: FL-0253
entered: 2026.11.29
source: derived/topak-safety-liveness-quorum-lattice-2026.11.05.md
source_id: What it would take, item 1
kind: suggested entry
severity: ungraded
statement: Columns in the binding table: Kind (□ or ~>), Fairness, Network, Quorum (capture, loss); the liveness modules have no rows yet, so they would be the first to use them
against: spec/theorem-premise-binding.md
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: spec/theorem-premise-binding.md:37 the header has none of the four columns; no row names Coupling_live or Emergency_live (grep)
carrier: G11 item 90 (the missing rows only)
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: open-list item 90, not closed in any cut to G12 (last stated at G12). The carrier cell itself limits the cover, so read it before deciding: "G11 item 90 (the missing rows only)". For `ref`: the debt its carrier names, in part: open-list item 90, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 92
```

- CK-3: every line the evidence cites (1) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0516

```text
id: FL-0516
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/E.md
source_id: E-12
kind: finding
severity: Low-Medium
statement: Three layers give three counts for stage 1's evidence, and Annex B's is the oldest: 21 traces and ten pinned modules against 82 traces and nineteen
against: decisions/ADR-0045.md:486 (and decisions/ADR-0045.md:474; spec/theorem-premise-binding.md:81)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: the lines under against; the verifier's verdict: confirmed
carrier: G11 item 56 (for the rerun only)
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: open-list item 56, not closed in any cut to G12 (last stated at G12). The carrier cell itself limits the cover, so read it before deciding: "G11 item 56 (for the rerun only)". For `ref`: the debt its carrier names, in part: open-list item 56, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; fix belongs in: decisions/ADR-0045.md Annex B (T-0045-28, T-0045-11); spec/theorem-premise-binding.md row `TraceMatches`; bears on FL-0188 (S031, found)
```

- CK-3: every line the evidence cites under `against`, as the evidence says, (3) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** what it is against still reads the same: all 3 line(s) unchanged since the grading
- CK-9 (if carried): the carrier is there and open
- Tied rows: FL-0188 (open, not dispositioned, not selected)

### FL-0525

```text
id: FL-0525
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/E.md
source_id: E-21
kind: finding
severity: Low-Medium
statement: ADR-0053 counts thirteen modules with a Lean route and cites results the tree has superseded; the checkpoint and the READMEs say fifteen proof modules and sixteen encodings
against: decisions/ADR-0053.md:179 (and decisions/ADR-0053.md:133, 164, 464-465; spec/README.md:165; checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:190)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: the lines under against; the verifier's verdict: confirmed
carrier: G11 item 107 in part ("Nine proved modules not encoded"); G11 §8 states the count difference
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: open-list item 107, not closed in any cut to G12 (last stated at G12). The carrier cell itself limits the cover, so read it before deciding: "G11 item 107 in part ("Nine proved modules not encoded"); G11 §8 states the count difference". For `ref`: the debt its carrier names, in part: open-list item 107, not closed in any cut to G12 (last stated at G12)
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; fix belongs in: decisions/ADR-0053.md (§2, §4, Open obligations, a history row for the 10.07 and 10.08 results); bears on FL-0306 (S064, found)
```

- CK-3: every line the evidence cites under `against`, as the evidence says, (4) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** what it is against still reads the same: all 4 line(s) unchanged since the grading
- CK-9 (if carried): the carrier is there and open
- Tied rows: FL-0306 (open, carried, not selected)

### FL-0685

```text
id: FL-0685
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/I2.md
source_id: I2-10
kind: finding
severity: Medium
statement: The stack's containment is an assumption of use where accepted text requires an appraisal at every grant; "This is A1 for a vehicle" misstates A1
against: decisions/ADR-0062.md:180 and decisions/ADR-0068.md:89 (and narrative/theory-of-operation.md:2217, decisions/ADR-0034.md:167, :190 and :228, decisions/ADR-0023.md:51 for the other side)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: the lines under against; the verifier's verdict: confirmed with correction
carrier: partly. ADR-0068 Open obligations names the governor's attestation; G11 §8 says no real principal is `Contained`
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: ADR-0068, unchanged since the pin. The carrier cell itself limits the cover, so read it before deciding: "partly. ADR-0068 Open obligations names the governor's attestation; G11 §8 says no real principal is `Contained`". For `ref`: the debt its carrier names, in part: ADR-0068, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; fix belongs in: ADR-0062 §1, §9 and §10; ADR-0068 §3 (A-0068-1) and Open obligations; ADR-0060 §3; the verifier's correction is what stands (see source)
```

- CK-3: every line the evidence cites under `against`, as the evidence says, (5) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** what it is against still reads the same: all 5 line(s) unchanged since the grading
- CK-9 (if carried): the carrier is there and open

### FL-0692

```text
id: FL-0692
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/I2.md
source_id: I2-17
kind: finding
severity: Medium
statement: ADR-0068's rows are not in ADR-0045's schema or classes, its count of rows that fail ADR-0045's test is short by its own text, and its status note does not carry what its Findings 2 concedes
against: decisions/ADR-0068.md:66-79, :128, :164 and :15 (and decisions/ADR-0045.md:85-94, :109, :165 and :203, narrative/theory-of-operation.md:2230 for the other side)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: the lines under against; the verifier's verdict: confirmed with correction
carrier: partly. ADR-0068 Findings 1 and 2 state the four rows and the ADR-0045 §4 conflict
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: ADR-0045, ADR-0068, unchanged since the pin. The carrier cell itself limits the cover, so read it before deciding: "partly. ADR-0068 Findings 1 and 2 state the four rows and the ADR-0045 §4 conflict". For `ref`: the debt its carrier names, in part: ADR-0045, ADR-0068, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; fix belongs in: ADR-0068 §2, §6, Findings 1 and 2, Status note; the verifier's correction is what stands (see source)
```

- CK-3: every line the evidence cites under `against`, as the evidence says, (25) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** what it is against still reads the same: all 25 line(s) unchanged since the grading
- CK-9 (if carried): the carrier is there and open

### FL-0694

```text
id: FL-0694
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/I2.md
source_id: I2-19
kind: finding
severity: Medium
statement: The membership step is "no vote" and a narrowing in ADR-0059, a vote that lowers the capture threshold in ADR-0061, and sits beside "no path that changes authority" in ADR-0060
against: decisions/ADR-0059.md:96 and :99, decisions/ADR-0060.md:81 (and decisions/ADR-0061.md:12, :79, :85 and :105-112, derived/topak-federated-c2-design-proposal-2026.11.10b.md:218 for the other side)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: the lines under against; the verifier's verdict: confirmed
carrier: partly. ADR-0061's first Negative names the strain on "a timeout is never a grant"
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: ADR-0061, unchanged since the pin. The carrier cell itself limits the cover, so read it before deciding: "partly. ADR-0061's first Negative names the strain on "a timeout is never a grant"". For `ref`: the debt its carrier names, in part: ADR-0061, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; fix belongs in: ADR-0059 §3; ADR-0060 §3; ADR-0061 §3
```

- CK-3: every line the evidence cites under `against`, as the evidence says, (4) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** what it is against still reads the same: all 4 line(s) unchanged since the grading
- CK-9 (if carried): the carrier is there and open

### FL-0700

```text
id: FL-0700
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/I2.md
source_id: I2-25
kind: finding
severity: Low-Medium
statement: ADR-0062's status note still says "Modelled, checked and proved" after R2 recorded that coupling at the grant is neither modelled nor written as policy
against: decisions/ADR-0062.md:16 (and decisions/ADR-0062.md:168-170 and :209-210 for the other side)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: the lines under against; the verifier's verdict: confirmed
carrier: partly. ADR-0062 Open obligations lists the property as owed
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: ADR-0062, unchanged since the pin. The carrier cell itself limits the cover, so read it before deciding: "partly. ADR-0062 Open obligations lists the property as owed". For `ref`: the debt its carrier names, in part: ADR-0062, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; fix belongs in: ADR-0062 Status note
```

- CK-3: every line the evidence cites under `against`, as the evidence says, (4) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** what it is against still reads the same: all 4 line(s) unchanged since the grading
- CK-9 (if carried): the carrier is there and open

### FL-0702

```text
id: FL-0702
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/I2.md
source_id: I2-27
kind: finding
severity: Low-Medium
statement: ADR-0060 §5 leaves a three-way choice open inside its Decision, with no ratification condition that it be made, while ADR-0062 §3 and `FD15` are already drafted for one answer
against: decisions/ADR-0060.md:127-128 and :159-176 (and decisions/ADR-0029.md:48, decisions/ADR-0062.md:90, decisions/ADR-0067.md:87 for the other side)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: the lines under against; the verifier's verdict: confirmed
carrier: partly. ADR-0060 Open obligations states that the choice is open
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: ADR-0060, unchanged since the pin. The carrier cell itself limits the cover, so read it before deciding: "partly. ADR-0060 Open obligations states that the choice is open". For `ref`: the debt its carrier names, in part: ADR-0060, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; fix belongs in: ADR-0060 §5 and §7
```

- CK-3: every line the evidence cites under `against`, as the evidence says, (5) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** what it is against still reads the same: all 5 line(s) unchanged since the grading
- CK-9 (if carried): the carrier is there and open

### FL-0707

```text
id: FL-0707
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/I2.md
source_id: I2-32
kind: finding
severity: Low-Medium
statement: The envelope every permit is checked against is a field of neither the charter nor the lease, and the decision consults a list of bundles where the accepted lease names one
against: decisions/ADR-0060.md:66-67 and decisions/ADR-0062.md:64-65 (and decisions/ADR-0059.md:51, :77, :142 and :203, decisions/ADR-0031.md:62 and :70, narrative/theory-of-operation.md:684 for the other side)
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: the lines under against; the verifier's verdict: confirmed with correction
carrier: partly. ADR-0059 Open obligations carries F4, the missing envelope field
proposed: carried (assistant, 2026.11.30), in part: by the carrier this row names: ADR-0059, unchanged since the pin. The carrier cell itself limits the cover, so read it before deciding: "partly. ADR-0059 Open obligations carries F4, the missing envelope field". For `ref`: the debt its carrier names, in part: ADR-0059, unchanged since the pin
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; fix belongs in: ADR-0059 §1, §2 and §8; ADR-0060 §2; ADR-0062 §2 and §10; the verifier's correction is what stands (see source); bears on FL-0229 (S054, found)
```

- CK-3: every line the evidence cites under `against`, as the evidence says, (7) is unchanged at a52eda077a13
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** what it is against still reads the same: all 7 line(s) unchanged since the grading
- CK-9 (if carried): the carrier is there and open
- Tied rows: FL-0229 (open, carried, not selected)
