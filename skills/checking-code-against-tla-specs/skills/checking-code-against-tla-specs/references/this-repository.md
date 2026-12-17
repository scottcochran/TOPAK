# In the TOPAK repository

Everything else in this skill is general. This file names the corpus's own paths and records.

## Where the claim lives

ADR-0045's row T-0045-28 carries "the Rust in `mechanism/` refines the modules in `spec/`" as **trusted**. Its stage 1 is
trace validation. No passing check here discharges the row. Only a record act changes it.

- **ADR-0045 §2**: a new trusted tool needs a promotion digest and a record of its own. Charon, Aeneas, Apalache and
  Verus have no row, so nothing that depends on them can be cited as corpus evidence yet.
- **ADR-0046 A1**: the certified solver configuration, cvc5 with its proofs checked by `ethos`. Its wrapper,
  `spec/smt-checked`, takes one query per file and refuses Verus's queries, which declare datatypes.
- **ADR-0053**: the Lean method, and the premise each kind of Lean artifact adds.

Check the current status of each record before citing it.

## What exists

| Purpose | Where |
|---|---|
| The code under check | `mechanism/crates/topak-core/src/` (`state.rs`, `admit.rs`, `clock.rs`, `lease.rs`) |
| Operational model of `State::apply` | `spec/Mechanism.tla`. Its header lists the facts it takes from the trace on trust |
| Recorder | `mechanism/crates/topak-core/src/trace.rs`, switched on by `TOPAK_TRACE_DIR` |
| Convert and check one trace | `spec/trace2tla.py`, `spec/mechanism-trace-run.sh` (exits 0 even on a mismatch: read its output) |
| Regenerate the results file | `spec/mechanism-trace-results.sh` |
| The same for the replicas | `spec/PaxosTrace.tla`, `spec/paxos-trace2tla.py`, `spec/paxos-trace-run.sh` |
| Hand transcriptions and models in Lean | `mechanism/lean/Topak/` |
| Replay against the Lean models | `mechanism/lean/seats-replay.sh`, `coupling-replay.sh` |
| Options compared | `derived/topak-refinement-verification-options-2026.11.04.md`, `derived/topak-refinable-code-and-externalization-2026.11.18.md` |

`Mechanism.tla` is itself separate from the discriminating modules (`Seats`, `Coupling`, `Lease_A1` and others): it
restates their rules operationally. A matching trace connects the code to `Mechanism.tla`, not to those modules.

## Constraints

- TOPAK's Lean pin is in `tools/LEAN-PIN`. Aeneas brings its own Lean version, so work with it outside the repository, on
  an export of a named commit.
- `mechanism/` is digest-pinned. Any change to it, even a refactor for a tool's sake, starts knock-on work that the
  custodian must agree to first.
- Run no TLC beside a proof scan, and never run `tlapm` under `nohup`.
- A disagreement between code and module may be a safety finding: see `SECURITY.md`. Findings go in `findings/ledger.tsv`
  when the custodian asks.
- Use "proved", "checked", "validated" and "trusted" as the records do.
