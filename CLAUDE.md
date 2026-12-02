# TOPAK: notes for an assistant session

TOPAK is a design corpus with one custodian, plus a Rust reference of the admit path. It is not a deployable system.
Most of the work here is reading and writing records whose text is pinned by digest, so the two rules that matter
most are: know which file is authoritative before you quote it, and know which files you may not edit.

`README.md` has the layout and the run commands, and each directory's README has its own detail. This file does not
repeat them. It says what to read first, what outranks what, and what not to touch.

## What outranks what

1. **The current checkpoint is the state of record.** `checkpoints/README.md` names it. Where the narrative and the
   checkpoint disagree, the checkpoint wins. Where a frozen checkpoint is known wrong, the errata table in that
   README says so.
2. **A record in `decisions/` decides only what its Status line says it decides.** Read the Status line and the
   History table before quoting a record. Many records are Proposed and not in force. Accepted records carry pending
   amendments and errata that are not in force either. Some are Superseded or tombstoned.
3. **`decisions/README.md` is an index as of the last checkpoint**, a convenience. The record's own Status line is
   the fact.
4. **`narrative/` is the living explanation**, cut with each checkpoint. `narrative/revisions/` is a closed archive.
5. **`derived/` is analysis, never authority.** Each document is dated and frozen, and many are superseded.
   `derived/README.md` says which. Do not cite a derived document for what the design is.
6. **`findings/ledger.tsv` lists findings and decides nothing.** Its rule, ADR-0078, is Proposed.
7. **TLC results are evidence, not proofs**, and neither the model checker nor the provers say anything about the
   running reference. `mechanism/GAPS-AND-ASSUMPTIONS.md` lists what the reference does not do.

When you report something from the corpus, say which of these it came from and whether it is in force.

## Finding things

The corpus is cited by identifier, so search for the identifier exactly.

| Looking for | Go to |
|---|---|
| A record, its status, what supersedes it | `decisions/README.md`, then the record's Status line and History |
| Everything that cites a record or clause | Search for `ADR-00NN`, then narrow by `§n`, `An` (amendment), `En` (erratum) |
| What is ratified, owed and open | The current checkpoint, by item number |
| A term | `narrative/glossary.md` |
| A TLA+ module, its record, run script and results | The table in `spec/README.md` |
| A trusted-base row (`T-0045-nn`) | `decisions/ADR-0045.md` |
| A path a frozen file cites that no longer exists | The layout map in `checkpoints/README.md` |
| What a manifest measured, and at which commit | `manifests/index.tsv`, `manifests/README.md` |
| A finding (`FL-nnnn`, `CR-nn`) | `findings/ledger.tsv`; the columns are in `findings/README.md` |
| The floor in force, and the floor the reference links | `floor/README.md`, `floor/proposed/README.md` |
| How a change gets in, and what CI asks | `.github/CONTRIBUTING.md` |

A few files are very large on one line or in total (`findings/ledger.tsv`, the test JSON under `floor/proposed/`,
the diagram SVGs). Search them; do not read them whole.

## What you may not edit

The `frozen-files` check fails a pull request that modifies, deletes or renames any of these. Add a new file instead.

| Frozen | Instead |
|---|---|
| A checkpoint | An erratum row in `checkpoints/README.md` |
| A derived document, after the date in its name | A new dated document that supersedes it, with a row in `derived/README.md` |
| A results file or evidence directory | A new dated file from the generating script |
| A manifest | A new cut (`cutting-manifests`) |
| A TLA+ module a non-Proposed record cites by digest | A successor module (`Lease` to `Lease_A1`), with its proof in the same commit |
| `narrative/revisions/` and `process/` | Nothing; they are closed |
| An accepted record's text | A pending amendment or erratum beside it (`drafting-records`) |

A Proposed record is revised in place, with the struck text kept and a History row. However obvious the mistake,
"fix it" on an accepted record means draft the erratum, not edit the text.

Two things move digests that other files pin, so check after touching them:

- A record the reference follows is pinned in `mechanism/corpus-pins.sha256`, and a test fails when it moves.
- A change in `policies/` needs the bundle rebuilt with `mechanism/scripts/build-bundle.sh` (needs Docker), the old
  tarball removed from `mechanism/bundles/`, and the new one committed.

## Who does what

- **Ratifying is the custodian's alone.** An assistant drafts, checks conditions and applies what the custodian
  decided. It does not accept a record, disposition a finding or mark a condition Met that it did not check. A merge
  or an approval on GitHub is not a ratification.
- **Commits, pushes and tags are made when the custodian asks.** The project settings prompt for both.
- **Use the project skills for the corpus's own procedures**: `drafting-records`, `ratifying-records`,
  `cutting-manifests`, `use-case-simulator`. Each states its own order of steps; follow it over habit. The skills
  under `skills/` are the portable ones for TLA+, Lean, diagrams and claim audits.
- **Safety findings are not filed in public.** `SECURITY.md` gives the private route.

## Writing in the corpus

- **Say what you read and what you ran.** A document or record states which files were read in full, which in part,
  and which checks were run against which commit. A count, a quotation or a "verified" that was not checked is the
  defect this corpus finds most often.
- **Keep who decided what visible.** Mark the custodian's decisions as theirs and a drafter's proposals as
  proposals.
- **Dates are `2026.11.29`**, in text and in file names. `tools/check-refs.py` flags other forms.
- **Cite paths in backticks from the repository root**, so the citation check can follow them.
- Lines wrap at 120 columns. Prose is plain and declarative, in the corpus's own vocabulary.

## Commits

- The subject names the record, amendment, module or finding in the corpus's terms, as the history does
  (`ADR-0033 A17 (pending): …`, `findings: enter four points …`). No conventional-commit prefixes.
- Sign off with `git commit -s`. `main` accepts only signed commits, and pull requests merge by merge commit.
- Say in the pull request that an assistant drafted the change, and name what a person checked.

## Before pushing

The required checks, none of which needs a prover, a model checker or a Rust build:

```sh
tools/check-pins.sh
spec/proof-sync.sh
tools/verify-manifest.sh --all
python3 -I .github/scripts/frozen-files.py main HEAD
```

The ratcheted checks (path citations, record lint, Lean results, corpus pins) fail only on what a change adds;
`.github/CONTRIBUTING.md` gives their commands and `.github/workflows/checks.yml` lists every step. The `results`
workflow reruns TLC, the reference's tests, the Lean builds and the floor's gates when their inputs change. It never
writes a results file: a results file that no longer reproduces is regenerated by hand under a new date.

An old manifest that fails against today's tree is not broken. Check it at the commit it measured.
