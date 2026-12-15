# Remainder rows: one TLC run for everything a mutation leaves alone

> explain the optimization technique used to facilitate the coverage of the mutation matrix testing. look in both
> the Topak and gov-tla repos.

> Is there an existing derived doc on this in TOPAK?

> write a derived doc on the remainder-row technique in TOPAK

(The custodian's prompts of 2026.12.15, in order. The first two were answered in the session; the answer to the
second was no.)

**2026.12.15** · derived · an answer, not a record · prepared by Claude at the custodian's request · basis: this
tree at `fcea5cd` (branch `claude/great-curie-yiphn3`, level with `main`), and the gov-tla repository at `fbfcf8a`
(its `main` of 2026.12.07) · the figures in §3, §4.1 and §5.2 are read from four committed results files; §2,
§4.2 and §6 report sixteen scratch TLC runs made in the session with the pinned jar, outside the tree · no source
file was changed: the tree gains this file and its row in `derived/README.md`

Nothing here is ratified, and this document proposes no decision text. It gives no finding an identifier and enters
no row in `findings/ledger.tsv`. §8 lists three things that could follow, none done. §9 says what was not checked.

**Not independent.** The drafter is of the corpus drafter's lineage, and sessions of the same model wrote the row
lists, the generators and the gov-tla note read here.

**How it was read.** The three row lists, their two generators and two run scripts were read in full, and the
results files were read by script and in part by eye. Counts of rows, cells and states come from a script over
those files, and times are the sums of the `Finished in` lines TLC printed into each results file, which are whole
seconds on the machine that made the file. An estimate is marked as one where it appears.

---

## 0. Short answer

1. **What it is.** A module with n properties and k mutations has a k × n matrix of claims: this mutation breaks
   this property, or leaves it alone. Run one cell at a time, that is k × n TLC launches. A remainder row replaces
   every "leaves it alone" cell of one mutation with a single launch that lists all of those properties as
   invariants. The cells the mutation must break keep a row each.
2. **Why it is sound.** TLC explores the whole reachable state space whichever invariant it checks, and checks
   every invariant in the configuration on every state. One exploration that reports no error says each listed
   invariant holds. Nothing is sampled or assumed.
3. **Where it is.** Three row lists: `spec/Workflow-rows.txt`, `spec/Workflow_A1-rows.txt` and
   `spec/Mesh-rows.txt`, run by `spec/workflow-gen-results.sh` and `spec/mesh-gen-results.sh`. Twenty-six
   remainder rows carry 216 cells. The name is ADR-0054 §12's and ADR-0055 §11's.
4. **What it saves.** 190 launches across the three lists. For `Mesh` that is an estimated five and a half hours
   on top of the 68 minutes its results file took; for `Workflow`, 29 minutes on top of six.
5. **What it does not fix.** The size of one exploration. Three remainder rows are still checked under a state
   constraint, and one of them is 88% of `Mesh`'s time. The proofs cover what those bounds leave out.
6. **Where it is not.** The row format the newer modules use, and the one the `writing-tla-specs-and-proofs` skill
   bundles, takes one property per row. gov-tla uses that format, and its note of 2026.11.17 proposes this
   technique as untried.

## 1. The matrix, and what one cell costs

`spec/README.md` asks of every module that each mutation fail its property and that `Safe` hold unmutated. The
skill's `references/model-checking.md` adds the row that is "most often skipped and the one the proofs later
need": one per mutation and property it must **not** break, expected to hold. Those rows are the "Breaks under"
column, and a theorem's hypothesis is the set of mutations whose rows against its property read as violated.

So the full matrix has a cell for every mutation and every property. Almost all of it is the third kind of row.
`Workflow.tla` has ten properties and nine mutations: 90 cells, of which 12 are breaks and 78 are holds.

A cell run alone costs one TLC launch. A launch has two parts:

- **A fixed part**: the JVM starts, TLC parses the module and computes the initial states. About five seconds on
  the machines that made the committed files (§5.2).
- **The exploration**: every reachable state under that mutation, once. It does not depend on which invariant is
  being checked, or on how many.

A break cell is cheap, because TLC stops at the first violating state: `do1` stops after 153 distinct states. A
hold cell is the expensive kind, because TLC must finish. Under `M_DECIDEONLY` that is 3,237,513 states, thirty
times the 106,199 of the unmutated module, since removing a guard grows the graph.

## 2. The technique

A row of the three lists is `name mut invariant[,invariant...] [constraint]`. The generator writes one `INVARIANT`
line into the row's configuration for each name in the comma-separated list (`spec/workflow-gen-results.sh`, the
line that writes the `.cfg`). A mutation's block is then:

```
do1      M_DECIDEONLY  AppliedRouteEnabled
do2      M_DECIDEONLY  FindingPrecedesNoRoute
do3      M_DECIDEONLY  OneRoutePerDecision
do_rest  M_DECIDEONLY  ChosenOnlyByRoute,EdgeAfterCoverage,TaintedNeverOutward,GrantUnderPromotion,PromotedAlternates,CompletedOnlyBySink,BasisStable
```

Three rules make the block.

- **One row for each property the mutation must break.** TLC stops at the first violation and names one invariant.
  A row that listed two expected breaks would show only one of them. Run in the session with all ten properties
  listed under `M_DECIDEONLY`, which breaks three, TLC reported `AppliedRouteEnabled` and stopped after 152 states.
- **One row, named `_rest`, for every other property.** It must run to completion with no error. Its state count
  is the size of the mutated graph.
- **The two sets partition the conjuncts of `Safe`.** Checked in the session for all twenty-six blocks: each
  block's break rows and its remainder row are disjoint and together are exactly the conjuncts of the module's
  `Safe` (ten, eleven and seven). Nothing in the tree checks this; a property left out of both would be a cell
  nobody ran.

The list is given to TLC as separate `INVARIANT` lines, not as a conjunction defined in the module, for two
reasons. The modules are frozen by digest, so a new operator for each mutation's remainder would be a module edit.
And TLC names the invariant it finds violated: given the conjunction `Safe` under `M_DECIDEONLY` in the session it
said only `Invariant Safe is violated`.

The unmutated `safe` row is the same idea at `Mut = "none"`, where the remainder is every property.

## 3. Where it is used

| Row list | Module | Rows | Properties | Mutations | Remainder rows | Cells they carry | Launches saved |
|---|---|---|---|---|---|---|---|
| `spec/Workflow-rows.txt` | `Workflow.tla` | 33 | 10 | 9 | 9 | 78 | 69 |
| `spec/Workflow_A1-rows.txt` | `Workflow_A1.tla` | 36 | 11 | 10 | 10 | 97 | 87 |
| `spec/Mesh-rows.txt` | `Mesh.tla` | 23 | 7 | 7 | 7 | 41 | 34 |
| Total | | 92 | | 26 | 26 | 216 | 190 |

"Launches saved" is the cells a remainder row carries, less the one launch it takes. The files arrived with the
modules on 2026.10.08 (commit `c8b696a`), and `Workflow_A1`'s list on 2026.11.20 (`15e56c2`). The results are
`spec/Workflow-results-2026.10.08.txt`, `spec/Workflow_A1-results-2026.11.20.txt` and
`spec/Mesh-results-2026.10.07.txt`. In all three every remainder row completed with no error.

The records name the rows. ADR-0054 §12 (Proposed) says each mutation "is shown to break nothing else" and that
"One remainder row is bounded"; ADR-0055 §11 (Proposed) says two are. `spec/README.md`'s rows for
`Workflow_proof.tla` and `Mesh_proof.tla` use the same word.

## 4. What it saves

### 4.1 From the committed results files

| Results file | All rows | Remainder rows | States in remainder rows | Estimated extra, one launch per cell |
|---|---|---|---|---|
| `Workflow`, 2026.10.08 | 362 s | 239 s | 11,495,898 | 1,727 s (29 min) |
| `Workflow_A1`, 2026.11.20 | 147 s | 142 s | 11,781,100 | 1,196 s (20 min) |
| `Mesh`, 2026.10.07 | 4,089 s (68 min) | 4,000 s | 518,354,003 | 19,953 s (5.5 h) |

The last column is an estimate: for each remainder row, its recorded time multiplied by one less than the number
of properties it lists. It assumes a launch that checks one property takes as long as the launch that checked all
of them, which §4.2 measured on two blocks. The three files were made on different machines and Java versions, so
the rows of this table do not compare with each other. `Workflow_A1`'s short rows are recorded as `00s`, so its
first column is low.

Run per cell, `Mesh` would explore about 3.1 billion states where its list explores 518 million, and would take
most of a working day. `spec/modules.tsv` already lists `Mesh` at tier `manual`, and `tools/check-results.sh` gives
the reason: about 70 minutes on the machine that made it.

### 4.2 Measured in the session

`Workflow.tla` at its committed digest (`a72973b5878e9468`), the pinned `tla2tools.jar` (v1.7.4), OpenJDK 21.0.13,
one worker, a four-core container, wall-clock time for the whole launch.

| Mutation | Run | Properties listed | Distinct states | Time |
|---|---|---|---|---|
| `M_DEFAULT` | the remainder row | 9 | 145,485 | 5.8 s, and 5.4 s repeated |
| `M_DEFAULT` | each of the nine alone | 1 | 145,485 each | 4.7 s to 5.6 s; 47.4 s together |
| `M_UNCOVERED` | the remainder row | 9 | 935,588 | 29.8 s |
| `M_UNCOVERED` | `BasisStable` alone | 1 | 935,588 | 27.0 s |

Nine invariants cost about a tenth more than one at 935,588 states, and no measurable amount at 145,485. Every
single-property run found the state count of the remainder row. So the nine runs explore one graph nine times, and
the remainder row explores it once.

## 5. Two regimes

The saving has two sources, and which one matters depends on the module.

### 5.1 The exploration dominates

`Mesh` is this case. One row, `tr_rest`, is 452,432,065 states and 3,581 of the file's 4,089 seconds. Run per
property it would be six such rows. The fixed part of a launch is noise here; what the remainder row removes is
repeated exploration.

### 5.2 The launch dominates

`spec/Planting-rows.txt` is the largest list in the one-property-per-row format, and shows the other case without
using the technique. Its results file (`spec/Planting-results-2026.12.02.txt`) has 183 rows and 933 seconds. Of
those, 155 rows are a mutation with a property it leaves alone, in fourteen blocks; each took five seconds, and
every row of a block reports the same state count (between 2,211 and 9,608). That is 775 seconds, 83% of the file,
spent mostly on starting TLC 155 times to explore fourteen small graphs. Fourteen remainder rows would take about
70 seconds in their place.

The gov-tla note of §7 measured the same thing on its own largest list: a fit of 4.2 seconds per launch plus 0.13
seconds per thousand states, with 29% of the time spent before any state was generated.

## 6. What a remainder row says, and what it does not

- **A completed remainder row is as strong as the rows it replaces.** Each listed invariant was evaluated on every
  reachable state. The results line attests several cells at once, and the heading lists them by name.
- **A violated remainder row names one property.** TLC reports the first invariant it finds violated on the first
  violating state it reaches. A second property the mutation also breaks would not appear. The block must then be
  rerun property by property, which `spec/workflow-run.sh` does for one row.
- **The expectation is in the row's name, not in a column.** The three-column format has no expected verdict, and
  the two generators print TLC's output and compare it with nothing. What holds the rows to their verdicts is
  `tools/check-results.sh`, which regenerates a file and compares it with the committed one
  (`tools/compare-results.py`), and the reading of the file that ADR-0054 §12 and ADR-0055 §11 record.
- **The state count is the remainder row's second reading.** A remainder row's count is the size of the mutated
  graph, and the skill calls the count "the cheapest check that a mutation changed the model as intended". Two
  blocks have the unmutated count: `td_rest` under `M_TIMEOUTDONE` (106,199, as `safe`) and `Mesh`'s `bd_rest`
  under `M_BUDGETDONE` (2,142,317, as `safe`). For those the break row alone shows the mutation is live. And
  `Workflow_A1`'s `fr_rest`, under the mutation that restores the frozen rule, has `Workflow.tla`'s unmutated count
  of 106,199 and not `Workflow_A1`'s 108,015.
- **Break-row counts are not reproducible in these files.** The two generators run TLC with `-workers auto`. A
  violation found by several workers is found after a number of states that varies: `df1` is 111 states in the
  committed file and was 104 with one worker in the session. `tools/compare-results.py` leaves those counts out of
  its comparison for that reason. A remainder row runs to completion, so its count is compared.

## 7. What it does not fix, and where it is not used

### 7.1 The size of one exploration

Batching removes the factor n. It does nothing about a graph that is too large or has no bound. Three remainder
rows are checked under a state constraint, by the custodian's decision in each record:

| Row | Mutation | Constraint | States under it | Why |
|---|---|---|---|---|
| `rw_rest` (`Workflow`) | `M_REWRITE` | `CapLog` (`idx ≤ 6`) | 5,016,678 | a route can be decided, voided and decided again without end |
| `of_rest` (`Mesh`) | `M_ORCHFREE` | `CapOnePast` (`nAll ≤ N + 1`) | 13,624,749 | unconstrained, stopped after eight hours at 282 million states |
| `tr_rest` (`Mesh`) | `M_TRACKER` | `CapOnePast` | 452,432,065 | the budget buys more worker rounds |

`Workflow_A1`'s `rw_rest` is the first of these again, at 5,099,053 states. A bounded row says "every state within
the bound", and ADR-0054 §12 supports its bound with two rows of the same file: `LogReach` holds unmutated and the
witness `NeverLogSix` is violated, so the bound is the furthest the unmutated module reaches.

The proofs are what closes these. `spec/README.md` records that `Workflow_proof.tla` and `Mesh_proof.tla` need no
state constraint, so they cover what the bounded remainder rows check only under `CapLog` and `CapOnePast`. Each
theorem takes as hypothesis only the mutations that break its property, which is the remainder row's claim stated
for every length of log.

### 7.2 The newer row format

`spec/live-gen-results.sh` and the skill's bundled `scripts/tlc_rows.py` read rows of the form
`name mut spec kind property expected [CONST=value ...]`, with one property in each row. That format gained what
the three-column one lacks: an expected verdict the generator enforces, a specification column for liveness rows,
constants for each row, one worker so that counts reproduce. It did not carry the comma-separated list.

Of the twenty `spec/*-rows.txt` files, fifteen are in that format. Grouping their rows by mutation, specification
and constants, a remainder row in each group would save 236 launches: 141 in `Planting`, 29 in `Release`, 15 in
`Alone`, and between none and nine in each of the others. These are small graphs, so the saving is launch time
(§5.2), a few seconds each.

The one-property row has a use the remainder row gives up. Each cell has its own line, can be rerun alone, and can
be read against a theorem's hypothesis without parsing a list. The skill's row matrix is written that way on
purpose.

### 7.3 gov-tla

gov-tla uses the six-column format throughout and runs one launch for each cell. At `fbfcf8a`,
`rows/Elections-rows.txt` has 579 rows, of which 466 are a mutation with the expected verdict `HOLDS`. Its note
`docs/MUTATION-MATRIX-FINDINGS-2026.11.17.md` calls the grid of one launch per cell the MutationMatrix pattern and
finds that the mutation rows take 74% of that list's time in a 71-minute CI run.

- Its §6 proposes "one launch per block": one run for each mutation and constant set, listing every property
  expected to hold, with the property the mutation breaks kept as its own row. That is the remainder row. The note
  says it "was not tried", and estimates 490 launches becoming about 50.
- Its §8 argues that a proof changes what the hold cells are for. Once each theorem cites only the mutations that
  break it and a flip test shows each hypothesis is needed, the hold cells are a cross-check of the prover and no
  longer the evidence, and a cross-check does not need a line for each cell.
- Its §9.3 says the consolidation "needs a row kind that lists several invariants, which the bundled `tlc_rows.py`
  does not have".

This tree had that row kind in its three-column generators from 2026.10.08, forty days before the note. Neither
repository says so: the note does not cite `Workflow` or `Mesh`, and nothing here cites the note. The rows of
gov-tla are unchanged at `fbfcf8a`.

## 8. What could follow, none done

Offered as options. None is a finding, and nothing here was built.

1. **A list in the six-column format.** Let the property column of an `INVARIANT` row expected to hold take a
   comma-separated list, in `spec/live-gen-results.sh` and in the skill's `scripts/tlc_rows.py`. Break rows and
   `PROPERTY` rows stay single. This would give gov-tla's §9.3 what it asks for and keep the enforced expected
   verdict the three-column format lacks. Regenerating a list in the new form means a new dated results file for
   each module whose rows change.
2. **A check that a block partitions `Safe`.** The session's script (§2) is a dozen lines: for each mutation, the
   break rows and the remainder row are disjoint and together are the conjuncts of `Safe`. It could run with
   `tools/check-results.sh` or beside `spec/proof-sync.sh`, which needs no checker.
3. **A paragraph in the skill.** `references/model-checking.md` describes the row matrix and has no cost model for
   it. Two sentences would do: cost goes with launches and with the size of each mutated graph, and the hold cells
   of one mutation can share a launch.

## 9. What was not checked

- No row list was regenerated. The figures of §3 and §4.1 are the committed files', read as text; whether they
  reproduce today is what `tools/check-results.sh` is for, and it was not run.
- The estimates of §4.1 rest on two measured blocks of one module. No `Mesh` row was run in the session.
- §5.2's "about 70 seconds" is fourteen launches at the five seconds each of those rows took. No batched
  `Planting` row was run.
- The count of 236 in §7.2 groups rows by the text of their mutation, specification and constants. It counts
  `INVARIANT` rows expected to hold and no others. TLC can also list several temporal properties in one run; that
  was not looked at.
- The partition check of §2 reads `Safe` from each module's text by pattern. It was not checked against a parser.
- gov-tla was read at `fbfcf8a` for its note, its `scripts/tlc_rows.py`, its CI workflow and the header of one row
  list. Its other notes were not read for this, and nothing was run there.
- Whether a remainder row changes what a proof results file or `spec/theorem-premise-binding.md` should cite was
  not looked at.

## Sources

In this tree, at `fcea5cd`:

- `spec/Workflow-rows.txt`, `spec/Workflow_A1-rows.txt`, `spec/Mesh-rows.txt`
- `spec/workflow-gen-results.sh`, `spec/workflow-run.sh`, `spec/mesh-gen-results.sh`, `spec/mesh-run.sh`
- `spec/Workflow-results-2026.10.08.txt`, `spec/Workflow_A1-results-2026.11.20.txt`,
  `spec/Mesh-results-2026.10.07.txt`, `spec/Planting-results-2026.12.02.txt`
- `spec/Workflow.tla`, `spec/Workflow_A1.tla`, `spec/Mesh.tla`, for `Safe` and the two constraints
- `spec/live-gen-results.sh`, `spec/Planting-rows.txt`, `spec/modules.tsv`, and the other row lists for their
  format only
- `spec/README.md`, its Practice section and the rows for `Workflow_proof.tla` and `Mesh_proof.tla`
- ADR-0054 §12 and History R1, R2, R7; ADR-0055 §11 and History R1, R3 (both Proposed)
- `tools/check-results.sh`, `tools/compare-results.py`
- the skill under `skills/writing-tla-specs-and-proofs/`: `references/model-checking.md`, `references/spec-design.md`,
  `scripts/tlc_rows.py`

In gov-tla, at `fbfcf8a`: `docs/MUTATION-MATRIX-FINDINGS-2026.11.17.md`, `scripts/tlc_rows.py`,
`scripts/ci_plan.py`, `rows/Elections-rows.txt`, and its `checks` workflow.
