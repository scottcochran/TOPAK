# The norm records' rules as a policy that can be run: the graded table of ADR-0085 over the history ADR-0086 lifts, with its load checks, its tests and what running it found

> Rewrite the illustration to the records' rules and re-run it

(The custodian's prompt of 2026.12.14, after ADR-0084, ADR-0085 and ADR-0086 were drafted.)

**2026.12.14** · derived · an illustration, not a record · prepared by Claude at the custodian's request ·
continues `derived/topak-norm-hierarchy-and-labellers-2026.12.13.md` and its annex, which are frozen and are not
changed · basis: the three records as drafted on this date, on `main` at `fcea5cd` · **the policy was written,
compiled and tested** with the OPA image the tree pins · nothing loads it · no file under `policies/`,
`mechanism/`, `floor/` or `spec/` was changed

Nothing here is ratified. The three records are Proposed, and this directory shows only that their rules can be
written down and that the tests the drafter chose pass.

**Not independent.** One hand wrote the reading of 2026.12.13, its illustration, the three records, this policy
and its tests.

## What is here

| File | What it is |
|---|---|
| `norms.rego` | ADR-0085 §4 to §6 and ADR-0086 §2 to §6 as one bundle module. It contributes `refused` and one set for exposure, and no permission |
| `norms_load.rego` | The load checks of ADR-0085 §3 and ADR-0086 §7, written as rules so a table can be shown to pass or fail. The records put them in the mechanism's loader |
| `data.json` | A table of five rows, one of each sort, and a horizon |
| `norms_test.rego` | 45 tests: a case for each sentence, and four properties over generated cases |
| `capabilities.json` | The 13 of OPA 1.11.1's 201 built-ins that `norms.rego` needs |
| `results-2026.12.14.txt` | What was run and what it printed |

## How it differs from the illustration of 2026.12.13

| The illustration of 2026.12.13 | Here | Record |
|---|---|---|
| A row names the classes that may raise it, and the rest only suggest | Any class raises any row. No rule reads who raised a flag | ADR-0085 §6 |
| One number for grade and outcome. At the top a remedy is refused | A grade and a level. An escalated norm still admits its remedy | ADR-0085 §4 |
| A norm label the table does not hold counts at the norm grade | It refuses nothing here | ADR-0085 §5 |
| A flag below its threshold is a suggestion | A finding that carries a confidence under its threshold is counted as a note, at level 1 | ADR-0085 §6 |
| Age is counted from `context.round` | Age is counted from the seat's grant ordinal | ADR-0086 §3 |
| Nothing closes a flag | A closed flag no longer stands, under a row with a remedy | ADR-0086 §5 |
| Escalation counts standing flags | Escalation counts every flag raised in the window but a dispensed one | ADR-0086 §5 |
| A flag carries `by`, one of five names | A flag carries the record it came from: a finding, a note or a fact | ADR-0084 §2 to §5 |

## What it found

The results file's §8 lists seven things against the records' first drafts. Two change a rule:

- **ADR-0085 §4's second rule refused a remedy that bears no effect.** The two rules are one here: an action is
  refused unless it is the remedy of every standing flag whose level reaches it.
- **Two standing flags whose remedies differ can each refuse the other's remedy.** A load check, one remedy among
  the rows that bind one seat kind, rules such a table out.

The other five are things the records did not say and a rule had to: the level of a flat finding under a manners
row, a flag under a row that binds another seat kind, two fields a flag's entry needs, an attribute that repeats a
flag's state, and what a rule does with a state the fold should never write.

## What it does not show

- **Nothing lifts its input.** The fold of ADR-0086 is not written.
- **ADR-0084 is not in it.** No finding, note or self-note is parsed, and the round's hold of ADR-0085 §5 is the
  mechanism's.
- **It is tested and not proved**, over cases the drafter chose. Eight broken copies of the module each fail a
  test, and that measures the tests only against the eight.
- **It was run by OPA alone**, in the pinned image on arm64. The Wasm build was not executed.
