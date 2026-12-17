# Three routes from specification to code, a Verus row under ADR-0045 §2, and what leaving TLA+ for Lean would lose

**2026.12.17** · derived · an answer, not a record · basis: the tree at `5acae4f` (G13, ToO rev 17) and tla-kit at
`0edf8c8`; ADR-0030 (A1), ADR-0033, ADR-0045 (§2, §4, §5, finding 1, T-0045-28, T-0045-31, T-0045-37), ADR-0046 (§3,
A1, A2, A4 pending), ADR-0053 (§2, Options considered), ADR-0057 and ADR-0058 (both Proposed), `spec/lean/README.md`,
`tools/LEAN-PIN`, `findings/ledger.tsv`, and `derived/topak-refinement-verification-options-2026.11.04.md` · written
by the assistant, at the custodian's request, as the write-up of one session's three answers · it follows the 11.04
options document and does not re-verify it · nothing here is built or ratified, and nothing was run but searches and
counts over the tree.

The custodian's three questions, as asked:

> tell me about Aeneas, Verus, and tla-connect's Apalache-based Rust workflows and their potential as pathways to spec
> to code refinement for TOPAK

> what is ADR-0045 §2 is relaxed?

> what is lost by dropping tla+ and migrating completely to Lean?

The second is read as "what if ADR-0045 §2 is relaxed".

**Short answer.**

1. The three tools work on different edges and none removes T-0045-28 alone. tla-connect links a TLA+ module to the
   running Rust on sampled behaviours, as a test. Aeneas turns the real Rust into Lean definitions a kernel-checked
   proof can be about. Verus proves a rewritten dialect of the Rust against a specification written in Verus.
2. The useful part of tla-connect is one of its three workflows: behaviours generated from the specification and
   replayed against the code. Stage 1 runs the other way only. The crate itself is very early.
3. Aeneas stays the route the 11.04 document chose. What blocked it then is still in the tree.
4. ADR-0045 §2 does not need relaxing to admit Verus. A pinned verifier is admissible as a trust root by a record of
   its own, as the TLA+ Proof System was. What Verus cannot yet meet is the practice the corpus then applied to its
   own prover: an SMT obligation counts only with a checked proof (ADR-0046 A1).
5. Leaving TLA+ for Lean loses TLC more than it loses the language: mutation rows, witnesses, counterexamples, the
   fairness properties, stage 1's replay, and the one check that a Lean encoding says what its module says. The
   invariant proofs lose nothing.

---

## 0. How this was read, and two corrections to the chat answers

**The tree.** Every repository fact below was read at `5acae4f` by search or count on 2026.12.17.

**Aeneas and Verus.** The tool facts are the 11.04 document's, as it read them on 2026.11.04, and were not read
again. Two web searches on 2026.12.17 returned summaries only, nothing at its source, and showed nothing for either
tool later than October 2026. That is weak evidence that nothing changed.

**tla-connect.** Read through a fetch agent on 2026.12.17: the crate's documentation on docs.rs (the crate root and
the `driver`, `trace_gen` and `trace_validation` pages), the crates.io API record, and the repository page, commit
list and README at `github.com/sig-id/tla-connect-rs`. Not read: the `rpc` and `replay` pages, the examples and the
tests. **Apalache** was read from a search summary only.

**Two claims of the chat answers are corrected here.**

- The first answer said Verus's uncertified solver verdicts are something "ADR-0045 §2 refuses elsewhere", and that
  Verus should be left out "unless ADR-0045 §2 changes". §2 does not say that (§4 below). The sentence followed the
  11.04 document's verdict without reading §2.
- The second answer corrected that, and then said the TLA+ Proof System entered as T-0045-31 "with an uncertified Z3
  behind it". That is true of the row as ratified in Batch 25 and incomplete since Batch 28: ADR-0046 A1 gave the
  row a certified configuration, with cvc5 and the `ethos` checker in place of Z3. §4 states the precedent whole.

---

## 1. Three tools, three edges

| | What it links | Kind of evidence | What it would add to the trusted base |
|---|---|---|---|
| **tla-connect, over Apalache** | A TLA+ module and the running Rust, on sampled behaviours | A test | Nothing, if no theorem is claimed from it |
| **Aeneas, with Charon** | The real Rust and Lean definitions generated from it | A kernel-checked proof, for every input | A translator row, pinned, beside T-0045-37 |
| **Verus** | A rewritten dialect of the Rust and a specification written in Verus | A solver's verdict, for every input | A verifier row: Verus, Z3, `vstd` and every `external_body` stub |

They are not alternatives. A chain from `spec/` to `mechanism/` needs a link at the specification's end and a link
at the code's end, and each tool supplies one end.

**What the row asks.** T-0045-28 leaves the trusted base "when a machine-checked refinement from the modules to the
code is promoted with the release and an ADR-0033 addendum cites it". G13 item 56 holds stages 2 and 3 open: "Stage
one was rerun: 96 of 100 traces match, and workflows are not modelled." The newest results file has 100 traces and
1,433 steps: 96 match, one mismatches at its first step and three end in a TLC error.

---

## 2. tla-connect

**What it is.** A Rust crate, "TLA+/Apalache integration for model-based testing". Version 0.0.4 was published on
2026.03.04, ten days after 0.0.1. The repository shows eleven commits by one author, the last on 2026.03.04, five
stars and no named users. The crates.io record names a repository under `wiggum-cc`; the code read was under
`sig-id`, and nothing read says how the two relate. The record also shows about 38,000 downloads of 0.0.4, which the
rest of the picture does not explain. The crate's documentation states no limitation and no Apalache version.

**Its three workflows, against the tree.**

| Workflow | How it works | Against the tree |
|---|---|---|
| Trace validation after the fact | The Rust writes its states as NDJSON; Apalache checks the file against a trace specification | Stage 1 already does this with TLC: `mechanism/crates/topak-core/src/trace.rs`, `spec/trace2tla.py`, `spec/Mechanism.tla`. Changing checker gains nothing and puts a solver where a held row (T-0045-29) stands |
| Generate and replay | Apalache writes traces of the specification in ITF; a Rust `Driver` maps each action name to code, replays it, and compares states | The direction the tree lacks: behaviours the specification allows that the code refuses or diverges on. The 11.04 document's §2.6 (iii) |
| Interactive | Specification and code stepped together through Apalache's JSON-RPC server | A feature that is off by default, and the least documented |

**What carries forward.** The second workflow makes the user write a function from the code's state to the
specification's state. That function is the abstraction function a refinement proof needs, whichever prover later
states it, so the work is not lost if the crate is.

**What it costs here.**

- **No module can be read by Apalache as it stands.** Apalache needs type annotations, and none of the 85 modules
  in `spec/` carries one.
- **`Mechanism.tla` cannot generate.** It is constrained by the trace it replays (`CONSTANTS InitState, Trace`).
  A generator would be one of the modules the code is meant to refine, `Seats`, `Lease_A1` or `Coupling`, or a
  free-running next-state relation written for the purpose.
- **tla-kit does not carry Apalache.** Its ADR-0012 makes Apalache a variant by tag and exploratory, and its README
  lists it as not yet built.
- **The crate is one person's, at 0.0.4.** Used at all, it would be pinned and kept as a copy, or its pattern
  rewritten in a few hundred lines.

**Without it.** The 11.04 document's §2.6 (iii) gets the same direction with tools the corpus holds: TLC writes
the state graph of a module at small constants and a generator emits one Rust test for each behaviour.

**What it is not.** A test. A behaviour replayed is a behaviour that agreed, and "A matching trace is not a
refinement" (ADR-0033). Filed as a tester whose failure subtracts, it adds no row.

---

## 3. Aeneas

The 11.04 document's verdict stands: the one route in which the kernel-checked statement is about definitions a tool
derived from the code, inside the prover row the corpus holds. It replaces the premise that a transcription was read
with a translator row whose product is deterministic and can be regenerated.

**What that document found would block it, read again at `5acae4f`.**

| Blocker | At `5acae4f` |
|---|---|
| Calls through `dyn` | Four `dyn Fn` parameters, two in `state.rs` and two in `workflow.rs`, as then |
| A `break` to an outer loop | One, `break 'find`, in `mechanism/crates/topak-core/src/workflow.rs` |
| No model of `BTreeMap` or `BTreeSet` upstream | Not read again |
| Overflow: Aeneas models a panic, a release build wraps | `mechanism/Cargo.toml` still declares no release profile |
| The Lean pin | `tools/LEAN-PIN` still names v4.33.1; Aeneas followed v4.35.0 at the 11.04 read |

`topak-core` is 6,485 lines, 246 more than the 11.04 document counted, with no `unsafe` and no `async fn`.

**The end it does not reach.** Aeneas reaches Lean, not TLA+. The chain still rests on "the Lean encoding is the
TLA+ module", which a graph check discharges for `Seats`, `FloorComposition` and `Emergency` and a reading carries
for the rest (`spec/lean/README.md`; ADR-0053 §2). And the mechanism's Lean package has been stale since G11 (ToO
rev 17, §11.1 item 6), so a pilot would begin by bringing `mechanism/lean/Topak/` into step.

**Cost**, as the 11.04 document estimated and nothing has measured: days for `admit.rs`, `clock.rs` and `lift.rs`;
months for `State::apply`, after the refactoring above.

---

## 4. Verus, and ADR-0045 §2

**What Verus is**, from the 11.04 document: the code is verified in place and the ghost code erased, so the proved
source can be the shipped source. Its published refinement pattern is Anvil's, a postcondition
`ensures post@ == model_step(pre@, cmd@)` over views of the state, with conformance proofs of 172 to 290 lines for
1,100 to 1,600 lines of implementation. It discharges through Z3 and emits no certificate. A port is a rewrite of
`topak-core` into its subset, with the `dyn`, serde-derive and closure limits that document lists.

**What §2 says.** "A component is a row only if its failure can only subtract, or its identity is issued." A trust
root is admissible if both hold: its identity is fixed "by an anchor issuance ... or by a promotion (an artifact
named by digest)", and "it entered by a record of its own". What is refused is a component "whose failure can add
authority and whose identity is fixed by neither issuance nor promotion".

**What §2 was applied to.** Finding 1 refused the solver at the floor's gate because floor changes it classed as
tightenings went by ordinary promotion, so it was "a component whose failure adds authority and whose identity no
issuance fixes". The remedy was ADR-0030 A1: "A routing verdict counts only with a checked proof." That rule is the
gate's.

**The precedent for a prover.** ADR-0046 §3 admitted the TLA+ Proof System as T-0045-31 on §2's second clause: "Its
identity is fixed by a digest the results files print." The Theory of Operation's reading of Moon and Varshney
(§11.1 item 7) says a Dafny or Verus chain "would replace [T-0045-28] with a trust-root row for the verifier, which
the paper accepts and this corpus would have to say", and then that with T-0045-31 "the corpus has said it".
ADR-0058 §3 (Proposed) already types the case for an adopter: "a Verus proof that a Rust mechanism refines a module
is *proved*, and its prover is a row".

So, on the drafter's reading, **a pinned Verus is admissible under §2 as written**, by a record of its own, which is
§4's rule: "Adding a row ... is a relaxation: its own record." Aeneas needs the same for its translator. The choice
between them is not one §2 makes. The 11.04 document read it otherwise ("Not a fit under ADR-0045 §2 as written";
"a row the corpus has said it will not add"); it is frozen, and the difference is SC-1 of §6.

**What the corpus then did to its own prover is the bar Verus does not meet.** ADR-0046 A1 (Batch 28) gave
T-0045-31 a certified configuration: cvc5 and the `ethos` checker in place of Z3, so that an SMT obligation counts
only with an accepted proof. Thirty-six of thirty-nine proof modules certify; three do not, are kept, and say so.
Nobody has shown Verus's queries can be discharged that way. The 11.04 document's condition for a Verus row is
therefore the one consistent with practice: that "someone first shows the `-V cvc5` output can be checked by
`ethos`". Without it a Verus result would stand where the three uncertified modules stand, declared and tolerated,
and not where the other thirty-six do.

**What a Verus row would change.**

- **T-0045-28 narrows and does not go.** It becomes the verifier row and the premise "the Verus specification is the
  TLA+ module". Nothing mechanical links the two languages. Until that premise has a check, the result is "proved of
  a reading", which is what the open row FL-0637 says of ADR-0058's Verus example.
- **Verus becomes the stronger candidate for `State::apply`**, the stateful part over maps where Aeneas costs
  months and wants hand-written collection models. That is the drafter's expectation from Anvil's figures, not a
  measurement on this crate.
- **The decision's proofs stay where they are.** `admit.rs` and `clock.rs` are proved in Lean already.
- **The row would accrue residual clauses.** T-0045-31 is the precedent: two known unsound cases in the prover's
  translation ratified on 2026.10.08 (ADR-0046 A2), six days after the row's admission, and a third pending (A4,
  drafted 2026.12.15). Verus releases weekly.

**What loosening §2 itself would do.** More than the question needs. The refusal clause is what holds the solver
out of the floor's gate and a time source out of break-glass (§6 of the record). A Verus row needs no change to it.

---

## 5. What leaving TLA+ for Lean would lose

**What exists on each side.** `spec/` holds 85 modules in 31,731 lines: 39 proof modules and 46 others. Sixteen
modules are re-encoded in Lean (`spec/lean/README.md`). The three Lean packages under `spec/lean`, `mechanism/lean`
and `floor/lean` are 14,067 lines.

**Lost, the most costly first.**

| What | Why Lean does not supply it |
|---|---|
| **Mutation rows and witnesses** | They are existential: this mutation breaks this invariant, this state is reached. "A Lean result does not replace a mutation row or a witness. Those are existential and stay with TLC" (ADR-0053 §2); "Witnesses stay with TLC" (`spec/lean/README.md`). Lean has no search over a state space: each trace would be written by hand, or an explorer built |
| **A counterexample before a proof** | TLC returns the steps to a bad state before anyone knows what to prove. A proof that fails says only that it failed |
| **Fairness and leads-to** | `spec/Coupling_live.tla` is the one module with fairness, and its four leads-to properties are checked by TLC alone. No proof module states them. The Lean README defers them: "Behaviours and fairness come with the leads-to proofs", which are not written |
| **Stage 1** | `spec/Mechanism.tla` replays the whole of `State::apply` through TLC. The Lean replays cover the seat, lease and coupling arms, and run through Lean's compiler and not its kernel (the 11.04 document, §1) |
| **The second reader** | The Lean theorems are "the TLAPS theorems with the LS4 premise removed and a different one added: that the Lean encoding is the TLA+ module". The graph check answers that premise from TLC's state graph. Without the module the premise goes, and so does the only check that the Lean states what was meant |
| **Three toolchain rows, not one** | T-0045-29, T-0045-31 and T-0045-37 fail in different ways. ADR-0053 rejected replacing TLAPS with Lean for that reason: "A second route with a different residual is worth more than a swap" |
| **Coverage, until ported** | At most sixteen of the 39 proved modules have a Lean counterpart. The frozen modules, their results files and every record that cites them by digest would be superseded, ADR-0046 first |
| **The temporal vocabulary** | Stuttering, `ENABLED`, fairness and refinement mappings are the language's own. In Lean each is a definition somebody wrote (`spec/lean/TopakSpec/Prelude.lean`, `spec/lean/TopakSpec/Temporal.lean`) and a reader must check |
| **Tools and readers** | tla-kit, the `writing-tla-specs-and-proofs` skill, and both routes to model-based testing in §2. TLA+ is also what a reader of a Paxos specification expects |

**Not lost.** The invariant proofs. The Lean versions hold at every size where TLC checks small constants, drop the
LS4 step that nothing checks, and include the three modules that do not certify under TLAPS. Specification and code
would also share one logic, which is where Aeneas arrives.

**A smaller move.** If the aim is fewer tools, the part Lean duplicates is the proof system and not the language or
the model checker: TLAPS for new modules could go and TLA+ with TLC stay. That reverses, for new work only, the
option ADR-0053 rejected, and is the custodian's to weigh against that record's reason. The Lean pin moves first in
either case: the 11.04 document's §5 item 1 stands, and a single prover row makes it weigh more.

---

## 6. What follows

Nothing here asks for a record. An order, the drafter's:

1. Move the Lean pin (the 11.04 document's step 0).
2. Build the direction stage 1 lacks, from specification to code, with tla-connect's `Driver` pattern over Apalache
   or with TLC's state graph. The abstraction function is the part to keep.
3. Pilot Aeneas on `admit.rs`, `clock.rs` and `lift.rs` as an oracle nothing trusts, against the hand
   transcriptions.
4. If Verus is wanted, decide it by a bounded pilot: the seat and lease arms of `State::apply`, once in Verus and
   once through Aeneas, with `mechanism/lean/Topak/SeatsModel.lean` as the baseline for both. Before any citation,
   the question the 11.04 document left open: can its queries be checked by `ethos`.

**Observations, SC-1 to SC-5, with rows in `findings/ledger.tsv`.** None is graded.

**SC-1. The 11.04 options document reads ADR-0045 §2 as refusing a Verus row; §2's text admits one by record.** Its
§0 item 2 says "a row the corpus has said it will not add" and "Not a fit under ADR-0045 §2 as written". The
trust-root clause, ADR-0046 §3 and the Theory of Operation's "the corpus has said it" read the other way. The bar a
Verus row misses is ADR-0046 A1's practice, which that document's own condition names. Against
`derived/topak-refinement-verification-options-2026.11.04.md`, which is frozen.

**SC-2. Stage 1 is one direction.** Every trace begins in the code. No check starts from a behaviour the modules
allow. Against ADR-0033 and `spec/mechanism-trace-run.sh`; ADR-0057 §11 holds the answer as a "could".

**SC-3. No module in `spec/` can be given to Apalache as it stands, and tla-kit does not carry it.** None of the 85
modules has a type annotation. It bears on one route of §2 and on nothing the corpus has decided.

**SC-4. The blockers the 11.04 document found for a mechanical translation are unchanged at G13.** The four `dyn Fn`
parameters and the labelled break in `mechanism/crates/topak-core/src/`, the missing release profile in
`mechanism/Cargo.toml`, and the Lean pin in `tools/LEAN-PIN`. G13 item 118 carries the last two.

**SC-5. Fairness has one prover-free home.** The four leads-to properties of `spec/Coupling_live.tla` rest on
T-0045-29 alone, at small constants, with no TLAPS and no Lean route.

---

## 7. Sources read

Repository, at `5acae4f`: `decisions/ADR-0030.md`, `decisions/ADR-0033.md`, `decisions/ADR-0045.md`,
`decisions/ADR-0046.md`, `decisions/ADR-0053.md`, `decisions/ADR-0057.md`, `decisions/ADR-0058.md`,
`narrative/theory-of-operation.md`, `checkpoints/topak-genesis-checkpoint-G13-2026.12.16.md`, `spec/lean/README.md`,
`spec/Mechanism.tla`, `spec/mechanism-trace-run.sh`, `spec/Mechanism-trace-results-2026.12.09.txt`,
`spec/Coupling_live.tla`, `spec/modules.tsv`, `mechanism/Cargo.toml`, `mechanism/lean/README.md`, the sources of
`mechanism/crates/topak-core/src/`, `tools/LEAN-PIN`, `findings/ledger.tsv`,
`derived/topak-refinement-verification-options-2026.11.04.md`,
`derived/topak-lean-formalization-options-2026.10.05.md`,
`derived/topak-policy-externalization-and-refinement-2026.11.18.md` and
`derived/topak-refinable-code-and-externalization-2026.11.18.md`. tla-kit at `0edf8c8`: its README, PLAN, pins file,
ADR-0012, ADR-0014 and ADR-0015.

External, on 2026.12.17. Through a fetch agent: https://docs.rs/tla-connect/latest/tla_connect/,
https://crates.io/api/v1/crates/tla-connect, https://github.com/sig-id/tla-connect-rs. From search summaries only,
none read at its source: https://github.com/apalache-mc/apalache/releases, https://github.com/AeneasVerif/aeneas,
https://github.com/AeneasVerif/aeneas/releases/tag/nightly-2026.10.13-73b7cf9,
https://github.com/leanprover/con-ron/blob/master/AENEAS_FINDINGS.md,
https://verus-lang.github.io/verus/guide/features.html, https://github.com/verus-lang/verus.

**Caveat.** Every statement about Aeneas, Verus and Anvil is the 11.04 document's, six weeks old, and that
document carries its own caveat on negatives. The Apalache facts in §2 (that it needs type annotations, writes ITF
and serves JSON-RPC) are from the crate's documentation and general knowledge, not from Apalache's own.
