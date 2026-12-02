# Findings ledger: a presentation for disposition

Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git at
the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.

- **Ledger:** `findings/ledger.tsv` at `b08090cbcebd3f2820afb717265297ff753f8696` (2c6b45a41b9d7151)
- **Presenter:** `tools/findings-present.py`, sha256 `713bb1236263c7f3454b756b3b80ad683939a8d37d83d3ac9a7ecffbc04cd6f2`
- **Selection:** `selection.txt`, sha256 `6bf44efe72e6ae4b60e4f81c52032510f8ee1fc53206072de90998739d95d332`
- **Latest checkpoint:** SHA256SUMS-G12 at `0a1bc8d`

## The selection, in its maker's words

- **By:** assistant, 2026.12.01
- **Filter:** rows the line comparison could not check, read again against main at 8a21243, where what the finding asks for is now there or the finding names its own carrier
- **Rows selected:** 3, in 2 group(s)

## What the selection leaves out (SE-4)

- **Rows with no disposition that are not selected, nor shown under a selected row: 712.** By severity: High 1 · Medium-High 11 · Medium 90 · Low-Medium 189 · Low 181 · ungraded 240.
- **High or Medium-High among them: 12.** FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596, FL-0624, FL-0625, FL-0676, FL-0677, FL-0678, FL-0718.
- **Rows tied to a selected row that are not selected: 0.**

## Group 1: Proposed applied: what was missing is there

*The heading is the selection maker's (assistant, 2026.12.01).*

> **Note by assistant, 2026.12.01:** FL-0826 was open and FL-0222 partly addressed; both are regraded appears addressed. Derived documents written after G12 are unmeasured until the next cut, as every new file is.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0222

```text
id: FL-0222
entered: 2026.11.29
source: derived/topak-command-chain-diagram-findings-2026.11.10.md
source_id: §5 decision 7
kind: suggested entry
severity: ungraded
statement: Make regeneration a routine check: run the full family after every batch, and treat any diff that is not a declared amendment as a finding
against: diagrams/README.md; process
state: appears addressed
checked_at: 8a21243dc44f1f24e487961f99afe18d14430906
evidence: .github/workflows/diagrams.yml:1 and :50-54 regenerate the family on every pull request and push to main and fail if the committed files differ; diagrams/README.md:13-15 states it. That is oftener than after every batch; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): regraded appears addressed on main at 8a21243; what the finding asks for is there, as the evidence cell shows. For `ref`: commit dd398c970a (2026.11.26, "Link the diagrams to each other and to their sources at the …"), which last wrote .github/workflows/diagrams.yml:1, diagrams/README.md:13-15; commit c6e96b7682 (2026.11.26, "Diagrams CI, releases and the Pages site, adapted from gov-t…"), which last wrote .github/workflows/diagrams.yml:50-54, diagrams/README.md:13-15
disposition: 
disposed: 
ref: 
same_as: 
note: basis: process; source line 199; regraded 2026.12.01 from partly addressed at bbda621, where the evidence was: skills/generating-corpus-diagrams/skills/generating-corpus-diagrams/references/rationale.md:70-71 and content-rules.md:75 state it for the skill; diagrams/README.md:153-166 (Regenerating) carries no such rule; no batch has followed
```

- CK-3: every line the evidence cites (3) is unchanged at b08090cbcebd
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0826

```text
id: FL-0826
entered: 2026.11.29
source: derived/topak-open-findings-register-2026.11.11.md
source_id: §5 item 11, sentence 1
kind: finding
severity: ungraded
statement: Fourteen of forty-six derived documents are measured by no manifest, among them the three that the living documents treat as current (the 10.09 alignment, the 10.09 residual-risk statement, the 11.05 feature list).
against: derived/; manifests/
state: appears addressed
checked_at: 8a21243dc44f1f24e487961f99afe18d14430906
evidence: manifests/SHA256SUMS-G12:274, :280 and :302 measure the 10.09 alignment, the 10.09 residual-risk statement and the 11.05 feature list; of the files under derived/ in the tree G12 was cut from (0a1bc8d), the manifest leaves out only derived/README.md, which manifests/EXCLUDE:13 names. Documents written after G12 wait for the next cut, as every file does; regraded 2026.12.01 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.01): regraded appears addressed on main at 8a21243; what the finding asks for is there, as the evidence cell shows. For `ref`: commit 0a1bc8d3e7 (2026.11.16, "Genesis Checkpoint G12"), which last wrote manifests/SHA256SUMS-G12:274, manifests/SHA256SUMS-G12:280, manifests/SHA256SUMS-G12:302
disposition: 
disposed: 
ref: 
same_as: 
note: source line 1384; entered in place of Part II's 47 rows, which are not seeded; regraded 2026.12.01 from open at bbda621, where the evidence was: Part II of the register, graded document by document at the pin (derived/topak-self-review-annex-2026.11.11/register.tsv, the rows of part II)
```

- CK-3: every line the evidence cites (2) is unchanged at b08090cbcebd
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

## Group 2: Proposed carried: the finding names its own open-list item

*The heading is the selection maker's (assistant, 2026.12.01).*

> **Note by assistant, 2026.12.01:** FL-0908's carrier cell was none. Its statement says the defect is G12 item 119 and already on the open list, so the cell now names that item.

**Group line (DS-4):** not offered: 1 row(s) with a warning (FL-0908).

### FL-0908

```text
id: FL-0908
entered: 2026.11.29
source: derived/topak-sici-assessment-2026.11.16.md
source_id: SA-6
kind: finding
severity: ungraded
statement: Resource limits. SICI 3.5.4 asks for them. G12 item 119 finds that the launcher "applies no memory, CPU or environment limits, and ignores unknown launch keys". This is the same defect seen from outside, and is already on the open list.
against: G12 item 119
state: open
checked_at: 5a77f976388ad45d0405c2437cdd3423fc49a8d3
evidence: the source's own statement, at line 225; not graded by a second reader
carrier: G12 item 119
proposed: carried (assistant, 2026.12.01): by the carrier this row names: open-list item 119, a new item at G12 and not closed in any cut. The finding's own words are that it 'is already on the open list'. For `ref`: the debt its carrier names: open-list item 119, a new item at G12 and not closed in any cut
disposition: 
disposed: 
ref: 
same_as: 
note: source line 225; carrier regraded 2026.12.01 (assistant) from none: the statement itself names the item
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open
