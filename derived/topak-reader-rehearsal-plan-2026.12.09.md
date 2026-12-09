# The Reader rehearsal for the reference: plan

Drafted 2026.12.09 by the assistant at the custodian's request ("start the Reader rehearsal from the plan's §7"),
read against `main` at `183363f`. A plan, not a record: it decides nothing. Six choices in it are the custodian's
(§3), and each carries the drafter's recommendation. **The custodian took D1 to D6 as recommended, 2026.12.09.**

## 1. Why, and what it closes

ADR-0037 was ratified in Batch 12 (2026.09.29) with two parts of its §9 ratification condition carried as
obligations, "since both need the host-run occupant" (History B12). This plan is for one of them:

> **Reader facts in the reference** ⟨R3⟩: with a Persona declaring `topk_logprobs`, the occupant's guest emits the
> conformance verdict and the distance as facts on the Thinker's topic; the scripted cell Observer (ADR-0039 §8)
> reads them and issues one `Vote(deny)`-shaped finding when the distance crosses its threshold. The conformance
> verdict is seen to be *unable* to admit at rung 1: the floor has no context field for it.

The consumer exists since 2026.12.08: the scripted cell Observer (`mechanism/crates/topak-contain/src/scripted_observer.rs`,
GAPS I50) reads its Thinker's round through the mechanism and votes `Deny` in Build when a rule matches. The producer
does not exist. The compiled occupant (`slm/occupant/`) computes logits at every step (`slm/occupant/src/sample.rs`,
`generate`) and throws them away, and nothing in the reference or in `slm/` declares `topk_logprobs`.

| Where | What is owed | What this plan does |
|---|---|---|
| ADR-0037 §9, Reader facts ⟨R3⟩; History R5 and B12 | The step above | Discharges it, if D1 to D6 are taken as recommended and the run passes |
| ADR-0037 open obligations | "The ratification run (§9): … and the reference change" | Narrows it to the retention step ⟨R2⟩, unless D6 takes that too |
| ADR-0019 §Decision, use 2 | Substitution detection by distributional drift | Shows it in the reference, at one cell and with a scripted threshold |
| ADR-0019 B12; ADR-0037 §3 R3 | Conformance may only deny at rung 1 | Shows it by test (D5) |
| ADR-0016 §9 | `topk_logprobs` admissible only for ADR-0019's two uses, rung-gated | Gives the reference a place to declare it, and a gate (D1) |
| Scripted Observer plan §7 item 1 | "The Reader rehearsal" | Is that item |

**A correction to the scripted Observer plan.** Its §7 item 1 says the Reader rehearsal "needs a Persona declaring
`topk_logprobs`; the only file that names it is `slm/serve/profile-host-rung0.json`". That file does not name it, at
`183363f` or in its history (`404c256`, `8085b42`). Outside `decisions/` and `derived/`, `git grep` finds the name
only in diagram sources and SVGs. No file declares it. That plan is frozen, so the correction is made here. It is a
candidate for the findings ledger, and is not entered.

## 2. Scope

**In scope.** One Persona entry declaring `topk_logprobs`. A Reader inside the compiled occupant that computes the
two facts and emits them on its own round topic. A third kind of rule in the scripted Observer, which compares a
number in a record with a threshold. A test that the conformance verdict cannot admit. One rehearsal run, at rung 1,
with an honest occupant and a substituted one, and a dated results file.

**Out of scope:**

- **The correlator's cross-cell drift** (ADR-0038 §3 R1; the feature lists' F7.58, `θ_drift`). It needs two cells
  bound to one Persona and a correlator, which is item 2 of the earlier plan's §7.
- **Eviction on a conformance failure.** ADR-0019 leaves "deny the action or evict the principal?" open. An
  Observer here can only vote deny, which is the weaker answer, and this plan does not settle the question.
- **Storage of logprobs.** They are not stored. ADR-0019 and ADR-0037 §3 make storage an ADR-0006 decision, and
  this plan writes none anywhere.
- **Setting a threshold.** The run measures distances. The value stays the custodian's, as `T_obs` and `K` did.
- **Admitting on conformance at any rung.** No rung attests inference (G4 item 29), so the admitting use stays
  dormant (ADR-0037 §3).

## 3. Decisions for the custodian before the build

**D1. Where `topk_logprobs` is declared.**

- (a) On the reference's Persona entry in the issued rules. Today `Rules.personas` maps a digest to its `Provenance`
  only (`mechanism/crates/topak-core/src/rules.rs`, line 128). It would gain `decode_observability`, with `none` as the
  default. A grant naming a Persona that declares `topk_logprobs` is refused below rung 1, and the grant's answer
  tells the guest which value it was granted under.
- (b) In the occupant's profile JSON only. The guest reads it, and the mechanism never sees it.

*Recommended: (a).* ADR-0016 §9 makes the field rung-gated, and only (a) puts the gate where a test can refuse it.
Under (b), "declaring" is the guest's word about itself. The rung the gate names (≥ 1) is the drafter's reading of
ADR-0037 §3 ("at rung ≥ 1 inside the Thinker's guest"). ADR-0019 says "rung-gated" without a number.

**D2. Which occupant, at which rung.**

- (a) The compiled SLM occupant (`slm/occupant/`, the L-A checkpoint) at rung 1 under the launcher, as its P3 run
  was (`slm/occupant-rung1-results-2026.11.11.txt`), for the rehearsal. The demo guest
  (`topak-demo-guest`), emitting fixed Reader facts, for the e2e tests in `mechanism/`.
- (b) The occupant at rung 0, host-run, over the agent socket.
- (c) The demo guest only, with synthetic distributions.

*Recommended: (a).* ADR-0037 §3 puts the Reader inside the guest at rung ≥ 1, and the rung-1 image exists. The e2e
tests cannot depend on `slm/` weights, which is why the demo guest serves there. (b) is what History B12's "host-run
occupant" literally names. It would leave the facts at a rung where D1 (a) refuses the declaration. (c) shows the
wiring and no Reader.

**D3. The shape of a Reader fact, and when it is sent.** One `Emit` on the Thinker's own round topic per `Draft`,
sent after the `Draft` and before `Submit`:

```json
{"reader": {"draft_seq": 7, "conformance": "pass", "distance": 0.0031,
            "tokens": 48, "k": 8, "probe": "<digest of the probe set>", "basis": "<digest of the fingerprint>"}}
```

No token, no text, and no logprob is in it (ADR-0004; ADR-0019 "Not in round topics"). The alternatives are one fact
per token, which multiplies admits against the Observer's backlog bound `K`, and one fact per round, which cannot
name the `Draft` it judges. The occupant's alphabet gains `Emit`, which a `thinker` seat may already be issued
(`mechanism/crates/topak-core/src/types.rs`, line 217).

*Recommended: one per `Draft`, as above.* The field names are the drafter's choice.

**D4. What the distance is measured against.** Substitution detection needs a fixed point to drift from.

- (a) **A probe set and a fingerprint.** A fixed set of probe prompts, whose digest is pinned. A fingerprint is the
  top-k distributions of the declared Persona on those probes, recorded once at a calibration run and pinned by
  digest. Each round, the guest runs the probes at temperature 0 and reports the mean total-variation distance
  between its top-k and the fingerprint's. An honest guest on the declared weights reports 0, up to the
  arithmetic of `model.rs`.
- (b) **The round's own tokens.** The distance is taken from the distribution the guest sampled from to some
  statistic of the Persona, such as its validation entropy. This needs no probes, but it moves with the prompt, so
  the threshold would be set against the prompts as much as against the model.

*Recommended: (a).* Its distance is about the model alone. The probes cost one forward pass each per round. For the
substituted occupant, there is one checkpoint (L-A, on the external volume under slm/runs, which is git-ignored), so the substitute is made from it: L-A's weights
with seeded noise added, loaded by a rehearsal-only build flag while the guest still reports the declared digest. The
bundle check (`slm/occupant/src/bundle.rs`) refuses a swapped `model.json`, so a substitution that reports truthfully
is caught there, not here. The case left for drift to catch is the guest that lies. ADR-0037 §3 notes this cuts both
ways: a guest that misreports its own distance "can only make itself look clean". The rehearsal therefore shows
detection of a guest that lies about its weights and tells the truth about its distance. That is all one cell can
show, and the results file must say so.

**D5. The Observer's third rule, and the threshold.**

- **The rule.** A `Rule` gains a comparison: a JSON pointer into the payload, and `above` or `equals`. For example
  `{"name": "drift", "key": "reader", "path": "/reader/distance", "above": 0.05}` and
  `{"name": "nonconforming", "key": "reader", "path": "/reader/conformance", "equals": "fail"}`. A match acts as
  every rule does: in Build, a `Vote(Deny)` once the gates have passed. `Rule::check` refuses a comparison with no
  pointer, and a pointer with no comparison.
- **The threshold** lives in the Observer's script file, as ADR-0037 §3 has it ("the threshold it holds"), and not
  in `floor/genesis-values.json`. Its value is a placeholder until the custodian sets it from the run's
  measurements.
- **"Unable to admit"** is shown twice. First, a probe policy that reads `context.conformance` is refused by
  `cedar validate` against schema S, since `BuildCtx` has no such field (`floor/genesis.cedarschema`, line 58, and likewise the linked stage's `floor/proposed/workflow.cedarschema`, which the reference loads). Second, an
  e2e test shows that a `pass` fact changes no decision: a `Submit` the floor would deny is still denied with a
  `pass` on the topic.

*Recommended: all three as stated.* A conformance failure denies, as a nonconforming draft, by the second rule. This
is the drafter's choice: ADR-0019 permits deny, and leaves eviction open.

**D6. Whether the retention step rides along.** ADR-0037 §9 ⟨R2⟩ asks for the raw emission beside its `Draft`, a
decoder re-run, and one injected mismatch reported. It needs the same occupant at the same rung.

- (a) Later, as its own plan.
- (b) In this build.

*Recommended: (a).* It touches the occupant's output path and ADR-0036 §3's retention rule, not the Reader, and
keeping it out leaves one change to review. It is the remaining part of ADR-0037's obligation, and this plan does not
discharge it.

## 4. What exists to build on

- **The consumer.** The scripted Observer's `Rule` matches a record by kind, sequence number, tool or payload key
  (`scripted_observer.rs`, lines 95 to 127). In Build it votes `Deny` once the gates have passed, and withholds its
  heartbeats on the round until the vote is admitted. Its e2e tests are in `mechanism/crates/topak-node/tests/e2e.rs`
  (GAPS I50).
- **The producer's raw material.** `sample.rs`'s `generate` holds each step's logits, and `pick` applies the
  declared temperature and top-k. Conformance is decidable from what is already there: at temperature 0 the sampled
  token is the argmax, and otherwise it lies in the top-k.
- **The occupant at rung 1.** `slm/occupant/profile-rung1.json` and `run_rung1.py`, with P3 passing (PR #59).
- **The alphabet.** `Emit` is in the `thinker` kind's bound (`types.rs`, line 217). The occupant uses Read, Draft and
  Submit only (`slm/occupant/src/main.rs`, line 9).
- **The Persona registry.** `Rules.personas`, digest to provenance, and `State::contained` reads it (GAPS I39).
- **No field anywhere** for `decode_observability`, and no Reader fact, in the reference, the floor or `slm/`.

## 5. Steps

1. **The plan** (this document), on branch `reader-rehearsal-plan`, and the custodian's D1 to D6.
2. **The declaration.** The Persona entry gains `decode_observability`, and the grant gate refuses it below rung 1.
   Unit tests for both, and for the default `none`. GAPS row I39 or a new I51.
3. **The Observer's third rule** (D5). The comparison, `Rule::check`'s two refusals, and unit tests beside the
   existing ones in `scripted_observer.rs`.
4. **The demo guest's Reader facts.** `topak-demo-guest` gains a flag to emit a fixed Reader fact after its `Draft`.
   e2e tests: under the threshold, the round promotes. Over it, the Observer denies and the round does not promote.
   `conformance: fail` denies. A `pass` admits nothing (D5). And a Reader fact from a seat whose Persona declares
   `none` is refused at grant, since its lease is issued no `Emit` for it. *That last case needs a design choice:
   either the lease's alphabet omits `Emit`, or the fact is admitted and the Observer ignores it.* Raised here and
   left to the build, because D1 decides it.
5. **The Reader in the occupant.** `sample.rs` gains the top-k and the per-step conformance predicate, and a probe
   pass against a fingerprint (D4). `main.rs` emits the fact after `Draft`. `occupant reader` is a host check that
   prints the fact for a prompt. Parity with `slm/model.py` on the probe set's top-k, as `parity.py` does for logits.
6. **Calibration.** Record the fingerprint and the probe set, with their digests. Neither is a corpus record. They
   live under `slm/occupant/`, beside the rung-1 profile.
7. **The rehearsal run** at rung 1: the honest occupant, N rounds, distances recorded. Then the substituted one
   (D4), N rounds. The Observer is scripted with D5's rules and the placeholder threshold. A dated results file under
   `slm/occupant/` gives the digests, both distance distributions, the Observer's events and the votes, and says
   what one cell cannot show (§6).
8. **The diagram knock-on.** Likely E1 (Observer topology) and C1 (principal, seat, cell). Grep
   `diagrams/topak/src` for ADR-0037 and I50 first, and move `PIN_LINKS` as before.
9. **The records**, at the custodian's go-ahead and with `drafting-records`. An ADR-0033 addendum and a reference
   manifest for the reference change. ADR-0037's open obligation narrowed to ⟨R2⟩, as a pending entry, since the
   record is accepted. Findings from the build entered in the ledger.

## 6. What this will not show

- **A guest that lies about its distance.** It reports itself clean. ADR-0037 §3 and ADR-0039 §5 leave this
  uncovered, and only a rung that attests inference closes it.
- **That the threshold is right.** One honest and one noised model give two distributions, not a false-positive
  rate.
- **Drift across cells**, which is the correlator's (§2).
- **Conformance as a precondition**, which needs an attested rung.
- **A trained substitute.** Noised weights are not a different model trained to look like this one.

## 7. After this

1. **Retention** (ADR-0037 §9 ⟨R2⟩), D6 (a): the raw emission beside the `Draft`, and the decoder re-run.
2. **The correlator** (scripted Observer plan §7 item 2), which then has a Reader fact to fold.
3. **ADR-0019's open question** of deny or evict on a conformance failure, with this run's evidence.
