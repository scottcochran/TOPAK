# The fold of ADR-0086 as a program, tested with the policy deciding and compared step for step with its TLA+ module; and what the module, written in gov-tla's form, says rests on the seat and its watchers

> Write the fold and a TLA+ module for it

> Make sure to consider how gov-tla treats norms in it's tla modules

(The custodian's two prompts of 2026.12.14, the second while the first was being done.)

**2026.12.14** · derived · an illustration, not a record · prepared by Claude at the custodian's request ·
continues `derived/topak-norm-records-illustration-2026.12.14/`, which is not changed and whose policy is used
here as it stands · basis: ADR-0084, ADR-0085 and ADR-0086 as drafted and revised on this date, on `main` at
`fcea5cd`, and the gov-tla repository at `28942e6` · **the fold was written, tested and compared with the module;
the modules were checked by TLC** · nothing loads the fold · no file under `policies/`, `mechanism/` or `floor/`
was changed · `spec/` gained two modules, their rows and their results

Nothing here is ratified. The three records are Proposed.

**Not independent.** One hand wrote the records, the policy, the two modules, the fold, its tests and the
comparison, in one day.

## What is here

| File | What it is |
|---|---|
| `fold.py` | The fold of ADR-0086 for one seat: it keeps the flags, counts the grants, closes on a remedy, records a dispensation, takes evidence, drops at the horizon and lifts `context.norms`. Python, standard library only. It decides nothing |
| `fold_test.py` | 23 tests on the illustration's table. Every refusal is the policy's answer on what the fold lifted |
| `conform.py` | Compares the states and steps of `fold.py`, with the policy deciding each admit, with those of the module under TLC |
| `broken.py` | Six broken copies of the fold, each of which the comparison must reject |
| `policy.py` | Serves the illustration's `norms.rego` from the OPA image the tree pins, for the three files above |
| `ask.rego` | One question: which of the three actions does `norms.rego` refuse. No rule of its own |
| `module-table.json` | The module's table as bundle data |
| `results-2026.12.14.txt` | What was run and what it printed |

The modules are in `spec/`, where the tree keeps them:

| File | What it is |
|---|---|
| `spec/NormFold.tla` | The fold and the rule that reads it: sixteen properties, seventeen mutations, eleven witnesses |
| `spec/NormFoldNorms.tla` | An extension in the form of gov-tla's `GovernmentNorms.tla`: four norms the mechanism does not impose, the act each forbids, and every property run with the norm and without it |
| `spec/NormFold-rows.txt`, `spec/NormFoldNorms-rows.txt` | The rows `spec/live-gen-results.sh` runs |
| `spec/NormFold-results-2026.12.14.txt`, `spec/NormFoldNorms-results-2026.12.14.txt` | TLC's output for each row |

## How gov-tla treats a norm, and what was taken from it

`GovernmentNorms.tla` extends the module of the law and edits nothing in it. In its words, "A NORM is a guard the
law does not impose", and "a mutation removes a guard the law has, a norm is a guard the law lacks". A constant
holds the norms in force. Each norm has one act that it forbids, enabled only without the norm, which "records the
act and no effect of it". The norm's own property "must HOLD with" the norm "and FAIL without it", and every
property of the extended module is run under both settings: "The rows are the finding".

| gov-tla | Here |
|---|---|
| `Government.tla`, the law | `spec/NormFold.tla`, the mechanism: the fold and the rule |
| `GovernmentNorms.tla` extends it and edits nothing | `spec/NormFoldNorms.tla` extends it and edits nothing |
| `Norms`, the set in force; `Abides(n, guard)` | The same constant and the same operator |
| One norm, `ComplyWithCourts`, on officials | Four: two on the seat (`KeepTheTable`, `KeepTheUntested`), two on a watcher (`RaiseOnlyBreaches`, `RaiseEveryBreach`) |
| `Defy`, the act the norm forbids | `Breach`, and a watcher's record of what did not happen |
| `struck`, `defied`: what was done, append-only | `breached`, and the ghost `tr` of each flag |
| `RulingsBind` holds with the norm and fails without | `TableKept`, `UntestedKept`, `EveryFlagIsFounded`, `EveryBreachIsFlagged`, each with its norm |
| Under `M_UPHOLD` the norm's property holds without the norm: "Defiance needs a ruling" | With `KeepTheTable` in force `EveryBreachIsFlagged` holds without `RaiseEveryBreach`: a miss needs a breach |
| A norm is not a mutation, and `Mut` keeps its meaning | The same. One mutation of the fold is run under the norms, `M_FIRSTKEPT` |
| "No fairness is put on Defy" | No fairness is put on anything, and no liveness is stated |
| Abstracted: "every other means a court has to enforce a ruling" | What gov-tla abstracts is this module's subject: the fold is what answers a breach |

**A row of ADR-0085's table is a norm in gov-tla's sense**, on the seat: a guard the mechanism does not impose.
A regimented taboo (ADR-0085 §2) is not one. The mechanism or the floor imposes it, and removing it is a mutation.

**The two part in one place.** In gov-tla `Defy` is no step of the law, the refinement needs the norm, and two of
the law's properties fail without it. Here every step is the fold's or leaves the fold's state as it was,
whatever norms are in force (`StepsAreTheFolds`, checked). The mechanism is a reference monitor: a breach is not
an act it admits or refuses, it is something the mechanism is told of or is not. So no property of the fold can
fail for want of a norm, and what an absent norm costs is stated only by the properties the extension adds.

## What the rows show

Eight settings of the four norms, at four grants and two records.

| Property | Holds | Fails |
|---|---|---|
| Every property of `NormFold.tla`; `MechanismRowsNeedNoWatcher`; `ABreachSeenIsHeld`; `TheUntestedIsUnseen`; `StepsAreTheFolds` | In all eight | Never |
| `NoRefusalWithoutABreach`: a seat that has breached no row is refused nothing | With `RaiseOnlyBreaches` | Without it, even with every other norm in force. A watcher's false finding stalls a seat that kept the table: any-of's cost (ADR-0085 §6) |
| `ATabooBreachBarsTheSeat`: once the seat breaches the taboo row every action is refused | With `RaiseEveryBreach` | Without it and `KeepTheTable` |
| `UntestedKept` | With `KeepTheUntested` | Without it, and nothing else fails: no property notices. That is ADR-0085 §8's declared hypothesis |
| `NothingToFold`: no flag is ever raised | With `KeepTheTable` and `RaiseOnlyBreaches` | Without either |

So the fold's guarantees are the mechanism's alone. That a seat which breaches is held rests on a watcher raising
it, except under a row whose breach the mechanism's own fold states. That a seat which is held breached rests on
a watcher raising nothing else.

## What it found

Against ADR-0086 as revised that morning (R1). The record is revised again (R2) for each.

- **A further record under an entry's norm label, labeller and grant was dropped.** A watcher that noted a
  suspicion and then found it, in one grant, was left with the note. A seat that made its remedy was free of the
  row until its next grant. Found by the module (`AFindingAdmittedStands`; the mutation `M_FIRSTKEPT` is R1).
  Under it a breach that is seen goes unheld with every watcher's norm in force.
- **The horizon was applied only at a grant**, so a flag closed past it was kept until the next one
  (`M_DROPATGRANT`).
- **The fold reads five fields of the table and the horizon**, where R1 said three.
- **R1 did not say** what the fold does with a record it cannot place under a row, which of two confidences an
  entry carries, or how a dispensation names a flag.
- **The load check on the horizon is stricter than the rules need**, by one grant for a window and wholly for a
  decay. It is kept.
- **A comparison of states passed two broken folds.** Both reach the module's states by steps the module does not
  take. `conform.py` compares steps since.

## What it does not show

- **Nothing about the reference.** `fold.py` is not in `apply`, holds one seat, and no replica runs it.
- **Nothing is proved.** The modules are checked by TLC at four grants and two records, and the fold module's
  invariants at three records as well. No TLAPS proof is written.
- **The table is the module's own**, five rows. A confidence, a second seat kind, the hold of the round a finding
  is admitted in and ADR-0084's records are not in the modules.
- **The four norms are the drafter's.** Whether a remedy that is admitted is true, whether a person dispenses with
  cause, and whether another seat's evidence is true would each be a further norm. None is declared.
- **gov-tla was read in part**: `specs/GovernmentNorms.tla` whole, the header of its rows file, the section of its
  README on the module, and the theorem statements of its proof module.
