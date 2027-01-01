# Reading an outside model's proposal to generate code from a constrained TLA+ refinement against TOPAK: the tree holds the proposed layer twice, each time with half of it, and the generator would be a row where a check is wanted

> From a Myster Model regarding TLA+ spec to code generation.
>
> Mid session prompt was(IR is intermediate representation i think):
> What if that IR is a highly opinionated, and constrained TLA+ spec refinement of the base spec?
>
> [the model's reply: Appendix A]

> Write derived reading

(The custodian's prompts of 2026.12.31, as typed. The first came with the outside model's reply pasted under it and no
instruction, and was answered in the session. The second is the label of a choice that answer offered, which the
custodian took.)

**2026.12.31** · derived · a reading, not a record · prepared by Claude at the custodian's request · basis: the tree
at `3c4ef9d` (branch `claude/vigilant-newton-fznly7`, which is `main` at that commit; G13 the state of record; ToO
revision 17), with Proposed records cited as Proposed · one outside text: the reply of a model the custodian did not
name, as pasted, kept as Appendix A · its three sources were opened, two through fetch agents and one from its PDF ·
two papers of the project it cites as precedent were read from their PDFs, in the passages a word search found ·
five more pages through a fetch agent, and two web searches read as summaries · two TLC evaluations of `CHOOSE` over
small sets of strings, in scratch directories · nothing else was modelled, checked or built, and no source file was
changed

**The date.** The session's clock read 2027.01.01 UTC. The custodian's commits carry the offset -0500, in which it was
still 2026.12.31, and the document takes that date.

Nothing here is ratified, and this document proposes no decision text. §7 states four findings, RI-1 to RI-4. §8
lists suggested entries, none made. §9 corrects the session's answer. §10 says what was not checked.

**This corrects the answer given in session in five places** (§9). The largest: that answer said the tree already has
the proposed layer once. It has it twice, and the second instance, `spec/Paxos.tla`, already does most of what the
reply asks of such a layer.

**Not independent.** The drafter is of the corpus drafter's lineage, and so are the two documents this reading leans
on most: the options survey of 2026.11.04 and the skill of 2026.12.17 that was drafted from three pilots. A reader of
that lineage converges on the corpus's own readings. The reply in Appendix A is by another model and is kept as
received. By its own words it was given "the excerpt you supplied" of this corpus. This reading does not know which
excerpt, and did not see the earlier part of that session.

**Read once by a fresh agent, which is not a review.** Before this text was committed, an agent that had not seen
the drafting compared it claim by claim with the tree, the papers and the pages, by the repository's skill for
auditing claims against evidence. Of about 245 statements it reported twenty as wrong, overstated or misattributed.
The drafter checked each of the twenty against the tree, and each is corrected here. All four findings stood, RI-2
and RI-4 narrowed. That agent is of the same lineage as the drafter, and its read is not a second reader's review.

---

## 0. Verdict

1. **The reply proposes a node and two edges.** The node is a constrained, executable TLA+ module that sits between
   the abstract modules and the code. The edge up is a refinement, proved or with its scope stated. The edge down is
   code generation. §1.
2. **The tree already holds that node twice, each time with half of what the reply asks.** `spec/Mechanism.tla`, for
   the admit path, has abstract modules above it. It has no behaviours, witnesses or mutations of its own, and no
   refinement relates it to the modules above. `spec/Paxos.tla`, for the consensus log, has behaviours, ten witnesses,
   four mutations, and runs of mutated code replayed under their own mutation. It has nothing above it. §3.
3. **The edge up is worth finishing. The reply adds two things to the survey's plan for it, and reading the reply
   against the tree adds a third.** Witnesses must be rerun at the lower layer, because a refinement can remove what
   the abstract module could reach. Mutations need their own correspondence across layers, which the consensus log
   already has. The third: the check must take a form that can hold. One step of `apply` is sometimes several steps
   of `Seats`, which the reply's own step obligation does not allow, and which the paper the reply cites shows how
   to handle. §6.
4. **The edge down, by generation, would replace the refinement row and not remove it.** A generator of implementation
   code can add behaviour when it fails, so under ADR-0045 §2 it enters only as a trust root, with a pinned identity
   and a record of its own. The project the reply cites as precedent says in print that its compiler must be trusted.
   Two years later two of its authors found nine bugs in that trusted base by replaying traces, one of them a
   miscompilation. That replay is what this tree already runs. §5.
5. **Generation would also change what the replay shows.** Today a match compares two artifacts, each written by hand.
   With generated code a match says the generator agreed with its input on those runs, and a wrong model is carried
   into the code faithfully. What generation would fix is drift, which is real here. §5.4, §5.5.
6. **Read as a lint, the reply's profile finds one thing in `Mechanism.tla`**: a `CHOOSE` that the code resolves by
   key order and the model does not resolve. §4, RI-1.
7. **The reply is accurate about TLA+ where it was checked, and cites one page for more than the page says.** Of its
   three citations of that page, one is for a statement about liveness that the page does not make, and one is for
   an inference from the page, which the reply words as an inference. Both statements are sound. §2.

The drafter's view, which decides nothing: finish the edge up. Keep the code hand-written, or generate it as a way of
writing it. In either case type the edge down by the check that is run on the output, and not by how the output was
produced.

## 1. What the reply says

As pasted (Appendix A).

- **The design.** Put no separate semantic language between the specification and the generated code. Make the
  intermediate representation "a constrained, implementation-oriented TLA+ refinement of the base specification",
  held to a profile by the compiler, with metadata beside it. Two contracts follow: "The refined specification
  implements the base specification", and "Generated code implements the refined specification".
- **The profile.** Thirteen restrictions. Among them are a closed state schema, constructive choices, exclusive
  `CASE` guards, declared atomicity, explicit effects, a separate environment, classified ghost state, and mutations
  "excluded from production by construction". Its rule: "If a construct has no executable interpretation under the
  profile, compilation fails."
- **The acceptance test.** A mapping from concrete state to abstract state, under which the refined specification
  implies the base one. For safety, initial states map to initial states, and "Every refined transition maps to a
  permitted base transition or abstract stuttering". Liveness needs more.
- **The catch it names.** "Refinement permits fewer behaviors", so a required capability must be "Explicitly shown
  reachable in the refinement". It credits the corpus's `Never…` witnesses with supplying that check.
- **Mutations.** Keep their identities across layers, and do not assume that a mutant refines the unmutated base.
  Classify each correspondence. A mutation that the refinement makes impossible is "fault prevention", not a kill.
- **Premises.** Every premise the refinement adds needs a disposition in the implementation.
- **The backend.** "intentionally unambitious": it translates what the refined module has already decided.
- **What it concedes.** "A proved second arrow does not prove the first." The link from running code to the refined
  module is "a separate assurance obligation". The reply would meet it with "a small, precisely specified backend,
  runtime contracts, translation validation where feasible, and TOPAK-style replay and mutation evidence".

**What it compares itself with.** Its bottom line calls the design "stronger" than "a separately maintained semantic
IR". That reads as a comparison with a proposal made earlier in its session, which this reading did not see. The
reply does not claim that a generated core is stronger than a hand-written core that is checked.

## 2. The reply's sources, opened

It cites three sources, the first of them three times.

| The reply says | It cites | What the source says | Standing |
|---|---|---|---|
| TLA+ provides the first contract "through refinement mappings and stuttering" | The TLA+ editor extension's knowledge-base page on refinement, 4,383 characters | "Implementation Spec refines High-Level Spec if every behavior of the implementation is allowed by the high-level spec"; a mapping "can use any state function"; "TLA+ refinement is stuttering insensitive" | Supported |
| With liveness the step obligations are not enough; stuttering "cannot justify indefinite inactivity when progress is required" | The same page | Nothing. The page does not mention liveness, fairness or progress | Not in the source. Sound, as the drafter recalls the logic |
| A refinement "permits fewer behaviors", so what the base can reach the refinement may not | The same page | The inclusion sentence above, and nothing on reachability | An inference from the source, and worded as one: "That follows from refinement’s behavior-inclusion interpretation" |
| Auxiliary variables support a refinement argument "without changing the represented implementation behavior" | Lamport and Merz, "Auxiliary Variables in TLA+" | Auxiliary variables "do not alter the behavior of the actual variables and need not be implemented" (§1) | Supported |
| Separating the algorithm from "implementation-dependent resources" has a precedent in MPCal and PGo | The Modular PlusCal page | Three features, "archetypes, mapping macros, and references"; "only source code for archetypes is generated"; an archetype's parameters are "implementation-specific details that need to be filled in by the developer" | Supported in substance. "Resources" is not the page's word |

**What those sources hold that the reply did not use.**

- **The paper's §5.1 answers a case the reply's acceptance test refuses** (§6.3). Its example is an hour clock that
  must be shown to implement an hour-and-minute clock with the minutes hidden. "There is no refinement mapping", and
  "we need to add an auxiliary variable", a stuttering variable, that adds steps which leave the specification's own
  variables unchanged.
- **The precedent compiles Modular PlusCal, not TLA+, and into Go.** "PGo is a source to source compiler that
  translates Modular PlusCal specifications (which use a superset of PlusCal) into Go programs" (its home page).
- **The precedent's own papers say what its users must trust, and what a check of that trust found** (§5.3).

## 3. The proposed layer, in the tree twice

The reply's refined specification is implementation-shaped, keeps the base's properties, has witnesses and mutations
of its own, and has the code tied to it. Two modules in `spec/` are implementation-shaped models of the reference.

| What the reply's design has | Admit path: `spec/Mechanism.tla` (720 lines) | Consensus log: `spec/Paxos.tla` (487 lines) |
|---|---|---|
| **A base specification above it** | Yes. Its header names six modules whose rules it restates (`Lease_A1`, `Seats`, `Observers`, `Coupling`, `RunCoupling`, `RunSeats`), and `spec/ConfinementRefinement.tla` reads it against `Confinement_A1`. Each of the seven has a proof module | No. "the safety argument is `Voting`'s, which is not written as a module" (`spec/README.md`) |
| **The refinement between them** | None in TLA+. No module in `spec/` has an `INSTANCE`. `ConfinementRefinement.tla` extends it and reads four invariants on replayed states. For `Seats`, a separate model in Lean is proved to refine the Lean encoding of the module at its constants (`mechanism/lean/Topak/SeatsModel.lean`). That model is stale against the Rust, left so by the custodian's decision of 2026.10.08 (ADR-0033 A16; A23: "`mechanism/lean` is stale in the same three series") | None |
| **Behaviours of its own** | None. Its only specification is `TraceSpec`, which replays one given trace. "Not modelled": the clock, and "the Paxos log itself (entries arrive in index order)" | `Spec == Init /\ [][Next]_vars`. Its `Next` hands in a value, elects, beats, crashes a replica, receives a message, and receives or duplicates a forward. Checked by TLC at "three replicas, and one round in which replicas 1 and 3 may stand" (`spec/README.md`) |
| **Properties at the layer** | `TraceMatches`, and the four invariants above on replayed states | `Safe`, a conjunction of six, and `NoAmplification` |
| **Witnesses at the layer** | None | Ten `Never…` properties, each to be violated |
| **Mutations at the layer** | None. The module has no `Mut` | Four: `M_IGNOREPROMISED`, `M_BELOWPROMISE`, `M_NOPERSIST`, `M_REQUEUE`, with what each keeps (`KeptUnderLogMutations`, `KeptUnderRequeue`) |
| **The code tied to it** | By replay: 100 traces, 1,433 steps (`spec/Mechanism-trace-results-2026.12.09.txt`) | By replay: 8 traces, 3,302 events (`spec/Paxos-trace-results-2026.11.14.txt`) |
| **Mutations mapped from layer to code** | Not in TLA+. The core's mutants are tests that state what a mutation would admit (`mechanism/crates/topak-core/tests/mutations.rs`), and none is a run replayed under a mutated model. In Lean, before the models went stale: nine mutants of the models of `apply` and of coupling, each failing its proofs, and one copy of `state.rs` without ADR-0037 §1's check, whose replay failed (`mechanism/lean/README.md`) | Yes. A run of each mutated build, "Replayed under `Mut = "none"` it must not match, and under its own mutation it must" (`mechanism/crates/topak-paxos/tests/sim.rs`). The results file: "4 unmutated, 4 mutated · every line as expected" |
| **A proof** | None | None |

**The consensus log already has the reply's §5.** The reply's classes of correspondence for a mutation include
"Trace correspondence at stated configurations", and it asks to "recheck the properties designated as retained under
each mutation". `Paxos.tla` does both: the mutated code's run matches the mutated model up to the event at which the
property that mutation must break is violated, and the kept properties are checked under each mutation.

**Both modules were written from the code, after it.** `Mechanism.tla` is "the specification the code is checked
against", with the modules' rules "written once, operationally", and "What it is not: a proof". `Paxos.tla` "is
written from `replica.rs`, one operator per function and in the same order of effects". The reply runs the other way:
refine the base, then produce the code from the refinement. So the tree shows that the layer is useful. It does not
show that the reply's order of work can be followed here.

**Three implications between specifications are proved in TLA+ in the tree, elsewhere, all of one kind.**
`NormRefinesFold` in `spec/NormFoldNorms_proof.tla` states `NormSpec => Spec`, and
`spec/NormFoldNorms-proof-results-2026.12.15.txt` reports "All 688 obligations proved". `SpecLImpliesSpec`, stated
as `SpecL => Spec` in `spec/Coupling_live_proof.tla` and in `spec/Emergency_live_proof.tla`, is proved in 31 and in
160 obligations. Each relates a module to an extension of it, with no mapping between two state spaces.

## 4. The profile's thirteen rows against the two modules

The reply's profile is offered as what a compiler would enforce. Read instead as a lint of the two modules, by the
drafter and by no program except where a count is given:

| Profile row | `Mechanism.tla` | `Paxos.tla` |
|---|---|---|
| **State**: explicit, closed schema | One record, whose fields the header lists as "exactly the fields `trace.rs` projects". No `TypeOK` | `TypeOK`, a conjunct of `Safe` |
| **Types**: logical types and concrete representations | None. No module in `spec/` carries a type annotation. The representations are chosen in the Rust | The same |
| **Actions**: a guard, explicit updates, frame conditions | One operator per entry kind, from a state and an entry to the next state and the result. A refusal returns the state it was given (`Rej`) | One operator per function of the replica |
| **Choices**: enumerable, or resolved by an annotation | Two `CHOOSE x \in S : TRUE`. One is from a set of at most one. The other is unresolved (below; RI-1) | Three `CHOOSE`, each with a predicate that defines what is chosen (`Max`, `Min`, and a promise by slot and ballot). Whether the third is always unique was not checked |
| **Expressions**: pure and terminating | No `RECURSIVE` | Five `RECURSIVE` operators, over finite sets and sequences |
| **`CASE`**: exclusive guards | Seven `CASE` expressions, five with an `OTHER` arm. Each tests one field against distinct constants | One |
| **Ownership**: one owner for each piece of state | One state machine. The log orders what reaches it | One state for each replica |
| **Atomicity**: a declared commit boundary | One applied entry is one step | One call of `handle` is one event |
| **Effects**: explicit intents and completions | The result kind only. "Not modelled": payloads, denials, and the floor and bundle decisions | What a call sent is compared (`TraceSendsMatch`) |
| **Environment**: separate actions | None. Entries come from the trace | Network and restart events, and a host that does not persist (`M_NOPERSIST`) |
| **Ghost state**: classified | None | Kept and named as such: `Safe` is checked "over the ghosts the model keeps" (`spec/PaxosTrace.tla`) |
| **Scheduling**: a declared policy, progress obligations | Not applicable to `apply` | None. No fairness; a timer tick that did something is an event |
| **Mutations**: excluded from production by construction | No mutation in the model or the core's code | The model has four. The code carries three as a public field of the shipped configuration type (RI-3) |

**The two choices in `Mechanism.tla`.** The first, in `HeartbeatOk`, picks a Thinker seat from the seats whose live
or sealed round has the topic named. A topic names its seat (`TopicOf(lr) == <<lr.seat, lr.epoch, lr.round>>`), so by
this reading the set holds at most one seat and the choice is unique. The code's loop keeps the last match
(`check_heartbeat` in `mechanism/crates/topak-core/src/state.rs`), which is then the same seat. The second is RI-1.

**The `CASE` row meets a pending amendment.** ADR-0046 A4, drafted 2026.12.15 and not applied, records the prover's
handling of a `CASE` with two true guards as its third known unsound case, and `spec/proof-scan.sh` section 5 lists
"every CASE expression of spec/*.tla (the traces aside)" with each pair of guards shown exclusive or not. That scan
was not run here, and whether "the traces aside" sets `Mechanism.tla` aside was not checked.

**A profile in TLA+ has a precedent the reply does not name.** Both generators found for this reading take a dialect
of PlusCal, not TLA+ (§5.2). A PlusCal dialect is a constrained, executable way of writing a TLA+ specification, with
its restrictions enforced by a translator. The reply's profile would enforce similar restrictions on TLA+ text
directly, which no tool found here does.

## 5. The edge down: a generator as a row

### 5.1 What the rule says

T-0045-28 is the row of ADR-0045 for the deployed implementation "as a refinement of the specification". What it is
trusted for: "The code admits exactly what the checked modules admit". ADR-0033 owns it as a debt in three stages:
trace validation, which exists, then "a Lean model with differential testing" and "its compilation".

ADR-0045 §2 does not refuse a code generator. It makes it a trust root: a component whose "failure can produce an
addition", admissible only if its identity is fixed by issuance or by promotion, "**and** it entered by a record of
its own". A generator that miscompiles a guard produces an admit the module refuses, which is an addition.

The survey of 2026.11.04 (`derived/topak-refinement-verification-options-2026.11.04.md`) reached the general form:
"No tool removes T-0045-28. Every route either keeps the code-to-spec link a tested premise, or replaces the premise
with a trust-root row for a verifier or translator." It weighed three ways to compile a model (Dafny to Rust, the
Lean model compiled and run as the core, Lean to Rust) and rejected them as "Compiler or backend rows whose failure
adds". It did not weigh a generator from TLA+.

### 5.2 What the row would be for

- **No generator from TLA+ to Rust was found.** Two web searches, read as summaries, returned none. The nearest
  things they returned: PGo, from Modular PlusCal to Go; Erla+, which "automatically translates models written in a
  subset of the PlusCal language to TLA+ for formal reasoning and produces executable Erlang programs in one run"
  (its abstract); TLA-Verus (arXiv:2610.14923), which translates TLA+ specifications into Verus "via both a
  deterministic transpiler and an agentic translator" to prove properties of the specification, and whose abstract
  describes no generated implementation; and one author's experiment that has a model write a C++ state-space
  generator from a TLA+ specification for faster model checking, "not aiming to build any kind of generic compiler".
  So the generator would be written here.
- **Its inputs would be two modules.** `Mechanism.tla` is 720 lines and `Paxos.tla` 487. What they model is
  `state.rs`, 2,126 lines, within a core of 6,485, and `replica.rs`, 563 lines.
- **A generator of this kind is not small.** "The PGo compiler is implemented in 6,170 SLOC of Scala 2.13", beside a
  runtime library written by hand in Go (the PGo paper). That is about the size of the crate whose core it would
  generate.

### 5.3 What the reply's precedent found

The PGo paper (ASPLOS 2023), §2.1, "Trusted Computing Base Assumptions":

> must trust that the MPCal→Go compilation with PGo is correct, i.e., the PGo-generated Go code conforms to the TLA+
> spec that was checked with TLC.

It adds that "the developer must trust any hand-written glue Go code" and the hand-written libraries, that "PGo and
its libraries are part of the trusted computing base of the output system", and, of the systems it compares itself
with, that "all systems similar to PGo must trust: the verifier, the code generator, the OS, some configuration, and
some scheduling and I/O code."

Two of the same authors then built trace validation for the compiled systems (TraceLink, OOPSLA 2025). The abstract
gives the reason: "The runtime behavior of this compiled implementation, however, may deviate from its design. For
example, the compiler may contain bugs, the design may make incorrect assumptions about the deployment environment,
or the implementation might be misconfigured." What it found:

> We report on 9 bugs that we found across PGo’s trusted computing base, split into 6 categories: 1 PGo
> miscompilation bug, 2 inaccurate network models, 2 runtime instrumentation bugs, 2 incorrect timeout behaviors, 1
> misconfigured failure detector, and an out of place symbolic abstraction.

Two things follow for this tree.

- **The project that generates code added the replay.** Generation did not make the check unnecessary there. The
  check is the first stage this tree already has.
- **One bug of nine was the compiler's.** The others were in the models of the environment, the instrumentation and
  the configuration: what the reply calls "contracted runtime adapters". That is where this tree's residual sits
  too. `Mechanism.tla` takes from the trace, on trust, whether each signature verified, whether issuance was valid,
  and whether a parameter digest matched. The survey's §5 item 4 adds the node's call site. A generated core would
  leave all of that hand-written and premised.

### 5.4 What generation would do to the replay

ADR-0053's finding 7 is about a model in Lean that was "written without `apply_admit`'s end of the lease after
`Submit` and `Vote`", with every proof holding: "The first replay failed 25 of 58 traces at the step after a
`Submit`. A model that is read against the code and not run against it can be wrong and still proved."

The replay could find that because the model and the code were two artifacts, each written by hand. If the code is
produced from the model, a wrong model gives wrong code that matches it on every run. A match then shows that the
generator agreed with its input on those runs. Whether the refined module says the right thing would rest wholly on
the edge up: the refinement, the witnesses and the mutations of §6.

### 5.5 What generation would fix

Drift, which is real here.

- **The model trails the code in two places the ledger carries.** Of the 100 traces in the latest results, 96 match.
  One mismatches at its first step, because the model has no `decode_observability` (FL-0993). Three end in an
  error, and each is a workflow test: `Mechanism.tla` does not model workflows (G11 item 56; FL-0822).
- **A third place, read here and not run.** The code counts an `orchestrator` seat as coupled (`is_coupled` in
  `mechanism/crates/topak-core/src/types.rs`, "by ADR-0039 A3 (pending)"). The model's `Watches` and `HeartbeatOk`
  name `thinker` alone, and the word `orchestrator` is not in the module. This is part of the same workflow gap.
- **The replay is run by hand.** ADR-0033 writes "was not rerun" of trace validation sixteen times, in its addenda
  and its history. Its latest addendum, A23, says so of the admit path, with the reason that only one file of
  `topak-contain` and its test had changed and `spec/Mechanism.tla` had not. The `reference` job of
  `.github/workflows/results.yml` is "cargo test in mechanism/". The workflow does not name the replay.

A generated core cannot trail its source. That is a property of maintenance. It does not say the source is right,
and the same drift is caught, though not prevented, by a replay that runs on every change.

### 5.6 In the terms of ADR-0057 (Proposed)

ADR-0057 §3 types an edge by what it leaves to a person. *Generated* is the second strongest of eight: the lower
node "Is produced from the higher by a pinned tool and not edited", and the edge leaves "The generator". It ranks
above *proved*. The record's one example is `floor/proposed/build.py`, which is 524 lines and builds the floor's
stages from the genesis files. Its finding 4 already doubts the order: "*Executed* and *generated* each leave one
tool; which is stronger depends on the tool."

By that table, a core generated from the refined module and a refined module proved against the base would give
every mechanism theorem a route whose weakest edge is *proved*. Today the only route for all but two theorems is the
row. That is a large move in grade for a tool that does not exist, and §3's table would record it by the edge's type
alone. §10 of the record says that a new method "enters with its toolchain row". The one generator in the tree has
none (RI-4).

### 5.7 The drafter's view

It decides nothing.

- **Generation is a way of writing the code.** A person, a model or a program can write `apply` from the refined
  module. The claim about the result is the claim of the check that was run on it.
- **The check types the edge.** Replayed, if the runs are replayed. Proved of a reading, if a transcription is
  proved. Proved, if a tool proves each step of the real code to be a step of the module. The skill of 2026.12.17
  says: "To reach the module with a proof, when the code is a state machine over standard collections, Verus is the
  route that has worked. Aeneas stopped at the iterators in the same code." Its Verus pilot was on "a cut-down copy
  of that module's code". It also says that neither tool has a row, "so nothing that depends on them can be cited
  as corpus evidence yet".
- **A generator earns a row only when it is declared one.** That takes a pinned identity, a record, and a stated
  residual, as ADR-0045 §2 asks of any trust root.

## 6. The edge up: what the reply adds to the survey's step 2

Step 2 of the survey's order is "`Mechanism.tla` against `Seats`, `Lease_A1` and `Coupling` by refinement mapping at
small constants", with "Weeks; no row". Its §2.6 (vi) gives the reason: "`Mechanism.tla` has never been checked to
refine `Seats`, `Lease_A1` or `Coupling` at small constants". The reply's §3 to §6 are about the same edge.

### 6.1 Witnesses must be rerun below

The reply: "A refinement proof says “the implementation does nothing forbidden.” A reachability obligation
additionally says “it can do the required things.”" This agrees with ADR-0046's division, in which a witness is an
existential claim and stays with TLC.

The tree runs its witnesses in the abstract modules, and in `Paxos.tla`. For the admit path none has been run in
`Mechanism.tla`, the module the code is replayed through, because it has no behaviours of its own (RI-2). Two
things are at hand.

- **The recorded traces are witnesses at the code's layer.** A trace in which an entry is admitted shows that the
  code can admit. Nobody has read the modules' `Never…` lists against the hundred traces to say which witness some
  trace violates and which none does.
- **An entry generator for `Mechanism.tla`** would let TLC explore it at small constants. The same generator serves
  the survey's step 1, inputs generated for the replays, and its §2.6 (iii), tests generated from the model.

### 6.2 Mutations across layers

The reply asks for each mutation to be mapped across layers and for the mapping to be classified. The consensus log
has this (§3). The admit path does not have it in TLA+: `Mechanism.tla` has no `Mut`, so a mutated build of the core
has no mutated module to be replayed under.

It had a form of it in Lean. `mechanism/lean/README.md` records nine mutants of the Lean models of `apply` and of
coupling, under the modules' names where they have one (`M_SEAT`, `M_KIND`, `M_ROUNDS`, `M_NOCOUPLE`, `M_MARK`),
each failing its proofs. It records one mutant of the Rust, a copy of `state.rs` without ADR-0037 §1's check,
whose replay through the model failed: "A model without the check fails the proofs, and code without it fails the
replay." Those models are stale against the Rust now (§3).

The reply's distinction between a mutation that is killed and one that the refinement makes impossible, "fault
prevention", has no use in the tree yet. It would be needed as soon as the operational module gained mutations.

### 6.3 The step obligation needs widening

The reply requires that "Every refined transition maps to a permitted base transition or abstract stuttering". The
tree's one refinement of `Seats`, which is in Lean and stale against the Rust now (§3), does not have that form.
`SeatsModel.lean` proves that every model step is "a
module step, a run of `EndRound`s, an `Act` and then an `EndRound` (a terminal act), or a stutter". Its theorem
`step_refines` concludes `Steps (Seats.Next .none) …`, a run of module steps, not one. A revocation, a fence or an
issuance ends several leases in one step of `apply`, and `Seats` ends them one at a time.

TLA+ refinement lets the lower specification take extra steps that the higher one sees as stuttering. It does not
let the higher one take several steps for one of the lower. Lamport and Merz's §5.1 is that case: "To construct the
necessary refinement mapping we need to add an auxiliary variable". The variable is a stuttering variable on the
specification that takes fewer steps. The reply cites that paper for "History or other auxiliary variables" and does
not name the stuttering variable.

So the survey's step 2, done as a step refinement, would fail on `Seats` at the first revocation of two leases, for
a reason that is no defect of the code. Three forms can hold, from weakest to strongest:

- the abstract module's invariants, read on mapped states, which is what `ConfinementRefinement.tla` does on traces;
- reachable-state inclusion under the mapping, which is what the Lean theorem `model_refines_seats` proves, and
  which is enough for every invariant the abstract module states;
- step refinement, after a stuttering variable is added to the operational module.

### 6.4 Premises with dispositions

The reply: every premise the refinement adds needs "an implementation disposition". The corpus's form of this is the
premise binding (`spec/theorem-premise-binding.md`), in which a theorem holds only while each premise it names does,
and ADR-0045's rows, each with its residual. One of the reply's examples is open in the tree. For an "Integer bound"
its table asks for a "Proved invariant, checked limit, or explicit deployment restriction". The survey's §5 item 2
found that release builds wrap on overflow, and `mechanism/Cargo.toml` still declares no release profile.

### 6.5 Liveness

The reply notes that step obligations do not carry a liveness property down. Most of the corpus's properties are
invariants. Two modules state liveness or availability (`Coupling_live` and `Emergency_live`), and neither is among
those `Mechanism.tla` restates. A temporal refinement would be proved by the prover in the region where ADR-0045's
row for it (T-0045-31) records "Two known unsound cases", among them "an `ENABLED` or a `\cdot` not expanded, a
temporal formula", with fourteen modules under `spec/defects/`. That is a cost of the branch and not an argument
against it.

---

## 7. Findings

Four, graded by the drafter and by no second reader, read at `3c4ef9d`.

### RI-1. The operational model reports a heartbeat's promoted artifact by an unresolved choice, and the code by key order

`spec/Mechanism.tla` line 452 gives the result of an admitted heartbeat as `CHOOSE x \in promo : TRUE`, where
`promo` is the set of candidates that heartbeat promotes. `mechanism/crates/topak-core/src/state.rs` sets `promoted`
inside a loop over `self.candidates`, a `BTreeMap` keyed by digest, so the code reports the promoted candidate with
the greatest digest. TLC's choice follows its own order, which was the order in which the module's text first
spells each string: from `{"b2", "a1", "c3"}` TLC 2.19 (`tools/tla2tools.jar`) returned `"b2"` in a module that
spells `"b2"` first and `"c3"` in one that spells `"c3"` first, however the set itself was written. So where one
heartbeat
promotes two candidates, the model and the code can name different ones in the result while agreeing on the state,
and a trace through that step could mismatch. The code's result, an `Option<Digest>`, also names one artifact where
two were promoted.

By reading, the step is reachable: two unpromoted candidates of one author, each with its votes in, and the author's
latest seal uncovered until the heartbeat. It was not run. A word search of the core's tests found none that promotes
two candidates at one heartbeat. Grade: Low. It admits nothing, and the state agrees.

### RI-2. The admit path's operational module has no behaviours of its own, so no witness and no mutation has been run in the TLA+ module the code is replayed through

`spec/Mechanism.tla` has one specification, `TraceSpec`, which replays a given trace. It has no `Next` that
generates entries, no `Mut` and no `Never…` property, and no module in `spec/` instantiates it.

ADR-0046 §1 asks of every module "that each mutation named in the module fails the property it targets, and that
each reachability witness is violated". This module names neither a mutation nor a witness, so it meets that with
nothing to run. A third thing, that its behaviours are those of the modules it restates, is the survey's, in
`derived/topak-refinement-verification-options-2026.11.04.md` §2.6 (vi). The form the survey proposed for it, "by
refinement mapping", cannot hold for `Seats` as a step refinement (§6.3).

`spec/Paxos.tla` shows the first two at the same layer for the consensus log, and has no module above it for the
third. The Lean models narrow the gap for `Seats` and for coupling: they were proved, mutated and replayed in
2026.10, and are stale against the Rust now (§3, §6.2).

Grade: Low-Medium. The claim made of the replay is not wrong. What is missing is evidence that the TLA+ module it
is made through can tell a rule from its negation.

### RI-3. The replica's mutations are a public field of the shipped configuration type

`mechanism/crates/topak-paxos/src/replica.rs` declares `pub mutation: Option<Mutation>` on `Config`, and three
places in the replica's code read it. `Config::new` sets `None`. `mechanism/crates/topak-node/src/lib.rs` builds its
configuration with `Config::new`, and the word `mutation` is not in the node's sources. So the switch is off by a
default and a convention. Nothing in the build keeps a host from constructing a `Config` with a mutation on. A word
search of `mechanism/GAPS-AND-ASSUMPTIONS.md` found the mutations described and the field not registered as a gap.
The reply's profile asks for mutations "excluded from production by construction". Grade: Low.

### RI-4. ADR-0057 §3 ranks a generated edge above a proved one, and the one generator in the tree has no row

ADR-0057 (Proposed) §3 gives *generated* as its second strongest edge type, above *proved*. Its cells for what
*executed* and *proved* leave each end "(a row)". Its cell for *generated* is "The generator", with one example,
`floor/proposed/build.py`. §10 says "A method new to the corpus enters with its toolchain row (ADR-0045 §4)", and
that the type of its edges is "read from §3's table by what the edge leaves, whatever the tool". §13's "No row is
added" is said of the checker.

A word search of ADR-0045 found no row that names `build.py` or a generator. The graph's four generated edges
(`spec/specification-graph.json`) each leave "the generator, floor/proposed/build.py". So §10 would ask a row of a
code generator, as ADR-0045 §2 would, and §3's grading does not wait for one: as drafted, four edges are graded
above proved ones on a generator that has no row. The record's finding 4 already says of *executed* and
*generated* that "which is stronger depends on the tool".

Grade: Low. The record is Proposed. For the floor the stages are also pinned by digest, which this reading did not
weigh. For code, the case arises only if code is generated.

## 8. Suggested entries, none made

1. **Give `spec/Mechanism.tla` behaviours of its own.** An entry generator at small constants, as a `Next` beside
   `TraceNext`, so that TLC explores the model and not only replays through it. It also serves the survey's step 1
   and its §2.6 (iii). (RI-2)
2. **Read the modules' witnesses against the recorded traces.** For each `Never…` property of the six modules
   `Mechanism.tla` restates, state it over the model's state and report which recorded trace violates it and which
   witnesses no trace reaches. The replays exist, so this needs no new tool. (RI-2)
3. **Check `Mechanism.tla` against `Seats`, `Lease_A1` and `Coupling` in a form that can hold.** First the modules'
   invariants on mapped states, then reachable-state inclusion, and a step refinement only after a stuttering
   variable is added where one step of `apply` ends several leases. Say in the survey's successor that step 2 as
   worded would fail on `Seats` for that reason. (RI-2)
4. **Resolve the second `CHOOSE` in `Mechanism.tla`.** Either make the model's choice the code's, the greatest
   digest, or make the result carry every promoted artifact in both. Add a test in which one heartbeat promotes two
   candidates, and replay its trace. (RI-1)
5. **Keep the replica's mutations out of the shipped type, or register them.** A build feature the node does not
   enable would exclude them by construction. Failing that, a row in `mechanism/GAPS-AND-ASSUMPTIONS.md` would say
   that the switch is off by convention. (RI-3)
6. **Before ADR-0057 is ratified, make its §3 and §10 agree on a generated edge.** Either §3's cell says the
   generator is a row, as its neighbours' cells do, and `floor/proposed/build.py` gets one, or the type's place in
   the order depends on the tool, as the record's finding 4 already suggests. (RI-4)
7. **If generating the core is ever taken up, record first which check types the edge.** The reading of "stage 3"
   that the survey's §2.5 says ADR-0033 should pin is the place. PGo's history, in §5.3, is the argument that the
   replay stays whatever produces the code.
8. **Run the admit-path replay where the reference's tests run, or say why not.** The `reference` job of
   `.github/workflows/results.yml` runs the tests that record the traces. Replaying them there would turn "was not
   rerun" from a line in an addendum into a check, and would catch the drift of §5.5 when it is made.

## 9. Corrections to the session's answer

1. **The layer is in the tree twice, not once.** The answer named `Mechanism.tla` alone. `Paxos.tla` is the fuller
   instance (§3).
2. **The tool named for the proof direction is out of date.** The answer said to keep the proof direction from code
   to model and named Aeneas, as the survey's reading of stage 3. The survey says so. The skill of 2026.12.17,
   drafted from pilots made after it, says that Aeneas stopped at the iterators and that Verus carried a cut-down
   copy to the module. The direction stands. Neither tool has a row.
3. **The survey did not reject this proposal.** The answer called generating the Rust "the family the survey
   rejected". The survey rejected three members of the family and did not weigh a generator from TLA+, and ADR-0045
   §2 does not refuse one (§5.1). The objection here is what the row would cost and what it would leave.
4. **The two choices are now read.** The answer said it had not checked how the Rust picks where `Mechanism.tla` has
   a `CHOOSE`. One is unique by this reading and the other is RI-1 (§4).
5. **`NormRefinesFold` supports less than the answer implied.** The answer offered it as showing that the method of
   the edge up works here. It and two theorems like it relate a module to an extension of it (§3). A refinement under
   a mapping between two state spaces has not been proved in TLA+ in this tree.

## 10. What was not checked

- **The reply.** Its statements about TLA+ that carry no citation were read and not compared with a text. The model
  is unnamed, and the earlier part of its session was not seen.
- **RI-1's path.** No trace was made and no replay run. TLC's order was measured on nine expressions in two scratch
  modules, and how TLC orders the strings of a replayed trace was not looked at. That two candidates can be
  promoted by one heartbeat is argued from the code and the model as read.
- **§4.** The table is a reading. `spec/proof-scan.sh` was not run. The uniqueness of the first choice in
  `Mechanism.tla`, and of the third in `Paxos.tla`, is not checked by any program here.
- **The results files.** Read as committed. No replay, model check or proof was rerun.
- **The Lean models.** `mechanism/lean/README.md` was read for its theorems and its mutation check. Nothing in Lean
  was built. `tools/lean-sync.sh`, which compares digests, was run and reports the three series stale.
- **RI-4's rows.** That ADR-0045 has no row for `floor/proposed/build.py` is a word search for its name and for
  "generator". Whether pinning the built stages by digest answers the same need was not weighed.
- **The pilots.** What the skill of 2026.12.17 says of Aeneas, Verus and behaviour replay is quoted as the skill's.
  Their results are not in the tree as evidence, and none of those tools has a row.
- **The outside papers.** The PGo and TraceLink papers were read in the passages a word search found, and not whole.
  Lamport and Merz was read in its abstract, §1 and the start of §5.1. The knowledge-base page, the Modular PlusCal
  pages, the abstracts of Erla+ and TLA-Verus, and the page on the C++ experiment are as a fetch agent reported them.
  The agent that audited the draft opened six of those pages again and found each quotation there.
- **The audit.** The twenty statements it reported were each checked by the drafter. The statements it reported as
  holding were not checked a second time, and it did not check §9's account of the session's answer.
- **"No generator was found"** is what two web searches returned, read as summaries. It is not a survey.
- **The survey's outside facts**, of 2026.11.04, were not reopened.
- **Go and Erlang.** The reply names them as targets. The reference is Rust, and nothing here weighs the others.
- **The size of a generator** was not estimated beyond one published figure for one compiler.
- **Records** were read in the clauses cited and not whole. ADR-0057 is Proposed, and ADR-0046 A4 is pending.

## Sources

**In the tree, at `3c4ef9d`.**

- `spec/Mechanism.tla`, `spec/ConfinementRefinement.tla`, `spec/Paxos.tla`, `spec/PaxosTrace.tla`, `spec/README.md`,
  `spec/proof-scan.sh` (its header), `spec/theorem-premise-binding.md`
- `spec/Mechanism-trace-results-2026.12.09.txt`, `spec/Paxos-trace-results-2026.11.14.txt`
- `spec/NormFoldNorms_proof.tla`, `spec/Coupling_live_proof.tla`, `spec/Emergency_live_proof.tla`, and their
  results: `spec/NormFoldNorms-proof-results-2026.12.15.txt`, `spec/Coupling_live-proof-results-2026.10.08.txt`,
  `spec/Emergency_live-proof-results-2026.10.07.txt`
- `spec/specification-graph.json` (its four generated edges), `floor/proposed/build.py` (its length),
  `tools/lean-sync.sh` (run)
- `mechanism/crates/topak-core/src/state.rs`, `mechanism/crates/topak-core/src/types.rs`,
  `mechanism/crates/topak-core/tests/mutations.rs`, `mechanism/crates/topak-paxos/src/replica.rs`,
  `mechanism/crates/topak-paxos/tests/sim.rs`, `mechanism/crates/topak-node/src/lib.rs`,
  `mechanism/lean/Topak/SeatsModel.lean`, `mechanism/lean/README.md`, `mechanism/GAPS-AND-ASSUMPTIONS.md`
- ADR-0033 (§7's addenda, A16 and A23 among them; History; Open obligations), ADR-0045 (§2, §5, Annex A and B),
  ADR-0046 (§1; A4, pending), ADR-0053 (§5; finding 7), ADR-0057 (Proposed: §3 to §5, §10, §11, §13, finding 4)
- `derived/topak-refinement-verification-options-2026.11.04.md`
- The skill `checking-code-against-tla-specs` under `skills/`: its `SKILL.md` and `references/this-repository.md`
- `findings/ledger.tsv`: FL-0822, FL-0993
- `.github/workflows/results.yml`

**Outside, opened on 2026.12.31.**

- The TLA+ editor extension's knowledge base, "TLA+ Spec Refinement":
  https://github.com/tlaplus/vscode-tlaplus/blob/master/resources/knowledgebase/tla-refinement.md (through a fetch
  agent, from the raw file)
- Leslie Lamport and Stephan Merz, "Auxiliary Variables in TLA+", 27 May 2017, 71 pages:
  https://lamport.azurewebsites.net/pubs/auxiliary.pdf, also arXiv:1703.05121 (from a PDF the fetch saved, sha256
  `3d0356d1f37c19aa`, not held in the tree)
- The Modular PlusCal page and PGo's home page and repository: https://distcompiler.github.io/mpcal/,
  https://distcompiler.github.io/, https://github.com/DistCompiler/pgo (through a fetch agent)
- Finn Hackett, Shayan Hosseini, Renato Costa, Matthew Do and Ivan Beschastnikh, "Compiling Distributed System
  Models with PGo", ASPLOS 2023: https://www.cs.ubc.ca/~bestchai/papers/asplos23-pgo.pdf (from the PDF, sha256
  `62ee2b0aa3da1fc1`, not held in the tree)
- Finn Hackett and Ivan Beschastnikh, "TraceLinking Implementations with Their Verified Designs", Proc. ACM Program.
  Lang. 9, OOPSLA2, Article 350, October 2025: https://www.cs.ubc.ca/~bestchai/papers/oopsla25-trace-link.pdf (from
  the PDF, sha256 `c987b8580c6056e6`, not held in the tree)
- Marian Hristov and Annette Bieniusa, "Erla+: Translating TLA+ Models into Executable Actor-Based Implementations",
  Erlang Workshop 2024:
  https://icfp24.sigplan.org/details/erlang-2024/3/Erla-Translating-TLA-Models-into-Executable-Actor-Based-Implementations
  (its abstract, through a fetch agent)
- Kseniia Strelbytska, Balázs Szilágyi, Anna Mészáros and Ferenc Huszár, "TLA-Verus: Generating and Solving Temporal
  Proof Obligations with LLM Agents", arXiv:2610.14923 (its abstract, through a fetch agent)
- William Schultz, "Bespoke Verified Compilation with Claude", 18 January 2026:
  https://will62794.github.io/staging/bespoke-compilation.html (through a fetch agent)

**The outside reply:** Appendix A, as the custodian pasted it on 2026.12.31.

---

## Appendix A. The outside model's reply, as received

What follows is the text the custodian pasted under the first prompt. It is kept verbatim and is not this document's
statement. §1 summarizes it and §2 says what of it was checked. Its lines are not wrapped. The paste came inside a
four-backtick fence and ended with three backticks after its last sentence, which are kept.

````markdown
**Yes—that would be my preferred architecture.** Instead of introducing a separate semantic language, make the IR **a constrained, implementation-oriented TLA+ refinement of the base specification**, with a compiler-enforced profile and sidecar metadata.

That gives you two distinct contracts:

1. **The refined specification implements the base specification.**
2. **Generated code implements the refined specification.**

TLA+ already provides the foundation for the first contract through refinement mappings and stuttering; your compiler and runtime would need to establish the second. ([github.com](https://github.com/tlaplus/vscode-tlaplus/blob/master/resources/knowledgebase/tla-refinement.md))

The architecture below is a proposal, not an existing standard.

## 1. What the architecture becomes

```text
Base TLA+ specification
  Requirements, abstract behavior, validation properties
                 │
       Refinement + implementation decisions
                 ▼
Executable-profile TLA+ specification
  Concrete state, shallow actions, explicit effects,
  constructive choices, scheduling contracts
                 │
       Profile validation + code generation
                 ▼
Rust / Go / Erlang implementation
  Generated core + contracted runtime adapters
```

Alongside all three layers:

```text
Pinned provenance · mutation expectations · reachability goals
Premise graph · proofs · model checks · trace replay
```

**The refined TLA+ text is the semantic IR.** A compiler will still need an internal AST or lower-level representation, but that becomes an implementation detail rather than another manually maintained specification.

## 2. “Opinionated” must mean mechanically enforced

I would define an **Executable TLA+ Profile** with restrictions such as these:

| Area | Proposed restriction | Benefit |
|---|---|---|
| State | Explicit, closed state schema | Predictable layouts and serialization |
| Types | Logical types, refinements, concrete representations | No implicit mathematical-to-machine conversion |
| Actions | Guard plus explicit simultaneous updates and frame conditions | Direct execution semantics |
| Choices | Finite enumerable choices or annotated constructive resolvers | No unresolved relational search |
| Expressions | Pure, terminating executable subset | Predictable evaluation |
| `CASE` | Exclusive guards, or explicitly preserved choice | No accidental priority semantics |
| Ownership | One declared owner per mutable state component | Controlled concurrency |
| Atomicity | Declared transition commit boundary | No implicit splitting across suspension |
| Effects | Explicit intents and completion/failure events | Visible runtime boundary |
| Environment | Separate network, storage, clock, and failure actions | Prevents generating environment behavior as application logic |
| Ghost state | Explicitly classified and removable only under obligations | Keeps validation instrumentation separate |
| Scheduling | Declared selection policy and progress obligations | Makes implementation choices reviewable |
| Mutations | Named variants, excluded from production by construction | Preserves discrimination testing without shipping fault switches |

The key rule would be:

> **If a construct has no executable interpretation under the profile, compilation fails.**

The sidecar should identify decisions and obligations, not provide an unchecked escape hatch for arbitrary code.

## 3. Refinement is the semantic acceptance test

Suppose the refined module has concrete state `c`, and the base module has abstract state `a`. Define a mapping:

```text
a = Abstract(c)
```

The central obligation is schematically:

```text
RefinedSpec ⇒ BaseSpec under Abstract
```

For a straightforward safety argument, I would require:

- Refined initialization maps to valid base initialization.
- Every refined transition maps to a permitted base transition or abstract stuttering.
- Representation invariants hold.

If the base specification includes liveness, those step obligations are not sufficient: the refined scheduling and environment assumptions must also support its temporal requirements. Stuttering supports extra implementation steps, but cannot justify indefinite inactivity when progress is required. ([github.com](https://github.com/tlaplus/vscode-tlaplus/blob/master/resources/knowledgebase/tla-refinement.md))

### This permits substantial implementation choices

Your refinement can choose:

- A concrete queue representation.
- A deterministic selection policy.
- An actor-owned state machine.
- A persistence protocol.
- Smaller internal steps.
- Additional bookkeeping.

But each choice needs justification against the **complete claimed specification**, not just against individual action guards.

History or other auxiliary variables may help establish the correspondence. Such variables can support refinement arguments without changing the represented implementation behavior, provided their introduction is justified. ([lamport.azurewebsites.net](https://lamport.azurewebsites.net/pubs/auxiliary.pdf))

## 4. The important catch: refinement does not preserve every possibility

This matters particularly for TOPAK’s reachability witnesses.

**Refinement permits fewer behaviors.** Consequently, an event reachable in the base specification need not remain reachable in the implementation-oriented refinement. That follows from refinement’s behavior-inclusion interpretation. ([github.com](https://github.com/tlaplus/vscode-tlaplus/blob/master/resources/knowledgebase/tla-refinement.md))

For your architecture, I would distinguish:

| Requirement | Acceptance condition |
|---|---|
| Base safety property | Established through refinement and its premises |
| Base liveness property | Established through temporal refinement obligations |
| Required capability | Explicitly shown reachable in the refinement |
| Optional base behavior | May be removed by implementation choices |
| Mutation discrimination | Rechecked at the refined layer |
| Runtime behavior | Connected to the refinement through compiler/runtime evidence |

Thus:

> **A refinement proof says “the implementation does nothing forbidden.” A reachability obligation additionally says “it can do the required things.”**

Your TOPAK-style `Never…` witnesses are valuable precisely because they supply this additional capability check.

## 5. Mutations should have their own correspondence

Based on the excerpt you supplied, I would retain TOPAK’s mutation identities across layers, but **not assume the mutants refine the unmutated base**. A mutant is deliberately intended to violate something.

For each mapped mutation:

```text
Base baseline       ← refinement ←       Refined baseline
Base mutation M     ← correspondence ←   Refined mutation M
                                              │
                                       Generated mutant M
```

The second relationship should be classified explicitly:

- Refinement of the **mutated** base, where appropriate.
- Trace correspondence at stated configurations.
- A mapped fault with specified violation expectations.
- Unmapped or unsupported.

Also recheck the properties designated as retained under each mutation.

A strongly opinionated refinement might make a base mutation unreachable or structurally impossible. That can be a useful design improvement, but it should be recorded as **fault prevention**, not reported as a successful mutation kill.

## 6. Refinement assumptions cannot silently become deployment assumptions

I would require every added premise to have an implementation disposition:

| Added premise | Required disposition |
|---|---|
| Integer bound | Proved invariant, checked limit, or explicit deployment restriction |
| Reliable delivery | Implemented protocol or declared environmental dependency |
| Fair scheduling | Runtime policy and corresponding progress argument |
| Durable storage | Contracted adapter and crash/recovery model |
| Honest participant | Explicit trust assumption |
| Finite model-checking bound | Evidence scope only, unless separately adopted as a production limit |

Otherwise, it is too easy to prove:

```text
StrongAssumptions /\ RefinedSpec ⇒ BaseSpec
```

while leaving the running system unable to satisfy `StrongAssumptions`.

For environment-sensitive systems, separating algorithm and implementation-dependent resources has a concrete precedent in MPCal/PGo. Your proposal differs by making the implementation-oriented artifact itself a constrained TLA+ refinement. ([distcompiler.github.io](https://distcompiler.github.io/mpcal/))

## 7. What this changes about Rust and Go generation

Under this design, I would make the backend intentionally unambitious:

- Translate already-resolved expressions.
- Implement already-declared transition boundaries.
- Use already-selected representations.
- Bind explicit effect interfaces.
- Emit trace identifiers and optional validation monitors.
- Reject unsupported profile features.

**The backend should not invent the algorithm, scheduler, or persistence semantics.** Those decisions belong in the refined specification and its reviewed metadata.

The remaining assurance boundary is still real:

```text
Runtime executions
       ↓ code-to-model correspondence
Refined TLA+ behaviors
       ↓ refinement
Base TLA+ behaviors
```

A proved second arrow does not prove the first. I would address the first through a small, precisely specified backend, runtime contracts, translation validation where feasible, and TOPAK-style replay and mutation evidence.

## Bottom line

**A constrained TLA+ refinement is a stronger design than a separately maintained semantic IR for this use case.** It keeps implementation decisions, validation properties, and refinement obligations in one formal framework.

The decisive requirements are:

1. **Mechanically enforce the executable profile.**
2. **Prove or clearly scope the refinement claim.**
3. **Preserve required capabilities separately from behavior inclusion.**
4. **Map mutations explicitly across layers.**
5. **Keep the compiler/runtime connection as a separate assurance obligation.**

That turns the problem from “compile arbitrary TLA+” into **“compile a deliberately executable refinement whose relationship to the requirements is explicit.”**```
````
