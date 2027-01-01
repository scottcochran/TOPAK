# Findings

`ledger.tsv` is the one list of findings made against this repository: what was found, how each finding stands, and
what the custodian decided about it. The rule is ADR-0078, **ratified in Batch 42 (2026.12.14) and in force**. The
dispositions written before that date were made under a rule that was not yet in force, and they stand (ADR-0078 §6
D-1).

It is a living file. It changes between cuts, a checkpoint's manifest measures it, and it is not a record: it
decides nothing about the design, and a row changes no record.

## What gets a row

- A finding stated in a frozen file: a checkpoint, a derived document or directory, the narrative archive, a process
  log, a results or evidence file. The file cannot say how the finding stands, so the row does.
- A finding made with no document: in a session, at the review of a pull request, by an outside reader. The row is
  its statement.

What a living file states of itself is **not** copied here: a record's Open obligations and Pending line, the rows
of `mechanism/GAPS-AND-ASSUMPTIONS.md`, the errata in `checkpoints/README.md`, and what a ratcheted check prints.
A finding *against* one of those is a finding and gets a row. A safety finding under private handling
(`SECURITY.md`) has no row until the custodian discloses it.

## The columns

Tab-separated, one row for each finding, no quoting. A cell holds no tab and no line break.

| Part | Column | What it holds |
|---|---|---|
| **Found** | `id` | `FL-` and four digits, in the order rows are entered. Never reused, never changed. Final when merged to `main` |
| | `entered` | The date the row was entered, as `2026.11.29` |
| | `source` | The path of the file that states the finding, or `session` and a date |
| | `source_id` | The identifier the source gave the finding (`CR-41`, `K1-3`, `SF-4`), or its line |
| | `kind` | finding · gap · exposure · stale sentence · suggested entry · question |
| | `severity` | The source's own grade: High · Medium-High · Medium · Low-Medium · Low, or `ungraded` |
| | `statement` | The finding, in the source's words |
| | `against` | The place in the tree it is about, as the source cited it |
| **State** | `state` | open · partly addressed · appears addressed · superseded · cannot tell |
| | `checked_at` | The commit the state was graded at, in full |
| | `evidence` | The file and line opened at that commit |
| | `carrier` | Where the corpus itself carries the item, or `none` |
| **Disposition** | `proposed` | Anyone's proposal for a disposition, and whose it is |
| | `disposition` | Empty, or `applied`, `declined` or `carried` |
| | `disposed` | The date and the source of the custodian's decision |
| | `ref` | applied: the commit, or the Batch and History tag. declined: the reason. carried: the debt's name |
| | `same_as` | The earlier row this one is the same item as. The disposition is written on that row alone |
| | `note` | Anything else. A correction to a Found column goes here |

## Who writes what

- **Found** is written once by whoever enters the row, and is not edited after the row is merged.
- **State** is rewritten by whoever checks the row against the tree, with the commit and the evidence. *Appears
  addressed* is not closed: only a disposition closes a row.
- **Disposition** is the custodian's alone. Anyone may fill `proposed`.
  - `applied`: a change answers the finding. The state is appears addressed or superseded at a commit that holds it.
  - `declined`: not acted on, with the reason. This covers a finding that is wrong and one that has been overtaken.
  - `carried`: named debt, with a carrier that is not `none`. A carried row is still owed.

What the lint holds a disposition to:

- **`applied`** names in `ref` a commit of the repository, or a Batch (`Batch 41, ADR-0015 E2`). Where it names a
  commit, the row's `checked_at` has to contain it, so the state was graded after the change and not before.
- **`carried`** names in `carrier` at least one thing that can carry a debt, in a form the lint can look up:
  `G12 item 121`, `G11 items 88, 90 and 92`, `ADR-0054 open obligations`, `ADR-0033 A18 (pending)`, `GAPS I47`. Each
  one named has to be there and open: the item not closed or discharged at the latest cut to state it, the record's
  file present, the amendment still Pending in its History, the gaps row present. When a cut closes an item, the
  rows it carried need a new disposition in the same change.
- **A changed disposition keeps the old one.** `note` gains `was declined: <its old ref>`, or whichever it was.

A disposition here is the drafter's own until a reader who is not the author has read the finding. Dispositioning
every row does not complete the review ADR-0029 A2.1 asks for.

## Dispositioning rows: a pass

ADR-0079 (ratified in Batch 42) has dispositions made at a **pass**, through `tools/findings-present.py`. The assistant, or
anyone, chooses and groups the rows; the program shows them; the custodian decides; the program checks and writes.

1. **A selection** is a text file: `by:` and `filter:` lines, then `# heading` lines, each followed by row
   identifiers. A line starting `> ` is a note on the heading or row above it, shown under the selection maker's
   name. Nothing in a selection is shown as a row's.
2. **Present it** at a commit, into a new pass directory:
   `tools/findings-present.py present <selection> --at HEAD --out findings/passes/<date>-<n>`.
   This writes `presentation.md` (every selected row, every cell verbatim, the checks, and what the selection
   left out), `sheet.tsv`, a copy of the selection and `pass.txt` (the commit and three digests).
3. **The custodian fills `sheet.tsv`:** the `channel` line, and `decision`, `ref` and `note` on each line to
   decide. An empty line decides nothing. A group line is offered only when no row in the group warns and none is
   High or Medium-High; a row's own filled line takes it out of the group. A `-` line belongs to a row with a
   `same_as`, which its primary decides.
   **Or fill it in the terminal:** `tools/findings-sheet.py findings/passes/<date>-<n>`. It shows each line with
   the row as the presentation showed it, sets a decision on a keystroke (`a`, `d`, `c`), copies the ref a row's
   proposal names on `p`, and on `A`, after you confirm, does `p` and `a` for every undecided row of a group whose
   proposal is applied, skipping rows that warn or are High or Medium-High. It edits the ref, note and channel,
   checks the sheet as apply would without writing the ledger (`v`), and saves only on `s`. It fills in nothing
   by itself. `?` lists the keys. Pasted text is taken as one event and never as keystrokes: in an edit field it
   goes in whole, with each line break made a space, and anywhere else it is ignored and sets nothing.
4. **Apply it:** `tools/findings-present.py apply findings/passes/<date>-<n>`. It renders the presentation again
   and refuses unless the bytes are the same, runs the checks of ADR-0079 §5 (the lint among them), and writes the
   ledger only if nothing refuses. A refused pass writes `refused.txt` and no row; correct the sheet in a new pass.
5. **The custodian commits** the pass directory and the ledger, locally, with their own key. The program commits
   nothing.

`tools/findings-present.py check`, in the `checks` workflow, holds every pass to the ledger: each row a pass
decided has that decision, or says in `note` what it was, and every row naming a pass names one that was applied.
A pass directory is not edited once it is on `main`.

## Adding a row

Append it with the next identifier. A dated document that states findings adds their rows in the same pull request,
keeps its own identifiers for them, and does not cite their ledger identifiers, which can move until merge. Two
branches that both add rows take the same numbers, and the second to merge renumbers its own. No two rows may have
the same `source` and `source_id`.

`tools/findings-rows.py --rows derived/<document>.md` prints the rows for a document's items, ready to append: each
finding the document gives its own identifier (a heading `### SF-4. …`, a bold lead `**BD-2. …**`, a bullet
`- **L-1.** …` or a table row `| S-1 | … |`, in an unbroken series), and each item of a section headed "Suggested
entries, none made". Correct the state, the carrier and the note before appending.

`not-entered.tsv` lists the items that are deliberately not rows, each with its reason. An item of a later derived
document needs a row or a line there; `tools/findings-rows.py --check` fails otherwise.

## Checking it

```sh
tools/findings-lint.py --base "$(git merge-base origin/main HEAD)"   # the form, and nothing removed or rewritten
tools/findings-lint.py --counts                                      # the counts a checkpoint states
tools/findings-lint.py --selftest                                    # each rule, shown refusing
tools/findings-seed.py --check                                       # the first 829 rows are still the seed
tools/findings-rows.py --check                                       # every later document's items have a row
```

All four checks run in the `checks` workflow. They read form. They cannot tell that a finding a document states only
in prose has a row, that a disposition is the custodian's, that a state is right, or that the change an `applied`
row names does answer the finding.

## The seed

The first 829 rows are the self review of 2026.11.11, as `tools/findings-seed.py` builds them from the register and
three tables of its annex at fixed digests:

- **FL-0001 to FL-0340**: Part I of `register.tsv`, every row but the open obligations and pending amendments.
- **FL-0341 to FL-0825**: the 485 findings of `findings.tsv` that a verifier confirmed.
- **FL-0826 to FL-0829**: the four sentences of the register's §5, item 11, about the derived documents as documents.

Part II of the register, one row for each derived document, is not seeded: such a row describes a document, and
what Part II found is what item 11 says.

- **Every seeded row was graded at `bbda621`**, the review's pin, and had no disposition when it was seeded. Since
  then rows have been regraded and dispositioned at passes (`findings/passes/`). `tools/findings-lint.py --counts`
  says how the rows stand now, and reports as stale each row still graded behind the latest cut.
- **Six rows have a `same_as`**, for the three groups the register's §5 item 9 calls the same item. The readers'
  findings that met a known defect again are linked in `note` on both rows, and are not merged.
- `tools/findings-seed.py --check` rebuilds the seed and compares the Found columns of those rows.

## Rows after the seed

**FL-0830 to FL-0938**, entered 2026.11.29, are from the derived documents dated after 2026.11.11 that are on
`main`. A row was entered for each finding a document gives its own identifier, and for each item of a section it
titles "Suggested entries, none made".

| Rows | Source | What |
|---|---|---|
| FL-0830 to FL-0881 | `derived/scenarios-2026.11.12/FINDINGS_TOPAK.md` | SF-1 to SF-26, and its 26 suggested entries |
| FL-0882 to FL-0889 | `derived/topak-schelling-points-2026.11.13.md` | 8 suggested entries |
| FL-0890 to FL-0902 | `derived/topak-boundaries-sequence-assessment-2026.11.14.md` | BD-1 to BD-8, and 5 suggested entries |
| FL-0903 to FL-0920 | `derived/topak-sici-assessment-2026.11.16.md` | SA-1 to SA-10, and 8 suggested entries |
| FL-0921 to FL-0931 | `derived/topak-adr-skills-comparison-2026.11.18.md` | SK-1 to SK-7, and 4 suggested entries |
| FL-0932 to FL-0938 | `derived/topak-shortest-path-to-poc-2026.11.26.md` | S-1 to S-3, and L-1 to L-4 |

- **Each is graded as its source states it**, at the last commit that changed the source, and by no second reader.
  The `evidence` cell says so. S-1 to S-3 are *appears addressed*, because their source says its own commit made
  the change.
- **Each statement is the source's words.** `tools/findings-rows.py --check` rebuilds the Found columns of these
  109 rows from the six documents, each at a fixed digest, and compares.
- **A suggested entry's `note` names the findings its source names for it.** Nothing is merged.
- **Not entered:** a finding a document states only in prose, with no identifier; and anything from the six later
  documents that have neither an identified finding nor a suggested-entries section.
- **The six documents are the ones in the table above.** A seventh, entered 2026.12.02, is described below;
  `tools/findings-rows.py --check` holds its rows to coverage, each item to a row, and does not rebuild them.

**FL-0939 to FL-0942**, entered 2026.12.01, are four points from the two readings of the AI-control literature by an
outside model, `derived/topak-ai-control-reading-qwen-3.8-reasoning-2026.12.01.md` and its `-agentic-` companion.

- **They were entered by hand, at the custodian's instruction, and chosen by the assistant.** The readings give their
  points no identifiers, so `source_id` is the line and `tools/findings-rows.py --check` does not rebuild these rows.
- **The rest of the two readings is not entered.** Most of it restates findings that already have rows.
- **Each is graded as its source states it.** Where the row's `evidence` names a line of the tree, the assistant
  opened that line and it says what the reading quotes. Nothing else in the row was checked.

**FL-0943 to FL-0983**, entered 2026.12.02, are DF-1 to DF-41 of `derived/topak-diagram-batch-findings-2026.12.02.md`:
what drawing and amending twenty-five diagrams that day found in the records, the modules and the ledger.
`tools/findings-rows.py --rows` built them from the document, and each is graded as its source states it, at the
commit that added the document, and by no second reader. The document says of each item whether the assistant checked
it.

**FL-0984**, entered 2026.12.06, is a finding made in session, with no document: a bundle entrypoint of the form
`allow if not refused` fails open when its rules package is absent. The assistant found it answering the custodian's question
about deny-only, and checked it with OPA. It was entered at the custodian's instruction.

**FL-0985 to FL-0992**, entered 2026.12.08, are findings made in session, with no document: what building and
measuring the scripted cell Observer of ADR-0039 §8 found in the reference, its read path and its transports. They
were entered at the custodian's go-ahead for step 9 of that day's plan, each is graded as the session found it, at
`c60e431`, and by no second reader. FL-0990 was fixed in the same session, and its row is `appears addressed`.

**FL-0993 to FL-0998**, entered 2026.12.09, are findings made in session, with no document: what building the
Reader's facts of ADR-0037 §9 and running the Reader rehearsal at rung 1 found in the reference, its models, the
occupant's run and an earlier plan. They were entered at the custodian's go-ahead for step 9 of that day's plan, each
is graded as the session found it, at `1f32ea6`, and by no second reader. None is addressed.

**FL-0999 to FL-1002**, entered 2026.12.11, are PT-1 to PT-4 of `derived/topak-power-of-ten-reading-2026.12.11.md`:
what reading the reference against the ten rules of Holzmann's "Power of Ten" found in its lints, a discarded
proposal, the panics inside `apply` and the trace writer. `tools/findings-rows.py --rows` built them from the
document, and each is graded as its source states it, at the commit that added the document, and by no second reader.
The `evidence` of each names the lines the assistant opened, and the document says that none of the four was
provoked. The assistant entered them with the document, unasked; the custodian kept them the same day.

**FL-1003 to FL-1008**, entered 2026.12.11, are L-1 to L-6 of
`derived/topak-poc-containers-before-kubernetes-2026.11.26.md`: what building and running the compose cluster on
2026.11.26 left as leads, on the register's evidence row, the images the host-mode files name, what the node log and
`status` say after a crash and during a partition, and the one code change a Kubernetes stage would need.
`tools/findings-rows.py --rows` built them from the document, and each is graded as its source states it, at the last
commit that changed the document, and by no second reader. The document was written before
`tools/findings-rows.py --check` existed, and its pull request (#105) was still open when that check refused it for
six items with no row; the rows were entered then, at the custodian's instruction. The `note` of three says what the
assistant saw at entry: FL-1003 is on the same row of the register as FL-0935, FL-1004 answers FL-0937 and states no
defect, and FL-1005 is partly overtaken by `tools/OPA-PIN`. None is regraded.

**FL-1009 to FL-1010**, entered 2026.12.13, are AO-1 and AO-2 of
`derived/topak-obligations-and-norms-sketch-2026.12.13.md`: that the alignment-practice reading of the same date
omits the closest outside work on enforcement, and that nothing restricts the built-ins a bundle may call.
`tools/findings-rows.py --rows` built them from the document, and each is graded as its source states it, at the
commit that added the document, and by no second reader. The `evidence` of each names the lines the assistant opened.
FL-1010 was read and not provoked: no bundle with such a rule was built or loaded. The assistant entered them with
the document, unasked.

**FL-1011**, entered 2026.12.13, is NH-1 of `derived/topak-norm-hierarchy-and-labellers-2026.12.13.md`: that the
obligations sketch of the same date puts a fold in the mechanism and does not weigh the two places the corpus speaks
to that. `tools/findings-rows.py --rows` built it from the document, and it is graded as its source states it, at the
commit that added the document, and by no second reader. Its `evidence` names the lines the assistant opened. That
document's annex also bears on FL-1010: with the pinned OPA binary and no capabilities file a rule that reads the
clock compiles, and with one it does not. FL-1010 is not regraded. The assistant entered the row with the document,
unasked.

**FL-1012**, entered 2026.12.15, was found in a session, so the row is its statement: the pinned prover has a third
unsound case, a `CASE` with two true guards, which no record in force names. The repository's `proofs` check found it
on pull request 173, by refusing under a newer build a step the pinned build had certified. Upstream had it already.
The row is checked at the commit before the amendment that would record it (ADR-0046 A4, pending) was drafted, and its
proposed disposition is the assistant's. The assistant entered it at the custodian's direction.

**FL-1013 to FL-1017**, entered 2026.12.09, are five of the eight leads of two derived documents of 2026.11.27:
L-1 to L-3 of `derived/topak-technology-readiness-reading-2026.11.27.md`, and L-3 and L-4 of
`derived/topak-togaf-mapping-2026.11.27.md`.

- **`tools/findings-rows.py --rows` built them, and the assistant chose which to enter.** Each is graded as its
  source states it, at the last commit that changed the source, and by no second reader.
- **Two are entered as `question`** where the script gave `finding`: each asks whether the corpus should state
  something at all, which is the custodian's to say. Each row's `note` says so.
- **The other three leads have lines in `not-entered.tsv`.** Each says what its own document did not read or did
  not confirm, which is a limit of the document and not a finding against the tree.
- **The choice is the assistant's.** It was made to meet the coverage check after the two documents were written,
  and not at the custodian's instruction.

**FL-1018 to FL-1033**, entered 2026.12.16, are from `derived/topak-medicare-scenario-norms-hierarchy-observability-2026.12.16.md`, which reads the OpenAI and Medicare scenario entry of the same date against the norm records, the ranking of norms and observability: its findings MD-1 to MD-9 and the seven items of its §6. `tools/findings-rows.py --rows` built them from the document. The findings are graded as the source states them, at the commit the document was read against, and by no second reader; their `evidence` names the lines the assistant opened. The suggested entries are ungraded. The drafter of the document also wrote the scenario entry, so neither reads the other independently. The assistant entered the rows with the document, at the custodian's direction.

**FL-1034 to FL-1039**, entered 2026.12.16, are WV-1 to WV-6 of
`derived/topak-world-effects-and-pushback-reading-2026.12.16.md`: what reading the records, the command-chain overlay
and the norm hierarchy for the world outside the deployment found that no record says. The statements are the ones
`tools/findings-rows.py --rows` gives for the document, and each row is graded as its source states it, at the commit
the document was read against, and by no second reader. The `evidence` of each names lines of the records. The
assistant entered them with the document.

**FL-1040 to FL-1047**, entered 2026.12.16, are the eight suggested entries of §7 of
`derived/topak-human-coordination-article-reading-2026.12.16.md`, none made: what one article on coordination among
people and among agents would have the corpus state, measure or weigh. `tools/findings-rows.py --rows` built them from
the document, at the commit that added it, and no second reader has graded them. The assistant entered them with the
document.

These two paragraphs were written after their pull requests (#179 and #180) merged without them. The rows of #178,
#179 and #180 were renumbered as the four pull requests of 2026.12.16 merged, since each had begun at FL-1013.

**FL-1048 to FL-1059**, entered 2026.12.31, are RI-1 to RI-4 and the eight suggested entries of §8 of
`derived/topak-constrained-refinement-codegen-reading-2026.12.31.md`, none made: what reading an outside model's
proposal to generate code from a constrained TLA+ refinement found in the two operational modules, the replica's
configuration type and ADR-0057 (Proposed). `tools/findings-rows.py --rows` built them from the document, at the
commit that added it. The four findings carry the document's own grades, and no second reader has graded them. The
`entered` date is the document's, the custodian's local date; the session's clock read 2027.01.01 UTC. The
assistant entered them with the document.
