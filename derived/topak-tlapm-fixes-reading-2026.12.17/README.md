# Upstream's later soundness fixes to `tlapm`, and the defects still open there, read against TOPAK's proof modules: step (f) of ADR-0077 §5

> start step (f), read upstream's fixes against the proofs

(The custodian's prompt of 2026.12.17.)

**2026.12.17** · derived · a reading, not a record · prepared by Claude at the custodian's request · basis: this tree
at `5989734`; tlaplus/tlapm at `9ddcfb9` (2026.12.16), with its open issues and pull requests as of 2026.12.17 · the
prover's code was read at `ff40755`, the build ADR-0077's choice A would pin, and compared with `7824dab`, the build
pinned now, in the coalescing code only · **no later build was run**: a run of the 39 modules under upstream's current
release was begun and refused by the session's permission check, and step (f) asks for none · nothing under
`decisions/`, `spec/`, `floor/`, `policies/` or `mechanism/` was changed

Nothing here is ratified. Q4 of ADR-0077 is the custodian's.

**Not independent.** The drafter also drafted ADR-0077 R3, most of the proof modules, and the script used here.

## 1. Answer

The question was whether a proof here could rest on a defect that `ff40755` still has.

- **The fixes ADR-0077 marks "To be read" (#148, #346, #350, #357, #358): no.** No proof module contains the shape any
  of them needs.
- **The open #310 (its capture half) and #376: no**, nor any of the nine soundness issues opened on 2026.12.16.
- **The open #345, Zenon: not excluded by its shape in one module, and harmless there.** `RulesFloorNV_rev5_proof` has
  five steps that only an unconfirmed Zenon proof closes. The five statements are true, and a scratch copy that keeps
  one more definition hidden proves them with no Zenon, and certifies (§4).
- **The open #361, Z3: not excluded for six obligations**, three in each of `Confinement_proof` and
  `Confinement_A1_proof`. Only Z3 proves them. That was already on record; `ff40755` neither adds it nor removes it
  (§5).

So the reading found nothing that the temporal fixes would change. By ADR-0077's own rule, that favours choice A. *(A
recommendation; §6.)*

## 2. Why the temporal fixes do not matter here

#346 and #350 are about one rule. From `F`, a `PTL` step may conclude `[]F`, but only if `F` holds in every state, and
not merely in the current one. Before the fixes `tlapm` could draw that conclusion from a fact with a hypothesis about
the current state.

Whatever rule the prover applies, the conclusion is sound if every fact the step uses really does hold in every state.
That is so when the facts, and the theorem around the step, have only constant hypotheses: `Mut = "none"`,
`NEW c \in Corrs` with `Corrs` a constant. So the sources can settle the matter without the prover's rule.

`read_fixes.py` checks it for all 270 `PTL` steps in the 39 proof modules:

| Checked | Number | Depending on the state |
|---|---|---|
| Hypotheses of the theorems around the steps | 334 | 0 |
| Facts the steps cite (earlier steps, lemmas, constant assumptions) | 778 | 0 |
| Steps inside a `SUFFICES`, `TAKE`, `PICK`, `HAVE` or nested proof | 0 | |

It also settles the capture half of #310 for `PTL` steps. A capture needs a definition expanded at an argument whose
name its body binds. The 254 definitions these steps expand have no parameters.

## 3. Row by row

"Not met" means the shape the defect needs is in no module the proofs read: 79 modules of `spec/`, the 39 proof modules
included. Library modules are covered by what the proofs cite from them: 17 theorems of `FiniteSetTheorems` and
`SequenceTheorems`, read as statements. Upstream's own proofs of those theorems were not read.

**Fixed upstream after `ff40755`**

| Defect | What it needs | Here |
|---|---|---|
| #346, PTL boxes a sequent after checking only its conclusion | A `PTL` fact with a state-level hypothesis | Not met (§2) |
| #350, necessitation under a bounded `NEW` | A `PTL` step under `NEW x \in S`, `S` state-level, or citing such a step | Not met (§2) |
| #358 (issue #356), `[]` moved through a quantifier over a variable set | Outside `PTL`, a `[]` or `<>` whose visible body starts with a quantifier over a state-level set | Not met. 260 such steps state or cite a temporal formula; nearly all repeat a theorem by name. The three that expose a body (`NormFold_proof` 1648, `NormFoldNorms_proof` 798 and 806) have it inside `[...]_v`, which the rule does not enter, and quantify over constant sets |
| #357 (issue #355), equality substituted into a temporal argument | An operator whose parameter is under a prime, `ENABLED`, `UNCHANGED`, fairness or a temporal operator, applied to a state-level argument | Not met. 188 arguments stand in such a place, counted generously; none depends on the state |
| #148, `ENABLED` | `ENABLEDaxioms`, `AutoUSE`, or `INSTANCE` | Not met. What it changes on the path of `ExpandENABLED`, used in 23 steps of 11 modules, is how bound variables are named. The old names contain `#`, which no source name can |
| #344, #348, #353 | A primed `LAMBDA` parameter; `LevelComparison`; `-+->` | Not met |
| #336, ambiguous precedence | `SUBSET S \cap T`, `a % b % c` and the like | Not met, the five modules tla-kit did not run included. Those five were searched line by line and not parsed |
| `9a52faf`, the last commit of #336 | Two formulas that differ only in the grouping of `\X`, a subscript, a label or stacked prefix operators, in one obligation. **Not in ADR-0077's table.** The prover names hidden terms by their printed text, so they get one name; its tests prove a false theorem by `PTL` and by Zenon | Not met: no `\X`, no label, and every subscript is `vars` or `normVars` |
| #340 | `--debug disable_arithmetic` | Not met: no script passes it |
| #349, `-C` exits 0 when Isabelle refuses a Zenon proof | A script that trusts the exit code | `spec/proof-cert.sh` reads the message and does not |

**Open upstream, in no build**

| Defect | What it needs | Here |
|---|---|---|
| #310, capture half, and #354 | A definition expanded at an argument its body binds | Not met: §2 for `PTL`; for the rest, section 4 of `spec/proof-scan-results-2026.12.15b.txt` found no capture in 6,018 obligations, under `7824dab` |
| #376, arguments of a hidden temporal term swapped | A hidden term with two or more free constants, declared in different orders | Not met. The prover moves primes inward to names, which take no such arguments. Three steps leave an `ENABLED` whole (`DualCoupling_proof` 396, `Planting_proof` 979, `RunCoupling_proof` 342), each of an action with no arguments |
| #345, #363, Zenon drops a case | A Zenon proof Isabelle has not confirmed | **`RulesFloorNV_rev5_proof`, five steps** (§4). In every other module, each Zenon proof in the certified run was confirmed |
| #361, Z3 upgrade | An obligation only Z3 proves | **The two `Confinement` modules, three each** (§5) |
| #373 | A function of two or more arguments | Not met |
| #266, wrong arity in an axiom for `{e : x \in S, y \in T}` | That form | One use, `NewFlags` in `NormFold`, which no proof step expands |
| #385, #386 | A parameterized `INSTANCE`; `@` in a chain of proof steps | Not met |
| #387 | A defined operator that takes an operator | Not met. `NormFold_proof` 398 has a `NEW Op(_)`, in a step Isabelle proves |
| #388, #389, #390 | `LevelComparison`; `ENABLEDrewrites`; `--debug rw` | Not met |
| #391, #392, #393 | A string with `|`; record fields with `_`; literals in base 2, 8 or 16 | Not met, over every string and record set in the 79 modules |
| #375, #301 | — | Crashes. They prove nothing |

#385 to #393 were opened the day after ADR-0077 R3 was written. The list is still growing.

## 4. The five Zenon proofs in `RulesFloorNV_rev5_proof`

Lines 115, 120, 122, 124 and 126. SMT does not close them, Zenon does, and Isabelle refuses each Zenon proof. That is
why the module has never certified (ADR-0046 §3 and E4). It is also how #345 shows itself, so the refusals were read.

- **They are not #345.** That bug leaves "Undefined fact" in Isabelle's log; here there is none. All five fail in one
  way: Zenon's script writes `succ[1]` where the goal has `2`, and Isabelle does not match them. The two texts are
  otherwise the same.
- **The statements are true.** Each says the invariant `Base` survives a step. `Base` mentions only `rules`. Four of
  the steps leave `rules` unchanged, and the fifth, `Issue`, requires of the new value what `Base` says.
- **They need no Zenon.** The steps expand `Entry`, a `CASE` they do not use. With `Entry` left hidden in those five
  lines, SMT proves all five, the checker accepts each proof, and the whole module certifies under `7824dab`: 262
  obligations, 255 on a checked proof or the prover's own normalization and 7 on LS4.

That was a scratch copy. ADR-0026 and ADR-0046 cite the module by digest, so the change means a successor module, which
the custodian deferred on 2026.10.04.

## 5. The six obligations only Z3 proves

cvc5 does not prove them, so no checker confirms them. #361 proposes a later Z3 for its fixes. One, Z3Prover/z3#11658,
corrects an `unsat` answer to a satisfiable query; whether the Z3 4.8.9 in both builds has that bug, and whether a
query from `tlapm` can reach it, is not known here, and upstream asks the second question too. Another, #11930, concerns
an arithmetic solver option. No choice in Q4 removes this: it ends when the steps are split so that cvc5 proves them.

## 6. What this says for Q4

*(Recommendations of the drafter; the choice is the custodian's.)*

1. **Choice A, `ff40755`.** No proof was found that rests on a fix it lacks, and it has the fixes for the three cases
   known in `7824dab`. Choice C would protect future proofs, not these.
2. **Keep the shape out of new proofs.** The result holds for the 39 modules as they stand. A new module with, say, a
   `PTL` step under `NEW i \in acts` would meet #350. `read_fixes.py` takes two seconds and could run in CI beside the
   scan until the pin reaches a build with the fixes.
3. **Certify `RulesFloorNV_rev5` by a successor module**, before or with the move: five words removed. It closes the
   only place where #345 cannot be ruled out by a check.

If the custodian accepts it, ADR-0077 would be owed a revision: (f) done, its table's "To be read" rows answered, the
`9a52faf` row and #385 to #393 added. ADR-0046 A4's debt on upstream's later fixes would be discharged by the same
reading. Neither is drafted.

## 7. What was not done

- No proof was run under a build later than `7824dab`. The five newest modules have no certified run under `ff40755`
  (ADR-0077 §5 (c)).
- The script reads text and is not a parser. It overestimates levels, so it errs towards reporting. It was tried on one
  planted module, where each of its nineteen checks found what was planted; a shape written in a form it does not expect would be
  missed.
- The reading covers the defects upstream has found. Older open issues that upstream does not label as soundness were
  read by title only.
- Of #148, the changes to how `INSTANCE` is elaborated were skimmed, since no module here uses it.
- The rows this document adds are not in `findings/ledger.tsv`.

## Files

| File | What it is |
|---|---|
| `read_fixes.py` | The checks of §2 and §3. `python3 read_fixes.py`, or `--controls` for the planted module |
| `results.txt` | Its output, Isabelle's refusals, and the certified run of the scratch copy in §4 |
