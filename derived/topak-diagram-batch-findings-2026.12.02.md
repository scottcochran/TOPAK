# TOPAK — What drawing twenty-five diagrams found in the corpus (2026.12.02)

**2026.12.02** · derived · **findings, not a record**: it decides nothing, and where it and the records disagree, the
records win · by the assistant, from the reports of ten agents it gave the work to · read against the tree at
`1f9bdc0`, the commit the diagram family is pinned to

On 2026.12.02 the diagram family gained thirteen diagrams and thirteen were amended (`diagrams/README.md`, the note of
that date). A diagram here is a second reading of the corpus: it quotes a record, a module or a results file and
compares what it draws with the file at build time. Reading that closely turns up places where two files disagree, or
where one has gone stale. This document lists them, so that they are stated somewhere that does not change and each
has a row in the findings ledger.

**How they were found, and how far each was checked.** Ten agents each drew or amended a group of diagrams in a
worktree of its own and reported findings against the corpus beside its work. Each agent was told to quote and not to
fix. The assistant then checked the findings below against the files with a search for the quoted text or the named
row, on 2026.12.02 at `1f9bdc0`. An item marked *(checked)* was confirmed that way: the text is there, or is absent,
as the item says. An item marked *(as reported)* was not re-checked and is the agent's reading.

**Not independent.** The agents, the assistant and the corpus's drafter are of one lineage.

**What is not here.** Findings against the two records drafted the same day, ADR-0080 and ADR-0081, and their modules,
were corrected in the same pull request and are in those records' History (ADR-0080 R6, ADR-0081 R4). Three of the ten
reports also found the same things as another; each is listed once, with every diagram that found it.

---

## Findings

The diagram named at the end of each item is the one whose drawing found it.

### Accepted records

- **DF-1.** ADR-0039 §8 says of `CorrelatorNeverGates`: "a state predicate using `ENABLED`. With a live cell Observer,
  the Thinker's admit stays enabled whatever the correlator's state." `spec/Coupling.tla` defines it as
  `~refusedForCorr`, a flag the refusing action sets, and the module has no `ENABLED` anywhere. ADR-0039's History row
  B14 records the condition as met. *(checked)* I16.
- **DF-2.** ADR-0042 §8, the `SealCountsEffects` bullet, says: "Mutation `M_ROUNDS`, carried over from `Coupling.tla`,
  must still fail." Under `M_ROUNDS` that property holds (`spec/RunCoupling-results-2026.09.29.txt`, row
  `rc-rounds-seal`, HOLDS); it is `UnreadEffectsBounded` that fails. ADR-0046 §5 and ADR-0042 B25 corrected the
  premise table, and §8's sentence stands uncorrected and unmarked. *(checked)* I17.
- **DF-3.** ADR-0039's History row A1 still gives its State as "Pending — drafted 2026.09.29; ratifies with ADR-0041
  and ADR-0042", while the record's Pending line says A1 was ratified on 2026.09.30 in Batch 20 and row B20 is there.
  ADR-0003's row A3 and ADR-0037's row A1 read the same way, and the record lint fails ADR-0037 on it. *(checked for
  ADR-0039; as reported for the other two)* E2, C1.
- **DF-4.** ADR-0042's History row B25 gives no count of obligations and names three of the five theorems of
  `spec/RunCoupling_proof.tla`. The other two and the count, 469, are in ADR-0041's row B25. *(checked that the row
  has no count)* I17.
- **DF-5.** ADR-0042's History row B20 says the module "carries the four properties"; `spec/RunCoupling.tla` states
  five, the fifth being ADR-0039 §2's. *(as reported)* I17.
- **DF-6.** ADR-0038's Open obligations still lists "The ratification run (§8)" and the dependent entries, though its
  rows R3 and B13 record them done. *(as reported)* I15.
- **DF-7.** ADR-0052's Depends on line still reads "ADR-0050 (Proposed: …)"; ADR-0050 is Accepted and provisional.
  *(checked)* I19.
- **DF-8.** ADR-0053's Open obligations lists `Emergency` among "The modules not yet encoded". The Lean file
  `spec/lean/TopakSpec/Emergency.lean` exists, `spec/lean/TopakSpec-results-2026.10.07.txt` proves it, and G11 §3 says
  the 10.07 file adds it. No decision record cites that Lean file or the 10.07 results. *(checked that the line and
  the file are there)* I19, I21.
- **DF-9.** ADR-0029's confirmation marking is stated two ways. Its Status note says "Confirmation required: for A2
  only (C3)" and the index row in `decisions/README.md` says the same. The diagram B7, drawn 2026.11.17, says "A2 and
  A4 only". Which is right was not traced. *(checked)* H2, B7.

### Proposed records

- **DF-10.** ADR-0051 calls ratified records Proposed. §2's table reads "ADR-0047, ADR-0049 (Proposed)" for
  `carried-label`, and its provenance note and Relates to line say the same. ADR-0047 and ADR-0049 are Accepted
  (genesis), 2026.10.05, Batch 34. §10's item "ADR-0047 and ADR-0049 are ratified first, or `carried-label` is left
  out" carries no Met line. *(checked for §2 and ADR-0047's Status line)* E3, I18.
- **DF-11.** ADR-0051 §10's Met line says the module was checked with "two rounds, one send, and one or two shared
  targets", and `spec/Correlator_proof.tla`'s header says "two rounds and one send". Row `w-named2` of
  `spec/Correlator-results-2026.10.04.txt` ran with `MaxSends=2`. *(checked)* I18.
- **DF-12.** ADR-0051 §10 says "Each hypothesis was dropped in a scratch copy and the prover failed each time." No
  results file records those runs. *(as reported)* I18.
- **DF-13.** ADR-0069 does not have a step its workflow runs. `.github/workflows/checks.yml` has a step "Every
  disposition pass agrees with the ledger", which runs `tools/findings-present.py`. No row, list or History row of
  ADR-0069 at R8 mentions it, the record never names ADR-0079, and ADR-0079's Annex A owes no revision of ADR-0069.
  *(checked)* B11.
- **DF-14.** ADR-0069 §10.2's row for `checks` names the findings lint only. The seed check and the rows check, which
  run in the same step, appear only in History row R8 and in §12's R8 note. *(as reported)* B11.
- **DF-15.** No record states the digest of `.github/workflows/checks.yml` as it is at `1f9bdc0`. ADR-0069 R6 gives
  one digest and ADR-0078 §11 another, each for the file on its own branch. *(as reported)* B11.
- **DF-16.** ADR-0069 R6 cites `tools/findings-lint.py` by a digest that was not updated at R8; the file's digest is
  the one ADR-0078 §11 states. *(as reported)* B11.
- **DF-17.** ADR-0069's provenance note lists what R4, R5, R6 and R8 read and has no line for R7. *(checked)* B11.
- **DF-18.** ADR-0069's Status note still says the workflows are "not yet on `main`". Its own row R8 and G12 item 113
  say otherwise of `checks`. *(checked that the phrase is there)* B11.
- **DF-19.** ADR-0069 says "TLC: 14 modules". `spec/modules.tsv` lists 17 at tier `pr` at `1f9bdc0`, and the digest of
  that file in the record's "As built" table matched neither at G12 nor now. *(checked for the count)* B11.
- **DF-20.** ADR-0077 and ADR-0069 R4 say their workflow files are "on this record's branch" and "not run on GitHub".
  At `1f9bdc0` the files are in the tree with the digests stated, and no record says whether they have since run. *(as
  reported)* B11.
- **DF-21.** ADR-0078's Status note says "No row has a disposition." At `1f9bdc0` the ledger holds 274: 87 applied, 25
  declined and 162 carried, as the cells are written. *(checked)* H1, H12.
- **DF-22.** ADR-0078 §11 marks "The custodian has dispositioned at least one row each way" as Not met, and cites the
  ledger by the digest `30ba0f44906dc756`, 938 rows. That is the ledger as it was seeded; at `1f9bdc0` it has 942 rows
  and dispositions of all three kinds. *(checked for the digest)* H12.
- **DF-23.** ADR-0079's Status note says "Built on the branch `findings-presenter` and not yet run on GitHub" and "No
  pass has been made." Its own §8 at R4 marks the first pass and the run in `checks` as Met, and `findings/passes/`
  holds nine passes. *(checked)* B11, H1, H14.
- **DF-24.** `tools/findings-sheet.py` is named in no clause of ADR-0079, only in `findings/README.md`, and its
  self-test is not a step of `checks.yml`. *(checked that the record does not name it)* H14.
- **DF-25.** Nothing checks the content of a pass's channel line; a sheet is refused only when it has none. *(as
  reported)* H14.

### Modules, results files and the proof modules' headers

- **DF-26.** `spec/Coupling.tla`'s header says of `M_NOCOUPLE`: "R3-observer-live and the grant condition are absent."
  In the module that mutation acts only on what an admit reads; the grant tests only `M_ROUNDS`, so the grant
  condition stays. `spec/RunCoupling.tla`'s grant does drop it under `M_NOCOUPLE`. *(checked)* I16.
- **DF-27.** `spec/RunCoupling.tla`'s header says of `M_NOCOUPLE` only "NoEffectWithoutLiveObserver must fail". TLC
  also has it break `UnreadEffectsBounded` (row `rc-nocouple-unread`), the results file's expected line names both,
  and the theorem `UnreadEffectsBoundedAlways` excludes `M_NOCOUPLE`. *(as reported)* I17.
- **DF-28.** Three proof modules' headers say their module "is cited by digest in" its record:
  `spec/Observers_proof.tla` of ADR-0038, `spec/Coupling_proof.tla` of ADR-0039 and `spec/RunCoupling_proof.tla` of
  ADR-0042; ADR-0042 §8 says the same of `Coupling.tla`. None of ADR-0038, ADR-0039, ADR-0041 or ADR-0042 contains the
  module's digest. They cite the proof module and the proof results; the module digests are in ADR-0046, ADR-0053 and
  the checkpoint manifests. *(checked for ADR-0039 and `Coupling.tla`)* I15, I16, I17.
- **DF-29.** Frozen text still calls accepted records Proposed. `spec/Emergency.tla`, `spec/Emergency_proof.tla` and
  the title of `spec/Emergency-results-2026.10.04.txt` call ADR-0052 Proposed; `spec/RunCoupling.tla`'s header and the
  first line of `spec/RunCoupling-results-2026.09.29.txt` call ADR-0042 Proposed. *(checked for `Emergency.tla`)* I17,
  I19, I21.
- **DF-30.** Witness comments say more than the property shows. In `spec/Correlator.tla`, `NeverErasedARow` is `erased
  = {}` under a comment about a row keyed by an erased round being held, and `NeverSharedTwo` tests only that a
  finding names more than one principal. In `spec/Emergency.tla`, `NeverRefused` is `~refused` under "A call outside
  the envelope is refused", though either seat's refusal of any tool sets it, and `NeverThinkerCall` sits under "The
  Thinker is refused" while its violation is an admitted Thinker call. *(as reported)* I18, I19.
- **DF-31.** `spec/Coupling_live.tla`'s header names assumption A12 and calls two further conditions "one more
  condition" each. The Theory of Operation at revision 16, §13, carries those as A18, and neither the module nor its
  proof module names A18. *(checked)* I20.
- **DF-32.** A comment in `spec/Coupling_live-rows.txt` says "M_HBCOUPLED admits nothing, so none of the last three is
  reached under it" and is followed by four rows that hold, the fourth being `Coupling.tla`'s own
  `NeverBacklogRefusal`. *(checked that the comment is there)* I20.
- **DF-33.** The control rows of `spec/premise-corrections-results-2026.10.02.txt` give other state counts than the
  original witnesses at the same constants: `pc-c-k1r3-backlog` 137 against `w-backlog` 127, and `pc-rc-k1r4-actuates`
  283 against `w-refused-actuates` 249. Two versions of TLC made the two files, which may be the whole of it; it was
  not looked into. *(as reported)* I16, I17.
- **DF-34.** `spec/proof-scan-results-2026.12.02.txt` gives two figures for Zenon on `Planting_proof.tla`: its Names
  section says "Zenon 2 · Isabelle 2" and its Runs line "Zenon 0 · Isabelle 2", which is what the certified results
  say. They may count different things, a backend's inputs against the route that closed an obligation; neither the
  scan nor `spec/proof-certification.md` was read to settle it. *(as reported)* E6.

### No record names it

- **DF-35.** No decision record names `spec/Coupling_live.tla` or `spec/Emergency_live.tla`, or cites the results of
  either by digest. `spec/README.md` gives ADR-0052 §9 as the record for `Emergency_live.tla`, and that section cites
  `spec/Emergency.tla` only. *(as reported)* I20, I21.
- **DF-36.** `spec/theorem-premise-binding.md` has no row for `Emergency`, `Emergency_live` or `Coupling_live`, though
  two invariants over `ENABLED` are proved of the second. *(checked)* I19, I20, I21.
- **DF-37.** The liveness plan, `derived/topak-liveness-2026.10.07.md`, Tier 1 item 1, says "Repeat it for
  `Actuate`/`Report` in `RunCoupling`". No `RunCoupling_live.tla` exists, and no record lists it as owed. *(as
  reported)* I20.
- **DF-38.** `README.md` at the root names none of `findings/`, `AI_SAFETY_README.md`, `AI_ALIGNMENT_README.md` and
  `FUNDING.md`, and its layout table has no row for `findings/`. *(checked for `findings/`)* H1.
- **DF-39.** `manifests/EXCLUDE` names none of `AI_SAFETY_README.md`, `AI_ALIGNMENT_README.md` and `FUNDING.md`, and
  no record says whether the three are to be measured at the next cut. ADR-0078 §7 covers the ledger only. *(checked
  for `EXCLUDE`)* H1.

### The ledger and its passes

- **DF-40.** Pass `2026.11.30-3` is damaged as committed. `findings/passes/2026.11.30-3/sheet.tsv` has the channel
  line `# channel: heckpoint G12")`, and several `ref` cells are cut short or run together. The 19 rows the pass
  applied carry that text in `disposed` and `ref`. `tools/findings-lint.py` and `tools/findings-present.py check` both
  pass it. *(checked for the channel line)* H13.
- **DF-41.** `findings/README.md` says "*Appears addressed* is not closed: only a disposition closes a row." ADR-0078
  S-3, since R9, says "This record does not call a row closed", because a carried row is still owed. *(checked)* H12.

---

## What this document did not do

- It fixed nothing it lists.
- The items marked *(as reported)* were not checked by the assistant.
- An item marked *(checked)* was checked for the text it quotes, at `1f9bdc0`, by a search. Whether the finding
  matters, and what should be done about it, was not judged.
- No finding was looked for outside what the twenty-five diagrams read. The records and modules no diagram of that day
  touched were not read for this.
- Nothing was graded for severity.
