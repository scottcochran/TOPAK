# Reading chess-ace against TOPAK: the safety habits are shared, and what chess-ace adds is that it never stalls

> How could chess-ace's policy, bot, and agent design inform TOPAK's design? Temporal safety constraints, liveness,
> etc ..

> write this up as a derived doc in TOPAK

(The custodian's prompts of 2026.12.27, in order. The second came after the first had been answered in the session.)

**2026.12.27** · derived · an answer, not a record · prepared by Claude at the custodian's request · basis: the tree
at `5f7fc2b` (branch `claude/keen-newton-t12lvr`, level with `main`) and the chess-ace repository at `04ab202` ·
**read in chess-ace**: its README, ADR 3, ADR 5, ADR 19 and ADR 24, the Rego packages for the bot, chat, one panel
agent and the shared library, the policy guard and the bot's graph · **read here**: the Theory of Operation §1, §2.2,
§2.9, §2.11, §5.1, §5.4, §5.5 and §5.7, the liveness plan of 2026.10.07, ADR-0054 §8 and §9, the bundle tier's two
entry modules, and FL-1021 · one thing was **run**: the bundle policy on three requests, with the OPA binary
`tools/OPA-PIN` names (§4) · no source file was changed

Nothing here is ratified, and this document proposes no decision text. §4 states one finding, CA-1. §6 suggests four
entries and makes none. §7 says what was not checked.

---

## 0. Verdict

1. **The two repositories have the same safety habits.** Deny by default, facts worked out by code and decided by
   policy, an agent given only its own inputs, and a test that counts only when it has been seen to fail. chess-ace
   is the smaller and later of the two, and little of its safety design is news here. §2.
2. **What it adds is on the liveness side.** TOPAK's answer to a failure is to stall or to fail the workflow.
   chess-ace's is a **stand-in**: another chooser, weaker and trusted more, picks instead, and the same check judges
   what it picks. Every request there ends, and ends with something usable. §3.1.
3. **TOPAK's stated liveness rests on principals it calls Byzantine.** The four leads-to properties of
   `Coupling_live` assume A12 and A18: an Observer that keeps up and a Thinker that asks again. A stand-in that is
   not a model would move that assumption onto code the mechanism's own grade. §3.1.
4. **Three smaller ideas carry over**: a bound enforced twice, by the shape of the graph and by a count in policy
   (§3.3); a refusal that goes back to the agent once, with its reasons (§3.4); and evidence the agent carries with
   the act, checked by rule (§3.5).
5. **One finding against the tree.** The bundle's entry rule has the form chess-ace's ADR 5 rules out, and a
   request whose action is missing or misspelled passes it. The reference's lift cannot produce one. CA-1, §4.
6. **Much of chess-ace cannot inform TOPAK at all**: one trusted process, no concurrency, no collusion, and a total
   oracle for what is legal. §5.

---

## 1. What chess-ace is

chess-ace is a web app for studying chess positions. Fifteen agents write commentary, answer questions or choose a
move for a bot opponent. Each has a Rego package with two decisions, `pre` before the model is called and `post`
after it. The packages compile to one Wasm bundle evaluated inside the backend. Python works out every input a
policy reads, such as whether a move is legal, and python-chess is the authority on the rules of the game.

Three parts of it bear on the question.

- **The policies** (its ADR 5). Only an explicit `allow: true` lets anything through. A missing decision, an error
  and an evaluation that runs out of its execution limit are all denials. Rules say what must be true, and its record
  says why: "A rule such as 'allow if nothing is denied' could pass when an input field is missing."
- **The bot** (its ADR 19). Four opponents share one path, `facts -> bot/pre -> choose -> bot/post`. For two of
  them the policy itself chooses: `bot/choose` is given a position, finds the legal moves by its own rules of chess,
  and ranks them by weights held as policy data. `bot/post` is given python-chess's list, which `bot/choose` never
  sees, and denies a move that is not on it.
- **The agents** (its ADR 3 and ADR 24). Each graph is a short line of steps with no loop. The chat agent has one
  tool, and "the graph has no path back to the tool, so a second lookup is impossible rather than only forbidden."
  A chat reply is checked for what it claims, and a reply that fails is asked for once more.

---

## 2. Where the two already agree

| chess-ace | TOPAK | Note |
|---|---|---|
| `pre`: is this model allowed, are the facts and tools the agent's own | The grant: the lease, the seating, the pinned model, a closed list of ingress (§2.5, §2.9, §6) | chess-ace asks at each call what TOPAK settles once for a round |
| `post`: may the model's output go on | The admit: the floor permits and the bundle narrows (§3.1) | A model's output in TOPAK is a request, so chess-ace's check after the call is TOPAK's check before the effect |
| Python works out the inputs and Rego decides | Syntactic lift, then policy (§2.2) | See §5 for where chess-ace's lift stops being syntactic |
| Fact IDs: an agent is given its own and must cite them | Handles and labels (§2.10) | chess-ace has the agent declare where a point came from and checks it; TOPAK tracks it without asking |
| A broken copy of each rule, which the tests must catch | A mutation for each property, which must break it and nothing else | The same rule, taken in both from the chess specification's ADR-0024 or its like |
| python-chess is "the judge and never the source" | A second derivation with its own premises: Lean beside TLAPS, the floor beside the bundle (§7.11, §3.1) | §3.6 |
| The backend holds no game: each call stands alone | The orchestrator holds no state between rounds (§2.11) | |
| "What is still not checked", in each record | What a claim does not cover, at each point it is made | |

None of this is a suggestion. It is the ground the rest stands on.

---

## 3. What chess-ace does that TOPAK does not

### 3.1 A stand-in where TOPAK stalls or fails

**In chess-ace.** The model opponent is asked for a move. If the reply cannot be read or `bot/post` denies it, the
model is asked once more with the reason. If that fails too, the search bot at depth 2 chooses. If the policy's own
chess names a move python-chess does not list, or reaches no answer, Python picks at random from python-chess's
list. Each of these is a **stand-in**, and three things are true of every one:

- the same `bot/post` judges it, so a stand-in adds no way for a move to reach the board;
- it is marked: the result carries `stand_in` and the reasons the first chooser failed, and the page shows both;
- it is weaker and trusted more than what it replaces. The order runs from a model, to a rule and a search, to
  chance over a trusted list.

So a request for a move ends in at most two calls to the model, and unless the position has no legal move it ends
with one played.

**In TOPAK.** The corpus's answer to failure is to stall (§5.5). A Thinker without a live Observer waits. A workflow
whose orchestrator's lease ends with a decision point open fails (ADR-0054 §8), and "a Byzantine orchestrator can
stall a workflow and cannot misroute it." Stalling is safe, and the liveness plan asks which stalls must end. Its
answer so far is `Coupling_live`, whose four leads-to properties TLC checks under A12 and A18: the cell Observer is
regranted and keeps up, a refused Thinker asks again, and grants are made.

**The observation.** Two of those three conditions are fairness assumed of principals. The premise of the pattern
is that an agent is Byzantine at every position, and an Observer is an agent. A property that holds only if a
Byzantine principal cooperates says little against the principal it is about. chess-ace gets its liveness the other
way: progress never needs the model, because something that is not a model can always take its place.

**What that would look like here.** Two places, and the first already half exists.

- **A stand-in Observer.** The reference has a scripted cell Observer that reads its cell's rounds through the
  mechanism and judges by fixed rules (§5.4, I50). Seated beside a model Observer in the same cell, it would keep the
  watermark moving when the model Observer is dead, slow or silent. A12 would then be an assumption about a script
  and the transport, which is the grade of assumption Tier 2 of the liveness plan already declares.
- **A stand-in orchestrator.** An orchestrator chooses only among edges whose guards already hold, so every safety
  property holds whichever it takes. A rule that picks among enabled edges, as `bot/choose` picks among legal moves,
  is safe for the same reason.

**What it costs, and what it would have to answer.**

- **A stand-in Observer covers less.** It reads, and by fixed rules it finds only what those rules name. Coverage
  would have to say who gave it, as chess-ace's result says `stand_in`, so that a guard on an edge into an outward
  entry could ask for a model Observer's coverage and not a script's. Without that mark the stand-in would quietly
  turn "read by an Observer" into "read by a script".
- **Two Observers in a cell is the case `DualCoupling` and ADR-0053 finding 10 already raise.** With a stand-in the
  admit's bound is met by whichever Observer is further ahead, which will be the script. Whether ADR-0039 means the
  collective bound or the per-Observer one stops being a question about a future archetype.
- **ADR-0054 rejected a default edge on the orchestrator's timeout**, as "a grant made by a timeout", and
  `M_DEFAULT` is the mutation. A stand-in orchestrator is not that edge: it would be a seating the quorum voted in
  the promotion, granted a round at the decision event, routing under the same re-check at apply. But what makes it
  ready is the first orchestrator's lapse, and whether a grant made ready by a lapse is a grant made by a timeout is
  ADR-0024 §2's question. This document does not answer it.
- **Completion would mean less.** ADR-0054 §9 already says completion is not success. A workflow completed by
  stand-ins would be further from it, and the attributes would have to say so.

### 3.2 A stand-in only for what is not trusted

chess-ace replaces a model's bad move and the policy's bad move. It does not replace Stockfish's: if `bot/post`
denies the engine's move the bot plays nothing and says so. The engine is trusted, so its failure is a fault to
show and not a choice to route around.

TOPAK draws the same line without stating it as a rule. An agent's failure is expected and bounded; a fault in the
mechanism, the floor or the log stalls. If stand-ins were adopted, the rule would be worth stating: **a stand-in
replaces a principal and never a row of the trusted base.**

### 3.3 A bound held twice

chess-ace's chat agent may look up one line per question. Two things hold that bound. The graph has no edge back to
the tool. And the chat policy's `post` still counts the lookups and denies a reply with more than the limit allows.
The second check would catch a change to the graph that the first no longer rules out.

TOPAK holds its bounds by shape: a `dag` with a cycle does not load, attributes are written once, a mesh has an
activation budget and a round has `R`. Each is checked by the mechanism that also enforces it. chess-ace's habit
suggests the cheap second reading: where the mechanism holds a count, a bundle rule that reads the same count and
refuses past it. It can only narrow, so it costs no theorem, and it puts the bound in front of the quorum as policy
data they voted.

### 3.4 A refusal that goes back once, with its reasons

A chat reply that fails `post` is sent back to the model with the reasons, without the tool, and the second reply is
checked the same way. A second failure is blocked. Where the model's request itself failed, chess-ace does not ask
again: "asking again would fail the same way, and cost the same." So a question costs at most three requests, by
construction.

A18 says a refused Thinker asks again. Nothing in the pattern gives that asking a shape: how often, with what
knowledge of why, and charged to what. A floor denial where no permit matched carries no reason at all (§15, gap
10). chess-ace's form would be a typed refusal, written by the mechanism, delivered as ingress, with the retries
charged to the round's bound.

The cost is real and chess-ace does not face it. Its agents are not adversaries of its policy. A reason given to a
Byzantine principal is an answer to a probe, and a deployment might rightly give none.

### 3.5 Evidence carried with the act

chess-ace's ADR 24 is the part with the least precedent here. A chat reply ends with a line the player never sees:

```
[%ace attacks g5f7, defends d1d4, pinned f6, hangs c6, legal Nf3, illegal Qxf7]
```

Each mark is a typed claim, and python-chess checks each one. A sentence that says a piece attacks or is pinned
needs a mark that backs it, and a mark that cannot be read fails. The model is asked to state, in a closed form,
what its free text relies on, and the rule checks the closed form.

TOPAK's §2.2 offers two places for a concern: it is expressible at admit, by syntactic lift, or it is restated as a
detection. The working line is a third: **the agent supplies the typed claim, and the mechanism checks it against
what it already holds.** That is still a lift in ADR-0007's sense, mechanical and total over a constrained
interface, because nothing interprets the claim. The corpus has two instances already and does not name the kind: a
worker's declared `outcome` from a closed enum, and a route's basis (ADR-0054 §8).

It bears on one open finding. FL-1021 says a duty to act within a time has no form in the norm records. Some duties
of that kind can be turned into this one: evidence owed with the act, where an act without it is refused, leaves
nothing outstanding to track and needs no liveness argument. ADR-0086's strict rows, which treat missing evidence as
the breach, are close to it. A report owed after an event that the seat does not itself cause cannot be turned this
way, and FL-1021 stands for those.

The limit is the oracle. chess-ace can check every mark because python-chess decides every question the marks can
ask. In TOPAK the only thing of that standing is the record: pinned content, settled attributes, the log. A claim
about those can be checked by rule. A claim about the world cannot, and stays an Observer's.

### 3.6 A chooser and a judge that share nothing

`bot/choose` works out the legal moves from its own rules. `bot/post` reads python-chess's list. Neither is given
the other's, on purpose, and they are compared on every move played, not only in tests. A mistake in the policy's
chess is caught at the move where it first matters, logged with both lists, and replaced.

TOPAK's second derivations are compared when someone runs them: the Lean packages against the TLAPS proofs, the
engines against each other in a dated results file. The reference's Lean series are stale against the Rust they
transcribe (§7.11). chess-ace's arrangement is weaker in what it proves and stronger in when it is checked. Where
TOPAK has two derivations of one decision cheap enough to run on the path, such as the bundle in the sidecar and in
the in-process fallback, comparing them at each decision and refusing on a difference is the same move.

---

## 4. One finding

**CA-1. The bundle's entry rule passes a request whose action is missing or misspelled.** The rule is in
`policies/bundle.rego`, and `policies/bundle_test.rego` has no case for either. The drafter grades it Low. The rule
reads:

```
default allow := false
allow if not refused
```

and `refused` has one rule for `Invoke` and one for `Actuate`, each of which begins by matching `input.action`. A
request with no `action`, or with one that matches neither, makes `refused` undefined, and `allow` is true. Run on
2026.12.27 with OPA 1.11.1, the build `tools/OPA-PIN` names, from `policies/`:

| Input | `data.topak.bundle.allow` |
|---|---|
| `resource` names a tool that is not listed, and there is no `action` | `true` |
| The same, with `"action": "actuate"` | `true` |
| The same, with `"action": "Actuate"` | `false` |

**Why it is Low.** The file says the form is meant: the bundle is consulted only after the floor has permitted,
"so it can only refuse", and "actions no module narrows pass at the floor". And the reference's lift writes
`action` from a typed value (`mechanism/crates/topak-core/src/lift.rs`), so it cannot send either of the first two
inputs.

**Why it is a finding.** Two things rest on that and neither is checked in `policies/`. The header of
`policies/actuate.rego` says a sidecar evaluates the policy "over data the mechanism did not load", so the lift
that feeds a sidecar is a premise of the bundle's narrowing. And a variant added to an alphabet with no module here
is narrowed by nothing, silently, where a rule that named the variants it passes would fail to load or would deny.
`policies/bundle_test.rego` has no case with a missing or unknown action. chess-ace's rule for this, from its ADR 5:
state what must be true to allow.

---

## 5. Where chess-ace cannot inform TOPAK

- **Its trusted base is one Python process.** The guard, the graph, the readers and python-chess are all inside it,
  and nothing there is asked to distrust anything else there.
- **Nothing is concurrent.** No two agents race, nothing is decided at one position and applied at another, and
  there is no fairness to assume because there is no scheduler to be unfair.
- **No agent is an adversary of the policy, and none can collude.** Its models are unreliable, which is a much
  smaller thing than Byzantine.
- **Legality has a total oracle.** Most of what TOPAK must decide has none.
- **Its reading of prose is semantic lift, and its record says so.** ADR 24 reads claims from sentences by pattern:
  "a true sentence can be blocked" and "a false sentence can still pass." In chess-ace that reader sits in front of
  the reply as a gate. Under ADR-0007 it could sit only where a finding sits, deny-only and outside the admit path.
  §3.5 is about the working line, which is typed, and not about the prose reader.
- **It states no temporal property and checks none.** Its bounds are true by the shape of three small graphs and
  by tests. That is enough at its size. Its graphs are small enough to model, and the direction of help there runs
  from TOPAK to chess-ace.

---

## 6. Suggested entries, none made

1. A stand-in Observer: a scripted `observer` seat beside a model Observer in a cell, with coverage that records
   which of them gave it, and `Coupling_live`'s properties restated with A12 as fairness on the stand-in alone. It
   would have to settle ADR-0053 finding 10 first. (§3.1)
2. A stand-in orchestrator: a rule-based seating voted in the promotion and granted at a decision event when the
   first orchestrator lapses, with an answer to whether that grant is one ADR-0024 §2 forbids, and a mutation beside
   `M_DEFAULT` that shows the difference or shows there is none. (§3.1)
3. Evidence carried with the act, named as a kind: a typed claim in a request that the mechanism checks against the
   record, with the declared `outcome` and the route's basis as its first two instances, and the part of FL-1021 it
   can and cannot take. (§3.5)
4. The bundle's entry rule stated positively, with a test for a missing and for an unknown action. (CA-1)

---

## 7. What was not checked

- **No model was written or run for §3.1.** That a stand-in Observer leaves `Coupling`'s safety properties
  standing, and that the leads-to properties then hold under fairness on the stand-in alone, are the drafter's
  expectation. `DualCoupling` is the nearest module and it was not re-run.
- **The Proposed records were read through the Theory of Operation**, except ADR-0054 §8 and §9. ADR-0084 to
  ADR-0086 were not opened, so what §3.5 says of strict rows is from §5.7.
- **chess-ace was read and not run.** Its tests, its bundle and its app were not built. Its own record says ADR 24
  has not been tried with a real model, and nothing here should be read as saying its checks work in use.
- **chess-ace's other twenty-one records were not read**, nor its tests, its hosted mode or its front end.
- **The sidecar path of CA-1 was not traced.** Whether any code other than the reference's lift builds a bundle
  input was not looked for.
- **No reader other than the drafter has read this.**
