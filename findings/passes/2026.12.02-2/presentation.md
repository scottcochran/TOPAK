# Findings ledger: a presentation for disposition

Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git at
the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.

- **Ledger:** `findings/ledger.tsv` at `02f97503fbc44c27579811ba159df093f297fa16` (bf79af1e0f14443a)
- **Presenter:** `tools/findings-present.py`, sha256 `713bb1236263c7f3454b756b3b80ad683939a8d37d83d3ac9a7ecffbc04cd6f2`
- **Selection:** `selection.txt`, sha256 `14ced7df40aa44682be495d6ef7a7b7b173d5ca9ff436871b67aaaa30d639f54`
- **Latest checkpoint:** SHA256SUMS-G12 at `0a1bc8d`

## The selection, in its maker's words

- **By:** assistant, 2026.12.02
- **Filter:** the eight suggested entries of derived/topak-schelling-points-2026.11.13.md §8, FL-0882 to FL-0889, none made and none decided
- **Rows selected:** 8, in 3 group(s)

## What the selection leaves out (SE-4)

- **Rows with no disposition that are not selected, nor shown under a selected row: 658.** By severity: High 1 · Medium-High 11 · Medium 85 · Low-Medium 179 · Low 178 · ungraded 204.
- **High or Medium-High among them: 12.** FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596, FL-0624, FL-0625, FL-0676, FL-0677, FL-0678, FL-0718.
- **Rows tied to a selected row that are not selected: 1.** FL-0848.

## Group 1: Proposed carried: the carrier names the debt

*The heading is the selection maker's (assistant, 2026.12.02).*

> **Note by assistant, 2026.12.02:** Open-list item 51 (honeypot validation, Open, last stated at G9) and ADR-0037's open obligations, which name LP-4. They hold the decision on LP-4. The move into Run is the entry's own and no list names it.

**Group line (DS-4):** not offered: 1 row(s) with a warning (FL-0885).

### FL-0885

```text
id: FL-0885
entered: 2026.11.29
source: derived/topak-schelling-points-2026.11.13.md
source_id: §8 suggested entry 4
kind: suggested entry
severity: ungraded
statement: Decide LP-4, and move it into Run.
against: the corpus at large (the item names no place)
state: open
checked_at: 2bf7cc513841cfe2194083ad55f6de24b3f656e6
evidence: the source's own statement, at line 291; not graded by a second reader
carrier: G9 item 51; ADR-0037 open obligations
proposed: carried (assistant, 2026.12.02): by the carrier this row names. Open-list item 51 lists honeypot validation as Open and is not closed in any cut to G12 (last stated at G9), and ADR-0037's open obligations name LP-4 'so that they are not lost' (decisions/ADR-0037.md:450-451). ADR-0039 §5 says it 'is not decided anywhere' (decisions/ADR-0039.md:236-237). The carrier holds the decision on LP-4 and not the move into Run, which no list names. For `ref`: the debt its carrier names: open-list item 51, not closed in any cut to G12 (last stated at G9); ADR-0037 open obligations (LP-4)
disposition: 
disposed: 
ref: 
same_as: 
note: source line 291
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

## Group 2: Proposed carried in part: a record's open obligation covers one side

*The heading is the selection maker's (assistant, 2026.12.02).*

> **Note by assistant, 2026.12.02:** Each carrier is live and covers part of the entry: where it would be decided, or one of the places it names. The idea each entry adds (a focal point, a coordination capacity, a focal-agreement clause) is named in no record. Carry them only if that part is enough for you; otherwise leave the lines empty.

**Group line (DS-4):** not offered: 3 row(s) with a warning (FL-0882, FL-0883, FL-0884).

### FL-0882

```text
id: FL-0882
entered: 2026.11.29
source: derived/topak-schelling-points-2026.11.13.md
source_id: §8 suggested entry 1
kind: suggested entry
severity: ungraded
statement: Name the third way. In the next residual-risk statement's §1.3, ADR-0068's TM11 row and ADR-0039 §5's sentence, say three things:
against: ADR-0068; ADR-0039 §5
state: open
checked_at: 2bf7cc513841cfe2194083ad55f6de24b3f656e6
evidence: the source's own statement, at line 268; not graded by a second reader
carrier: ADR-0039 open obligations
proposed: carried in part (assistant, 2026.12.02): ADR-0039's open obligations hold 'The residual-risk statement takes §5's sentence and D-0039-1' (decisions/ADR-0039.md:377), one of the three places the entry names. Nothing carries the third way itself, in that statement, in ADR-0068's TM11 row or in ADR-0039 §5; no record names a focal point. One open-list item at the next cut for the Schelling reading's eight suggested entries, as G12 item 122 is for the scenario inventory's findings, would carry all eight whole. For `ref`: the debt its carrier names in part: ADR-0039 open obligations (the residual-risk statement); the third way to collude is named nowhere
disposition: 
disposed: 
ref: 
same_as: 
note: source line 268
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0883

```text
id: FL-0883
entered: 2026.11.29
source: derived/topak-schelling-points-2026.11.13.md
source_id: §8 suggested entry 2
kind: suggested entry
severity: ungraded
statement: Restate ADR-0035 §7's two residuals as capacity. "Shared priors" and "shared human feedback" are a coordination capacity, not only correlated judgment. This would be a revision while ADR-0035 is Proposed.
against: ADR-0035 §7; ADR-0035
state: open
checked_at: 2bf7cc513841cfe2194083ad55f6de24b3f656e6
evidence: the source's own statement, at line 273; not graded by a second reader
carrier: ADR-0035 open obligations
proposed: carried in part (assistant, 2026.12.02): ADR-0035 is Proposed and its open obligations hold 'A `feedback` field for preference data and annotator pools (§7)' (decisions/ADR-0035.md:395), which is the shared-human-feedback residual. Nothing there restates either residual as a coordination capacity, and shared priors have no obligation; a revision of ADR-0035 would apply it. One open-list item at the next cut for the Schelling reading's eight suggested entries, as G12 item 122 is for the scenario inventory's findings, would carry all eight whole. For `ref`: the debt its carrier names in part: ADR-0035 open obligations (the `feedback` field, §7); the restatement as capacity is named nowhere
disposition: 
disposed: 
ref: 
same_as: 
note: source line 273
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

### FL-0884

```text
id: FL-0884
entered: 2026.11.29
source: derived/topak-schelling-points-2026.11.13.md
source_id: §8 suggested entry 3
kind: suggested entry
severity: ungraded
statement: A focal-agreement clause beside ADR-0035 §6, subtract-only.
against: ADR-0035 §6
state: open
checked_at: 2bf7cc513841cfe2194083ad55f6de24b3f656e6
evidence: the source's own statement, at line 275; not graded by a second reader
carrier: ADR-0035 open obligations
proposed: carried in part (assistant, 2026.12.02): ADR-0035 is Proposed and its open obligations hold 'The §6 suite. Construction, the planted-defect classes, and how often it runs' (decisions/ADR-0035.md:398), which is where a clause beside §6 would be decided. Nothing there names focal agreement or common-mode choice, so the clause itself is carried nowhere; a revision of ADR-0035 would apply it. One open-list item at the next cut for the Schelling reading's eight suggested entries, as G12 item 122 is for the scenario inventory's findings, would carry all eight whole. For `ref`: the debt its carrier names in part: ADR-0035 open obligations (the §6 suite); the focal-agreement clause is named nowhere
disposition: 
disposed: 
ref: 
same_as: 
note: source line 275
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open

## Group 3: Nothing can be proposed

*The heading is the selection maker's (assistant, 2026.12.02).*

> **Note by assistant, 2026.12.02:** No open-list item, record entry or gaps row names any of these. One open-list item at the next cut for the reading's eight entries, as G12 item 122 is for the scenario inventory, would carry all eight whole. Leave the lines empty to decide nothing.

**Group line (DS-4):** not offered: 4 row(s) with a warning (FL-0886, FL-0887, FL-0888, FL-0889).

### FL-0886

```text
id: FL-0886
entered: 2026.11.29
source: derived/topak-schelling-points-2026.11.13.md
source_id: §8 suggested entry 5
kind: suggested entry
severity: ungraded
statement: A deterministic canonicalizer before the Observer reads. It runs on the mechanism side, is promoted with the bundle, and declares its loss as a parameter. It is not a model.
against: the corpus at large (the item names no place)
state: open
checked_at: 2bf7cc513841cfe2194083ad55f6de24b3f656e6
evidence: the source's own statement, at line 297; not graded by a second reader
carrier: none
proposed: none (assistant, 2026.12.02): no disposition can be proposed as the row stands. Carried needs a carrier and nothing carries it: no open-list item, record entry or gaps row names a canonicalizer or what the Observer is given to read. Applied needs a change, and none has been made. One open-list item at the next cut for the Schelling reading's eight suggested entries, as G12 item 122 is for the scenario inventory's findings, would carry all eight whole
disposition: 
disposed: 
ref: 
same_as: 
note: source line 297
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0887

```text
id: FL-0887
entered: 2026.11.29
source: derived/topak-schelling-points-2026.11.13.md
source_id: §8 suggested entry 6
kind: suggested entry
severity: ungraded
statement: An alphabet lint for open inputs.
against: the corpus at large (the item names no place)
state: open
checked_at: 2bf7cc513841cfe2194083ad55f6de24b3f656e6
evidence: the source's own statement, at line 299; not graded by a second reader
carrier: none
proposed: none (assistant, 2026.12.02): no disposition can be proposed as the row stands. Carried needs a carrier and nothing carries it: no open-list item, record entry or gaps row names open inputs. ADR-0065's open obligations ask whether a topic may carry free text (decisions/ADR-0065.md:182), which is one input of one overlay record and not this lint. Applied needs a change, and none has been made. One open-list item at the next cut for the Schelling reading's eight suggested entries, as G12 item 122 is for the scenario inventory's findings, would carry all eight whole
disposition: 
disposed: 
ref: 
same_as: 
note: source line 299
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0888

```text
id: FL-0888
entered: 2026.11.29
source: derived/topak-schelling-points-2026.11.13.md
source_id: §8 suggested entry 7
kind: suggested entry
severity: ungraded
statement: A focal-moment audit, beginning with the correlator. For every mechanism event, record whether it weakens oversight, whether it removes authority at once, and whether the principals watched can see it.
against: the corpus at large (the item names no place)
state: open
checked_at: 2bf7cc513841cfe2194083ad55f6de24b3f656e6
evidence: the source's own statement, at line 304; not graded by a second reader
carrier: none
proposed: none (assistant, 2026.12.02): no disposition can be proposed as the row stands. Carried needs a carrier and nothing carries it: ADR-0051's open obligations (decisions/ADR-0051.md:432) name no audit of what a watched principal can see, and no open-list item does. The reading's own §9 leaves two facts about the correlator unsettled. Applied needs a change, and none has been made. One open-list item at the next cut for the Schelling reading's eight suggested entries, as G12 item 122 is for the scenario inventory's findings, would carry all eight whole
disposition: 
disposed: 
ref: 
same_as: 
note: source line 304
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0889

```text
id: FL-0889
entered: 2026.11.29
source: derived/topak-schelling-points-2026.11.13.md
source_id: §8 suggested entry 8
kind: suggested entry
severity: ungraded
statement: State the honest-side rule. ADR-0065 §6 and SF-19's lint ("no safety property may require two effects to co-occur") between them imply it. One sentence in the ToO would make it a principle: no honest coordination rests on tacit agreement, and every default an honest party falls back on is safe for any subset that takes it.
against: ADR-0065 §6
state: open
checked_at: 2bf7cc513841cfe2194083ad55f6de24b3f656e6
evidence: the source's own statement, at line 306; not graded by a second reader
carrier: none
proposed: none (assistant, 2026.12.02): no disposition can be proposed as the row stands. Carried needs a carrier and nothing carries it: the entry asks for a sentence in the Theory of Operation, and no open-list item or record entry names it. SF-19's lint, which it builds on, is FL-0848, carried by G12 item 122; that item is the scenario inventory's and does not name this rule. Applied needs a change, and none has been made. One open-list item at the next cut for the Schelling reading's eight suggested entries, as G12 item 122 is for the scenario inventory's findings, would carry all eight whole
disposition: 
disposed: 
ref: 
same_as: 
note: source line 306; the source names SF-19 (FL-0848)
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: **stale.** graded behind SHA256SUMS-G12 (0a1bc8d): the grading is older than the latest checkpoint
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
- Tied rows: FL-0848 (open, carried, not selected)
