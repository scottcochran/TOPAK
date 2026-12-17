# Traces, in both directions

## Contents

- Trace validation: code to spec
- Behaviour replay: spec to code
- When both run

## Trace validation: code to spec

The code records its own steps during its tests, and TLC checks that the module agrees with each one.

1. **Record inside the code**, where the state changes, behind a switch that is off by default. Each step holds the
   operation, the result, and the mapped state afterward. Record refusals too: a wrongly refused or wrongly accepted
   operation shows up there.
2. **Write the model's step as a function** of the mapped state and the operation. TLC then computes the one expected
   state, and a mismatch points at a step instead of at a failed search.
3. **Convert each trace to a module** that sets the initial state and the sequence of steps. Encode functions, sets and
   tuples explicitly, because JSON cannot tell them apart.
4. **Check equality at every step as an invariant.** The first violation is then the first step that differs. Where
   several comparisons matter (the message was receivable, the state matches, the sends match), use one invariant each,
   so that the failure names its kind.
5. **Check the module's own safety invariants on the replayed states.** They may hold in the module and fail on states
   that the code reaches.

Things that go wrong:

- **An empty or truncated trace passes.** Print the number of steps and compare it with what was recorded.
- **The exit status may say nothing.** Read the outcome of each trace, and count errors apart from mismatches. A trace that
  could not be checked is not a match.
- **A stale binary records old behaviour.** Rebuild, and tie each trace to a source digest.
- **Trusted inputs hide bugs.** A fact such as "the signature verified" is copied from the code, so the module cannot
  disagree with it. List these in the module's header.
- **The recorder computes the state it records.** If it uses the same helper as the code under test, they can be wrong
  together. Read the stored state directly.
- **Parallel TLC runs collide** in a shared temporary directory. Give each its own, with `-Djava.io.tmpdir` and
  `-metadir`.

**Control:** break the code, record again, and confirm a mismatch at the step that the missing guard governs. Breaking
the module instead shows only that TLC compares things.

## Behaviour replay: spec to code

The module generates behaviours, and a driver performs each one on the real code. Done once so far, on a small module.

1. **Type the module for Apalache in a copy**, and check that TLC still gives the same results on it, state counts and mutants
   included. Typing can need a rewrite, for instance of a record used as a function, and a rewrite can change the meaning.
2. **Name the step.** Extend the module with one variable that records the action taken and its arguments. Otherwise the
   driver has to guess the step from two states.
3. **Generate.** `apalache-mc simulate --max-run=N --output-traces` gave varied runs quickly. If the module is small enough
   for TLC to enumerate, TLC alone may do.
4. **Measure coverage** against something countable, such as every reachable pair of state and last step. For what is
   missed, state "this is never reached" as an invariant and let the checker find the trace.
5. **Drive the real entry point**, not a helper beneath it, and compare the mapped state after every step.
6. **In every state reached, also try the steps the module forbids there**, each on a copy of the state. The code must
   refuse them all. Take the list from the checker's own enumeration, so that it isn't your reading of the guards.
7. **Write the driver by hand.** It is mostly the mapping. `tla-connect` 0.0.4 gave the same verdicts on the same traces but
   saved no code, and step 6 still had to be written. Don't use its trace generator as it stands: its default mode returned
   one trace, twice, when asked for 50. Generate with Apalache directly.
8. **Count the distinct traces replayed**, and fail if there are none. A generator can quietly give you one.

**Step 6 is most of the test.** A valid behaviour never asks for what a guard refuses, so it can't notice that the guard is
gone. With one check removed at a time from the code, 250 valid traces caught one defect in seven. The forbidden steps
caught the other six. Replaying a module mutant's counterexample on the unbroken code is worth doing, but it tests only the
guard which that mutant removes.

**Control:** remove each guard from the code, one at a time, and expect each to be caught. One that gets through usually
shows a forbidden step that the driver never tries. Force a rebuild when switching between copies, because Cargo can keep
the previous build.

**When the steps don't line up.** One code step may do several module steps. A vote that also ends the voter's round is the
module's `Act` followed by `EndRound`. That is sound if each is allowed in turn, but it belongs in the mapping, and it rules
out a claim of step-for-step refinement. Constrain the generator so that the pair always comes together, and keep the
unconstrained run as the evidence that this is the only difference.

Generated behaviours are bounded in length and in constants. Give both with the result.

## When both run

Report them separately. Recorded traces reach states that the bounded model does not, such as real identifiers and long
runs. Generated ones reach orderings that nobody wrote a test for. Agreement in both directions is stronger evidence,
and still a test.
