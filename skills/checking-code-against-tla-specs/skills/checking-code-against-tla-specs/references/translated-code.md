# Proofs about the code itself

## Contents

- Hand transcription
- Aeneas: Rust to Lean
- What Aeneas could not translate
- Verus: contracts on the Rust itself
- Verus: what to expect
- Verus: checking the solver
- From a function to the module

## Hand transcription

A person, or Claude, writes the function again in Lean and proves things about that. `writing-lean-encodings-and-proofs`
covers how to write it. What belongs here is the link to the code, which no proof covers:

1. **Keep it readable side by side**: the source in the comment, and the checks in the same order.
2. **Pin the source by digest**, so that a change to the code marks the transcription stale.
3. **Test the link.** Run the real function against the same rule: over every input where the types are small enough,
   otherwise one change to each field and the values on both sides of every comparison. This is a test, and it is called one.
4. **Control both halves.** Breaking the Lean copy must break the proof. Breaking the code must fail the test in step 3, or
   the link is only as good as the reading.

If the function is later translated by a tool, prove the translation equal to the transcription. The theorems already
proved then carry over, and the reading is no longer trusted. The Aeneas pilot did this for two files.

## Aeneas: Rust to Lean

Charon turns Rust into an intermediate form (LLBC), and Aeneas turns that into Lean definitions. You then prove things
about the Lean. It suits pure decision functions over simple data.

1. **Pin the set.** One Aeneas release fixes a Charon version, a nightly Rust and a Lean version. Install them beside
   the project's own toolchains, and change no defaults. If the project pins another Lean, its proofs have to be
   rebuilt under Aeneas's, and a pass there says nothing about the project's own results.
2. **Start from named functions**, guarded. The impl block has no name, so it is written `_`:

   ```sh
   charon cargo --preset=aeneas --start-from 'crate::lease::_::check_renewal' --dest-file out.llbc
   aeneas -backend lean -namespace gen -dest gen -split-files -no-progress-bar out.llbc
   ```

   Touch the crate root first, or cargo may decide that there is nothing to do.
3. **Read the externals.** Anything that Aeneas has no model for becomes an axiom in a template file. Each one is a
   premise. Give it a definition where you can, and list it either way. Search for `axiom` in the output.
4. **State the target** as a definition that a person can compare with the module, then prove the generated function
   equal to it. Put the type mapping at the top of the file, marked for review: `Vec` to a list, `U64` to its value.
5. **State that it returns.** Generated functions can fail, which covers panics and overflow. `f x = ok y` says both
   that it does not panic and what it gives. A theorem that assumes success has assumed away the panics.
6. **Print the axioms** of every theorem, refuse `sorryAx`, and replay the proofs through the kernel with the project's
   usual checker.
7. **Control:** change the Rust and run the whole pipeline. In the pilot, a fail-open error path, a weakened comparison
   and a negated guard each broke exactly the theorems they should have.

Still trusted: Charon, Aeneas, the compiler's lowering to MIR, the library models, and everything below the Rust.

## What Aeneas could not translate

Seen with the 2026.12.17 nightly (Charon 0.1.343) on one real crate. The tools move quickly, so try again before
relying on this table.

| Obstacle | What to try |
|---|---|
| Functions using iterators: a crash on a method signature of the standard `Iterator` trait | Not known. Rewriting the function's own iterator chains may not help, because the crash is in the trait |
| Borrows captured in an iterator closure | Perhaps a loop; not tried |
| A recursive function that passes itself to `map` | Mark it opaque, and list it |
| Early return from inside a loop | A small rewrite |
| `dyn Fn` parameters | Generics, or an enum of the cases |
| Some lifetime constraints | Not known |
| `BTreeMap` and `BTreeSet` | They become axioms. Models must be written and reviewed |
| Building `serde_json::Value` | Separate computing the facts from encoding them |
| serde's derived `Deserialize` | Output roughly doubles with each field (12 fields: 264 MB). `--no-code-duplication` avoided it in Charon, which warns that Aeneas may not accept that form |

Aeneas can stop at the first crash, so a short error list is not a short distance to success. To find what causes an
error, hide one item at a time and count the errors again.

When a function will not translate, the honest choices are: prove something smaller, refactor the real code and land it,
write models for the library types, or use traces. Choose with the user, because a refactor changes their code.

## Verus: contracts on the Rust itself

Verus proves contracts on code written in its own extension of Rust, using an SMT solver. In the pilot it accepted real
decision functions with only serde's derives removed, and it carried a cut-down state machine all the way to the module.

1. **Start with the code and no contracts.** What Verus rejects is the porting work. What it cannot prove, such as an
   `unreachable!`, is the first contract to write.
2. **Write the module in the same file**: the state, `Init`, one relation for each action, `Next`, the invariant, and proofs
   that `Init` gives it and `Next` keeps it. Where the code does less or more than the module's action, write the
   difference into the relation and report it. Do not adjust it silently.
3. **Write the mapping as a spec function** from the code's state to the module's. A history variable becomes a `Ghost`
   field, which is erased when compiled.
4. **Give each operation one contract with two halves**: accepted means this module action happened, refused means nothing
   changed. An operation that covers two module actions names the state between them.
5. **Keep the code's own order and text.** Mark each change `CHANGED` with its reason and each omission `CUT`. Before
   changing a line, try the original: one rewrite in the pilot turned out to be unnecessary.

**If it is a copy, the result is about the copy.** Prefer verifying the source that ships. Otherwise connect the two with a
replay or a differential test, and call that a test. Say which omitted checks only refuse, and whether that was proved or
read. Search the source for every other place that writes the mapped state, and list those that the slice leaves out.

**Controls:**

- Remove each guard in turn. The failure should be in that function alone.
- Break the code and the specification together. The invariant proof should then fail.
- Put `assert(false)` at the end of each function. If it verifies, the assumptions or the preconditions contradict each other.
- Make the operation refuse everything. That verifies, so say that the claim is safety only.

**List every escape**: `assume`, `admit`, `external_body`, `assume_specification`. `--no-cheating` finds those in your file.
Verus's own descriptions of the standard library are also trusted, and it does not report them.

## Verus: what to expect

Seen with 0.2026.12.13. It changes often, so try again before relying on this table.

| Obstacle | What worked |
|---|---|
| `BTreeMap` and `BTreeSet` specifications say nothing | The key type's order must be known, and `btree_map_inv` or `btree_set_inv` must be in the invariant and preconditions |
| No order for `String` | One `external_body` lemma that assumes it. List it. Put it in its own submodule, or using it module-wide is reported as a cycle |
| Derived `Ord` and `PartialEq` mean nothing | Implement `PartialEqSpecImpl`, `PartialOrdSpecImpl` and `OrdSpecImpl`. Verus checks them against the derived code |
| A lemma about a type's order causes a cycle | Put `broadcast use` inside the functions that need it, not at module level |
| `filter_map` is not supported | One `find` with the lookup inside it |
| Closures passed to `find` or `map` | Give the closure an `ensures` |
| "`find` returned nothing" is not linked to the map | Name the iterator, keep its `remaining()` as a ghost, and show that each map value is among the items |
| An assertion fails without saying why | Assert its parts one at a time in a scratch copy |

Checking took about a second, so run it after every edit.

## Verus: checking the solver

By default the solver is trusted. If the project requires checked proofs, read its rule first. This worked in the pilot for
all 50 queries:

1. Write the queries with `-V cvc5-smtlib --log smt --log-dir <dir>`.
2. Split them: one file holds many queries between `(push)` and `(pop)`. Drop the Z3 options.
3. Run cvc5 with proofs on, and the independent checker on each proof.
4. Check that every assumption in a proof is one of the query's assertions, or the proof may be about something else.
5. **Control:** broken code must get no proof. Give it clearly more time than the correct query needed, because a timeout
   just above that shows little. A query without its goal must not be provable.

This removes the solver from what is trusted. It does not cover the translation from Rust to the queries.

## From a function to the module

A proved function covers one guard or one computation. To say that the code refines the module, all of these are needed:

1. Every initial state of the code maps to a state satisfying `Init`.
2. Every step of the code maps to a `Next` step, or leaves the mapped variables unchanged.
3. The steps really are the code's steps: nothing interleaves inside one, and a crash leaves a state that is covered.
4. For liveness, the code's scheduling gives the fairness that the module assumes. None of the routes here shows this.

Write down which of these are proved, which are tested and which are assumed. That list is the claim.
