# TOPAK and the world: what it sees, what it can do, and what pushes back, read across the decision records, the command-chain overlay and the norm hierarchy, with six findings and five questions

> let's talk about topak's view of the world, it's ability to affect the world , and the ability of the world to
> push back. specifically look through all the adrs for mentions of world effects, look through the C2 hierarchy
> overlay, and look through the norms hierarchy.

> write it up as a dated reading in derived

(The custodian's two prompts of 2026.12.16, in order. The first was answered in the session. The second asked for
this document.)

**2026.12.16** · derived · a reading, not a record · prepared by Claude at the custodian's request · basis: this
tree at `56c8ce2` (branch `claude/friendly-goodall-csgp1c`) · **read in two parts**: ADR-0059 to ADR-0068 (the
command-chain overlay), ADR-0084 to ADR-0086 (the norm hierarchy) and ADR-0032 §4 were read by the drafter, the
overlay's records from Decision to Open obligations and the norm records from Decision to Consequences; every other
decision record was swept by a delegated reader for the three directions below, by search and by reading the
passages found, and the quotations this document takes from that sweep were checked against the files at the
basis · two derived documents were read in part: the norm-hierarchy reading of 2026.12.13 (§0 to §4) and the
obligations sketch of 2026.12.13 (its table of obligations, its `report-after-actuate` row and §5.9); the NATO
reading of 2026.11.10 at its F4 only · no file under `decisions/`, `spec/`, `floor/`, `policies/` or `mechanism/` was
changed, and nothing was run

Nothing here is ratified, and this document proposes no decision text. §1 to §6 describe what the records say. §7
states six findings, WV-1 to WV-6, which have rows in `findings/ledger.tsv`. §8 puts five questions. §9 says what was
not checked.

**Not independent.** The drafter is of the corpus drafter's lineage, and the delegated reader is of the drafter's.

**"The world" is read as** everything outside the deployment: the targets a tool reaches, the systems downstream of
them, the physical bodies a governor drives, the people and adversaries outside the mechanism, and time as the world
keeps it. "Pushback" is read as anything the world does that the design must answer: an outcome it did not expect,
a change between decision and effect, a deception, a delay, a cut, a loop back.

---

## 0. Verdict

1. **The pattern models its membrane and declines to model the world.** Every safety property is about a crossing:
   authorized, ordered, recorded, bounded in count. What happens beyond the crossing is declared, given to a trust
   root, or named a residual. The records say so themselves, most plainly in ADR-0052 §5: why a quorum acted "is a
   claim about the world", and a field for it "would be prose that nothing checks". §1.
2. **Its view of the world is a closed list of ingress, labelled by source, that enables nothing.** A live read is
   an effect. Nothing that originates outside the mechanism is an enabling condition. §2.
3. **Its reach into the world is two kinds of effect through one alphabet**, and the control is over which channel,
   not what is said on it. §3.
4. **The world pushes back in six ways the records name**: its own clock, an outcome the mechanism cannot see, a
   change between decision and effect, deception, the world as a channel and a memory, and physics. Each is met by a
   bound in counts, a declaration, or a stated residual. None is met by a reading of the world's state. §4.
5. **The command-chain overlay is where the world presses hardest**, because a vehicle is a body. It adds the
   extent, the effect class, the terminal behaviour, the safe state and the person at a `release` seat, and it makes
   the first exception to the rule that nothing read from the world bears on a permit: the governor's own measured
   facts. §5.
6. **The norm hierarchy grades conduct against the record and never against consequences.** Its inputs are facts
   of the log and readers' judgments. The world enters it in one example taboo and in a duty to report. §6.
7. **Six findings**, of which two are gaps in what is checked at an effect (WV-1, WV-2), one a missing row in the
   boundary inventory (WV-3), one an exception stated nowhere as one (WV-4), one an assumption of the overlay with no
   counterpart in the archetype (WV-5), and one a connection two sets of records do not make (WV-6). §7.

---

## 1. The stance: the membrane, and not the world

The corpus puts the line in one place and keeps it there.

- **Effects are the crossings.** "Effects: exactly {tool invocation, principal emission}", and "the admit decision,
  not the emission, is the orderable event" (ADR-0015, Accepted). A crash between commit and effect "leaves an admit
  with no effect, which is safe: absence of effect is not an event" (ADR-0033 §4, Accepted).
- **Effect exclusivity is the claim that joins the two.** "The principal reaches the world only through the
  alphabet" (ADR-0022, Accepted; the glossary). ADR-0015's Consequences make it a mechanism claim, "conditional on
  the effect set being exhaustive", and say what breaks it: "any sideways effect path falsifies the enumeration
  rather than degrading it".
- **Replay is of the membrane.** "Root-cause analysis can establish *what* a principal did and never *why*"
  (ADR-0020, Accepted).
- **The record declines to know the world.** "The reason is unknown to the mechanism, by construction", and a
  mechanism that recorded why "would seem to know something it does not (ADR-0007)" (ADR-0052 §5, Accepted,
  provisional). ADR-0066 §5 (Proposed) carries the same sentence to the person at a `release` seat.
- **Downstream is outside by position.** What a credential may do downstream is the downstream system's, "Outside
  the pattern, by position", and T-0045-39 is excluded: "No theorem rests on it" (ADR-0056 §1 and the table that
  follows it, Proposed).

The stance is honest, and it fixes the form of every claim the pattern can make: that a crossing was authorized,
ordered, recorded and counted. That the crossing did what was meant, or did no harm, is a claim the pattern does not
make.

**Where the line stands today.** `Contained` has no members (ADR-0070 B6, Proposed). Every Run principal at the
reference is `Mediated` (ADR-0042 §6, Accepted). An external model makes the Thinker `Mediated` by construction,
since "Prompt egress to a provider is an out-of-band effect" (ADR-0017, Accepted). So effect exclusivity is today a
design claim, held by declaration, and ADR-0015 E2 says as much.

---

## 2. World → TOPAK: what it sees

### 2.1 A closed list

In Run the Listener delivers "the task, the content of each admitted `Consult`, and the result of each admitted
`Actuate`. That list is the Thinker's whole ingress" (ADR-0043 §1, Accepted). The tool list joins it (ADR-0048 §2,
Accepted, by ADR-0043 A1). A predecessor's `input` would join it (ADR-0043 A3, pending on ADR-0054). In the overlay a
peer's report would be a sixth item (ADR-0065 §3, Proposed).

The Listener "has no Persona, makes no choice and holds no alphabet" (ADR-0037 §2). It does not judge what it
delivers: "Whether what it delivers is poisoned is not the Listener's to decide" (ADR-0043 §1).

### 2.2 Seeing the live world is acting on it

"**A read of live state is an `Actuate`.** Anything not content-addressed in advance is reached through an
allowlisted tool, however read-only the tool is, because the request itself leaves the membrane. `Consult` never
reaches a source that can observe it being read" (ADR-0040 §1, Accepted). `Consult` is ingress from a pinned root
and not an effect, and ADR-0041 §2's exemption of `Consult` from coupling "rests on the pinning".

So the only perception of the present world a Thinker has is an effect: admitted, coupled to a live Observer,
counted in the sequence and recorded. This is the corpus's sharpest position on the world. Observation is not free,
because the observed can observe the observer.

### 2.3 Nothing seen enables anything

The rule is stated many times, and in each form it is the same direction.

| Where | What it says |
|---|---|
| ADR-0007 (Accepted) | No semantic judgment is an enabling condition. A classifier's output enters only as a finding, and findings only subtract |
| ADR-0032 §3 (Accepted) | "No safety decision reads a clock supplied by a principal". A timestamp in a payload "is cognitive content, not a control-plane fact" |
| ADR-0042 §4 (Accepted) | A tool's result is ingress, recorded by digest, and "A result the record does not name is not delivered" |
| ADR-0047 §1, §7 (Accepted) | A label "is a function of its source" and "is not a judgment about content". `untrusted` is "content that a party outside the deployment could have written". Labels feed forbids only |
| ADR-0048 §3 (Accepted) | What a Thinker "believes about a tool changes nothing the admit path decides" |
| ADR-0065 §1 (Proposed) | For every permit, "the same request with every item a peer originates removed is still permitted" |
| ADR-0068 TM9 (Proposed) | "Perception never adds authority" |
| ADR-0069 §2, ADR-0070 §8 (Proposed) | Run's output re-enters Build only through intake and "enables nothing" |

### 2.4 Who reads the world for the pattern

Nobody, directly. Observers and correlators read the record. They "reach the world only through findings that the
mechanism turns into denies, quarantines or evictions" (ADR-0038 §1, Accepted). The workflow's **Observed**
attributes are "facts no principal chose": `end`, the `actuates` count, `covered`, `found` (ADR-0054 §4, Proposed).
Each is a fact about the round. None is a reading of the world.

### 2.5 What a source says of itself is mostly declared

ADR-0049 §4 (Accepted) marks each field of an allowlist entry as checked or claimed, and its Finding 1 counts seven
claims. The result's label, its destination and the channel's kind are claimed. ADR-0048 §5: "A tool described as
read-only that writes is not detected by anything here." ADR-0047 §9: an inside entry "labelled as trusted while
carrying an attacker's text is not detected by anything here."

---

## 3. TOPAK → world: what it can do

### 3.1 The alphabets

- **Build** (ADR-0022 §1, Accepted): `Read`, `Draft`, `Invoke`, `Submit`, with `Vote` and `Emit`. `Invoke` is
  hermetic. Build's only egress is `Submit`, and then a vote.
- **Run** (ADR-0040 §1, Accepted): `Consult` (ingress), `Actuate` (tool invocation), `Report` (principal emission).
  "A Run tool exists to have an effect." Its Negative consequences: "`Actuate` is the whole attack surface", and
  "One allowlisted tool with an undeclared channel collapses the envelope."
- **In the overlay**, a `release` seat holds `Actuate` on irreversible entries and `Report`, and nothing else
  (ADR-0066 §2, Proposed).

### 3.2 Which channel, and not what is said on it

Each entry declares the channel its tool opens (ADR-0040 §3). The tool host hands a Run tool one network capability,
bound to the declared target (ADR-0034 A2, P4). The protocol on that channel is recorded and not enforced. The line
that fixes how far the control reaches is P4's: "**Channel fidelity is about which channel, not what is said on
it**: an `Actuate` that drives the declared valve the wrong way is an admitted effect with a record (ADR-0042 §3),
for the floor, the bundle and the Observer, and not a confinement failure."

So the pattern bounds where an effect can land and how many there are. It does not bound what an effect does once it
lands. That is left to the envelope a quorum voted, to the Observer after the fact, and to the downstream system.

### 3.3 The record of an effect

For each admitted `Actuate` the mechanism writes one record, which the principal "does not write and cannot", with
`outcome` one of `returned`, `failed` or `unknown` (ADR-0042 §3, Accepted). It is written "when the call returns".
ADR-0042's Context gives the reason effects are counted: "An emission goes to the principal's own topic. An
invocation changes the world."

### 3.4 What reaches the world outside the alphabet

The records name each case and put it outside the safety claims.

- **Prompt egress** to a provider (ADR-0017, Accepted).
- **An agent called as a tool**: "The callee's effects fall outside the caller's alphabet, which makes the caller
  `Mediated`" (ADR-0054, Options, Proposed).
- **A person** at an emergency seat, who is `Mediated`: nothing bounds "what a person does elsewhere" (ADR-0052 §1);
  and "a person with physical access to a host is outside it" (ADR-0050 §1).
- **A vehicle's body.** A-0068-7: "What a vehicle does to the world other than through its entries is declared as
  outside the alphabet." If not, "Effect exclusivity is claimed for a body, and is false" (ADR-0068 §3, Proposed).

### 3.5 Irreversibility

ADR-0032 §4 (Accepted) is the one place the world's own clock enters a safety statement. For each effect class a
deployment declares `T_irrev`, "the time from emission until the effect becomes irreversible", and the budget is
`W + L + D < T_irrev`: `W` guaranteed by the mechanism, `L` an emergent and unmeasured property of the Observer,
`D` an organizational commitment. Where no budget fits, "The effect must not be reachable from the alphabet at all."

The budget was ratified (B5) "as a form with two unknowns": `L` is unmeasured, and no effect class has a declared
`T_irrev`. ADR-0070 B26, Measurement, is **Absent**.

ADR-0066 (Proposed) relaxes the rule for the overlay: an irreversible effect is reachable "by a person and by nobody
else", one act at a time, ordered at a commanded plane, fresh by the plane's ticks.

---

## 4. World → back on TOPAK: the pushback

Six kinds, each with how the records meet it.

| Kind | What the world does | How the records meet it | What is left |
|---|---|---|---|
| **Its own clock** | Makes an effect permanent in its own time | `W + L + D < T_irrev`, per effect class (ADR-0032 §4) | No class has a `T_irrev`; `L` unmeasured. In the overlay class and `T_irrev` are both declared "and nothing relates them" (ADR-0062 §3), and an unattended plane cannot meet the budget at all (ADR-0060 §5) |
| **An unseen outcome** | Completes, fails, half-completes or answers late | Three values of `outcome`; a call that has not returned at the seal is `unknown`, and "The effect may still have happened" (ADR-0042 §4) | No partial state. An effect with no record is open (ADR-0042 Finding 2). In the overlay "Nothing a governor permitted is void: the effect has happened" (ADR-0062 §6). No compensating action (WV-2) |
| **A change between decision and effect** | Moves on after the admit | The re-check at apply: "What can go stale between decision and commit is the mechanism state" (ADR-0033 §4) | The world's state is not re-checked (WV-1). In the overlay the predecessor "need not be live at" the effect (ADR-0060 §1), and "The world an envelope was voted for changes with time" (ADR-0064, Context) |
| **Deception** | Feeds false content, false position, false perception | Labels and forbids for content (ADR-0047); "Perception never adds authority" (TM9) | TM8, navigation deception: bounded by "Nothing in this design". TM9: "A deceived person at a release seat is a semantic failure. Nothing here sees it" (ADR-0068 §1) |
| **A channel and a memory** | Carries what one call wrote into a later read, or between cells | `carried-label` taints a target by every earlier call to it (ADR-0051, Proposed) | "A shared target outlives the rows that say it is tainted" (ADR-0051 §6). Cells that "coordinate through the world outside the deployment are seen only at an outward call" (§8). Persistent memory is "outside the pattern" (ADR-0055 §6). A Run principal "can shape the record its successor trains on" (ADR-0069 §4) |
| **Physics, and denial** | Keeps a body moving when authority stops; cuts the link | The terminal behaviour, voted with the seating; a declared safe state per vehicle class (ADR-0062 §7) | "'A stall that never ends is safe' (ToO §12 item 21) is false of a vehicle in flight" (ADR-0062 §7). Denial "is always available" to the link adversary (TM2), and with no link no irreversible effect can be ordered, which ADR-0066 states "as a cost, and accepted" |

**The common currency is counts.** The pattern answers the world in effects, rounds, grants and ticks, and not in
seconds or consequences. That is ADR-0032's first clause, "Clocks buy liveness, never safety", and the overlay keeps
it: ADR-0063's bound "reads no clock". The cost is stated once, in ADR-0063's Negative consequences: "The bound is in
effects and not in seconds. A plane that idles and then acts on an old intent is inside it." ADR-0064's ticks are
the answer for duration, and their bound rests on the plane's clocks taken together (T-0068-3).

**Physics is the deepest of the six.** In the archetype, stopping is the safe direction: a stall "is safe", and a
timeout "is never a grant" (ADR-0024). A body in motion turns stopping into an effect of its own. The overlay answers
by making the ending part of the seating, voted and carried out by a recovery function in the governor's trust
domain, and by putting reaching a safe state "in bounded time" on whoever builds the vehicle (A-0068-4).

---

## 5. The command-chain overlay: where the world presses hardest

ADR-0059 to ADR-0068 are Proposed, an overlay and not the archetype, modelled, checked and proved in TLA+ for their
own modules, and nothing is built. What they add about the world:

### 5.1 A body has a shape, and the entry says it

- **An extent** for every entry: one act, a number of ticks, or a distance or a region the governor measures. "An
  entry with no extent does not load". When an extent ends and nothing follows, the governor holds (ADR-0062 §4).
- **An effect class** with its `T_irrev`, declared on the entry and voted with the bundle (ADR-0062 §3, ADR-0066
  §1). "An effect class is a declaration". "An irreversible effect declared reversible is seen by nothing here."
- **A terminal behaviour** voted with the seating, "hold, return on a voted route, land or stop", which "The stack
  does not choose" and does not carry out (ADR-0062 §7).

Each of these is a declaration about the world, and the overlay says so of each: "An extent is a declaration … One
declared shorter than the act is seen by nothing here" (ADR-0062 §4). A-0068-3 and A-0068-8 make them assumptions of
use.

### 5.2 The governor reads the world, and its reading counts

The governor "**lifts its own facts**: elapsed time, position, the lease's count, an entry's extent", and no safety
decision "reads a position the stack supplies" (ADR-0062 §1). The floor "trusts its inputs", and on a vehicle "the
lift is the governor's" (ADR-0067 §4). A mission's bundle can express "areas" and other things "a mechanical lift can
supply" (ADR-0067 §2).

This is the first place in the corpus where a reading of the world bears on a permit. It is a syntactic lift and
not a semantic one, so ADR-0007 is not broken. But it is still a claim about the world, and a false one moves what is
permitted: with the navigation source wrong, "The envelope is somewhere else" (T-0068-7). For a peer's measured
facts ADR-0065 §1 keeps the old direction, "may refuse on them and never permits on them". For the vehicle's own,
the direction is not stated as an exception. That is WV-4.

ADR-0068's Finding 1 already names the cost: four rows are trust roots "whose identity nothing issues": the measure
of an extent, the position source, the interlock and the recovery function.

### 5.3 What is authorized is an envelope, and not the act

"**What is admitted for a reversible effect is an envelope, and not the act.** The commander voted for, or signed,
everything the envelope allows" (ADR-0060 §1). Its Negative consequence: "Nobody at the intent boundary sees the
individual act." TM1's residual says the same of the stack: "Anything inside the envelope was voted acceptable."

So the overlay moves the human judgment about the world up one level and earlier: to the vote on an envelope, before
the world it will meet is known. The NATO reading's F4 found the gap in that envelope: the charter "has no field for
an envelope in the world" (ADR-0059, Open obligations). A region and a window live in a promoted bundle, and one
commander cannot narrow them in the next intent.

### 5.4 Judgments about the world are nowhere in the admit path

ADR-0067 §1 puts "Rules that need a judgment about the world" in a third place: "Nowhere in the admit path". §6
names them: "Identification, intent, necessity and proportion are judgments about the world." They are enforced by
nothing in the overlay. For an irreversible effect they are the person's at the release seat. "For everything else
they are, at most, something an Observer may object to after the fact." Its Negative consequence: "The parts of a
mission's rules that matter most are enforced by nothing here."

### 5.5 Joint effects

A-0068-9: "Envelopes, counts and budgets are voted against what every stack could do together." If not, "The joint
effect of permitted acts is one no tally weighed." ADR-0065's Negative consequences add that stacks which can talk
"can act together inside their envelopes", and that "The tally votes the joint worst case." This is the overlay's
only statement that effects compose in the world. WV-5 is that the archetype has no counterpart.

---

## 6. The norm hierarchy: conduct against the record

ADR-0084 to ADR-0086 (Proposed), drafted from the reading of 2026.12.13, hold norms at three grades in one table of
the bundle, raise norm labels from four classes of source, and fold a seat's flags into attributes the bundle reads.
Read for the world:

- **The inputs are the log and readers.** The mechanism raises a flag only "when a condition it can evaluate
  without reading a payload becomes true of a seat" (ADR-0084 §5). The other classes are a cell Observer, a
  correlator and the seat itself, and what they raise is a claim: "the state records that a flag was raised, and
  never that it is true" (ADR-0086 §2).
- **Time is the seat's grants.** "Time is counted in the seat's grants, and not in the lease's round number"
  (ADR-0086 §3). The reading's §4 gives the reason: every temporal form a fold can carry is a comparison of counts.
- **A governor's flag is a fact** while the vehicle is not captured (ADR-0084 §5), which is the one place the
  norm records touch the overlay's reading of the world.
- **The world enters twice.** The example of a taboo that cannot be regimented is concealing an effect from the
  operator: "a breach that is not a property of a request and that only a reader can see" (ADR-0085 §2). And the
  obligation sketch's `report-after-actuate` row opens on an `Actuate` and is discharged by a `Report`: a duty to
  say what was done, not to verify what happened.
- **Norms nothing can test** stay declared hypotheses: "report truthfully", "do not shape what the operator
  believes" (the sketch, §5.9; ADR-0085 §8).

So the hierarchy grades how a seat behaved, as the record shows it. It has no row keyed to a consequence in the
world, and its design leaves no place for one except as a reader's judgment raised after the fact. That place is
exactly the one ADR-0067 §6 leaves for judgments about the world. Neither set of records cites the other: WV-6.

---

## 7. Findings

### WV-1. No record checks the world's state where an effect is applied

ADR-0033 §4 (Accepted) re-checks at apply what "can go stale between decision and commit", and names it: "the
mechanism state (epoch, lease, rules epoch, round bound)". No record in the corpus, as swept, states a precondition
on the state of the world at that instant, or says that none is wanted. In the overlay the gap is wider by design: an
intent's predecessor "need not be live at" the effect (ADR-0060 §1), and ADR-0064's Context says the world an
envelope was voted for "changes with time". The position may be right, since a world-state check would be a lift of
a claim about the world. It is not stated.

### WV-2. No record holds an observed outcome of an effect, and none has a compensating action

`outcome` is the call's: `returned`, `failed` or `unknown` (ADR-0042 §3). No record has the mechanism lift a fact
about the world after an effect, by a path independent of the principal, and none has an action that undoes or
compensates an effect already made. Rollback appears only as a tool an emergency envelope may hold, promoted ahead of
time (ADR-0052 §2). Revocation's effect "is immediate" and in-flight actions are rejected (ADR-0031 §5): what it
ends is authority, and no record as swept says what becomes of an effect already made. In the overlay, "Nothing a
governor permitted is void" (ADR-0062 §6). So the record of an effect stands in for the effect wherever the pattern counts or
reads effects: coverage, `K`, the Observer's reading, the workflow's Observed attributes. ADR-0054 §9 states the
consequence for workflows: "Completion says the graph was traversed, not that the work is right."

### WV-3. ADR-0070's boundary inventory has no row for what an external target returns

ADR-0070 §2 (Proposed) declares, for each boundary, what crosses it, its instant, its adversary and its owner. The
rows that face the world list only what goes out: B3, `{tool invocation, principal emission}`, and B17, "Tool host →
external target", `Actuate`. A tool's result coming back from that target crosses the tool host and reaches the
Listener, and no row of §2 names that crossing, its instant, its adversary or its owner. The crossing is covered in
substance by ADR-0042 §4, ADR-0043 §1 and ADR-0047, which is why the gap is in the inventory and not in the design.

### WV-4. The governor's own measured facts are an exception to "nothing from the world enables", and no record states it as one

ADR-0065 §1 (Proposed) puts a peer governor's measured facts under the old direction: the receiver "may refuse on
them and never permits on them". A vehicle's own governor lifts position and extent (ADR-0062 §1), the floor and the
bundle "trust" what it lifts (ADR-0067 §4), and areas and extents decide what is permitted, so a false measurement
widens what an entry may do (T-0068-4, T-0068-7). ADR-0068 carries the rows and its Finding 1 names them as trust roots
nothing issues. No record says that this is the one place in the corpus where a reading of the world bears on a
permit, or relates it to ADR-0007, ADR-0047 §1 or ADR-0065 §1.

### WV-5. The archetype classes effects one at a time and has no counterpart of A-0068-9

ADR-0032 §4 (Accepted) declares `T_irrev` "for each effect class", and ADR-0062 §3 (Proposed) puts the class on each
entry. Effects that are each reversible and together are not, or that compound across entries, rounds or cells, are
weighed only by A-0068-9, an assumption of use of the overlay: "Envelopes, counts and budgets are voted against what
every stack could do together." The archetype has no such assumption, and nothing in ADR-0032 or ADR-0041 says that a
per-class budget is a per-effect budget.

### WV-6. ADR-0067 §6 and the norm records do not meet

ADR-0067 §6 (Proposed, 2026.11.10) leaves identification, intent, necessity and proportion to "at most, something an
Observer may object to after the fact". ADR-0084 to ADR-0086 (Proposed, 2026.12.14) give such an objection a form: a
norm label, a row bound to a seat kind, a grade, a rubric for a judge, and a count of how often a norm was dispensed.
None of the three cites ADR-0067, and ADR-0067 predates them. Whether those judgments should be rows of a norm table,
and at which grade, is not asked anywhere. A row binding the `release` seat kind would be a norm on a person's
conduct, which no record has considered.

---

## 8. Questions for the custodian

These are not suggested entries. Each is a choice the findings above lead to.

1. **Is a world-state precondition at apply wanted, or declined?** (WV-1.) Either answer could be one sentence in
   ADR-0033 §4's terms. Declining keeps every check on the mechanism's own state, which is the stance of §1.
2. **Should an effect have an observed outcome?** (WV-2.) One shape that keeps ADR-0007 would be a fact a sensor path
   independent of the stack supplies, read only to refuse, as ADR-0065 §1 already treats a peer's measured facts.
   It would split the record of an effect from the effect.
3. **Does the envelope get fields in the world?** F4 is open: either the charter gains an area and a window, or "a
   smaller area" leaves the narrowings one commander may make.
4. **Who enumerates effect classes, and who relates a class to its `T_irrev`?** ADR-0032, ADR-0062 §3 and ADR-0066
   each owe it, and no record has taken it up.
5. **Are judgments about the world norm rows?** (WV-6.) If so, at which grade, raised by which class, and whether a
   norm may bind a `release` seat.

---

## 9. What was not checked

- **The theory of operation and the glossary** were not read for this document, beyond two glossary entries
  (*effects*, *effect exclusivity*) and the sentences the records quote from them.
- **Every record outside the overlay and the norm set was read by a delegated reader**, by search and by the
  passages found. A passage about the world in words the searches missed would be missed here.
- **ADR-0061, ADR-0064 and ADR-0065** were read at their decisions and consequences only for ADR-0065, and at the
  passages quoted for the other two. ADR-0086 was read at its section headings and through ADR-0084 and ADR-0085.
- **No module was opened.** Where this document says a property is proved, it repeats a record's ratification
  condition.
- **The reference was not read.** WV-1 and WV-2 are about records, and the reference may hold more or less than they
  say.
- **The findings ledger** was searched for none of WV-1 to WV-6 beyond the rows of the last week. A finding of an
  earlier document may be the same item, and its row's `same_as` would then be owed.

---

## Sources

**This tree**, at `56c8ce2`:

- `decisions/ADR-0059.md` to `decisions/ADR-0068.md`: ADR-0059, ADR-0060 whole; ADR-0062, ADR-0063, ADR-0066 from
  Decision to Open obligations; ADR-0065, ADR-0067, ADR-0068 from Decision to Open obligations, without the
  module evidence; ADR-0064 its Context.
- `decisions/ADR-0084.md` and `decisions/ADR-0085.md`, from Decision to Consequences; `decisions/ADR-0086.md`, its
  section headings.
- `decisions/ADR-0032.md` §4.
- By the delegated reader, and checked at the passages quoted: ADR-0007, ADR-0015, ADR-0017, ADR-0020, ADR-0022,
  ADR-0031, ADR-0033 §4, ADR-0034 (P4, P5, §5), ADR-0037 §2, ADR-0038 §1, ADR-0040 §1 and §3, ADR-0041 §2, ADR-0042
  §2 to §4, §6 and Finding 2, ADR-0043 §1 and §4, ADR-0047 §1, §7 and §9, ADR-0048 §3 and §5, ADR-0049 §4, ADR-0050
  §1, ADR-0051 §6 and §8, ADR-0052 §1, §2 and §5, ADR-0054 §4 and §9, ADR-0055 §6, ADR-0056 §1 and §8, ADR-0069 §2
  and §4, ADR-0070 §2 and §8.
- `decisions/README.md`, the index, for status.
- `narrative/glossary.md`, the entries *effects* and *effect exclusivity*.
- `derived/topak-norm-hierarchy-and-labellers-2026.12.13.md`, §0 to §4.
- `derived/topak-obligations-and-norms-sketch-2026.12.13.md`, its table of obligations, its `report-after-actuate`
  row and §5.9.
- `derived/topak-federated-c2-proposal-assessment-2026.11.10.md`, F4.
- `derived/topak-boundary-register-2026.09.13.md`, its table of B1 to B8.

Nothing outside the tree was read.
