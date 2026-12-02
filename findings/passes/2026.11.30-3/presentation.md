# Findings ledger: a presentation for disposition

Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git at
the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.

- **Ledger:** `findings/ledger.tsv` at `3f673b4ab2c31aecdc47078bdaae871fea99453c` (6ae8e6d6a2fdff76)
- **Presenter:** `tools/findings-present.py`, sha256 `713bb1236263c7f3454b756b3b80ad683939a8d37d83d3ac9a7ecffbc04cd6f2`
- **Selection:** `selection.txt`, sha256 `963d86f4d06a0973108fdc4285565fc5d5c0c9ad95213cf0d56847c4efbc2d1d`
- **Latest checkpoint:** SHA256SUMS-G12 at `0a1bc8d`

## The selection, in its maker's words

- **By:** assistant, 2026.11.30
- **Filter:** undecided rows whose cited lines changed since grading and which main now answers whole; each regraded appears addressed at 25515b5 and proposed applied
- **Rows selected:** 19, in 7 group(s)

## What the selection leaves out (SE-4)

- **Rows with no disposition that are not selected, nor shown under a selected row: 717.** By severity: High 1 · Medium-High 11 · Medium 90 · Low-Medium 189 · Low 181 · ungraded 245.
- **High or Medium-High among them: 12.** FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596, FL-0624, FL-0625, FL-0676, FL-0677, FL-0678, FL-0718.
- **Rows tied to a selected row that are not selected: 8.** FL-0025, FL-0181, FL-0400, FL-0575, FL-0715, FL-0755, FL-0757, FL-0778.

## Group 1: The decisions index's status header

*The heading is the selection maker's (assistant, 2026.11.30).*

> **Note by assistant, 2026.11.30:** Three rows state one finding: the column header said G8 under a lead that said G11. Both now say G12.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0051

```text
id: FL-0051
entered: 2026.11.29
source: derived/topak-format-and-schema-inventory-2026.10.03.md
source_id: finding 5
kind: stale sentence
severity: ungraded
statement: decisions/README.md is headed 'Status at G8'
against: decisions/README.md
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: decisions/README.md:12 the column header now reads 'Status at G12', under :3-4 'Status is as of Genesis Checkpoint G12 (2026.11.16)'; regraded 2026.11.30 by the assistant
carrier: derived/topak-feature-list-2026.11.05.md §16 (decisions/README.md row)
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote decisions/README.md:12, decisions/README.md:4
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 853; the 2026.11.11 readers (S005, found): FL-0363, FL-0400, FL-0575, FL-0715, FL-0757, FL-0778; regraded 2026.11.30 from open at bbda621, where the evidence was: decisions/README.md:12 column header 'Status at G8', under :3-4 'Status is as of Genesis Checkpoint G11'
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register
- Tied rows: FL-0363 (appears addressed, not dispositioned, selected); FL-0400 (open, not dispositioned, not selected); FL-0575 (open, not dispositioned, not selected); FL-0715 (open, not dispositioned, not selected); FL-0757 (open, not dispositioned, not selected); FL-0778 (open, not dispositioned, not selected)

### FL-0183

```text
id: FL-0183
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §16 row 8
kind: stale sentence
severity: ungraded
statement: decisions/README.md: the table's column header reads 'Status at G8' under a heading that says G11
against: decisions/README.md
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: decisions/README.md:12 the column header now reads 'Status at G12', under :3-4 'Status is as of Genesis Checkpoint G12 (2026.11.16)'; regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote decisions/README.md:12, decisions/README.md:4
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 1222; the 2026.11.11 readers (S026, found): FL-0363, FL-0400, FL-0575, FL-0715, FL-0757, FL-0778; regraded 2026.11.30 from open at bbda621, where the evidence was: decisions/README.md:12 header 'Status at G8'; :3-4 'Status is as of Genesis Checkpoint G11'
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0363 (appears addressed, not dispositioned, selected); FL-0400 (open, not dispositioned, not selected); FL-0575 (open, not dispositioned, not selected); FL-0715 (open, not dispositioned, not selected); FL-0757 (open, not dispositioned, not selected); FL-0778 (open, not dispositioned, not selected)

### FL-0363

```text
id: FL-0363
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/A.md
source_id: A-23
kind: finding
severity: Low
statement: The index says its statuses are as of G11 and heads the column "Status at G8"
against: decisions/README.md:12 (and decisions/README.md:3)
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: decisions/README.md:12 the column header now reads 'Status at G12', under :3-4 'Status is as of Genesis Checkpoint G12 (2026.11.16)'; regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote decisions/README.md:12, decisions/README.md:4
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: decisions/README.md; bears on FL-0025 (S002, found); bears on FL-0051 (S005, found); bears on FL-0183 (S026, found); regraded 2026.11.30 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 2 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0025 (open, not dispositioned, not selected); FL-0051 (appears addressed, not dispositioned, selected); FL-0183 (appears addressed, not dispositioned, selected)

## Group 2: The prover's cases reported upstream, in the narrative and the glossary

*The heading is the selection maker's (assistant, 2026.11.30).*

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0176

```text
id: FL-0176
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §16 row 1
kind: stale sentence
severity: ungraded
statement: ToO §7.9 and §12 item 19 say 'The defects are not reported upstream'; reported 2026.10.18 as tlaplus/tlapm#309 and #310 (ADR-0046 A3, ADR-0045 A4, Batch 39)
against: narrative/theory-of-operation.md §7.9, §12 item 19
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: narrative/theory-of-operation.md:1696 'Both cases are now reported upstream (ADR-0046 A3, ADR-0045 A4, Batch 39)' and :2477 'Both cases are reported upstream and partly fixed there'; 'not reported upstream' is in neither place; regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 603847533c (2026.11.16, "Narrative against G12: ToO revision 16, glossary, architectu…"), which last wrote narrative/theory-of-operation.md:1696, narrative/theory-of-operation.md:2477
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 1215; the annex on its carrier: nowhere (G11 item 100 is the narrative against G11, before Batch 39); the 2026.11.11 readers (S019, found): FL-0747; regraded 2026.11.30 from open at bbda621, where the evidence was: narrative/theory-of-operation.md:1557 and :2198 still say 'not reported upstream'; decisions/ADR-0046.md:473 'reported 2026.10.18'
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0747 (appears addressed, not dispositioned, selected)

### FL-0747

```text
id: FL-0747
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K1.md
source_id: K1-1
kind: finding
severity: Medium
statement: The narrative says the prover's two defects are not reported upstream; a ratified amendment says they were reported on 2026.10.18
against: narrative/theory-of-operation.md:1557 and narrative/theory-of-operation.md:2198 (and decisions/ADR-0046.md:473, decisions/ADR-0045.md:489 for the other side)
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: narrative/theory-of-operation.md:1696 'Both cases are now reported upstream (ADR-0046 A3, ADR-0045 A4, Batch 39)' and :2477 'Both cases are reported upstream and partly fixed there'; 'not reported upstream' is in neither place; regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 603847533c (2026.11.16, "Narrative against G12: ToO revision 16, glossary, architectu…"), which last wrote narrative/theory-of-operation.md:1696, narrative/theory-of-operation.md:2477
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: narrative/theory-of-operation.md §7.9 and §12 item 19; the next checkpoint (G11 is frozen and checkpoints/README.md carries no note for it); the verifier's correction is what stands (see source); the annex on its carrier: no (G11 item 104 states the stale side); bears on FL-0176 (S019, found); regraded 2026.11.30 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed with correction
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 2 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0176 (appears addressed, not dispositioned, selected)

### FL-0182

```text
id: FL-0182
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §16 row 7
kind: stale sentence
severity: ungraded
statement: Glossary §9, Unsound case, says 'Not reported upstream, by the custodian's decision'; reported (Batch 39)
against: narrative/glossary.md §9
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: narrative/glossary.md:1378-1379 'Reported upstream on 2026.10.18 as tlapm #309 and #310 (ADR-0046 A3, Batch 39)'; the file no longer says 'unreported upstream' (grep); regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 603847533c (2026.11.16, "Narrative against G12: ToO revision 16, glossary, architectu…"), which last wrote narrative/glossary.md:1378-1379
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 1221; the 2026.11.11 readers (S025, found): FL-0774; regraded 2026.11.30 from open at bbda621, where the evidence was: narrative/glossary.md:1363 'Not reported upstream' (and :1554 'unreported upstream'); decisions/ADR-0046.md:473
```

- CK-3: every line the evidence cites (2) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0774 (appears addressed, not dispositioned, selected)

### FL-0774

```text
id: FL-0774
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K2.md
source_id: K2-2
kind: finding
severity: Medium
statement: The glossary says the prover's two unsound cases are not reported upstream; a ratified amendment says they are
against: narrative/glossary.md:1363-1364 and :1554 (and decisions/ADR-0046.md:513-514, spec/README.md:113-114)
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: narrative/glossary.md:1378-1379 'Reported upstream on 2026.10.18 as tlapm #309 and #310 (ADR-0046 A3, Batch 39)'; the file no longer says 'unreported upstream' (grep); regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 603847533c (2026.11.16, "Narrative against G12: ToO revision 16, glossary, architectu…"), which last wrote narrative/glossary.md:1378-1379
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: narrative/glossary.md (§9 *Unsound case*, §11 row 104); the annex on its carrier: no (G11 item 104 itself still reads "unreported upstream"; the checkpoint is frozen); bears on FL-0182 (S025, found); regraded 2026.11.30 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (2) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 5 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0182 (appears addressed, not dispositioned, selected)

## Group 3: The residual-risk statement called unwritten

*The heading is the selection maker's (assistant, 2026.11.30).*

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0177

```text
id: FL-0177
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §16 row 2
kind: stale sentence
severity: ungraded
statement: ToO §10 says 'the residual-risk statement, which is unwritten'; written 2026.10.03 and again 2026.10.09
against: narrative/theory-of-operation.md §10
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: narrative/theory-of-operation.md:2160 the residual-risk statement is cited as existing 'since its first edition of 2026.10.03'; 'which is unwritten' is nowhere in the file (grep); regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 603847533c (2026.11.16, "Narrative against G12: ToO revision 16, glossary, architectu…"), which last wrote narrative/theory-of-operation.md:2160
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 1216; the 2026.11.11 readers (S020, found): FL-0755; regraded 2026.11.30 from open at bbda621, where the evidence was: narrative/theory-of-operation.md:1897 still says 'which is unwritten'; derived/topak-residual-risk-statement-2026.10.09.md:3 exists
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0755 (open, not dispositioned, not selected)

## Group 4: The tag list and the tags it names

*The heading is the selection maker's (assistant, 2026.11.30).*

> **Note by assistant, 2026.11.30:** The list was edited by a commit; the tags themselves were answered by pushes, which no commit records. FL-0053 was partly addressed before.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0053

```text
id: FL-0053
entered: 2026.11.29
source: derived/topak-format-and-schema-inventory-2026.10.03.md
source_id: finding 7
kind: stale sentence
severity: ungraded
statement: checkpoints/README.md lists tags ToO-rev7–ToO-rev12 while ToO-rev13 exists; and no REF-2026.10.01 tag exists although SHA256SUMS-REF-2026.10.01 and its index row do
against: checkpoints/README.md; git tags
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: checkpoints/README.md:74 now 'ToO-rev7 to ToO-rev16', and the narrative is revision 16; the origin holds ToO-rev15, glossary-2026.10.09 and REF-2026.10.01 (git ls-remote --tags origin, 2026.11.30), so the REF-2026.10.01 tag exists; regraded 2026.11.30 by the assistant
carrier: derived/topak-feature-list-2026.11.05.md §16 (checkpoints/README.md Tags row) for the ToO tag; the REF-2026.10.01 tag nowhere
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit cd97cb341b (2026.11.16, "Narrative tags ToO-rev16 and glossary-2026.11.16: cite them"), which last wrote checkpoints/README.md:74
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 855; regraded 2026.11.30 from partly addressed at bbda621, where the evidence was: checkpoints/README.md:70 now 'ToO-rev7 to ToO-rev14' (the narrative is revision 15; README.md:20 cites tag ToO-rev15); `git tag` in this clone lists no REF-2026.10.01 (manifests/index.tsv:17 has the row) and no ToO-rev15
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0184

```text
id: FL-0184
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §16 row 9
kind: stale sentence
severity: ungraded
statement: checkpoints/README.md, Tags, says 'ToO-rev7 to ToO-rev14'; narrative/README.md names ToO-rev15 (2026.10.09); the tag itself was not checked
against: checkpoints/README.md, Tags
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: checkpoints/README.md:74 now 'ToO-rev7 to ToO-rev16', and the narrative is revision 16; the origin holds ToO-rev15, glossary-2026.10.09 and REF-2026.10.01 (git ls-remote --tags origin, 2026.11.30); regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit cd97cb341b (2026.11.16, "Narrative tags ToO-rev16 and glossary-2026.11.16: cite them"), which last wrote checkpoints/README.md:74
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 1223; the 2026.11.11 readers (S027, found): FL-0789; regraded 2026.11.30 from open at bbda621, where the evidence was: checkpoints/README.md:70 still 'ToO-rev7 to ToO-rev14'; narrative/README.md:9 names tag ToO-rev15; 'git tag' here lists ToO-rev7..rev14 and G11 but no ToO-rev15, so the stale side may be narrative/README.md
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0789 (appears addressed, not dispositioned, selected)

### FL-0340

```text
id: FL-0340
entered: 2026.11.29
source: checkpoints/README.md
source_id: Tags
kind: stale sentence
severity: ungraded
statement: G3 to G11 mark the commit that added each checkpoint; glossary-<date> each revision of the glossary in place; ToO-rev7 to ToO-rev14 each Theory of Operation revision.
against: git tags; narrative/
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: checkpoints/README.md:74 now 'ToO-rev7 to ToO-rev16', and the narrative is revision 16; the origin holds ToO-rev15, glossary-2026.10.09 and REF-2026.10.01 (git ls-remote --tags origin, 2026.11.30), so revision 15 and the 2026.10.09 glossary are tagged; regraded 2026.11.30 by the assistant
carrier: G11 item 100 (names only G11 and the REF tags)
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit cd97cb341b (2026.11.16, "Narrative tags ToO-rev16 and glossary-2026.11.16: cite them"), which last wrote checkpoints/README.md:74
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 69; the 2026.11.11 readers (S089, found in part): FL-0789; regraded 2026.11.30 from open at bbda621, where the evidence was: revision 15 (narrative/theory-of-operation.md:3) and the 2026.10.09 glossary are untagged: git tag and git ls-remote --tags origin list neither ToO-rev15 nor glossary-2026.10.09, which README.md:20, narrative/README.md:9, narrative/glossary.md:6,13 and REVIEWERS_GUIDE_README.md:73 cite
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried by open-list item 100, which G12 gives as '**Discharged** at `a77d226`: revision 15'
- Tied rows: FL-0789 (appears addressed, not dispositioned, selected)

### FL-0789

```text
id: FL-0789
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K2.md
source_id: K2-17
kind: finding
severity: Low
statement: The checkpoints README's tag list ends at ToO-rev14
against: checkpoints/README.md:70 (and narrative/README.md:8-9, README.md:20)
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: checkpoints/README.md:74 now 'ToO-rev7 to ToO-rev16', and the narrative is revision 16; the origin holds ToO-rev15, glossary-2026.10.09 and REF-2026.10.01 (git ls-remote --tags origin, 2026.11.30); regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit cd97cb341b (2026.11.16, "Narrative tags ToO-rev16 and glossary-2026.11.16: cite them"), which last wrote checkpoints/README.md:74
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: checkpoints/README.md "Tags"; the annex on its carrier: no (G11 item 100 lists tags owed, not this sentence); bears on FL-0025 (S002, found); bears on FL-0184 (S027, found); bears on FL-0340 (S089, found in part); regraded 2026.11.30 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 3 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0025 (open, not dispositioned, not selected); FL-0184 (appears addressed, not dispositioned, selected); FL-0340 (appears addressed, not dispositioned, selected)

## Group 5: The prover pin's full digest

*The heading is the selection maker's (assistant, 2026.11.30).*

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0062

```text
id: FL-0062
entered: 2026.11.29
source: derived/topak-format-and-schema-inventory-2026.10.03.md
source_id: finding 16
kind: finding
severity: ungraded
statement: tools/TLAPS-PIN postdates G9 and is measured by no manifest; its full digest is owed (the file says so)
against: tools/TLAPS-PIN
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: tools/TLAPS-PIN:8 gives binary_sha256 in full and :13 says it is the full digest; 'owed' is nowhere in the file (grep); manifests/SHA256SUMS-G12 measures the file; regraded 2026.11.30 by the assistant
carrier: G11 item 73 (discharged at G10; the owed digest only in the pin file)
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit d92de7d5e0 (2026.11.18, "ADR-0077 R2: tla-kit v0.4.0 pinned, the TLA+ checks in its i…"), which last wrote tools/TLAPS-PIN:8, tools/TLAPS-PIN:13
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 880; regraded 2026.11.30 from partly addressed at bbda621, where the evidence was: manifests/SHA256SUMS-G10:445 and manifests/SHA256SUMS-G11:550 now measure tools/TLAPS-PIN; tools/TLAPS-PIN:12 still 'The full digest is owed'
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0810

```text
id: FL-0810
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K2.md
source_id: K2-39
kind: finding
severity: Low
statement: The prover pin says its full digest is owed; the open list closed the item
against: tools/TLAPS-PIN:12 (and checkpoints/topak-genesis-checkpoint-G10-2026.10.05.md:349, checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:333)
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: tools/TLAPS-PIN:8 gives binary_sha256 in full and :13 says it is the full digest; 'owed' is nowhere in the file (grep); manifests/SHA256SUMS-G12 measures the file; regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit d92de7d5e0 (2026.11.18, "ADR-0077 R2: tla-kit v0.4.0 pinned, the TLA+ checks in its i…"), which last wrote tools/TLAPS-PIN:8, tools/TLAPS-PIN:13
disposition: 
disposed: 
ref: 
same_as: 
note: basis: evidence; fix belongs in: tools/TLAPS-PIN (pay it) or the next checkpoint's open list (carry it); regraded 2026.11.30 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 3 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

## Group 6: Diagrams G1, G3 and H6

*The heading is the selection maker's (assistant, 2026.11.30).*

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0214

```text
id: FL-0214
entered: 2026.11.29
source: derived/topak-command-chain-diagram-findings-2026.11.10.md
source_id: A-2
kind: finding
severity: ungraded
statement: G1 and G3 have not drawn Batch 39: regenerated, G1 takes ADR-0045 A4's text and G3 the premise routes of 2026.11.03; neither was regenerated at Batch 39
against: diagrams/topak/G1-…, G3-…
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: diagrams/topak/G3-theorem-premise-dag-2026.10.05.svg:603 names premise-routes-results-2026.11.03.txt; diagrams/topak/G1-trusted-base-2026.10.05.svg:3 carries the text that both unsound cases are reported upstream (ADR-0045 A4); regraded 2026.11.30 by the assistant
carrier: diagrams/README.md:86-88 ('left as drawn')
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit a56dd1eb1e (2026.11.29, "Diagrams: PIN_LINKS moves to 5fe7095, after ADR-0029 A5 (pen…"), which last wrote diagrams/topak/G3-theorem-premise-dag-2026.10.05.svg:603; commit e25dcf4757 (2026.11.17, "Diagrams amended against G12 and Batch 40: six new (A6, B11,…"), which last wrote diagrams/topak/G1-trusted-base-2026.10.05.svg:3
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 64; regraded 2026.11.30 from open at bbda621, where the evidence was: diagrams/topak/G3-theorem-premise-dag-2026.10.05.svg:456 names premise-routes-results-2026.10.08b.txt, and spec/ holds -2026.11.03.txt; G1's svg has no 'upstream' text; both last committed 3a1ca7b (2026.10.09)
```

- CK-3: every line the evidence cites (2) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0215

```text
id: FL-0215
entered: 2026.11.29
source: derived/topak-command-chain-diagram-findings-2026.11.10.md
source_id: A-3
kind: finding
severity: ungraded
statement: H6 would now draw the wrong scan: it reads the newest spec/proof-scan-results-*.txt by file name, which since 2026.11.10 is the overlay's eight-module scan, not the corpus's
against: diagrams/topak/src/d_h6_proof_certification.py
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: diagrams/topak/src/d_h6_proof_certification.py:94 reads spec/proof-scan-results-2026.10.08.txt by name, and no longer the newest file by glob; regraded 2026.11.30 by the assistant
carrier: diagrams/README.md:86-88 ('left as drawn')
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit e25dcf4757 (2026.11.17, "Diagrams amended against G12 and Batch 40: six new (A6, B11,…"), which last wrote diagrams/topak/src/d_h6_proof_certification.py:94
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 65; regraded 2026.11.30 from open at bbda621, where the evidence was: diagrams/topak/src/d_h6_proof_certification.py:68 sorted(glob('proof-scan-results-*.txt'))[-1]; spec/proof-scan-results-2026.11.10.txt is present
```

- CK-3: every line the evidence cites (1) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

### FL-0221

```text
id: FL-0221
entered: 2026.11.29
source: derived/topak-command-chain-diagram-findings-2026.11.10.md
source_id: §5 decision 6
kind: suggested entry
severity: ungraded
statement: Amend G1, G3 and H6 (A-2, A-3), with H6 told which scan file it draws
against: diagrams/topak G1, G3, H6
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: diagrams/topak/G3-theorem-premise-dag-2026.10.05.svg:603 names premise-routes-results-2026.11.03.txt; diagrams/topak/G1-trusted-base-2026.10.05.svg:3 carries the text that both unsound cases are reported upstream (ADR-0045 A4); diagrams/topak/src/d_h6_proof_certification.py:94 reads spec/proof-scan-results-2026.10.08.txt by name; regraded 2026.11.30 by the assistant
carrier: diagrams/README.md:86-88
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit a56dd1eb1e (2026.11.29, "Diagrams: PIN_LINKS moves to 5fe7095, after ADR-0029 A5 (pen…"), which last wrote diagrams/topak/G3-theorem-premise-dag-2026.10.05.svg:603; commit e25dcf4757 (2026.11.17, "Diagrams amended against G12 and Batch 40: six new (A6, B11,…"), which last wrote diagrams/topak/G1-trusted-base-2026.10.05.svg:3, diagrams/topak/src/d_h6_proof_certification.py:94
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 198; regraded 2026.11.30 from open at bbda621, where the evidence was: diagrams/README.md:86-88 'G1, G3 and H6 are left as drawn although their inputs have moved'; d_h6_proof_certification.py:68
```

- CK-3: every line the evidence cites (3) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register

## Group 7: Batches 38 and 39 in a checkpoint and the narrative

*The heading is the selection maker's (assistant, 2026.11.30).*

> **Note by assistant, 2026.11.30:** Batch 40 (2026.11.17) is later than G12 and in no checkpoint yet. That is a new instance of the pattern, not these rows.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0387

```text
id: FL-0387
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/B.md
source_id: B-6
kind: finding
severity: Medium
statement: Two batches were ratified after the state of record, one of them on a bootstrap-set record, and no checkpoint, index or narrative records them
against: checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:9 and checkpoints/README.md:3 (and decisions/ADR-0024.md:329, decisions/ADR-0046.md:514, narrative/glossary.md:1176)
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md:39-40 records Batches 38 and 39; checkpoints/README.md:3 names G12 as the state of record; narrative/theory-of-operation.md:6 records both batches. Batch 40 (2026.11.17) is later than G12 and is not this finding; regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md:39-40, checkpoints/README.md:3; commit 603847533c (2026.11.16, "Narrative against G12: ToO revision 16, glossary, architectu…"), which last wrote narrative/theory-of-operation.md:6
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; fix belongs in: a checkpoint after G11, or a dated note in checkpoints/README.md as its errata table does for G9; narrative/glossary.md; bears on FL-0181 (S024, found); regraded 2026.11.30 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (4) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 5 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0181 (open, not dispositioned, not selected)

### FL-0748

```text
id: FL-0748
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K1.md
source_id: K1-2
kind: finding
severity: Medium
statement: Batches 38 and 39 are ratified in the records and appear in neither the narrative nor any checkpoint
against: narrative/theory-of-operation.md:1809 (and decisions/ADR-0024.md:329, decisions/ADR-0046.md:514, decisions/ADR-0045.md:530)
state: appears addressed
checked_at: 25515b56b091a8d9f55da5125aae7a35eb6870f9
evidence: checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md:39-40 records Batches 38 and 39; checkpoints/README.md:3 names G12 as the state of record; narrative/theory-of-operation.md:6 records both batches. Batch 40 (2026.11.17) is later than G12 and is not this finding; regraded 2026.11.30 by the assistant
carrier: none
proposed: applied (assistant, 2026.11.30): regraded appears addressed on main at 25515b5; what the finding says is no longer so, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md:39-40, checkpoints/README.md:3; commit 603847533c (2026.11.16, "Narrative against G12: ToO revision 16, glossary, architectu…"), which last wrote narrative/theory-of-operation.md:6
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: the next checkpoint; narrative/theory-of-operation.md header, §9; the verifier's correction is what stands (see source); regraded 2026.11.30 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed with correction
```

- CK-3: every line the evidence cites (4) is unchanged at 3f673b4ab2c3
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 4 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
