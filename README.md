# TOPAK

TOPAK is a safe-by-design architecture pattern for agentic AI collaboration. It treats every
agent as Byzantine, keeps models out of the trusted computing base, and states every guarantee against what an
agent's action alphabet allows. The letters name roles, not products:

| | Role | Instrument at the reference |
|---|---|---|
| **T** | Formal specification and model checking | TLA+ / TLC |
| **O** | Policy as code: a verified floor and a per-request bundle | Cedar (floor), OPA/Rego (bundle) |
| **P** | Consensus over the control plane | Multi-Paxos |
| **A** | Agents, the principals doing the work | MCP-connected agents |
| **K** | Event transport | Kafka |

**Status:** a design corpus in its genesis phase, with a reference implementation of the admit path. It is not a
deployable system.

## Start here

- **How it fits together:** [Theory of Operation](narrative/theory-of-operation.md) (revision 17, tag `ToO-rev17`)
- **State of record** (what is ratified, owed and open): [Genesis Checkpoint G13](checkpoints/topak-genesis-checkpoint-G13-2026.12.16.md). Where it and the narrative disagree, the checkpoint wins; where a frozen checkpoint is known to be wrong, [`checkpoints/README.md`](checkpoints/README.md) says so.
- **Vocabulary:** [Glossary](narrative/glossary.md)
- **Reviews:** [Reviewer's Guide](REVIEWERS_GUIDE_README.md): guidance for potential reviewers.
- **Building on the pattern:** [Adopter's Guide](ADOPTERS_GUIDE_README.md) (draft): the deployment declaration, with the reference worked as the example, and the conformance checklist

## Layout

| Path | Contents |
|---|---|
| [`decisions/`](decisions/) | Architecture decision records, ADR-0001 onward ([index](decisions/README.md)) |
| [`checkpoints/`](checkpoints/) | Genesis checkpoints, the state of record; the layout map from the 2026.09.30 cut ([README](checkpoints/README.md)) |
| [`narrative/`](narrative/) | The living layer: the Theory of Operation and the glossary, cut with each checkpoint, and the closed archive of earlier revisions ([README](narrative/README.md)) |
| [`spec/`](spec/) | TLA+ modules, run scripts, generators, and dated TLC results ([README](spec/README.md)) |
| [`floor/`](floor/) | Draft genesis policy floor in Cedar, with tests and gates ([README](floor/README.md)) |
| [`policies/`](policies/) | Rego bundle-tier policies and tests |
| [`mechanism/`](mechanism/) | Rust reference implementation of the admit path ([README](mechanism/README.md), [gaps](mechanism/GAPS-AND-ASSUMPTIONS.md)) |
| [`slm/`](slm/) | Small-model pre-training and the ADR-0035 lineage rehearsal ([README](slm/README.md)) |
| [`derived/`](derived/) | Dated, frozen analyses, reviews and assessments ([index](derived/README.md)) |
| [`manifests/`](manifests/) | Digest manifests for checkpoint, reference and rehearsal cuts, with an index of what each measures ([README](manifests/README.md)) |
| [`process/`](process/) | The genesis cleanup's process logs ([README](process/README.md)) |
| [`tools/`](tools/) | The TLC jar and wrappers, the TLAPS wrapper and pin, the Lean pin, report and sync, the OPA wrapper and pin, the installers, the pin, results, proof and upstream checkers CI runs, the findings-ledger tools, and the manifest and reference checkers |
| [`findings/`](findings/) | The findings ledger, the reasons for items not entered, and the disposition passes ([README](findings/README.md)) |
| [`diagrams/`](diagrams/) | Diagrams and their generators |
| [`skills/`](skills/) | Agent skills drafted from the corpus's methods, each packaged as a plugin for use outside this repository: `writing-tla-specs-and-proofs`, the spec, model-checking and proof method as a reusable skill ([README](skills/writing-tla-specs-and-proofs/README.md)); `writing-lean-encodings-and-proofs`, its companion for the Lean 4 second derivations and the premise each one adds ([README](skills/writing-lean-encodings-and-proofs/README.md)); `generating-corpus-diagrams`, the diagram family's method, its rationale and its scripts ([README](skills/generating-corpus-diagrams/README.md)); `auditing-claims-against-evidence`, the reading of a document claim by claim against the evidence it rests on ([README](skills/auditing-claims-against-evidence/README.md)); `checking-code-against-tla-specs`, how running code is connected to the TLA+ module it is meant to follow, and how strong a claim each connection supports ([README](skills/checking-code-against-tla-specs/README.md)) |
| [`.claude/skills/`](.claude/skills/) | Project skills for this corpus's own procedures, which a Claude Code session opened in this repository loads from that path: `drafting-records`, how a record in `decisions/` is drafted, revised and amended before it is settled; `ratifying-records`, the numbered Batch under ADR-0029 §2; `cutting-manifests`, the reference and checkpoint manifests and their index rows; `use-case-simulator`, a stated use case configured and played out as an illustrative deployment. They are here and not in `skills/` because they are about this repository's records and tools, and are not packaged for use elsewhere |

## Running things

### Model checking

`tools/tlc` and `tools/tlc-workers` wrap TLC over the tracked `tools/tla2tools.jar`; each module has a `*-run.sh` in
`spec/` ([README](spec/README.md)).

TLC needs a config you write, which no script here keeps. Save this one as `Coupling.cfg` in `spec/`, where git ignores it: it checks
the invariant `Safe` of `Coupling` with no mutation, within the bounds the module states (`K < R`, `MaxRound = 2`):
```
SPECIFICATION Spec
INVARIANT Safe
CONSTANTS
  Mut = "none"
  K = 1
  R = 3
  MaxRound = 2
```

Run TLC on `Coupling` under that config (from `spec/`):
```sh
../tools/tlc -config Coupling.cfg -deadlock Coupling.tla
```

Run the same check with a worker per CPU core (from `spec/`):
```sh
../tools/tlc-workers -config Coupling.cfg -deadlock Coupling.tla
```

Run a module's checks through its run script, which writes the config itself: here `Coupling`'s `Safe` invariant
with no mutation, under a run named `c-none-safe` (from `spec/`; each script's header gives its arguments):
```sh
./coupling-run.sh c-none-safe none Safe
```

Regenerate a module's TLC results from its rows and compare them with its newest results file, here `Coupling_live`
(about seven minutes; with no module named, every module `spec/modules.tsv` lists):
```sh
tools/check-results.sh Coupling_live
```

### Proofs

`tools/tlapm` wraps the TLA+ Proof System. The build pinned has two known unsound cases, recorded against its
trusted-base row in Batch 37 (ADR-0046 A2): write proofs by `spec/proof-certification.md` §10, and run
`spec/proof-scan.sh` on every new proof module.

Install the pinned prover beside the wrapper (1.9 GB, not tracked):
```sh
tools/install-tlaps.sh
```

Check a proof module, here `Coupling_proof`, and write its results file (from `spec/`):
```sh
./proof-results.sh Coupling_proof > Coupling-proof-results-2026.10.13.txt
```

Scan a proof module, here `Coupling_proof`, for the known unsound cases (from `spec/`; with no module named it scans
every `*_proof.tla`, about 16 minutes):
```sh
./proof-scan.sh Coupling_proof > proof-scan-results-2026.10.13.txt
```

Check every proof results file against the tree and the pin:
```sh
spec/proof-sync.sh
```

Re-run a proof and compare its outcome with its newest results file, writing nothing, here `Coupling_proof` (with no
module named, every `*_proof.tla`):
```sh
tools/check-proofs.sh Coupling
```

### Lean

Three packages prove in Lean what the TLAPS proofs and the gates claim, by a second route (ADR-0053, ratified in
Batch 36). `spec/lean/` re-encodes sixteen modules, and checks the `Seats`, `FloorComposition` and `Emergency`
encodings against TLC's state graphs. `mechanism/lean/` transcribes `admit.rs`, `clock.rs` and the floor wrapper and
proves the admit decision a step of `FloorComposition`. It also models `State::apply`'s seat and lease arms and proves
that model refines `Seats`. It proves `Coupling`'s properties of a second model built on the first, and replays the
reference's recorded traces through both. `floor/lean/` states the floor in Cedar's verified model.

Install the toolchain `tools/LEAN-PIN` names, through elan (not tracked):
```sh
tools/install-lean.sh
```

Build and check the specification package (from `spec/lean/`):
```sh
./results.sh > TopakSpec-results-2026.10.13.txt
```

Build and check the mechanism package (from `mechanism/lean/`):
```sh
./results.sh > Admit-results-2026.10.13.txt
```

Build and check the floor package (from `floor/lean/`; needs `cedar` on `PATH`):
```sh
./results.sh > TopakFloor-results-2026.10.13.txt
```

Check every Lean results file against the tree and the pin (as of 2026.12.07 it exits 1: the three `mechanism/lean`
series are stale against the Rust they transcribe, which CI ratchets and does not fail on):
```sh
tools/lean-sync.sh
```

### Verifying a cut

Check every manifest at the commit it measured:
```sh
tools/verify-manifest.sh --all
```

Check every path a document cites (as of 2026.12.07 it exits 1: 19 missing paths and 113 date tokens stand, mostly
in `derived/`, which CI ratchets and does not fail on):
```sh
tools/check-refs.py
```

### Pins

Check that the pins agree with the tracked jar, with each other and with the files that run OPA:
```sh
tools/check-pins.sh
```

Ask whether upstream still serves the prover build `tools/TLAPS-PIN` names (needs network; exits 1 when upstream has
moved, as it has as of 2026.12.07, and never edits a pin):
```sh
tools/check-sources.sh
```

Install the OPA binary `tools/OPA-PIN` names, which `tools/opa` then runs (Linux x86_64 only, not tracked; on another
platform use the pinned image, as `mechanism/scripts/build-bundle.sh` does):
```sh
tools/install-opa.sh
```

### Findings ledger

`findings/ledger.tsv` holds one row for each finding against the corpus (ADR-0078), and `findings/passes/` the passes
in which the custodian dispositioned rows (ADR-0079) ([README](findings/README.md)).

Check the ledger's form and print its counts (add `--base <ref>` to check that no row was removed or rewritten since
that commit):
```sh
tools/findings-lint.py --counts
```

Check that the ledger's first rows are still the seed, and that every item a later derived document identifies has a
row or a reason:
```sh
tools/findings-seed.py --check
tools/findings-rows.py --check
```

Check that every pass agrees with the ledger:
```sh
tools/findings-present.py check
```

Open a pass's decision sheet in the terminal, here the pass `2026.12.02-2`:
```sh
tools/findings-sheet.py findings/passes/2026.12.02-2
```

### Floor, mechanism, SLM

See the README in each directory.

## License

Code, specifications, policies and tooling are Apache-2.0 ([LICENSE](LICENSE)); documentation is CC BY 4.0
([LICENSE-DOCS](LICENSE-DOCS)). See [NOTICE](NOTICE) for how the split applies.
