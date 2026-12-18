# Fail closed and a safe landing: chess-ace's split between what a model says and what the code knows, read against the archetype's stall and the overlay's terminal behaviour, with three findings and five questions

> How would the chess-ace app map onto TOPQK's worflows?

> How does chess-ace's "fail closed for semantics/fail open for facts" split inform TOPAK regarding real world safe
> landing scenario handling vs exclusive  fail closed .

> write it up as a dated reading in derived

(The custodian's three prompts of 2026.12.18, in order and as typed. "TOPQK" is read as TOPAK. The first two were
answered in the session. The third asked for this document, and "it" is read as the second answer. §2 keeps the
part of the first answer the second stands on.)

**2026.12.18** · derived · a reading, not a record · prepared by Claude at the custodian's request · basis: this
tree at `5f7fc2b` (branch `claude/bold-lovelace-fmbi2r`) and the chess-ace repository at `0d3969c` · **read by the
drafter**, with no delegated reader: in chess-ace, five of its nineteen decision records, its README and plan, and
four source files; in this tree, ADR-0062 whole, and the passages of the other records, the narrative, the modules
and the earlier derived documents that the Sources section lists · no file under `decisions/`, `spec/`, `floor/`,
`policies/` or `mechanism/` was changed, and nothing was run: no test of chess-ace, no module, no simulation

Nothing here is ratified, and this document proposes no decision text. §1 says what chess-ace does. §3 says what the
records here say. §4 reads one against the other. §6 corrects the session's answers where the records do not bear
them out. §7 states three findings, SL-1 to SL-3, which have rows in `findings/ledger.tsv`. §8 puts five questions.
§9 says what was not checked.

**Not independent.** The drafter is of the corpus drafter's lineage, and wrote the two session answers this document
checks. Chess-ace is the custodian's repository, and its records were drafted with an assistant of the same lineage.

**"Safe landing" is read as** what a deployment does, by a path fixed in advance, when the authority its agents
acted under has ended and something in the world is still in motion. The corpus's word for it is the *terminal
behaviour* (ADR-0062 §7, Proposed). **"Exclusive fail closed" is read as** the archetype's answer to every failure:
refuse, and wait.

---

## 0. Verdict

1. **The custodian's split is real, and it is a split by source and not by leniency.** Chess-ace never lets
   anything through when a check fails. What keeps working when its policies are missing is what never went through
   a model: the facts, from python-chess and Stockfish. In the corpus's words nothing there "fails open". A trusted
   path carries on, and an untrusted one is refused. §1.
2. **Chess-ace also declines to stall where a stall has a cost.** Its bot opponent plays a stand-in move from a
   trusted source when its chooser fails, and its record weighs "No fallback" and rejects it. That is a prepared
   terminal behaviour, at stakes of nothing. §1.3.
3. **The overlay already has this shape, and the archetype does not.** A vehicle is a Byzantine stack and a trusted
   governor, and the terminal behaviour is voted with the seating and carried out by the governor's side
   (ADR-0062 §7). Outside the overlay the answer to every failure is a stall, and four earlier findings say so:
   SF-1, SF-16, SA-2 and CR-37. This reading does not find that again. §3.
4. **What chess-ace adds is a way to say the rule without weakening fail closed.** Fail closed is a statement about
   authority: about what an agent may cause. A safe landing is a statement about the trusted base: about what it
   still does, by a vote taken earlier, when no agent may cause anything. The two do not conflict, and "exclusive
   fail closed" is true of the first and silent on the second. §4.2.
5. **Chess-ace's stand-in has three properties, and its one defect is the instructive part.** It comes from a
   trusted source, it is judged by the same check as the move it replaces, and it is marked. The defect: it passes
   through the gate whose failure can be the reason it is needed, so with no policy bundle there is no bot at all.
   That is harmless in chess. It is the property `TerminalNeverWaits` was written to exclude. §4.3.
6. **Three findings.** The archetype's only voted answer to an ending is a workflow edge, which waits on what
   failed (SL-1). ADR-0062 §7 does not carry two clauses of the proposal it was drafted from, on how far a terminal
   behaviour may reach and how one is selected (SL-2). No record says a terminal behaviour is recorded or reaches
   a person (SL-3). §7.
7. **The analogy stops at the world.** Chess is a closed domain with an exact oracle, in which every legal move is
   acceptable and none does harm. No such oracle exists for a body in motion, and the safe state stays an
   assumption on whoever builds the vehicle (A-0068-4). §5.

---

## 1. What chess-ace does

Chess-ace is a local web app for studying chess positions. Nine panels show computed facts about a position, and
agents add commentary, answer questions in a chat window and can play as an opponent. Each agent has a policy,
written in Rego and evaluated as Wasm, that is asked before and after its model call (its ADR 5).

### 1.1 Facts are outside the gate

"Code computes the facts, and the model only explains them" (ADR 2, Accepted). python-chess supplies legal moves,
checks, captures, attacks, pins and material, and Stockfish supplies scores and lines. "Facts appear in the panels
without waiting for a model call", and "The board and facts are useful with no API key."

The facts endpoint asks no policy. In `backend/ace/api/app.py` the handler for `/facts` builds the fact sheet from
the position and the engine and returns it, and the policy guard is not on that path. So when the README says
"Until the bundle exists, AI commentary is blocked and the facts still show", the second half is not a check that
failed open. No check was there to fail.

The facts degrade by source in the same way: "Without Stockfish the panels still work, but leave out engine scores
and lines" (README).

### 1.2 What a model says is refused unless it is allowed

"**Deny by default.** Only an explicit `allow: true` lets a call or its output through. A missing decision, an error
or exceeding the execution limit counts as a denial" (ADR 5, Accepted). The code agrees: "Only an explicit yes
allows anything. A missing bundle, an error or an odd answer all count as a no" (`backend/ace/policy/guard.py`).

When a panel's commentary is denied, the panel "shows its facts and the reason. There is no automatic retry."
When the bundle is missing or does not load, "AI text is blocked while the board and facts keep working." The
plan's test for the policy phase is the split itself: "removing the bundle blocks AI text while facts still show."

Chat has the same shape at a smaller grain: "What Stockfish said about the line is shown under the reply, even if
the reply is blocked" (ADR 3, Accepted).

### 1.3 The bot does not stall

The bot opponent (ADR 19, Accepted) has four choosers: a policy that ranks the moves it finds itself, the same
policy with a shallow search, Stockfish at a level, and the chosen model. Whichever chooses, "the move is chosen
from facts and checked by the bot's policy before it is played."

When a chooser fails, a move is still played, by a path fixed in the code and written in the record:

| What failed | What plays instead | Where |
|---|---|---|
| The policy's own chess names an illegal move, or reaches no answer | "a move at random from python-chess's list, marked on the page as a stand-in" | ADR 19; `_from_the_list` in `backend/ace/graph/bot.py` |
| The model's reply is unusable, or the bot's policy denies it | The model "is asked once more, and told why". After a second failure "the search bot picks the move at depth 2, and the move is marked as the search bot's" | ADR 19; `_by_model` |
| The request to the model fails | "it is not repeated: it would fail the same way. The search bot picks the move at once" | ADR 19; `_by_model` |

Three things are true of every stand-in:

- **It comes from the trusted side.** python-chess's list, or the policy and the search, and never a model.
- **It is judged by the same check.** "`bot/post` judges that move too."
- **It is marked**, on the page, in the result (`stand_in`) and in the log.

The record weighed the fail-closed answer and priced it: "**No fallback:** the game stops when the model fails
twice. Honest, and a stalled game is a poor opponent" (ADR 19, Alternatives). It also weighed a stronger stand-in
and declined it for a reason of dependence and not of strength: "**Fall back to Stockfish when the model fails:** a
stronger stand-in. It would make the model opponent depend on Stockfish being installed."

One rule holds the trusted source apart until it is needed: "python-chess is the judge and never the source." The
policy's chooser is not shown python-chess's legal moves, and the check after it is. Only at the stand-in does the
judge become the source.

### 1.4 What the stand-in still depends on

Every bot move passes two policy checks, `bot/pre` and `bot/post`, and a stand-in passes the second. With no
bundle, every check answers no (`_ask` in `guard.py`), so `bot/pre` denies and no move is chosen at all. With a
bundle, a stand-in that `bot/post` denies is not replaced a second time: the result is a denial and no move
(`_after` in `bot.py`). And Stockfish's own move, if denied, gets no stand-in.

So the stand-in is available when the chooser fails and unavailable when the judge does. For a chess opponent that
is the right trade, and ADR 19 gives the reason for one path: "one path for every move is simpler to reason about
than two."

### 1.5 The phrase, in the corpus's words

The custodian's phrase is "fail closed for semantics/fail open for facts". The first half is exact: what a model
says is a semantic product, and ADR-0007 (Accepted) keeps a semantic judgment out of the admit path here for the
reason chess-ace keeps a model's text behind a check. The second half names something real with a word the corpus
uses for something else. Here "fails open" is said of a check that lets through what it should have stopped:
"detection fails open against a colluding Observer" (ADR-0039 §5, Accepted). Chess-ace's facts are not let through
a failed check. They are the output of the trusted side, which is not under the check. The corpus's nearest word is
the *resident floor*: what is "staged and instantiated rather than fetched", so that it works "with no network
dependency, at cold start and under partition" (the glossary; ADR-0012, Accepted). This reading keeps the
custodian's phrase as the name of the split and reads its second half as: **the trusted path carries on**.

---

## 2. The mapping the session started from

The first answer mapped chess-ace's three graphs onto workflows as ADR-0054 has them (Proposed). It was made by
reading and by nothing run. Four rows of it bear on what follows.

| chess-ace | In the pattern | Basis |
|---|---|---|
| Facts, from python-chess and Stockfish | Not a cell. Tool results and mechanism-lifted facts, delivered by source | ADR-0040 §1 ("A read of live state is an `Actuate`"); ADR-0047 §1 |
| The check before a model call | Not a runtime decision. The model is the node's Persona, and the tools its alphabet and allowlist, all voted at the promotion | ADR-0054 §1, §2 |
| The check after a model call | A refusal at the admit of the effect the text would have, or a deny-only finding by a scripted cell Observer, which closes the edge to what would show it | ADR-0030 §1; ADR-0054 §4 (`found`), §7 |
| `bot/choose`, a policy that picks the move | Cannot be a bundle. "A bundle is never asked whether to grant, only whether to refuse." It would be a principal or a tool, judged by the same admit as any other | ADR-0030 §1 |

The fourth row is where chess-ace leaves the pattern's shape, and its own record says as much: "A policy now makes
a choice, not only a judgement" (ADR 19, Consequences).

---

## 3. What the records here say

### 3.1 The archetype's answer to failure is to stall

It says so in as many words: "The corpus's answer to failure is to stall. A Thinker without a live Observer waits,
a promotion without coverage waits, and a domain without an operator waits" (ToO §5.5). Each place a check can be
missing has the same direction.

| Where | What it says | Status |
|---|---|---|
| ADR-0012 | "Fail-closed is reachable with no network dependency, at cold start and under partition" | Accepted |
| ADR-0024 §2 | "Any grant-seat deny or abstention is a denial. **A timeout is never a grant.**" | Accepted |
| ADR-0030 §1 | "`bundle_deny` holds when the bundle denies, errors, returns undefined, is absent, or cannot be reached" | Accepted |
| ADR-0039 §2 to §4, by the glossary | "Coupling only refuses. A dead, partitioned or starved Observer stops its own cell and nothing else, and the Thinker waits" | Accepted |
| ADR-0054 §2 | "A refused grant fails the node; nothing grants it lower and no other seating stands in" | Proposed |
| ADR-0054 §8 | "A lapsed orchestrator takes no default edge." Taking one on a timeout "would be a grant made by a timeout" | Proposed |
| ADR-0054 §9 | "A timeout is always a failure." And a workflow's failure "stops nothing else" | Proposed |
| ADR-0063 §5 | "A cut link fails closed" | Proposed |

Chess-ace's ADR 5 has the same rule in the same direction, and for the same reason: "Rules state what must be true
to allow something. A rule such as 'allow if nothing is denied' could pass when an input field is missing." The
skill that configures a deployment here warns of the same line (`allow if not refused` "fails open on anything
undefined").

### 3.2 The corpus already doubts that a stall is enough

- **The narrative.** "Every check before 2026.10.07 was of safety, and a stall is safe; so is a stall that never
  ends" (ToO §5.5), and among its open items: "**No stall is shown to end.** The design's answer to failure is to
  stall, and a stall that never ends is safe" (ToO §12 item 21).
- **The boundary register and its reading.** The register's own rule is "Fail-closed answers are cheap. Fail-open
  and undefined answers are the findings" (the 09.13 register). The narrative lists as a weakness of it "fail-closed
  uniformity presented as costless" (ToO §10).
- **SF-1**, weight High: "'Failure can only subtract' classes a failure by what it does to authority; what a stop
  does to the world is priced nowhere" (the 11.12 scenario findings).
- **SF-16**: "A terminal behaviour fixed in advance exists only in the overlay." What the corpus does not say is
  "That the principle holds outside the overlay. The archetype's Run ends a round when its lease ends and says
  nothing about what a body does next."
- **SA-1 and SA-2** (the 11.16 SICI assessment): a deployment's protective paths should not pass through the
  mechanism, and no record has "A fail-safe state per effect class, and per refused step part-way through a
  sequence." SA-2 adds that a route refused at apply "leaves the predecessor's effects in place, and nothing models
  a compensating action", which WV-2 of the 12.16 world-effects reading found again.
- **ADR-0070 §7** (Proposed), in its first revision: "Subtraction is safe for what the pattern claims, and not for
  availability, which it does not claim." So "each deployment declares its safe state".
- **ADR-0066** (Proposed) is the one record that names the cost and takes it: "With no link no irreversible effect
  can be ordered", and "an adversary who jams the link gets that for nothing." It cites the register's weakness and
  says: "Here it is presented as a cost, and accepted."

### 3.3 The overlay splits a vehicle the way chess-ace splits an agent

ADR-0062 (Proposed, an overlay and not the archetype) begins from the sentence chess-ace's ADR 2 begins from, with
a vehicle in place of a tutor: "'Fully Byzantine' holds of the stack and cannot hold of the vehicle. Something on
board must check a chain and gate the actuators, and that part is trusted."

- **The stack is the untrusted side**: "planning, perception, any model. It is the Thinker, and it is Byzantine"
  (§1).
- **The governor is the trusted side**, "mechanism and not a principal". It "**lifts its own facts**: elapsed time,
  position, the lease's count, an entry's extent", and "**holds the radio**", "so a stack cannot make its own
  vehicle alone" (§1).
- **Authority fails closed at once.** "Going alone ends the lease", and a vehicle that is alone "permits no
  actuation. So a stack gains nothing by being alone" (§5).
- **And then something is still done.** "'A timeout is never a grant' (ADR-0024). A body in motion still has to do
  something when its lease ends." "**The terminal behaviour is part of the seating**, voted with it: hold, return
  on a voted route, land or stop. The stack does not choose it and does not carry it out. A recovery function in
  the governor's trust domain does" (§7).
- **The stall is declared false of a body.** "'A stall that never ends is safe' (ToO §12 item 21) is false of a
  vehicle in flight" (§7).
- **It never waits on the untrusted side.** `TerminalNeverWaits`, "that the terminal behaviour stays enabled once a
  lease has ended", is an invariant over `ENABLED` in `spec/Alone.tla`, with two mutations: `M_STACKCHOOSES`, in
  which the stack selects the terminal act, and `M_STACKGATED`, in which the terminal behaviour waits for the stack
  (§11; the module's header). The module says of the rest: "Reaching a safe state is physics, and is not here."
- **What it rests on is declared.** T-0068-9, the recovery function, is the "Trust root for the terminal
  behaviour", and if it fails there is "Expiry with no safe state". A-0068-4: "Each vehicle class has a declared
  safe state, and its recovery function reaches it in bounded time", and if not, "The terminal behaviour is a
  stall, which for a body in motion is not safe" (ADR-0068 §2, §3, Proposed).
- **The cost is stated.** "An adversary that cuts one vehicle from its plane gets its terminal behaviour within a
  tick period" (ADR-0062, Consequences). TM2 says the same of the link adversary: "Denial is always available to
  it, and the response is predictable" (ADR-0068 §1).

### 3.4 The archetype has two prepared answers, and both wait

- **The emergency seating** (ADR-0052, Accepted, provisional). A seating prepared in advance, whose envelope may
  hold "a tool to isolate or to roll back, which no ordinary seat's allowlist holds" (§2). It is the one path the
  archetype proves cannot be blocked by an Observer: `Emergency_live.tla`'s two invariants over `ENABLED`, which
  `TerminalNeverWaits` takes its shape from. It is held by a person, for one round, and activated by a roster's
  quorum. SF-16 says what it is not: "ADR-0052 seats a person for one round. It does not prepare the manoeuvre that
  person will need."
- **A workflow edge on an ending** (ADR-0054, Proposed). A node's `end` attribute may be `expired`, a guard may
  read it, and a computed edge that fires on it leads to a node the promotion voted. That is a voted answer to an
  ending, in the archetype's own terms. SL-1 is about what it waits for.

---

## 4. The split read against the pattern

### 4.1 The same shape, at two sizes

| | chess-ace | The overlay |
|---|---|---|
| The untrusted side | The model: commentary, chat replies, the model as opponent | The stack |
| The trusted side | python-chess, Stockfish, the policies | The governor, the floor and bundles it evaluates |
| What the trusted side knows by itself | The facts: legal moves, material, checks, scores | The governor's own facts: elapsed time, position, count, extent |
| When the untrusted side's authority ends | Its text is not shown, its move is not played | The lease ends, and nothing is permitted |
| What still happens | The facts show. The bot plays a stand-in from the legal list | Hold, or the terminal behaviour, by the recovery function |
| Who chose it, and when | The record and the code, before any game | The tally, with the seating |
| The rule that keeps the two apart | "python-chess is the judge and never the source" | "The stack does not choose it and does not carry it out" |
| The declared cost | A weaker move, marked | "gets its terminal behaviour within a tick period" |

Chess-ace is not evidence for the overlay. It is one author's app in a domain where nothing can go wrong. What it
gives is a small, running instance of the shape, with its alternatives written down, and a domain simple enough
that each property of the stand-in can be seen apart from the others.

### 4.2 Two statements, and "exclusive fail closed" is one of them

Chess-ace's split separates two questions the phrase "fail closed" runs together.

- **What may the untrusted side cause when a check is missing?** Nothing. Chess-ace's ADR 5 and this corpus's
  ADR-0030 §1 give the same answer, and neither has an exception.
- **What does the trusted side do when the untrusted side may cause nothing?** Chess-ace answers per feature: show
  the facts, play a stand-in, or, for commentary, show the reason and stop. The archetype gives one answer for
  every seat, which is to wait, and the overlay gives a voted one per seating.

On this reading a safe landing is not a softer rule about authority. Nothing an agent asks for is admitted
because a check was missing, a clock ran out or a link was cut: "An ending grants nothing" (ADR-0062 §7). The
landing is an act of the trusted base, under a vote taken when the seating was made, and it is what ADR-0054 §11
calls executing "a grant the quorum made". The stall is the special case in which the voted behaviour is to do
nothing. It is the right case for a seat whose effects are complete when they are admitted. It is a case that is
chosen silently for every other seat, which is the register's "fail-closed uniformity presented as costless", and
SF-1.

Chess-ace makes the choice visibly, three times, and differently each time: commentary stops, facts continue, the
bot plays on. What is worth carrying over is that each was decided, by feature, with the alternative written down.

### 4.3 A landing must not pass through what failed

Chess-ace's stand-in depends on its judge (§1.4). The case it serves is a chooser that fails while the policies
work. When the policies are what failed, there is no landing. In chess the right response to that is the stall.

The overlay names this property and excludes it for the stack: `M_STACKGATED` is the mutation in which "the
terminal behaviour waits for the stack", and `TerminalNeverWaits` must fail under it and under nothing else. The
governor, the recovery function and the vehicle's own clock are what the terminal behaviour does depend on, and
each is a declared trust root (T-0068-1, T-0068-2, T-0068-9).

The archetype's nearest form, the workflow edge, has chess-ace's defect and not the overlay's property. That is
SL-1.

### 4.4 How far a stand-in reaches, and who selects it

Chess-ace's stand-ins differ in strength. A random legal move is weaker than any chooser, so nothing is gained by
forcing it. The search bot at depth 2, standing in for the model, is a different program that may well play better
than the model it replaces, and a model that answers badly twice hands the move to it. In chess that does not
matter. As a shape it is a stand-in that an untrusted side can summon at will and that is not bounded by what the
untrusted side was allowed.

The selection among stand-ins is fixed, and it reads only what the trusted side observed: whether the request
failed, whether the reply could be read, whether the check denied it.

The overlay's proposal had both points: the terminal behaviour's "envelope is the lease's, or a route the tally
voted", and "Where a class has more than one terminal behaviour, a fixed rule over facts the governor measures
selects one" (the 11.10b proposal, §5.5). The record drafted from it has neither. That is SL-2.

In the archetype's workflow the first point is already covered in principle. A worker can bring about an ending by
not finishing, and can choose its declared `outcome`, so any edge that fires on either is reachable at will, and
ADR-0054 §3 requires that "every safety property must already hold for every enabled edge, whichever is taken".
An edge taken on a failure is the promotion's grant, voted like any other, and has to be read by the tally as one
an adversary can take whenever it likes.

### 4.5 A stand-in is marked

Chess-ace marks every stand-in where the person will see it and where the log keeps it, and exports the name of
the opponent in the game's record. The overlay writes its record "Under a lease" and seals it "At the lease's end"
(ADR-0062 §6), and the terminal behaviour is what happens after that. That is SL-3.

### 4.6 Facts that enable

In chess-ace, facts from the trusted side enable the stand-in and select it. In the pattern, nothing read from the
world enables anything, with one exception that the world-effects reading found and that no record states as one:
the governor's own measured facts (WV-4). The proposal's dropped clause (§4.4) is the narrowest use of that
exception there could be: facts the governor measures select among behaviours the tally already voted, and permit
nothing else. If WV-4 is answered by stating the exception, chess-ace suggests the form of the statement: a fact
from the trusted side may select and bound a voted landing, and may refuse, and may do nothing more.

---

## 5. Where the analogy stops

- **Chess has an oracle, and the world does not.** python-chess decides legality exactly, and every legal move is
  an acceptable outcome. A stand-in chosen at random among them is safe because the domain is. There is no list of
  the world's legal moves. The overlay's equivalent is a declared safe state per vehicle class, which is an
  assumption on the builder (A-0068-4), a trust root nothing issues (T-0068-9; ADR-0068, Findings 1), and "physics"
  that no module holds.
- **A stalled game costs nothing, so chess-ace can afford to let its landing depend on its judge.** A body cannot,
  and neither can a process part-way through a sequence (SA-2).
- **Nobody attacks a chess tutor through its fallback.** In the overlay the response to a cut link is "predictable"
  to the adversary who cuts it (TM2), and that is accepted as a cost. A deployment has to ask of every landing what
  it gives to whoever can trigger it.
- **Chess-ace's facts are trusted because they are computed, repeatable and tested against known positions.** The
  governor's facts are measurements. A label in this corpus "is a declaration and not a finding" (the glossary;
  A15), and a false measurement "widens what an entry may do" (WV-4).
- **Chess-ace's trusted side is most of the app.** Here models stay out of the trusted base and "The base still
  grows, on every vehicle" (ADR-0068 §2). Every prepared landing is trusted code, and ADR-0054 §11 already calls
  that growth a cost that "is real".
- **One hand, one domain, one day.** Chess-ace's nineteen records all carry the date 2026.12.17, the day before
  this reading, and none of its behaviour was run for it.

---

## 6. Corrections to the session's answers

1. **"The archetype has no counterpart" was given as what the comparison tells TOPAK.** The corpus had found it:
   SF-16 on 2026.11.12, SA-2 on 2026.11.16, SF-1 for the cost of a stop, and CR-37 before them. The session cited
   none. What this reading adds to them is SL-1.
2. **The jammed link was attributed to the wrong record.** The session said an adversary who jams the link "gets
   the terminal behaviour for nothing, which ADR-0066 accepts as a cost". ADR-0066's sentence is about irreversible
   effects that can no longer be ordered. The terminal behaviour reached by cutting a link is ADR-0062's
   Consequences and ADR-0068's TM2.
3. **"'Stand-in' shown on the page" was paired with "The governor's record and seal".** No record says the terminal
   behaviour is written to the chain, which is sealed before it happens. SL-3.
4. **A stand-in more capable than what it replaces was called "a grant made by a failure".** In a workflow such an
   edge is the promotion's grant and is voted. The point that stands is §4.4's: it is a grant an adversary can
   reach at will, and has to be weighed as one. For a vehicle the bound was in the proposal and is not in the
   record. SL-2.
5. **"Fail open for facts" was answered as "by provenance, not by leniency", which stands**, and §1.5 gives the
   corpus's word for it. The session did not say that the facts endpoint asks no policy, which is what makes the
   reading exact: §1.1.
6. **The session said ADR-0062 "requires that the terminal behaviour never waits on the stack".** The property is
   the custodian's decision of 2026.11.10, named in §11 of the record and stated in `spec/Alone.tla`. It is about
   the stack. It says nothing of the other things a landing might wait on, which for a vehicle are trust roots and
   for a workflow edge are SL-1.

The session's suggestion, that the archetype have every seating which opens an effect channel declare a terminal
behaviour, with "stop" a valid declaration, is not a finding and is not entered. It is question 1 of §8, and it
is near to what SA-2 and its suggested entry already ask of ADR-0023's declaration.

---

## 7. Findings

### SL-1. The archetype's only voted answer to an ending is a workflow edge, and an edge waits on what failed

ADR-0054 (Proposed) lets a guard read how a round ended (§4: `end` is `outcome`, `expired`, `fenced` or
`revoked`), so a computed edge can fire on an expiry and lead to a node the promotion voted. That is the
archetype's nearest form of a prepared landing. It waits on four things, each of which can be the failure it
answers:

- **The source's coverage.** "an edge is enabled only when its source's `covered` is true" (§7), and coverage needs
  a seal. The recon-fleet-7 run stated the consequence as an assumption: "A vehicle that is destroyed never seals."
- **A grant for the target.** The target is a cell. "A refused grant fails the node; nothing grants it lower and
  no other seating stands in" (§2).
- **A live cell Observer for the target.** `R3-observer-live` refuses `Actuate` and `Report` under a `thinker` seat
  when "no cell Observer is live" (ADR-0041 §1, Accepted).
- **The kind of ending.** At the reference a round that ended fenced or revoked is a failed activation, and no
  edge fires from it (`mechanism/crates/topak-core/src/workflow.rs`, where an `EndKind` of `Fenced` or `Revoked`
  sets `ActStatus::Failed`). The self-review's G-3 found that the record, the module and the reference differ on
  what a lapsed worker's round does at all.

So nothing in the archetype has the shape of `TerminalNeverWaits`: a behaviour that stays enabled whatever the
party that failed is doing. The emergency seating is not blocked by an Observer, and waits on a roster's quorum and
a person. SF-16 says the principle exists only in the overlay. This says the form the archetype would reach for
cannot carry it, and no record says whether a workflow is meant to.

### SL-2. ADR-0062 §7 does not carry two clauses of the proposal it was drafted from: the terminal behaviour's envelope, and how one is selected

The 11.10b proposal, which ADR-0062's provenance note names as its source at §5, says in §5.5: "The terminal
behaviour is part of the seating, voted with it. Its envelope is the lease's, or a route the tally voted", and
"Where a class has more than one terminal behaviour, a fixed rule over facts the governor measures selects one."
ADR-0062 §7 keeps the first sentence and lists "hold, return on a voted route, land or stop". It has neither the
envelope nor the selection rule, and its History does not say either was dropped. `spec/Alone.tla` takes one
seated behaviour as a constant (`Seated \in {"return", "land", "stop"}`), so it has nothing to select. No other
record of ADR-0059 to ADR-0068 mentions the terminal behaviour but ADR-0068's two rows, by search.

As the record stands, nothing says a terminal behaviour reaches no further than the lease it follows, and a class
with two has no stated way to take one. The second clause is also the narrowest statement of the exception WV-4
found.

### SL-3. No record says the terminal behaviour is recorded, or that it reaches a person

ADR-0062 §6 (Proposed) writes the governor's record "Under a lease" and closes it: "At the lease's end, the seal.
The governor closes the chain, and the plane orders it as one entry." The terminal behaviour is what the recovery
function does after the lease has ended (§5, §7). No clause says it is written to a chain, ordered, or carried by
the beacon, which is "a report of fixed schema, of facts the governor measures". So the record holds that a lease
ended, and not what the body then did.

Two earlier findings touch it from other sides: I2-3, that the terminal behaviour is classed as an effect and
charged to nothing, and SA-7, that "Nothing alerts a person" when a fallback is taken. WV-2 is the general case: no
record holds an observed outcome of an effect.

---

## 8. Questions for the custodian

These are not suggested entries. Each is a choice the reading leads to.

1. **Does the archetype state the two questions apart?** (§4.2; SF-1, SF-16, SA-2.) One form: authority fails
   closed, with no exception; and a seating that opens an effect channel declares what the trusted base does when
   its lease ends, of which "nothing" is a valid declaration. That would make the stall a stated choice per seating
   and would answer "fail-closed uniformity presented as costless" without changing any admit.
2. **If so, where does a landing live in the archetype?** (SL-1.) Three places are open, and each has a cost the
   records already name: in the mechanism or the tool host, as the governor's recovery function is, which grows
   the trusted base; in a workflow, as an edge to a scripted occupant, which waits; or in the emergency seating's
   tools, which waits on a quorum and a person.
3. **Does ADR-0062 §7 take back the proposal's two clauses?** (SL-2.) If the envelope clause was dropped on purpose,
   the record could say what bounds a terminal behaviour instead.
4. **Is WV-4's exception stated as a rule about selection?** (§4.6.) That a fact the trusted side measures may
   select and bound a voted landing, may refuse, and may enable nothing else.
5. **Is a landing recorded, and whom does it reach?** (SL-3; SA-7.) Chess-ace's three properties of a stand-in are
   a candidate checklist for any terminal behaviour: from the trusted side, judged by the same check, and marked.

---

## 9. What was not checked

- **Nothing was run.** Chess-ace's tests, its policies and its app were not run, so §1 says what its records and
  code say and not what it does. No module here was checked, and no simulation was made of chess-ace as a
  deployment.
- **Chess-ace was read in part.** Its ADRs 2, 3, 5 and 19 whole and ADR 14 by search; its README and plan; and, of
  its code, the three graphs, the policy guard and the `/facts` handler. Its policies, its tests, its frontend and
  its other fourteen records were not read. A place where it gates facts, or lets text through, would be missed.
- **The first answer's mapping** (§2) was checked only at the four rows kept. Its other claims are not repeated
  here and are not vouched for.
- **This tree was read at passages.** ADR-0062 whole. ADR-0054 from its provenance note to the first two items of §12,
  without Options, Consequences, Findings or History. Every other record, the narrative and the earlier derived documents at the
  passages quoted, found by search. A sentence on safe states in words the searches missed would be missed here.
- **`spec/Alone.tla`** was read at its header, its constants and the lines that mention recovery. Its results and
  proof were not opened, and where this document says a property is stated or proved it repeats the record.
- **The ledger** was searched for the three findings by nineteen phrases, which found SF-16, SA-2, SA-7, I2-3, G-3
  and WV-2, each cited above. A row in other words may be the same item, and its `same_as` would then be owed.
- **SL-2 does not know why the clauses are absent.** The session in which ADR-0062 was drafted was not read.

---

## Sources

**The chess-ace repository**, at `0d3969c`, with each file's digest as read:

- `docs/adr/0002-engine-grounded-facts.md` (`7d19b7fd35ec718b`), `docs/adr/0003-langgraph-agent-topology.md`
  (`75c74b263081672c`), `docs/adr/0005-opa-policy-per-agent.md` (`a588e454d0f00b22`) and
  `docs/adr/0019-bot-opponent.md` (`70c7407d2eeb3b6a`), whole. `docs/adr/0014-optional-reference-cards.md`
  (`417c31255e055427`), by search.
- `README.md` (`c5f7727d01876626`) and `PLAN.md` (`9baa0aaf66dd00af`), the plan to its phase 14.
- `backend/ace/graph/analysis.py` (`8c0ef5dbf925d0c1`), `backend/ace/graph/chat.py` (`2748b75a97ebaf0a`) and
  `backend/ace/graph/bot.py` (`b3bee89f02f05012`) to its `_read`; `backend/ace/policy/guard.py`
  (`8639a05784cf49d5`), its `Guard` class at construction, `choose`, `after_bot` and `_ask`;
  `backend/ace/api/app.py` (`7d37d798a34a9050`), the `/facts` handler and the list of routes.

**This tree**, at `5f7fc2b`:

- `decisions/ADR-0062.md` (`30ba84a0639139bd`), whole.
- `decisions/ADR-0054.md` (`df0d7536d2bc8225`), to the first two items of §12. `decisions/ADR-0055.md` (`4a85068eb398c133`), §8.
- `decisions/ADR-0068.md` (`2a9af1b8c6ec7772`), TM1 to TM6 of §1, §2 and A-0068-1 to A-0068-8 of §3.
- At the passages quoted: `decisions/ADR-0012.md`, `decisions/ADR-0024.md` (`e5a83b5ffca7dacc`),
  `decisions/ADR-0030.md` (`c1399b959ee0c754`), `decisions/ADR-0041.md` (`3baef4092347beaa`),
  `decisions/ADR-0052.md` (`7150a8aa958a81a6`), `decisions/ADR-0063.md` (`fb9fa222f5b0e364`),
  `decisions/ADR-0066.md` (`0f69b54d1cbaa41d`) and `decisions/ADR-0070.md` (`353df070bfb2091d`). ADR-0007, ADR-0039,
  ADR-0040 and ADR-0047 are taken as the glossary gives them.
- `narrative/theory-of-operation.md` (`733bb234ffe34943`), §5.5 and the passages of §10 and §12 quoted;
  `narrative/glossary.md` (`36d4cb4c7b6c985d`), the entries quoted.
- `spec/Alone.tla` (`9e7e04adb2ab5161`), as §9 says. `mechanism/crates/topak-core/src/workflow.rs`
  (`6f3ec5a3401e92e9`), by search for how a round's end is classed.
- `derived/topak-federated-c2-design-proposal-2026.11.10b.md` (`b0dd6ad21fa0b717`), §5.5 and the lines of §5 before
  it; `derived/scenarios-2026.11.12/FINDINGS_TOPAK.md` (`a591f324fc36d5d4`), SF-1's heading and SF-16;
  `derived/topak-sici-assessment-2026.11.16.md` (`91d281608c23aae7`), SA-1 and SA-2;
  `derived/topak-world-effects-and-pushback-reading-2026.12.16.md` (`f3fbd2a483070ab8`), §0, §1, the start of §2
  and §7 to §9; `derived/topak-boundary-register-2026.09.13.md` (`5cd08136cc979239`), its fourth-column paragraph
  and table; `derived/recon-fleet-7-simulation-2026.11.10/README.md` (`d082bc3d2df5b893`), its assumptions;
  `derived/topak-self-review-annex-2026.11.11/findings/I2.md` (`3593288e1b6e2180`), I2-3 and I2-8.
- `findings/ledger.tsv`, the rows for SF-16, SA-2, SA-7, I2-3, G-3, WV-1 and WV-2, and
  `.claude/skills/use-case-simulator/`, its `SKILL.md` and two reference files, read in the session for the first
  answer.
