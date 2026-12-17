---
name: checking-code-against-tla-specs
description: "Connects running code to the TLA+ module it is meant to follow, and says exactly how strong the connection is. Covers trace validation (recorded runs checked by TLC), replaying model-generated behaviours against the code (Apalache, ITF, tla-connect), proofs about translated Rust (Charon and Aeneas to Lean), Verus, and the state mapping they all share. Use whenever the user asks whether an implementation matches, conforms to, follows or refines a spec; wants to go from TLA+ to Rust or close a spec-to-code gap; wants conformance or model-based tests from a TLA+ module; has a trace mismatch to explain; asks to run Aeneas, Charon, Verus or Apalache on code; or wants to know what 'the code refines the spec' may honestly claim, even if they only say 'is the code right?' about something with a module. Not for writing, checking or proving the module itself (writing-tla-specs-and-proofs), nor for hand-written Lean models and transcriptions (writing-lean-encodings-and-proofs)."
---

# Checking Code Against TLA+ Specs

A proved module says nothing about the code until something connects them. This skill is about that connection: choosing
it, building it, showing it can fail, and claiming no more than it shows.

Two mistakes cause most of the trouble. One is calling a test a refinement. The other is trusting a check that nobody
has seen fail.

## When to Use

- Deciding how to connect an implementation to a module, or how strong an existing connection is
- Recording code runs and checking them against a module
- Generating behaviours from a module and replaying them on the code
- Translating code into a prover, or proving it in a verifier's own dialect
- Explaining a mismatch between code and model
- Wording a claim about code and a specification

## When NOT to Use

- Writing, model-checking or proving the module: `writing-tla-specs-and-proofs`
- Writing a Lean transcription or model by hand: `writing-lean-encodings-and-proofs`. Choosing that route over the others,
  and tying the transcription to the code, belong here.
- Ordinary unit tests with no module behind them

In the TOPAK repository, read [references/this-repository.md](references/this-repository.md) first. It has the paths,
the existing tooling, and which record owns each claim.

## 1. Choose the route

Ask what the user needs to be able to say, then take the cheapest route that supports it.

| Route | Direction | What a pass shows | Read |
|---|---|---|---|
| **Trace validation** | Code to spec | Every recorded step is a step the module allows | [traces.md](references/traces.md) |
| **Behaviour replay** | Spec to code | On each generated behaviour the code reached the module's state, and it refused the forbidden steps tried | [traces.md](references/traces.md) |
| **Hand transcription** | Proof, about a copy | For all inputs, a Lean copy of the function meets a stated rule. A person vouches that the copy is the code | [translated-code.md](references/translated-code.md) |
| **Translated code** | Proof | For all inputs, the function, as a tool translated it, meets a stated rule | [translated-code.md](references/translated-code.md) |
| **Verus** | Proof | For all inputs, code in Verus's dialect meets its contract. The contract can be "this is a module step" | [translated-code.md](references/translated-code.md) |

The first two are tests. They cover only the runs they were given, and they complement each other: recorded traces miss
what the test suites never do, and generated behaviours miss what the code does beyond the module.

The last three are proofs, but usually about functions. A theorem that `check_renewal` is right is not a theorem that the
system refines `Spec`. That also needs the initial states related, every code step shown to be a module step or a
stutter, and concurrency, storage and messages accounted for.

To reach the module with a proof, when the code is a state machine over standard collections, Verus is the route that has
worked. Aeneas stopped at the iterators in the same code.

For a small function that decides something, start with hand transcription if the project already has a prover and the
method. It needs no new trusted tool and shows early whether the theorem is right. Move to translated code when the copy
is too long to check by eye, or the code changes often enough that the copy will fall behind.

How well tried each route is here: trace validation and hand transcription are in regular use. Aeneas was piloted on two
small files, behaviour replay on one small module, and Verus on the same two files and a cut-down copy of that module's
code. Treat the last three as young, and correct their sections from what you find.

## 2. Write the mapping first

Every route needs the same thing: a function from the code's state to the module's variables, and from the code's
operations to the module's actions. Write it before choosing tools. It outlasts them, and it is the part a person must
review, because a wrong mapping can make a wrong program pass.

For each module variable, state which code state it is read from. For each action, state which operation it is. Then
list these separately:

- **Not modelled**: code state or operations that the mapping drops. A bug there is invisible to this check.
- **Taken on trust**: facts handed to the model instead of computed by it, such as "the signature verified".
- **Stutters**: code steps that should leave every mapped variable unchanged. Check that they do.
- **Atomicity**: module actions that take the code several steps, and where another process can get between them.

If a variable has no counterpart in the code, stop and say so. Either the module describes something the code does not
do, or the code is missing something.

## 3. Build the smallest check, then break it

Take one action or one pure function end to end before widening.

Then run controls. **A check counts only once a deliberately broken input has made it fail.** In scratch copies, never
in the working tree:

- Break the **code** once per guard that matters: remove a check, turn `>=` into `>`, make an error path succeed.
- Confirm the check fails at the place that guard governs, and that unrelated results still pass. Everything failing
  at once usually means the build broke, not that the defect was caught.
- Run the whole pipeline from the broken source. Editing a generated file tests less.
- If a control passes, the check cannot see that guard. Fix it, or record the blind spot beside the result.

A pass with no controls is worth reporting only as "ran, not yet shown able to fail".

## 4. Read a mismatch before fixing it

Establish which of the two disagrees with the intent. Do not edit either one until you know.

| What happened | What it means |
|---|---|
| The code took a step the module forbids | A refinement failure. Suspect the code first |
| The code reached a different state | A refinement failure, unless the mapping is wrong |
| The code refused a step the module allows | Not a safety failure: the module says *may*. It can break liveness, or show that a replay assumed too much |
| It differs on a field the module never mentions | The mapping is comparing too much |
| It fails just after a step the model treats as doing nothing | The model probably left out an effect |

Never loosen the module or the mapping just to make a run pass. If one of them really is wrong, change it as its own
step with its reason, then rerun the controls, because they were evidence about the old version.

A mismatch that could be a real defect is a finding. Give the user the smallest reproducing run before proposing a fix.

## 5. Run heavy tools under a guard

Translators and solvers can exhaust a machine on ordinary code. Charon, run on a whole crate, took 24 GB of memory and
48 GB of swap in eight minutes before the system killed it.

```sh
python3 scripts/guard.py 6 90 run.log -- <command> [args...]    # at most 6 GB and 90 seconds
```

Start from named functions, never a whole crate, and run one heavy job at a time. Hitting the limit is a result: record
it as "exceeds 6 GB", not as "unsupported".

## 6. Record and claim

Keep enough to rerun it: the source commit, digests of the module and the code, tool versions, the exact commands, the
controls with their outcomes, and what is not covered. Regenerate translated files twice and compare them.

Match the words to the evidence:

| Evidence | Say | Don't say |
|---|---|---|
| Traces matched | "N recorded runs of these suites agree with the module" | "the code conforms", "refines" |
| Behaviours replayed | "the code agreed on N generated behaviours, up to length L" | "verified against the spec" |
| A transcription proved | "the transcription of `f` satisfies the rule, and was read against `f` at this digest" | "`f` is proved" |
| A cut-down copy verified | "a copy of these functions, without the listed checks, refines the module" | "the code refines the module" |
| One translated function proved | "`f`, as translated, equals this definition for all inputs" | "the code is verified" |
| Every step simulated | "refines, given" and the list of what is trusted | "refines", alone |

Then name what is still trusted: the translator or the person who transcribed, the compiler, library models, the solver, the recorder, and the
mapping. "Proved" moves trust to these. It does not remove it.

## Rationalizations to Reject

| Thought | Reality |
|---|---|
| "All the traces match, so it refines the spec" | The traces are the runs somebody thought of |
| "The spec is proved, so the code is right" | That is the gap this work exists to close |
| "It passed first time, so no control is needed" | That is also what a check that compares nothing does |
| "250 generated traces agree, so the guards work" | Valid traces never ask for what a guard refuses. Try the forbidden steps |
| "I'll mark it opaque to get it through" | Fine, if the opaque item is listed as trusted. Otherwise it is a hole in the claim |
| "I'll rewrite the function so that the tool accepts it" | Then the claim is about the rewrite. Keep the patch, and test it against the original or land it |
| "It verifies with 0 errors, so it does what the module does" | Code that refuses everything verifies too. The claim is safety only |
| "One error left, so it nearly works" | A tool that stops at its first crash hides the rest |
| "The module is too strict, I'll relax it" | Perhaps, but then it is a change to the design, and the user decides it |
