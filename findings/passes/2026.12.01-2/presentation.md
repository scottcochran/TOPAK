# Findings ledger: a presentation for disposition

Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git at
the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.

- **Ledger:** `findings/ledger.tsv` at `f5687e6a3b810409f5a3a41e47ebb41cfd4ab9a2` (b4e9555347d83868)
- **Presenter:** `tools/findings-present.py`, sha256 `713bb1236263c7f3454b756b3b80ad683939a8d37d83d3ac9a7ecffbc04cd6f2`
- **Selection:** `selection.txt`, sha256 `bba31eed51aba975ad17115e33cdad75c137ba01fc357af9fa1202ab3f2104ce`
- **Latest checkpoint:** SHA256SUMS-G12 at `0a1bc8d`

## The selection, in its maker's words

- **By:** assistant, 2026.12.01
- **Filter:** undecided findings against decisions/README.md and manifests/README.md that commit ba7fefd corrects; each regraded appears addressed at ba7fefd and proposed applied
- **Rows selected:** 12, in 3 group(s)

## What the selection leaves out (SE-4)

- **Rows with no disposition that are not selected, nor shown under a selected row: 700.** By severity: High 1 · Medium-High 11 · Medium 88 · Low-Medium 184 · Low 178 · ungraded 238.
- **High or Medium-High among them: 12.** FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596, FL-0624, FL-0625, FL-0676, FL-0677, FL-0678, FL-0718.
- **Rows tied to a selected row that are not selected: 3.** FL-0025, FL-0051, FL-0183.

## Group 1: The decisions index omitted confirmation criteria

*The heading is the selection maker's (assistant, 2026.12.01).*

> **Note by assistant, 2026.12.01:** The index now carries the criteria for six accepted records and seven Proposed ones, each as its record states them. FL-0400, FL-0575 and FL-0757 also named the G8 header, which G12's cut had already corrected.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0362

```text
id: FL-0362
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/A.md
source_id: A-22
kind: finding
severity: Low-Medium
statement: The index omits the confirmation-required marking for six accepted records whose status lines or the checkpoint carry it
against: decisions/README.md:60 (and decisions/README.md:42, :61, :62, :63, :65; checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:50)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:44, :62, :63, :64, :65, :67 each of the six rows (ADR-0029, ADR-0047 to ADR-0050, ADR-0052) now ends 'confirmation required:' with the criteria its record's status gives; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:44, decisions/README.md:62, decisions/README.md:63, decisions/README.md:64, decisions/README.md:65, decisions/README.md:67
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: decisions/README.md; the verifier's correction is what stands (see source); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed with correction
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 3 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0400

```text
id: FL-0400
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/B.md
source_id: B-19
kind: finding
severity: Low-Medium
statement: The decisions index says its statuses are as of G11, heads the column "Status at G8", and omits the confirmation marking of three records G11 counts as marked
against: decisions/README.md:3 and decisions/README.md:12 (and decisions/README.md:60, checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:50, decisions/ADR-0047.md:19)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:14 the header reads 'Status at G12' under :4 'Checkpoint G12 (2026.11.16)'; decisions/README.md:62, :63, :64 the three rows (ADR-0047 to ADR-0049) carry their confirmation criteria; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote decisions/README.md:14, decisions/README.md:4; commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:62, decisions/README.md:63, decisions/README.md:64
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: decisions/README.md; bears on FL-0051 (S005, found); bears on FL-0183 (S026, found); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (2) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 5 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0051 (appears addressed, applied, not selected); FL-0183 (appears addressed, applied, not selected)

### FL-0575

```text
id: FL-0575
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/F.md
source_id: F-32
kind: finding
severity: Low-Medium
statement: The decisions index omits the confirmation-required criteria for all five records, and its status column is headed "Status at G8"
against: decisions/README.md:60-63, :65 and :12
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:14 the header reads 'Status at G12' under :4 'Checkpoint G12 (2026.11.16)'; decisions/README.md:62, :63, :64, :65, :67 the five rows (ADR-0047 to ADR-0050, ADR-0052) carry their confirmation criteria; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote decisions/README.md:14; commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:62, decisions/README.md:63, decisions/README.md:64, decisions/README.md:65, decisions/README.md:67
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: decisions/README.md; bears on FL-0051 (S005, found); bears on FL-0183 (S026, found); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (2) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 4 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0051 (appears addressed, applied, not selected); FL-0183 (appears addressed, applied, not selected)

### FL-0616

```text
id: FL-0616
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/G.md
source_id: G-26
kind: finding
severity: Low
statement: The index gives confirmation criteria for ADR-0056 and later Proposed records and none for ADR-0054 or ADR-0055
against: decisions/README.md:67-68 (and decisions/README.md:69; decisions/ADR-0054.md:21-25; decisions/ADR-0055.md:17)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:69, :70 the rows for ADR-0054 and ADR-0055 give C1, C2, C3, C4 and C1, as their status notes do; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:69, decisions/README.md:70
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: decisions/README.md; the verifier's correction is what stands (see source); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed with correction
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 9 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0645

```text
id: FL-0645
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/H.md
source_id: H-22
kind: finding
severity: Low
statement: The decisions index omits the confirmation criteria for ADR-0057 and ADR-0058 that it gives for the records on either side of them
against: decisions/README.md:70-71 (and decisions/README.md:3, :12, :69, :72; decisions/ADR-0057.md:19-21; decisions/ADR-0058.md:12)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:72, :73 the rows for ADR-0057 and ADR-0058 give C2, C4 and C2, as their status notes do; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:72, decisions/README.md:73
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: decisions/README.md; the verifier's correction is what stands (see source); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed with correction
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 7 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0757

```text
id: FL-0757
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K1.md
source_id: K1-11
kind: finding
severity: Medium
statement: The decisions index heads its status column "Status at G8" and shows six of the twenty-nine confirmation-required records without a marker
against: decisions/README.md:12 and decisions/README.md:42, :60-63, :65 (and narrative/theory-of-operation.md:1807-1809)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:14 the header reads 'Status at G12' under :4 'Checkpoint G12 (2026.11.16)'; decisions/README.md:44, :62, :63, :64, :65, :67 the six rows carry their confirmation criteria; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote decisions/README.md:14; commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:44, decisions/README.md:62, decisions/README.md:63, decisions/README.md:64, decisions/README.md:65, decisions/README.md:67
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; fix belongs in: decisions/README.md; bears on FL-0051 (S005, found); bears on FL-0183 (S026, found); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (2) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 5 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0051 (appears addressed, applied, not selected); FL-0183 (appears addressed, applied, not selected)

### FL-0777

```text
id: FL-0777
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K2.md
source_id: K2-5
kind: finding
severity: Medium
statement: The decisions index drops the confirmation-required marking of six accepted records and two Proposed ones
against: decisions/README.md:42, :60, :61, :62, :63, :65, :70, :71 (and decisions/ADR-0029.md:9, ADR-0047.md:19, ADR-0048.md:15, ADR-0049.md:15, ADR-0050.md:20, ADR-0052.md:18, ADR-0057.md:19, ADR-0058.md:12, checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md:50-51)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:44, :62, :63, :64, :65, :67 the six accepted rows and :72, :73 the two Proposed ones carry their confirmation criteria; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:44, decisions/README.md:62, decisions/README.md:63, decisions/README.md:64, decisions/README.md:65, decisions/README.md:67, decisions/README.md:72, decisions/README.md:73
disposition: 
disposed: 
ref: 
same_as: 
note: basis: in force; fix belongs in: decisions/README.md; regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 4 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

## Group 2: The decisions index's header, lead and later rows

*The heading is the selection maker's (assistant, 2026.12.01).*

> **Note by assistant, 2026.12.01:** Header and lead have agreed on G12 since the cut. The lead now also says what a row marked "after G12" is.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0715

```text
id: FL-0715
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/I2.md
source_id: I2-40
kind: finding
severity: Low
statement: The index's status column is headed "Status at G8", under a sentence that says G11, over rows that say "after G11"
against: decisions/README.md:12 (and decisions/README.md:3 and :72 for the other side)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:14 the header reads 'Status at G12' under :4 'Checkpoint G12 (2026.11.16)'; :9 the lead now says a row marked 'after G12' is a record drafted since the checkpoint, shown as it stands today; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote decisions/README.md:14, decisions/README.md:4; commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:9
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: decisions/README.md; bears on FL-0051 (S005, found); bears on FL-0183 (S026, found); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 2 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0051 (appears addressed, applied, not selected); FL-0183 (appears addressed, applied, not selected)

### FL-0778

```text
id: FL-0778
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K2.md
source_id: K2-6
kind: finding
severity: Low-Medium
statement: The decisions index heads its status column "Status at G8" under a lead that says G11, over rows later than G11
against: decisions/README.md:12 (and decisions/README.md:3-4, :69-81)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: decisions/README.md:14 the header reads 'Status at G12' under :4 'Checkpoint G12 (2026.11.16)'; :9 the lead now says a row marked 'after G12' is a record drafted since the checkpoint, shown as it stands today; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote decisions/README.md:14, decisions/README.md:4; commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote decisions/README.md:9
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: decisions/README.md; bears on FL-0025 (S002, found); bears on FL-0051 (S005, found); bears on FL-0183 (S026, found); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 3 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0025 (open, not dispositioned, not selected); FL-0051 (appears addressed, applied, not selected); FL-0183 (appears addressed, applied, not selected)

## Group 3: The manifests README named G8 as the newest cut

*The heading is the selection maker's (assistant, 2026.12.01).*

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0049

```text
id: FL-0049
entered: 2026.11.29
source: derived/topak-format-and-schema-inventory-2026.10.03.md
source_id: finding 3
kind: stale sentence
severity: ungraded
statement: manifests/README.md still says SHA256SUMS-G1 … -G8, and its verification example names G8
against: manifests/README.md
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: manifests/README.md:6 the example names SHA256SUMS-G12 and :11 the table reads 'SHA256SUMS-G1 … -G12'; manifests/SHA256SUMS-G12 is the newest checkpoint manifest (ls); regraded 2026.12.01 by the assistant
carrier: derived/topak-feature-list-2026.11.05.md §16 (manifests/README.md row)
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote manifests/README.md:6, manifests/README.md:11
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 850; the 2026.11.11 readers (S004, found): FL-0792; regraded 2026.12.01 from open at bbda621, where the evidence was: manifests/README.md:6 example names SHA256SUMS-G8 as the newest cut; :11 'SHA256SUMS-G1 … -G8'; manifests/SHA256SUMS-G11 exists
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** carried, and the carrier names no open-list item, record or row of the gaps register
- Tied rows: FL-0792 (appears addressed, not dispositioned, selected)

### FL-0195

```text
id: FL-0195
entered: 2026.11.29
source: derived/topak-feature-list-2026.11.05.md
source_id: §16 row 20
kind: stale sentence
severity: ungraded
statement: manifests/README.md names SHA256SUMS-G8 as the newest cut; SHA256SUMS-G11 is
against: manifests/README.md
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: manifests/README.md:6 the example names SHA256SUMS-G12 and :11 the table reads 'SHA256SUMS-G1 … -G12'; manifests/SHA256SUMS-G12 is the newest checkpoint manifest (ls); regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote manifests/README.md:6, manifests/README.md:11
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; source line 1234; the 2026.11.11 readers (S038, found): FL-0792; regraded 2026.12.01 from open at bbda621, where the evidence was: manifests/README.md:6 'SHA256SUMS-G8 … the newest cut'; :11 'SHA256SUMS-G1 … -G8'; manifests/SHA256SUMS-G11 is present (ls)
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0792 (appears addressed, not dispositioned, selected)

### FL-0792

```text
id: FL-0792
entered: 2026.11.29
source: derived/topak-self-review-annex-2026.11.11/findings/K2.md
source_id: K2-20
kind: finding
severity: Low-Medium
statement: The manifests README still treats G8 as the newest checkpoint cut
against: manifests/README.md:6 and :11 (and manifests/index.tsv:22, :29, :32)
state: appears addressed
checked_at: ba7fefdbee33340a7b398c1f1c265173c7540cd2
evidence: manifests/README.md:6 the example names SHA256SUMS-G12 and :11 the table reads 'SHA256SUMS-G1 … -G12'; manifests/SHA256SUMS-G12 is the newest checkpoint manifest (ls); regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): the file was corrected in ba7fefd, and the row is regraded appears addressed there, as the evidence cell shows. For `ref`: commit ba7fefdbee (2026.12.01, "decisions/README.md and manifests/README.md: the index shows…"), which last wrote manifests/README.md:6, manifests/README.md:11
disposition: 
disposed: 
ref: 
same_as: 
note: basis: living document; fix belongs in: manifests/README.md; bears on FL-0049 (S004, found); bears on FL-0195 (S038, found); regraded 2026.12.01 from open at bbda621, where the evidence was: the lines under against; the verifier's verdict: confirmed
```

- CK-3: every line the evidence cites (1) is unchanged at f5687e6a3b81
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** what it is against still reads the same: all 2 line(s) unchanged since the grading
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0049 (appears addressed, not dispositioned, selected); FL-0195 (appears addressed, not dispositioned, selected)
