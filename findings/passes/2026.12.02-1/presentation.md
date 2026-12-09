# Findings ledger: a presentation for disposition

Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git at
the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.

- **Ledger:** `findings/ledger.tsv` at `14b857c859ed0b173fc20fd29fe583319ec5dad4` (0a8bbde16c700f6e)
- **Presenter:** `tools/findings-present.py`, sha256 `713bb1236263c7f3454b756b3b80ad683939a8d37d83d3ac9a7ecffbc04cd6f2`
- **Selection:** `selection.txt`, sha256 `00136fb888a7ea4e5a4a9ae4712f85f336850faa01bf616e64772bbfd53cf934`
- **Latest checkpoint:** SHA256SUMS-G12 at `0a1bc8d`

## The selection, in its maker's words

- **By:** assistant, 2026.12.02
- **Filter:** the four rows entered on 2026.12.01 from the two outside readings of the AI-control literature, FL-0939 to FL-0942
- **Rows selected:** 4, in 3 group(s)

## What the selection leaves out (SE-4)

- **Rows with no disposition that are not selected, nor shown under a selected row: 665.** By severity: High 1 · Medium-High 11 · Medium 85 · Low-Medium 179 · Low 178 · ungraded 211.
- **High or Medium-High among them: 12.** FL-0341, FL-0382, FL-0383, FL-0439, FL-0466, FL-0596, FL-0624, FL-0625, FL-0676, FL-0677, FL-0678, FL-0718.
- **Rows tied to a selected row that are not selected: 1.** FL-0006.

## Group 1: Proposed applied: the safety paper was corrected in fb0998e

*The heading is the selection maker's (assistant, 2026.12.02).*

> **Note by assistant, 2026.12.02:** Both rows are regraded appears addressed at fb0998e. Each change is to AI_SAFETY_README.md only: §4 now says what an accepter cannot be shown, and commitment 3 names the assumption beside it. Read the two new sentences before applying; they are the assistant's wording in the custodian's paper.

**Group line (DS-4):** not offered: 1 row(s) with a warning (FL-0939).

### FL-0939

```text
id: FL-0939
entered: 2026.12.01
source: derived/topak-ai-control-reading-qwen-3.8-reasoning-agentic-2026.12.01.md
source_id: line 191
kind: finding
severity: ungraded
statement: No residual-risk quantity. There is no TOPAK analogue of a sabotage rate, so the design cannot be compared to any alternative — which is why FL-0126 was declined rather than resolved. A design that cannot express how much safety remains after its theorems cannot tell an adopter what they are accepting, despite `AI_SAFETY_README.md` §4 claiming "Someone who accepts a risk through TOPAK can be shown exactly what they accepted."
against: AI_SAFETY_README.md §4; FL-0126
state: appears addressed
checked_at: fb0998eab95bdc96f1f912a533b12cca797c6a17
evidence: AI_SAFETY_README.md:72 and AI_SAFETY_README.md:73 now read 'can be shown exactly which bounds they accepted. They cannot be shown how much risk is left inside those bounds: the corpus has no measure of it'; regraded 2026.12.02 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.02): the sentence the finding quotes was corrected in fb0998e, and the row is regraded appears addressed there, as the evidence cell shows. The change states the lack and builds no measure: the corpus still has no quantity for the risk inside the bounds, and the paper now says so where it had claimed more. The finding's clause on FL-0126 is not answered and need not be: FL-0126 declined a note that one assessment left the comparison out, not the comparison. For `ref`: commit fb0998eab9 (2026.12.02, "AI_SAFETY_README.md: say what an accepter cannot be shown, and…"), which last wrote AI_SAFETY_README.md:72, AI_SAFETY_README.md:73
disposition: 
disposed: 
ref: 
same_as: 
note: source line 191; entered by hand at the custodian's instruction, the statement cut from that line by the assistant; regraded 2026.12.02 from open at ad52395199, where the evidence was: the source's own statement, at line 191; the sentence it quotes is at AI_SAFETY_README.md line 72; not graded by a second reader
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

### FL-0940

```text
id: FL-0940
entered: 2026.12.01
source: derived/topak-ai-control-reading-qwen-3.8-reasoning-2026.12.01.md
source_id: line 106
kind: finding
severity: ungraded
statement: `AI_SAFETY_README.md` commitment 3 promises "No record will be accepted that lets an agent reach an irreversible effect except by a person's own act." That commitment is deliverable only under A‑0068‑5 and T‑0068‑8, and neither is attested. The commitment is a governance promise resting on an unchecked assumption, and the corpus says both halves but never puts them in the same sentence.
against: AI_SAFETY_README.md §7 commitment 3; ADR-0068 A-0068-5, T-0068-8
state: appears addressed
checked_at: fb0998eab95bdc96f1f912a533b12cca797c6a17
evidence: AI_SAFETY_README.md:133, AI_SAFETY_README.md:134 and AI_SAFETY_README.md:135, in commitment 3, now read 'This commits what the records decide. It does not make that person's act an informed one: the design assumes a trained person who can see what the act requires (ADR-0068, Proposed), and §6 says what the mechanism cannot check about them'; A-0068-5 is at decisions/ADR-0068.md:93; regraded 2026.12.02 by the assistant
carrier: none
proposed: applied (assistant, 2026.12.02): the commitment and the assumption it rests on are now in the same place, by fb0998e, and the row is regraded appears addressed there, as the evidence cell shows. The change is to the position paper only. A-0068-5 and T-0068-8 stay unattested, which ADR-0068 states of itself (its ratification condition on trust roots is Not met, decisions/ADR-0068.md:165), so that part is the record's own and has no row here. For `ref`: commit fb0998eab9 (2026.12.02, "AI_SAFETY_README.md: say what an accepter cannot be shown, and…"), which last wrote AI_SAFETY_README.md:133, AI_SAFETY_README.md:134, AI_SAFETY_README.md:135
disposition: 
disposed: 
ref: 
same_as: 
note: source line 106; entered by hand at the custodian's instruction, the statement cut from that line by the assistant; regraded 2026.12.02 from open at ad52395199, where the evidence was: the source's own statement, at line 106; the commitment is at AI_SAFETY_README.md line 132 and A-0068-5 at decisions/ADR-0068.md line 93; not graded by a second reader
```

- CK-3: every line the evidence cites (1) is unchanged at 14b857c859ed
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands

## Group 2: Proposed carried: the carrier FL-0006 has

*The heading is the selection maker's (assistant, 2026.12.02).*

> **Note by assistant, 2026.12.02:** Open-list item 93 and ADR-0047's open obligations, looked up on 2026.12.02: item 93 is not closed in any cut to G12 and the record is unchanged.

**Group line (DS-4):** offered. No row has a CK-3 warning, and none is High or Medium-High. A stale grading (CK-4) is shown and does not take a row out. A warning for the decision made takes a row out at apply.

### FL-0942

```text
id: FL-0942
entered: 2026.12.01
source: derived/topak-ai-control-reading-qwen-3.8-reasoning-agentic-2026.12.01.md
source_id: line 176
kind: finding
severity: ungraded
statement: So labels exist and are carried, and the denial that would make them load-bearing is not built, and the lineage rule does not reach Run. Theme 7 concludes "for AI agents, the corpus agrees by construction, and the gaps are at its edges" — which reads as stronger than CR-6 warrants.
against: ADR-0047; mechanism/GAPS-AND-ASSUMPTIONS.md; derived/scenarios-2026.11.12/README.md theme 7; CR-6
state: partly addressed
checked_at: fb0998eab95bdc96f1f912a533b12cca797c6a17
evidence: mechanism/GAPS-AND-ASSUMPTIONS.md:46 the ADR-0047 row: labels are followed, 'Not followed: a task, and so the refusal of one with no label'; decisions/ADR-0047.md:525 Open obligations; regraded 2026.12.02 by the assistant
carrier: ADR-0047 open obligations; G11 item 93
proposed: carried (assistant, 2026.12.02): by the carrier this row names, which is the one FL-0006 (CR-6) is carried by: open-list item 93, not closed in any cut to G12, and ADR-0047's open obligations. What the row adds to FL-0006 is that theme 7 of the scenario inventory reads stronger than CR-6 warrants. That sentence is in a frozen derived document and cannot be changed; a later inventory would say it. For `ref`: the debt its carrier names: open-list item 93, not closed in any cut to G12; ADR-0047 open obligations
disposition: 
disposed: 
ref: 
same_as: 
note: source line 176; entered by hand at the custodian's instruction, the statement cut from that line by the assistant; regraded 2026.12.02 from open at ad52395199, where the evidence was the source's own statement at line 176 and the register's sentence at mechanism/GAPS-AND-ASSUMPTIONS.md line 46; set partly addressed, the grade FL-0006 has for the same debt
```

- CK-3: every line the evidence cites (2) is unchanged at 14b857c859ed
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): the carrier is there and open
- Tied rows: FL-0006 (partly addressed, carried, not selected)

## Group 3: Nothing can be proposed

*The heading is the selection maker's (assistant, 2026.12.02).*

> **Note by assistant, 2026.12.02:** The row's proposed cell says why, and what would carry it together with FL-0891 and FL-0892. Leave the line empty to decide nothing.

**Group line (DS-4):** not offered: 1 row(s) with a warning (FL-0941).

### FL-0941

```text
id: FL-0941
entered: 2026.12.01
source: derived/topak-ai-control-reading-qwen-3.8-reasoning-2026.12.01.md
source_id: line 114
kind: finding
severity: ungraded
statement: It is also, in control terms, exactly the untrusted‑monitoring problem moved up one level: the corrector is the monitor, the agent shapes what the monitor reads, and TOPAK has no jamming at that interface — no canonicalizer between an agent's output and a person's judgment. §3.1's planted‑record idea is the only instrument in the corpus that could apply there, and nothing proposes applying it to human readers.
against: AI_ALIGNMENT_README.md §4; FL-0891; FL-0892
state: open
checked_at: ad523951999848803ffe46e14ab2f66ad3cc198f
evidence: the source's own statement, at line 114; not graded by a second reader
carrier: none
proposed: none (assistant, 2026.12.02): no disposition can be proposed as the row stands. Carried needs a carrier and nothing carries it: no open-list item, record entry or gaps row names what a person in a seat reads. Its ground is that of FL-0891 (BD-2) and FL-0892 (BD-3), which have no carrier either and are undecided; it is not the same item, since it adds a suggestion, planted records for human readers. Open-list item 51 (honeypot validation at seat admission, LP-4) is about Observers and does not reach it. Applied needs a change, and none has been made. Declined would say the design leaves this to alignment, which AI_ALIGNMENT_README.md §4 says in prose and no record decides. Two ways on: an open-list item at the next cut for what a person in a seat reads, which would carry this row, FL-0891 and FL-0892 together; or a record that decides LP-4 and says whether it reaches human readers
disposition: 
disposed: 
ref: 
same_as: 
note: source line 114; entered by hand at the custodian's instruction, the statement cut from that line by the assistant
```

- CK-3: **warning.** the evidence cites no line that can be compared; nothing was checked
- CK-4: graded at or after SHA256SUMS-G12 (0a1bc8d)
- CK-8 (if declined): **warning.** `against` cites no line that can be compared; nothing was checked
- CK-9 (if carried): **warning.** the carrier is `none`, so the row cannot be carried as it stands
