# Findings ledger: a presentation for disposition

Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git at
the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.

- **Ledger:** `findings/ledger.tsv` at `409e31c59cec2a857476646f8e6f04790641e0e6` (f08d1d2e0878ae8c)
- **Presenter:** `tools/findings-present.py`, sha256 `713bb1236263c7f3454b756b3b80ad683939a8d37d83d3ac9a7ecffbc04cd6f2`
- **Selection:** `selection.txt`, sha256 `6a469fd151448bd99a8596845c5f375edc15664220ebf75c8e1469da9f9a7efa`
- **Latest checkpoint:** SHA256SUMS-G12 at `0a1bc8d`

## The selection, in its maker's words

- **By:** assistant, 2026.11.30
- **Filter:** the rows the assistant proposes to decline after reading every undecided row's checks against main at 25515b5
- **Rows selected:** 2, in 1 group(s)

## What the selection leaves out (SE-4)

- **Rows with no disposition that are not selected, nor shown under a selected row: 734.** By severity: High 1 · Medium-High 11 · Medium 94 · Low-Medium 189 · Low 184 · ungraded 255.
- **High or Medium-High among them: 12.** FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596, FL-0624, FL-0625, FL-0676, FL-0677, FL-0678, FL-0718.
- **Rows tied to a selected row that are not selected: 0.**

## Group 1: Proposed declined

*The heading is the selection maker's (assistant, 2026.11.30).*

> **Note by assistant, 2026.11.30:** Two rows only. FL-0828 cannot be applied, because the documents are frozen. FL-0126 is a note of what an assessment left out. Each proposal ends with a sentence for ref.

**Group line (DS-4):** not offered: 1 row(s) with a warning (FL-0828).

### FL-0126

```text
id: FL-0126
entered: 2026.11.29
source: derived/topak-external-and-competitive-assessment-2026.10.05.md
source_id: §12 bullet 13
kind: question
severity: ungraded
statement: Not included: closed agent platforms; Sokolov's AEP/RATS composition, the comparable for a future note on ADR-0028's archive; the AI-control literature, better compared against ADR-0051 when it is in force
against: ADR-0028 (archive); ADR-0051
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: decisions/README.md:64 ADR-0051 still Proposed, so that comparison is not yet due; later derived documents give the AI-control literature one line (derived/topak-feature-list-2026.11.05.md:991) and Sokolov none; decisions/ADR-0028.md does not cite Sokolov (grep)
carrier: none
proposed: declined (assistant, 2026.11.30): it is a note of what one assessment left out, not a claim about the tree. Its evidence finds nothing that relies on the three subjects: decisions/ADR-0028.md does not cite Sokolov, and the comparison with ADR-0051 is not due while that record is Proposed. Unlike FL-0115, no live text rests on it. For `ref`: It records what one assessment chose not to cover and says nothing is wrong in the tree, and no record or narrative text relies on the three subjects it names.
disposition: 
disposed: 
ref: 
same_as: 
note: basis: Proposed; source line 986
```

- CK-3: every line the evidence cites (2) is unchanged at 409e31c59cec
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0828

```text
id: FL-0828
entered: 2026.11.29
source: derived/topak-open-findings-register-2026.11.11.md
source_id: §5 item 11, sentence 3
kind: finding
severity: ungraded
statement: Twelve have no title, date or basis line.
against: derived/
state: open
checked_at: bbda6211a32a026f076ed4611c858b68b4cd5c7b
evidence: Part II of the register, graded document by document at the pin (derived/topak-self-review-annex-2026.11.11/register.tsv, the rows of part II)
carrier: none
proposed: declined (assistant, 2026.11.30): it cannot be applied under the corpus's own rule. derived/README.md:3-4 says a derived document is dated and frozen, 'never revised, a new one is written', so a title, date or basis line cannot be added to the twelve; the finding stays true of them and stays on the register that states it. For `ref`: The twelve documents are frozen under derived/README.md:3-4, which says a derived document is never revised, so the missing lines cannot be added and the finding is left as a recorded fact about them.
disposition: 
disposed: 
ref: 
same_as: 
note: source line 1384; entered in place of Part II's 47 rows, which are not seeded
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
