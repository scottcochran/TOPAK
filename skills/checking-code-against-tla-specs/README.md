# checking-code-against-tla-specs

Connecting running code to the TLA+ module it is meant to follow, and saying how strong the connection is.

## What it does

Guides Claude through:

1. **Choosing a route**: trace validation, replay of generated behaviours, a hand transcription in Lean,
   proofs about translated code, or Verus.
2. **Writing the state mapping first**, with what it drops and what it takes on trust.
3. **Building the smallest check, then breaking it.** A check counts only once a broken input has made it fail.
4. **Reading a mismatch** before changing the code or the module.
5. **Running heavy tools under a guard**, starting from named functions.
6. **Claiming no more than the evidence shows.**

## Contents

All paths are relative to `skills/checking-code-against-tla-specs/`:

- `SKILL.md`: the workflow, the wording of claims, rationalizations to reject
- `references/traces.md`: recorded traces and generated behaviours
- `references/translated-code.md`: hand transcription, Aeneas, what it could not translate, Verus, and from a function to the module
- `references/this-repository.md`: where these things are in TOPAK; the only TOPAK-specific file
- `scripts/guard.py`: runs a command under a memory and time limit

## Where the rules come from

Trace validation comes from TOPAK's `spec/Mechanism.tla` and `spec/PaxosTrace.tla`. The Aeneas section comes from one
pilot on `topak-core`, 2026.12.17. Behaviour replay and Verus come from two more the same day, both on `Seats.tla`.

Companions: `writing-tla-specs-and-proofs` for the module, `writing-lean-encodings-and-proofs` for hand-written Lean.

## Status

A draft.
