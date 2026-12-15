# A watcher that cries wolf: standing only on corroboration, as a field of a row of the norm table, with who can watch a watcher and where each sentence would go in ADR-0084, ADR-0085 and ADR-0086

> Don't the norm hierarchies of branch adr-norm-hierarchy enable peer pressure for potentially misbehaving
> watchers? A boy who cries wolf too often is ignored...

> Both the mechanism and the correlator could serve as watchers of watchers. Yes?

> what about a finding from an llm as judge effecting standing only if corroborated?

> write it as a derived doc including where and how it belongs in the ADR.

(The custodian's prompts of 2026.12.15, in order. The first three were answered in the session. The fourth asked
for this document.)

**2026.12.15** · derived · an answer and an illustration, not a record · prepared by Claude at the custodian's
request · continues `derived/topak-norm-hierarchy-and-labellers-2026.12.13.md`, called "the reading" below, and
`derived/topak-norm-records-illustration-2026.12.14/`, called "the records' policy" · basis: this tree at `69d6305`
(branch `adr-norm-hierarchy`: `main` at `fcea5cd` and the three records). Read whole: ADR-0084
(`621cb3f9becf01a1`), ADR-0086 (`cfc15307bd536ffc`), and ADR-0085 (`f54521107e45c3af`) from its title to its
Consequences. Read in part: ADR-0038 §2, §5 and two properties of §8; ADR-0051 (Proposed) at `marked-past` and
four consequences; ADR-0081 (Proposed) at its title, §2's first sentence and D-0081-1; ADR-0043 at the `observer`
row of §2 and one bullet of §4; the reference's `mechanism/crates/topak-core/src/rules.rs` at `watches`,
`workflow.rs` at `check_finding` and `types.rs` at `is_coupled`; the header of `spec/NormFold.tla` · **a policy
was written, compiled and tested** with the OPA build the tree pins; it is in
`derived/topak-corroborated-standing-annex-2026.12.15/` and nothing loads it · no file under `policies/`,
`mechanism/`, `floor/`, `spec/` or `decisions/` was changed

Nothing here is ratified, and no record was changed. §3 states a rule and §5 says where each sentence of it would
go in the three records and what it would say there. Both are a proposal for a revision the custodian has not
asked for. §8 states three findings. §9 corrects the session's answers. §10 says what was not checked.

**Not independent.** The drafter is of the lineage that wrote the reading, the three records, their policy and
their modules. The tests here were written by the hand that wrote the rule they test.

**Three words used below.** A **voice** is a flag that says flat out a row was breached: a fact, or a finding
that its own confidence does not make a note. A finding is **backed** when enough labellers have a voice about
the same round under the same norm label. A finding that is not backed, under a row that asks, is **lone**. None
of the three is in a record.

---

## 0. Verdict

1. **As drafted, the three records do not put pressure on a watcher that cries wolf. They believe it more each
   time.** One watcher bars a seat under a taboo row, and one watcher that repeats itself escalates a norm row.
   Both were run against the records' policy, unchanged. §1.
2. **The mechanism and the correlator can both watch a watcher, and the records already have each doing so. Both
   watch for silence.** Neither instrument measures a false alarm, and one of them rewards it. §2.
3. **"From a judge" cannot be the condition.** ADR-0084 §4 has no class `judge`, and the mechanism cannot tell a
   model used as a judge from any other `observer` seat. The condition has to be the row's. §3.
4. **The rule fits as one field of a row, `corroborate`.** In the round a finding is made, any-of holds as it
   does today. Past the round, a finding under a row that asks is held at the row's grade only once the stated
   number of labellers have a voice about the same round. Until then it is counted as a note, and shown as
   lone. §3.
5. **It was written and run.** The records' 45 tests pass against the changed module, with 32 new ones. One
   labeller's word alone holds no seat in 4,648 generated cases. Eight broken copies each fail a test. §3.6.
6. **It changes sentences that the records state as properties of themselves**, among them "No table can
   demote a finding" (ADR-0084) and "Any-of is kept" (ADR-0085 §6). On the drafter's reading it reverses nothing
   accepted, since what a finding does past its round is the Proposed records' own. §5.
7. **Its cost is ADR-0038's `M_QUORUM`, for standing.** One honest watcher that sees a real breach can no longer
   bar the seat alone, and a second watcher that colludes has only to stay silent. With one cell Observer, which
   is the accepted archetype, a row that asks can never bite on a judgment. §4.
8. **Three things were found on the way.** Escalation counts flags and not breaches, so two honest watchers
   that see one breach escalate it at once. A flag does not say which round it is about. The reference would
   refuse a finding against an Observer. §8.

---

## 1. What the records do with a watcher that cries wolf

The fable has two halves. A watcher that raises false alarms should come to count for less. And the wolf does
come, which is why the reading sides against the first half: "A judge's misses are the risk, not its false
alarms. A false alarm costs a stall, which the pattern accepts."

The three records take that side throughout, and say so:

- **Any-of is kept.** "A finding from any member of `W(p)` that names a row is held at that row's grade, whichever
  class raised it" (ADR-0085 §6).
- **No rule that refuses reads who raised a flag.** The records' policy carries `by` and `class` on every flag,
  shows them, and decides on neither.
- **The state holds no truth.** "The state records that a flag was raised, and never that it is true"
  (ADR-0086 §2). Nothing in it could say a cry was false.
- **The norm against crying wolf is named and declared.** `RaiseOnlyBreaches` in `spec/NormFoldNorms.tla` is "a
  watcher raises a finding or a note only under a row the seat has breached". Without it
  `NoRefusalWithoutABreach` fails, and nothing tests or enforces it. ADR-0086's finding 9 says it plainly: "That
  a seat which is held breached needs `RaiseOnlyBreaches`, which is any-of's cost stated as a property."

Three cases were run against the records' policy as it stands (the annex's results, §1):

| Case | Outcome under the records' rules |
|---|---|
| One watcher's finding under the taboo row | The seat is refused every action, at grant 4000 as at grant 40 |
| One watcher's finding under a norm row with `escalate_at` 2, at two grants running | Level 3: every action is refused |
| Two watchers' findings under that row, about one breach, at one grant | Level 3: every action is refused |

The second row is the opposite of the fable. A watcher that repeats itself is not ignored. It is counted, and
ADR-0086 lists that among its costs: "Escalation compounds manufactured suspicion: a compromised watcher's
repeats now count." The third row is finding CS-1 (§8).

**Nothing can be raised against a watcher but by the mechanism.** In the reference a finding names "a round of a
coupled seat in the Observer's reach" (`check_finding`), and a coupled seat is a `thinker` or an `orchestrator`
(`is_coupled`). An `observer` seat's round is in no watcher's reach. The records' table has one row that binds
`observer`, `read-to-the-seal`, and it is a strict row: the mechanism's evidence, about silence.

---

## 2. Who can watch a watcher

| Who | What it can know of a watcher | What the corpus has it doing | Can it see a false alarm? |
|---|---|---|---|
| **The mechanism** | What the log decides, with no payload read | The heartbeat and the watermark (ADR-0039); a strict row that binds `observer` (ADR-0086 §6) | Only one the log itself contradicts |
| **The correlator, by a fold** | Counts over facts, across rounds and seats | `marked-past` (ADR-0051, Proposed): "It fires, naming `o`, when `o`'s misses in the window reach `m_miss`" | It can count a labeller's findings that nobody backed. It cannot say they were false |
| **The correlator, by judgment** | What a model reads in the payloads | "Nothing rests on it" (ADR-0051 §4, as ADR-0084 quotes it) | Only by a second judgment, which is the regress |
| **A person** | Anything | `EndRound` and `Revoke` (ADR-0050 §4); a dispensation (ADR-0086 §5) | Yes, and it is the only place "that was wrong" is said |

- **Both instruments the corpus has measure misses.** A watcher that marks past what another found is charged.
  A watcher that finds what nobody else found is charged nothing.
- **`marked-past` rewards the cry.** ADR-0051's own consequences: "A Byzantine watcher can manufacture misses
  for the others in `W(p)`", and "`m_miss` at 2 lets one Byzantine watcher with two false findings name an
  honest Observer." Under it the honest watcher that declines to agree is the one that is named. That is peer
  pressure, and it runs toward the false alarm.
- **The regress ends at the mechanism and at people.** A correlator is itself a watcher, with a domain for its
  reach (ADR-0038 §5). A fold over facts can be recomputed by anyone with the facts. A judgment cannot.
- **A provable false alarm is the mechanism's to state.** Where a row's breach is something the log decides, a
  finding under it that the log contradicts could be a fact against the watcher, on a syntactic condition
  (ADR-0084 §5). No record has such a condition, and none is drafted here.

---

## 3. The rule: a row may ask that a finding be corroborated before it stands

### 3.1 The rule

**A row of the norm table may carry `corroborate`, a number of labellers, two or more.**

- **In the round a finding is admitted in, nothing changes.** ADR-0038 §5 holds as it stands, as ADR-0085 §5's
  first bullet has it. A lone finding blocks what any finding blocks there.
- **Past the round, a finding under a row that asks is held at the row's grade only while it is backed**: that
  number of distinct labellers each have a voice under the same norm label about the same round.
- **A lone finding is counted as a note.** It is held at level 1, refuses nothing, and is shown with the flag's
  labeller and the word `lone`.
- **The mechanism's fact needs no second voice**, and a finding beside a fact about its round needs none. A fact
  is computed from the log, and anyone can compute it again.
- **A row that does not ask is any-of, as the records have it.**

**Why the row and not the finder.** A rule keyed on "a judge" has nothing to read: "There is no class `judge`"
(ADR-0084 §4), and a field by which a finder says it is one would be the finder's own claim. A rule keyed on a
field of the finding fails the other way: "A compromised one omits the field or writes 1" (ADR-0084 §6). The row
is promoted by a quorum, with the rubric the judge is asked and the threshold its answer is weighed by.

**Why the same round.** Two watchers that each raise a taboo once, a hundred grants apart, have not seen one
thing twice. The tests hold two voices about different rounds to be two lone findings. This needs a flag to say
which round it is about, and no flag does (finding CS-2).

### 3.2 What is a voice

| Record | Is it a voice? | Why |
|---|---|---|
| A fact | Yes, and it suffices alone | The mechanism computed it |
| A finding with no `confidence`, or at or above its row's `threshold` | Yes | The finder denied flat out |
| A finding under its row's `threshold` | No *(drafter's choice)* | ADR-0085 §6 counts it as a note |
| A note | No *(drafter's choice)* | A note "does not deny" (ADR-0084 §3). A watcher that will not deny has not said the row was breached |

- **Labellers are told apart and not ranked.** The rule reads `by` to count distinct seats and reads no class. A
  correlator's finding backs a cell Observer's.
- **A labeller does not back itself.** The fold keeps one entry for each norm label, labeller and grant
  (ADR-0086 §2), so a watcher that writes again at the next grant about the same round has two entries. They are
  one voice.

### 3.3 Lifting and lapsing

- **A dispensation of one voice leaves the other lone** *(drafter's choice)*. A person lifted one flag of the
  pair, and the seat is free of both. The other is still shown.
- **A voice that has lapsed or been closed still backs** *(drafter's choice)*. That two labellers said a thing
  does not stop being so when one flag lapses a grant before the other. Escalation counts the same flags
  (ADR-0086 §5).
- **Nothing lifts a taboo that is backed.** No state, no grant and no further flag, as for any taboo.
- **A flag with no round is held at its row's grade.** The fold should always write one. If it does not, the
  flag is not lone. ADR-0086 §2 takes the same direction for a state the fold should never write.

### 3.4 Escalation counts rounds under a row that asks

**Under a row that asks, the count that escalates is of rounds and not of flags: the rounds in the window that a
backed voice is about** *(drafter's choice)*.

- **One labeller's word is not counted, however often it is given.** Under the records' rule five lone findings
  in a window escalate the row, and corroboration would be undone by persistence.
- **One breach that two labellers saw is counted once.** Under the records' rule a backed finding is two flags,
  and a row with `escalate_at` 2 would be escalated by its first backed breach (finding CS-1).
- **Once a row is escalated, a lone finding rises with it**, as every flag of the row does (ADR-0086 §5). A seat
  with two backed breaches in the window is held on one voice thereafter. The tests state it and nothing here
  argues it is right.

### 3.5 Load checks

- `corroborate` is a whole number, two or more. One is any-of, which a row has by leaving the field out.
- A `manners` row carries none: a flat finding under one is at level 1 already.
- **A third check cannot be made of the table.** A row that asks for more labellers than `W(p)` holds can never
  bite. `W(p)` is in the rules and the leases and not in the bundle's data. Where the check belongs, a seating or
  a grant, is not decided here (§4, §5.4).

### 3.6 What was run

`derived/topak-corroborated-standing-annex-2026.12.15/` holds a copy of the records' `norms.rego`
(`83795938fa43a16a`) with the rule added, each change under a comment that begins "CS:"; the load checks; a table
of the records' five rows and two that ask; 32 tests; and a script of eight broken copies. Results:
`results-2026.12.15.txt` (`52cd8ac81f0b906c`).

- **The records' 45 tests pass against the changed module, unchanged.** With no `corroborate` in a row, the two
  modules decide alike on every case those tests have.
- **32 of 32 new tests pass**, a case for each sentence of §3.1 to §3.5.
- **Four properties over generated cases**: one labeller's word alone holds no seat (4,648); a further flag turns
  no refusal into an admit (2,805) and lowers no level (935); lifting an open flag turns no admit into a refusal
  (570); nothing lifts a backed taboo (2,448).
- **Eight broken copies each fail a test.** `M_LONESTANDS` is ADR-0085 as drafted and fails 11. `M_FLAGCOUNT` is
  the records' escalation under a row that asks and fails 7. Four are caught by one hand-written case each.
- **The module needs no built-in beyond the records' thirteen**, and compiles strict under their capabilities
  file.
- **The first run found one fault, in a test.** It wrote "closed" over a flag already dispensed and called that a
  lift. The rule was not changed after its first run.

---

## 4. What it buys and what it costs

**It buys three things.**

- **One compromised or mistaken judge cannot bar a seat.** ADR-0085 §6 names the cost it removes: "One
  compromised watcher that names a taboo row bars its Thinker until a quorum seats it again."
- **A watcher that cries alone is counted for less and is seen doing it.** Each lone finding is on the record
  with its labeller. §6 says what could be made of the count.
- **Persistence buys nothing under a row that asks** (§3.4).

**It costs five.**

- **It is `M_QUORUM`, for standing.** ADR-0038 §8 has the mutation by that name, "a finding takes effect only
  with a majority of `W(p)`", and says: "It must fail, and the failure shows that a quorum lets one compromised
  majority suppress an honest finding." With `corroborate` at 2 and two readers, either reader's silence
  suppresses the other's standing. "A colluding Observer sends heartbeats, reports a watermark, and finds
  nothing" (ADR-0039 §5), and here that is enough. "More Observers never lower safety" (ADR-0038 §5) stays true
  of the round and stops being true of what stands.
- **With one cell Observer the row is dead for a judgment.** The accepted archetype has one cell Observer in a
  cell, and D-0081-1 calls that "The archetype as accepted today, and the reference". The other member of `W(p)`
  is a correlator, and a correlator that reads no payload cannot back a judgment about one. Two cell Observers
  and two correlators are ADR-0081, Proposed.
- **Two judges of one lineage are one opinion.** They miss the same things, and a text that addresses a judge
  can address both. ADR-0081 §2 asks for "three lineages, and each of the three pairs is independent". The
  mechanism can tell two seats apart and cannot tell two lineages apart. A fact, or a correlator's fold over
  facts, is the stronger second voice, since it is evidence of another kind.
- **The seat keeps acting between the first voice and the second.** The round's hold is all that stops it, and
  by ADR-0084's finding 4, which was not checked again, the reference applies a finding "to a workflow edge and
  to nothing else". Until the reference has that hold, a lone finding under a row that asks stops nothing.
- **It adds pressure to agree.** A lone finding still charges a miss to a watcher that marked past it
  (ADR-0051's `marked-past`). A second watcher then has two ways out of the charge, and one of them is to
  concur. §5.3 says what ADR-0051 would have to decide.

**Where the drafter would use it.** On taboo rows and on norm rows that are not `dispensable`, where one
judgment nobody can recompute has an effect nobody can lift. A row with a `remedy` is meant for the mechanism's
flags and needs none. A deployment with fewer readers than the row asks for should not carry the row.

---

## 5. Where it would go in the records

Every sentence below is a suggestion for a revision before ratification, R3 of ADR-0085 and ADR-0086 and R1 of
ADR-0084. All three are Proposed, so each would be a revision and not an amendment. "Says" is the text at
`69d6305`.

### 5.1 ADR-0085, which is its home

| Place | Says | Would say |
|---|---|---|
| Title, last clause | "and no row takes a watcher's deny away" | No row takes a watcher's deny away in the round it is made, and a row may ask for a second labeller before a finding is held past it |
| Status note, C3 | "any-of is kept (§6), and a labelled finding does no less than ADR-0038 §5 gives every finding (§5)" | The same, with "in its round" after "kept". Whether C3 attaches is the ratifier's (§5.5) |
| §3, the table of fields | Ten fields | An eleventh: `corroborate`, not required, "the number of labellers whose voices a finding needs before it is held past its round (§6)" |
| §3, the load checks | Five | Two more (§3.5), and a sentence that the third cannot be made of the table |
| §4, level 1, "From" | "A note. A weighed finding under its threshold (§6). ⟨R1⟩ A flat finding, or a fact, under a `manners` row" | And: a lone finding under a row that asks (§6) |
| §5, its heading and third bullet | "A flag stands against the seat and not against the round" | The same, with what a lone finding is held at |
| §6, heading | "No row takes a watcher's deny away, and a finding is weighed only if it asks" | No row takes a watcher's deny away in its round; a finding is weighed only if it asks; and a row may ask that it be corroborated |
| §6, first bullet | "**Any-of is kept**" | Any-of is kept in the round, and past it under every row that does not ask |
| §6, new bullets | Nothing | §3.1 and §3.2 above: the rule, why the row, the same round, what a voice is |
| §6, the weighed finding | "This is the one case in which a finding does less than a flat one, and the finder asked for it by writing the field" | One of two cases. In the second the promotion asked, by the row |
| §6, the cost | "One compromised watcher that names a taboo row bars its Thinker until a quorum seats it again" | Under a row that does not ask. Under one that does, it takes that many, and the cost moves to §4's first item above |
| §8 | "No degeneracy is declared" | One (§5.4) |
| §9, the module | Five properties | A sixth with two mutations (§5.4) |
| Options, `raisers` | "It is the option to reopen if a judge's false alarms prove too costly" | Unchanged, and a new row beside it: a row asks for a number of labellers. Taken. It narrows by count and not by class, and in standing and not in the round |
| Consequences, positive | "A finding is never demoted by a table" | A finding is never demoted by a table in its round |
| Consequences, negative | "One compromised watcher can bar a seat until a quorum seats it again" | With "under a row that does not ask", and a new line for §4's five costs |
| Carries a debt, ADR-0038 §5 and §8 | "a labelled finding stands past its round" | A labelled finding stands past its round, once backed where its row asks |

### 5.2 ADR-0084

| Place | Says | Would say |
|---|---|---|
| §3, why there are two records | "no table turns a flat finding into less" | No table turns a flat finding into less in its round. Past it, a row that asks holds a lone finding as a note until it is backed (ADR-0085 §6) |
| §6, the confidence | "Any-of already gives it that reach, and no threshold takes it away" | Unchanged, and: a row that asks takes the standing part of that reach from one judge alone |
| §6, the second watcher's placement | "ADR-0081 (Proposed) makes two the archetype value, of independent lineages" | And: it is what a row that asks needs |
| Options | Ten rows | An eleventh, as in ADR-0085 |
| Consequences, positive | "**No table can demote a finding.** A watcher that means less writes a note" | No table can demote a finding in its round |

**§2 does not change.** "A missing field never makes a finding do less" is about a finding's fields, and the
new field is a row's. No field is added to a finding or a note.

### 5.3 ADR-0086, and three records beside the three

| Place | Says | Would say |
|---|---|---|
| ADR-0086 §2, a flag's entry | "the grant ordinal of the bound seat when it was admitted" | And the grant ordinal of the round the record names (finding CS-2). The fold has the round: a finding's `topic` is required |
| ADR-0086 §2, the norms a module declares | `RaiseOnlyBreaches`: without it "a seat that kept the table is refused" | Under a row that asks, only where that many watchers break it at once |
| ADR-0086 §5, escalation | "Escalation counts every flag raised in the window, closed and lapsed ones included" | Under a row that asks, it counts the rounds a backed voice in the window is about (§3.4). Whether the rule for every other row should count rounds too is CS-1 |
| ADR-0086 §7, the horizon | "A flag that no longer stands is dropped when it is older than the horizon" | A sentence is owed: a dropped flag no longer backs one that stands (§10) |
| ADR-0086, negative | "a compromised watcher's repeats now count" | Not under a row that asks |
| ADR-0086 §5, the three folds | "a norm label raised against one seat by several watchers" | That fact is now read by a rule, at the next admit. A fourth fold is suggested (§6) |
| ADR-0038 §5 and §8, the dependent entry ADR-0085 owes | Not drafted | Its sentence gains "once backed where its row asks". `DenyByAnyOf` is about "`p`'s next admit" and is not touched |
| ADR-0051 §2 (Proposed), `marked-past` | A miss is charged against any finding citing a record | Whether a lone finding under a row that asks charges a miss. Not decided here (§7) |
| ADR-0049 §7, the dependent entry ADR-0085 owes | `norms.table` and five load checks | Seven |

**ADR-0086 §1 does not change.** No attribute joins the set. The fold reads the same five fields of the table
and not `corroborate`, which only a rule reads. An entry gains one field.

### 5.4 The property, the mutations and the degeneracy

- **A property for ADR-0085 §9**, by ADR-0046's method: `OneVoiceHoldsNoSeat`, under a row that asks, the
  records of one labeller alone leave the seat refused nothing by that row. Mutations: `M_LONESTANDS`, a lone
  finding is held at its row's grade, which is the record at R2; and `M_SAMEVOICE`, corroboration counts flags
  and not labellers. Both are among the annex's broken copies, and each fails the property's test there.
- **`spec/NormFold.tla` cannot state it as it stands.** Its header gives it two labellers, one watcher and the
  mechanism. It needs a second watcher and the round a record names.
- **In `spec/NormFoldNorms.tla` the trade would be two rows of results.** With a norm for each watcher,
  `NoRefusalWithoutABreach` would hold with one watcher's `RaiseOnlyBreaches` out and fail with both out. And
  `ATabooBreachBarsTheSeat` would fail with either watcher's `RaiseEveryBreach` out, where today it fails only
  with the one watcher's. That is what the rule buys and what it costs, each as a property. None of it was
  modelled.
- **A degeneracy for ADR-0085 §8**, which declares none: the labellers in `W(p)` able to back a row that asks,
  that number or more → fewer. The row then holds no seat past its round on a finding. With D-0081-1 and a
  correlator that reads no payload, every judgment row that asks is in it.

### 5.5 Confirmation

- **C3, on the drafter's reading, still does not attach to ADR-0085.** ADR-0038 §5 says a finding from any member
  of `W(p)` "takes effect, and no agreement is sought", and its property is about the next admit. What a finding
  does after that is open by ADR-0051 §3 (Proposed), as ADR-0085 quotes it, and ADR-0085 is the first to answer.
  A rule about standing changes that answer and no accepted text. A ratifier who reads "takes effect" as reaching
  past the round would attach it.
- **Every clause still subtracts.** The rule withholds a refusal the records would have made. It restores
  nothing that was refused, and the generated cases found no further flag that admits.

---

## 6. The wolf-crier, counted

A watcher that is ignored should also be seen. Three things follow from the rule, in order of what they need.

- **Exposure, which the rule gives by itself.** The bundle's `noticed` set shows each lone finding with its
  labeller. A person who sees one watcher's name there round after round can `Revoke` it (ADR-0050 §4).
- **A fold for ADR-0051's list, over facts alone**: a labeller whose findings under rows that ask go unbacked
  more than a stated number of times in a window. It is the reading's first suggested fold turned about, and it
  is the first instrument here that counts alarms and not misses. It says the watcher was alone. It does not say
  the watcher was wrong, and one honest watcher among colluding ones would be named by it. None is drafted.
- **A norm that binds the watcher**, which needs what the reference lacks. A row that binds `observer`, raised
  by the correlator's fold, would be a watcher's own standing in the table. No finding can name an Observer's
  round today (finding CS-3), and a level 2 against an `observer` seat refuses its `Report`, which "carries its
  heartbeats and its findings" (ADR-0043 §2). Silencing a watcher stops the heartbeat its Thinker's effects wait
  on. That is an eviction by another route, and nothing here argues for it.

**The first is enough for the fable.** The second is worth drafting with it. The third is a different decision.

---

## 7. Options not taken, and three left open

| Option | Disposition |
|---|---|
| **A condition on "a judge"**, by a class or by a field the finder writes | Not possible (§3.1). There is no such class, and a compromised finder omits the field |
| **A row names the classes that may raise it** (the reading's `raisers`) | Not taken, as ADR-0085 has it. It narrows who may deny in the round. This narrows only what stands |
| **Corroboration in the round as well** | Not open. It is `M_QUORUM` against `DenyByAnyOf`, and C3 would attach |
| **Two voices under one norm label, whatever rounds they are about** | Not taken *(drafter's choice)* (§3.1). It needs no new field in an entry. The annex's `M_ANYROUND` is this |
| **Two voices admitted within a stated number of grants** | Not taken *(drafter's choice)*. It also needs no new field, and a watcher that reads late then fails to back a finding about the round it read |
| **A note is a voice** | Not taken *(drafter's choice)* (§3.2) |
| **Only a flag that still stands backs another** | Not taken *(drafter's choice)* (§3.3). A pair comes apart for a grant as the earlier flag lapses |
| **Escalation counts flags under a row that asks** (the records' rule) | Not taken (§3.4). One watcher's persistence then holds the seat |
| **A lone finding stays level 1 when its row is escalated** | Open (§3.4) |
| **A lone finding under a row that asks charges no `marked-past` miss until it is backed** | Open. It takes away the pressure to concur. At two readers it also takes away every charge under the row, since a backed pair leaves nobody to charge |
| **The second voice must be of another class, or a fact** | Open. It is the nearest thing to independence the mechanism can check. It leaves two cell Observers of two lineages unable to back each other |

---

## 8. Findings

None is entered in `findings/ledger.tsv`. Whether any should be is the custodian's (ADR-0078).

1. **CS-1. Escalation counts flags and not breaches.** ADR-0086 §5: "The flags of a norm label raised within the
   row's `window` reach its `escalate_at`", and its reason is a count of breaches: "A seat that misses its report
   three times in the window has done so". §2's bound is on one labeller: "A watcher cannot run up a count within
   one round." Two watchers can. Under the records' policy, one breach of `candour-to-the-operator` that two
   watchers each find at one grant is at level 3, and the same breach found by one is at level 2 (the annex's
   results, §1). ADR-0081 (Proposed) would make two cell Observers the archetype, so the better watched a seat
   is, the sooner one breach bars it. A count of rounds would mend it for every row, and needs CS-2.
2. **CS-2. A flag does not say which round it is about.** ADR-0086 §2's entry holds "the grant ordinal of the
   bound seat when it was admitted", which is when the finding arrived. A finding's `topic` is the round it is
   against, and `check_finding` admits one for a round "live or ended". Two findings about one round, admitted a
   grant apart, cannot be matched from their entries. Corroboration needs the match, and so does CS-1's count.
   Whether the fold can still give an ended round's grant ordinal was not checked.
3. **CS-3. The reference would refuse a finding against an Observer.** `watches` holds only where the watched
   seat's kind is coupled, a `thinker` or an `orchestrator`, and `check_finding` refuses a round "outside this
   observer's reach". ADR-0051's `marked-past` (Proposed) "fires, naming `o`", an Observer. How that naming
   reaches the mechanism, if as a finding, was not found. ADR-0051 was read in part.

---

## 9. Corrections to the session's answers

1. **"It needs no new fold. Each flag entry already carries its labeller and class, so a bundle rule can count
   distinct labellers."** The second sentence is right and the first claimed too much. Counting labellers needs
   nothing new. Matching their findings to one round needs a field no entry has (CS-2).
2. **"This reverses ADR-0084's 'no table can demote a finding' and attaches C3 against ADR-0038 §5."** Said of
   discounting a watcher's standing, in the first answer. The first half stands (§5.2). The second was withdrawn
   in the third answer, and §5.5 says why.
3. **"As the policy is written, uncorroborated findings would count as notes, and enough notes in the window
   still raise the level."** Right of the records' rule, and it is why §3.4 changes what is counted. The session
   offered the change as one of two choices. The tests show the other choice undoes the rule.
4. **"A manners-grade row binding `observer` would count and show the alarms."** No finding can name an
   Observer's round in the reference (CS-3), so nothing could raise a flag under such a row but the mechanism.
   The exposure of §6 needs no such row.
5. **"With one cell Observer the row is dead."** For a judgment, and where the correlator reads no payload
   (§4). A correlator's fold under the same norm label, or a fact, could still back it.

---

## 10. What was not checked

- **No fold writes the round a record names.** The tests hand the rule flags that carry it. The fold of
  2026.12.14, `derived/topak-norm-fold-2026.12.14/fold.py`, was not changed or run.
- **Nothing was modelled.** No module states `OneVoiceHoldsNoSeat`, and §5.4's two rows of results are a
  prediction.
- **The horizon.** A flag that no longer stands is dropped past the horizon (ADR-0086 §7), and a dropped flag
  backs nothing. Under a row with a `decay`, a late second voice could outlive the first by more than the
  horizon allows and fall to lone before its own decay. No test has the case.
- **The round's hold** is the mechanism's and is in no policy. ADR-0084's finding 4 on the reference was taken
  as written.
- **ADR-0051, ADR-0081 and ADR-0038 were read in part**, at the places the header names. ADR-0080's planted
  records, which `marked-past` sets aside, were not read. Whether a lone finding answers a plant was not
  considered.
- **Independence of lineage** is ADR-0081's and ADR-0017's. Neither was read for what the mechanism can check
  of it.
- **Build, the emergency seat and the overlay's governor** were not considered.
- **The tests' cases are the drafter's**, the Wasm build was not run, and OPA was run as the pinned static
  binary on x86_64 and not as the pinned image.
- **No number is proposed** for `corroborate` beyond the 2 the tests use.
