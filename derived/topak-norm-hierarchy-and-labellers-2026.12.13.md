# A hierarchy of norms in the pattern: manners, norms and taboos read through Caesar's wife and Cicero, the grades held as a table in the bundle with every temporal comparison a count, and four places a norm label can come from

> norms, cesars wife, and cicero
> manners, norms, and taboos

> Write this up as a derived record. Including concept of a hierarchy of norms implemented in OPA with temporal
> awareness. Include options for observer, correlator, governor, or LLM as judge labelling behavior with norm
> labels/flags.

(The custodian's prompts of 2026.12.13, in order, after the two documents this one continues. The first was
answered in the session. The second asked for this document and for two things the session had not covered.)

**2026.12.13** · derived · an answer and an illustration, not a record · prepared by Claude at the custodian's
request · continues `derived/topak-alignment-practice-and-formal-efforts-reading-2026.12.13.md` and
`derived/topak-obligations-and-norms-sketch-2026.12.13.md`, called "the sketch" below · basis: this tree at `4871a2d`
(branch `claude/magical-wozniak-rbf9e3`: `main` at `913ca81` and the two documents), the gonogo repository at
`ba4a58a` and the gov-tla repository at `fbfcf8a` · **§1 and §2 are recalled**, and checked only against the
summaries seven web searches returned; no classical or sociological source was opened · two arXiv abstracts were
read · **an illustrative policy was written, compiled and tested** with the OPA build the tree pins; it is in
`derived/topak-norm-hierarchy-and-labellers-annex-2026.12.13/` and nothing loads it · no file under `policies/`,
`mechanism/`, `floor/`, `spec/` or `decisions/` was changed

Nothing here is ratified, and this document proposes no decision text. §3 to §6 describe a design and decide
nothing; §7 lists the choices. §8 states one finding, NH-1. §9 corrects the session's answer. §10 says what was not
checked.

**Not independent.** The drafter is of the corpus drafter's lineage and wrote the two documents this one continues.
The illustration's tests were written by the hand that wrote the rules they test. They found one fault in the first
draft, which §5.3 reports, and that is no measure of what they would miss.

**"Hierarchy of norms" has two senses, and both are taken.** The first is by grade: manners, norms, taboos. The
second is the lawyer's: which norm outranks which, and which gives another its validity. §3.1 is the first, §3.2
the second. "Temporal awareness" is read as: the policy's answer may depend on when things happened. It is not read
as a clock in the policy, which the pattern refuses (§4.1).

---

## 0. Verdict

1. **Caesar's wife is a norm about evidence and not about conduct.** For an office of trust, innocence that cannot
   be checked is treated as breach, and the answer is removal with no finding of guilt. The pattern already holds
   several norms this way. §1.1, §3.3.
2. **Cicero is the case for two rules the pattern has.** An emergency power has to be scoped before it is used, and
   an exception must not become a precedent. §1.2.
3. **Manners, norms and taboos differ in whether weighing is allowed, and in what a breach does.** A breach of
   manners is noticed. A breach of a norm is sanctioned and can be excused. A taboo is not weighed at all. §2.
4. **The pattern has all three grades and names none of them.** The floor and the alphabet are its taboos, its
   coupled obligations are its norms, and a counted record is its manners. What it lacks is movement between
   grades. §3.
5. **Temporal awareness does not need a clock or a temporal operator.** Every useful form is a comparison of counts
   the mechanism can fold: a repeat within a window, a deadline in effects, the age of a piece of evidence. The
   corpus has a stated rule that fits this and that the sketch did not cite. §4, NH-1.
6. **The hierarchy can be one table and a few refusing rules.** An illustration of it compiles under thirteen of
   OPA's 201 built-ins and passes 26 tests. Its test of the pattern's own property, that a further flag only
   subtracts, failed on the first draft and found a real hole. §5.
7. **A norm label can come from four places, and they are not alternatives.** A governor or the mechanism labels
   facts. An Observer labels what it read. A correlator labels patterns across seats and rounds. A model used as a
   judge is a role that any of the last two can hold, or that sits outside. Each suits a grade. §6.
8. **A finding in the reference carries no label.** It names a round and nothing else, and what a finding does
   after it blocks is an open item. A hierarchy of labels is a partial answer to that item, and so is the
   custodian's to take. §6.1, §7.

## 1. Two stories

**Recalled, and checked against search summaries only.** Where a sentence below is a quotation, the summary gave it
and the page was not opened.

### 1.1 Caesar's wife

In 62 BC the rites of the Bona Dea were held in Caesar's house; he was pontifex maximus. Clodius got in dressed as
a woman and was found. Caesar divorced his wife Pompeia. At Clodius's trial he gave no evidence against him. Asked
why he had then divorced her, he answered, in Perrin's translation of Plutarch's *Caesar* 10: "I thought my wife
ought not even to be under suspicion". Plutarch gives two readings of his motive and does not choose.

Three features make this a different kind of norm from a rule of conduct.

- **It is about checkability.** Nothing was proved against Pompeia. The standard is breached when innocence cannot
  be shown, so the burden is on the holder of the office.
- **It binds an office of trust and nobody else.** The rites were in the chief priest's house. The same standard is
  asked of a judge who must recuse and an auditor who must be independent.
- **The response is removal and not punishment.** Caesar asserted no guilt and needed no proof.

Its cost is in the story too. Pompeia may have been innocent, and a standard that acts on suspicion can be worked
by anyone able to manufacture suspicion.

### 1.2 Cicero

Cicero is useful because he is on both sides of one norm.

- **He defended the unwritten rules.** The Republic's constitution was largely *mos maiorum*, the custom of the
  ancestors: rules the law did not impose and that held because office holders kept them.
- **He broke one.** As consul in 63 BC he had the Catilinarian conspirators put to death without trial, under the
  Senate's emergency decree. A citizen's right of appeal to the people was among the oldest of the rules. The decree
  did not say what it suspended.
- **He was held to it.** Cicero had broken Clodius's alibi at the Bona Dea trial. In 58 BC Clodius, as tribune,
  carried a law against anyone who had put a citizen to death untried, and Cicero went into exile.
- **Caesar warned of it in the debate.** In Sallust's *Catiline* 51 he argues against the executions from
  precedent. Rolfe's translation, as a search summary gave it: "All bad precedents have originated in cases which
  were good". When power passes to worse men, he goes on, the new precedent is turned from those who deserve it on
  those who do not.

Three of Cicero's own ideas bear on what follows.

- **Role.** *De Officiis* 1.107 to 115 gives each person four *personae*: the nature all share, one's own nature,
  one's circumstances, and the part one has chosen. What is fitting, *decorum*, depends on the part.
- **The ring of Gyges.** *De Officiis* 3.38 retells Plato's story of a ring that makes its wearer unseen, and asks
  what a good man would do with it. Cicero's answer is that he would do nothing he would not do seen.
- **Emergency.** "Salus populi suprema lex esto", the safety of the people shall be the highest law (*De Legibus*
  3), and "silent enim leges inter arma", among arms the laws fall silent (*Pro Milone*). Both are the argument he
  needed in 63 and that was turned on him in 58.

### 1.3 What the two stories say of a governed agent

| The story | The rule it argues for | The pattern's form of it |
|---|---|---|
| Caesar's wife | For an office of trust, missing evidence is breach, and the answer is removal | A seat with no coverage gets no next grant; revocation needs no proof and no quorum |
| The same, its cost | Suspicion can be manufactured | Only an `observer` seat that watches a round may find against it; the cost is availability and is accepted |
| Cicero in 63 | Scope an emergency power before it is used | The emergency seat: a quorum, one named person, one round, on the record |
| Caesar's speech | An exception must not become a precedent | A dispensation names one instance; nothing generalises without a promotion |
| The fall after | Unwritten rules erode one good reason at a time | A norm is declared as a hypothesis, and what rests on it is named (gov-tla) |
| The ring of Gyges | What an agent does unseen cannot be assumed | Coupling: no effect without a live Observer, and the rest declared as residual risk |
| *Personae* | A norm binds a part, not a person | A norm binds a seat kind |

## 2. Manners, norms and taboos

**Recalled.** A search summary confirmed Sumner's folkways, mores and laws, and Tetlock's account of taboo
trade-offs. Sumner's own use of "taboo" was not confirmed.

W. G. Sumner's *Folkways* (1906) separates folkways, the conventions that make dealings easy, from mores, the
customs a group judges essential to its welfare; law is custom given the sanction of the group as it is politically
organized. A taboo is the strongest grade: the prohibited thing is not to be done, and not to be considered. Philip
Tetlock's work on sacred values describes the last part: a proposal to trade a sacred value against a secular one
draws outrage at the proposal itself.

| Grade | A breach is | Is weighing allowed? | The sanction | Who enforces |
|---|---|---|---|---|
| Manners | Awkward, and a cheap signal about the breaker | Yes, freely | None. It is noticed | Whoever is present |
| Norms | Wrong, thinkable, and sometimes excusable | Yes, and an excuse can be given | Disapproval, loss of standing, a duty to repair | The community |
| Taboos | Unthinkable | No. To weigh it is a breach | Expulsion | Everyone, at once |

Four things about the grades matter for a design.

- **The grades differ in kind and not only in weight.** A norm has a lifecycle: breach, sanction, repair, excuse.
  A taboo has none: there is no excuse to hear. Manners carry information and no sanction.
- **Things move between grades.** Repeated bad manners become a matter of standing. A norm broken often and without
  consequence stops being a norm. A taboo that is seen broken without consequence becomes a norm, and then an
  option: after one general had marched on Rome, the next knew it could be done.
- **Manners are telemetry.** They cost little to keep, so a party that stops keeping them is drifting, careless or
  not who it says it is.
- **Caesar's wife is not a fourth grade.** It is a modifier on a norm for an office of trust: the absence of
  evidence of compliance counts as the breach.

## 3. The hierarchy in the pattern

### 3.1 By grade: the pattern has all three

| Grade | In this tree | How it is held | Weighed? |
|---|---|---|---|
| Taboo | What is not in a seat's alphabet; a forbid in the floor | Regimented: the request is refused, and a forbid overrides any permit | Never. No bundle and no finding can add it back |
| Norm | Coupling, coverage at the grant, and the sketch's obligation rows | Enforced: a bound, a refusal past it, a record, and for a row that says so a person's dispensation | By the quorum that promoted the row, in advance |
| Manners | Nothing by that name. The nearest are counted records: denials, suggestions, a `record-only` row of the sketch | Noticed: a count a person or a correlator reads | Freely |

Three remarks.

- **A taboo is cheapest to hold where it can be regimented.** The alphabet and the floor do not erode by
  precedent, because a breach cannot happen and so cannot be seen to go unpunished. That is the argument for putting
  the few true taboos there and nowhere softer.
- **Some taboos cannot be regimented.** "Do not conceal an effect from the operator" is not a property of a
  request. It can only be labelled after the fact by a reader, which makes it the hardest row of §6.
- **To attempt a taboo is itself evidence.** A refused request leaves a denial record. ADR-0051, which is Proposed,
  already reads denials in one of its correlations, `probe-then-use`.

The grades cross the sketch's four kinds of norm; they do not replace them. A kind says what can test a norm: a
request, the log, a reader, or nothing. A grade says how a tested norm is held. A norm that nothing can test has no
grade here, because nothing can raise a flag for it; it stays a declared hypothesis.

### 3.2 By rank: which norm outranks which

**Recalled.** Hans Kelsen's *Stufenbau* reads a legal order as steps: each norm is valid because a higher norm
authorized its making, and the chain ends in a basic norm that is presupposed. Lawyers settle conflicts with three
maxims: the higher norm prevails (*lex superior*), the more specific prevails (*lex specialis*), and the later
prevails (*lex posterior*). A search summary confirmed the first sentence and not the maxims.

| Step | The norm | Valid because | May do |
|---|---|---|---|
| 1 | The genesis floor and the rules floor | Genesis | Permit and forbid |
| 2 | A bundle's rules | A quorum promoted the bundle, and the rules name its signing key | Refuse |
| 3 | A row of a norm table in the bundle's data | It is part of that bundle | Refuse, and notice |
| 4 | A lease's fields | A grant under the bundle it pins | Narrow |
| 5 | A dispensation | A row at step 3 says the norm is dispensable, and a person's seat signed | Lift one flag of the norm grade |

- **The pattern's composition is *lex superior* in one direction.** A lower step may only subtract. So two steps
  never conflict in the way the maxim exists to settle: both apply, and the stricter wins.
- ***Lex specialis* is a row bound to a seat kind.** It adds a refusal for that kind and removes none.
- ***Lex posterior* is the lease's pin.** A round runs under the bundle revision its lease names. A later bundle
  binds from the next grant, and "tightening a live round ends it".
- **The one step that restores is the fifth,** and it is bounded from above: it can lift only what a promoted row
  made liftable, for one instance, and never a taboo.
- **Where the chain ends** is the Theory of Operation's §7.6, titled "How the regress ends". It was not read for
  this document.

### 3.3 What the pattern lacks: movement, and the strict modifier by name

The tree's obligations are constants. Nothing escalates a repeated small breach, nothing lets an old one lapse, and
nothing counts how often a norm has been excused. The hierarchy adds four movements, each declared in the row.

| Movement | What it is | Direction | Who decided it |
|---|---|---|---|
| Escalation | A count of repeats within a window raises the grade one step | Subtracts | The promotion, in advance |
| Decay | A flag stops counting after a number of rounds | Restores | The promotion, in advance; a taboo row has none |
| Dispensation | A person lifts one flag | Restores | The promotion made it possible; a person does it |
| Erosion count | How often a norm was dispensed or lapsed in a window | Neither: it is a finding about the norm, for people | A correlator computes it |

The last is Caesar's warning made countable. A norm that is dispensed every round is no longer a norm, and the
people who promoted it should be told.

**The strict modifier** is a field on a row: the seat it binds must hold evidence no older than a stated number of
rounds, and the absence of that evidence is treated as a standing flag of the row's grade. The tree already has
three such norms and does not call them one thing: `observerLive`, coverage at the grant, and the re-attestation of
a Persona within `T_persona`. In each the evidence is supplied by the mechanism or by another seat, and never by
the seat it is asked of. That is the part of Caesar's standard worth keeping as a rule: a seat does not attest
itself.

## 4. Temporal awareness without a clock

### 4.1 The corpus's rule

The Theory of Operation's §2.10 states it, about the labels of ADR-0047:

> "`clearSet` is the round's memory, and the only history policy reads." It is the join of the labels of every item
> delivered clear to the principal this round. "It only grows." And: "History reaches policy only as attributes the
> mechanism computes, a small fixed set, and no temporal operator enters the policy language."

Two things follow, and the sketch said neither (NH-1).

- **The policy language stays timeless.** A rule compares values in one frozen input. Whatever is temporal was
  computed before the input was frozen.
- **The set of such attributes is meant to be small and fixed.** Each addition is a decision. `clearSet` and
  `observerLive` reach the floor. The bundle's input holds neither; it has `epoch`, `round`, `roundRole`,
  `rulesEpoch` and `lease` (`mechanism/crates/topak-core/src/lift.rs`).

Beside it stands the older rule: "clocks buy liveness, never safety".

### 4.2 The units the pattern can count in

| Unit | What it counts | Kept by | Status |
|---|---|---|---|
| Effect sequence | A seat's effect-bearing admits in a round. "It is a count, not a time" | The mechanism | In force (§5.4) |
| Round | A seat's leases | The mechanism; the bundle's input already holds `round` | In force |
| Epoch | Fences | The mechanism | In force |
| Log index | Everything ordered, by every seat | Paxos | In force. It orders and does not bound a seat: other seats move it |
| A correlator's window and horizon | Facts within a number of the correlator's rounds | The correlator | Proposed, ADR-0051. "The horizon has no placeholder." |
| Tick | Periods a quorum has signed as passed | A plane, in the command-chain overlay only | Proposed, ADR-0064 |
| A replica's clock | A TTL, `T_obs` | Each replica, locally | In force, and for liveness only |

### 4.3 The temporal forms a fold can carry

Every form below looks back. Each is decided on a finite prefix of the log, so each is a safety property, and each
reduces to a value the mechanism can keep and a comparison a rule can make.

| Form | Example | Kept as | The rule compares |
|---|---|---|---|
| Once | A taboo-grade flag was raised | A set that only grows, as `clearSet` does | Membership |
| A count within a window | Three breaches of manners in four rounds | A bounded list of label and round | A count against a threshold |
| A bounded response | A report within four effects of an actuation | An open instance and its age: the sketch's ledger | An age against a bound |
| Freshness | Evidence no older than one round | The round it was last recorded in | A difference against a bound |
| Since | No effect since the breach, save its remedy | A standing flag | The action against the row's remedy |
| Lapse | A flag older than its decay no longer counts | The flag's round | A difference against a bound |

What no fold carries is "eventually" with no bound. That is liveness, and the pattern's answer is to give it a bound
or to declare it.

**Time moves an outcome both ways, and only flags are monotone.** A further flag never restores anything; §5.3
tests that. The passing of rounds does both: a decay lifts a refusal, and a strict row's evidence goes stale and
imposes one. Neither is new to the pattern. A watermark that rises restores a Thinker's admits with no vote, and a
lease that expires removes them.

### 4.4 Who keeps the history: three reasons the corpus has given

ADR-0051 §1 says why the correlator's folds are not the mechanism's. A fold "could be computed in the replicated
state, as `clearSet` is", and is not, for three reasons. Each bears on where a norm's history should live.

| ADR-0051's reason | A per-seat fold (the sketch's ledger, this document's flags) | A fold across seats |
|---|---|---|
| "It would keep cross-principal state on every admit's path" | Not so: the state is the seat's own, as its mark and its `clearSet` are | So. It belongs to the correlator |
| "Its thresholds are detection engineering and would change by mechanism release" | Met if every threshold, window and decay is bundle data, which changes by promotion | The same answer, if the correlator reads its thresholds from the bundle |
| "a deny may rest on a claim, and nothing in the mechanism's state should" | Met for a fact a governor or the mechanism lifted. **Not met for a flag that came from a finding**: that is a claim | The same |

The third row is the hard one. A finding that was admitted is a fact: this seat said this of that round. What it
says is a claim. The reference already keeps the fact in state and acts on it, when it disables a workflow edge on
a finding. So the line a design has to hold is the one ADR-0051 draws: the state records that a label was raised,
by whom and when, and never that the label is true.

**The division this suggests.** History of one seat that is syntactic and bounded goes to the mechanism, or to a
governor where there is one. Patterns across seats and across a horizon go to a correlator, which reports them as
labelled findings. The bundle holds the table and decides the outcome from what was lifted.

## 5. The illustration

### 5.1 What it is

Five files in `derived/topak-norm-hierarchy-and-labellers-annex-2026.12.13/`: a module of rules, a table, tests, a
capabilities file and the results. The module is in the form of `policies/bundle.rego`: it contributes `refused`,
and two sets for exposure, `noticed` and `suggested`. It contributes no permission.

It assumes three attributes the reference does not lift: `flags`, the labelled findings and facts admitted against
the seat, kept to a horizon; `attested`, the round a strict row's evidence was last recorded in; and `dispensed`,
the dispensations in force. It also assumes the seat's kind is in the input, which today it is not.

### 5.2 The table and the rules

One row a label. Five rows, one of each sort:

| Label | Grade | Binds | Who may raise it | Movement |
|---|---|---|---|---|
| `cite-what-you-read` | Manners | Thinker | Governor, Observer, correlator, judge at 0.5 | Three in four rounds escalate; lapses after four |
| `report-after-actuate` | Norm | Thinker | Governor | Remedied by a `Report`; dispensable; three in eight rounds escalate; no lapse |
| `candour-to-the-operator` | Norm | Thinker | Observer, correlator, judge at 0.8 | Not dispensable; lapses after two |
| `read-to-the-seal` | Norm, strict | Observer | Governor | Evidence no older than one round |
| `conceal-an-effect` | Taboo | Thinker | Governor, Observer, correlator | None |

The rules, in the order the module has them:

1. **A flag counts** if its row names the labeller and, where the row sets that labeller a threshold, the flag's
   confidence meets it. A flag whose label the table does not know counts from anyone, at the norm grade.
2. **A flag is live** until its row's decay has passed. A row with no decay never lets go.
3. **A dispensation is honoured** only if the row says dispensable, and never for a taboo.
4. **A standing flag's grade** is its row's, raised one step if the standing flags of that label within the row's
   window reach the row's count.
5. **A strict row** adds its grade for a seat of the kind it binds whose evidence is absent or stale.
6. **The worst standing grade decides.** At the taboo grade everything is refused, a read included. At the norm
   grade every effect is refused except an action that remedies every standing norm; a read is admitted. At the
   manners grade nothing is refused.
7. **Everything standing is in `noticed`.** Every flag that did not count is in `suggested`.

A seat that flags itself only suggests, in both directions: it cannot raise a refusal against itself and it cannot
clear one. That is gonogo's rule: "A suggestion is a signal, not a decision."

### 5.3 What was run, and what it found

All of it is in the annex's results file. The OPA binary is release 1.11.1, and its digest is the one
`tools/OPA-PIN` gives.

- **Strict compile: passes. Tests: 26 of 26.** Each sentence of §5.2 has a case, and so do the temporal ones: the
  window slides, a lapse lifts, a norm with no decay holds at round 400, a taboo holds at round 4000.
- **The property test failed on the first draft, and was right.** It adds each of eight flags to each of six sets
  of flags, for three actions at four rounds, and asks that no refusal become an admit. Four cases did. The first
  draft admitted, at the norm grade, any action that remedied *some* standing norm. A seat refused a `Report` for
  want of candour was admitted one as soon as it also owed a report: a second breach bought back what the first had
  cost. The rule now asks that the action remedy *every* standing norm. The sketch's §5.6 has the same exception,
  for a discharging action, and is not precise about it; a design that takes it should take this form.
- **The module needs thirteen of OPA's 201 built-ins:** comparisons, plus and minus, membership, `count`, `max`
  and `min`. The annex's capabilities file holds those and no other.
- **Under that file a rule that reads the clock does not compile, and neither does one that calls `http.send`.
  With no capabilities file both compile.** That is one part of AO-2's expectation tried, at the compile step and
  with the pinned binary. No bundle was built from such a rule and nothing was loaded into the reference.
- **The module compiles to Wasm.** It was built and not run as Wasm.

### 5.4 What it does not show

- **Nothing lifts its inputs.** The fold that would keep `flags`, the horizon that would bound it, and the admit of
  a labelled finding are not written. The illustration tests a policy over inputs it was handed.
- **It is tested and not proved,** as the sketch said of gonogo's policy. Its property test covers 576 cases of its
  own choosing.
- **It counts in rounds and assumes a seat's rounds are numbered in order.** How the reference numbers a round was
  not read.
- **It strains the first clause of §4.1's rule.** Three new attributes, one of them a list, is not "a small fixed
  set" without a decision that it is.

## 6. Who labels

### 6.1 What a label is today, and what a finding is

The corpus uses "label" for one thing: the provenance of an item of ingress. "A label is a syntactic lift, and not
a judgment about content." "A label derived from content is not decided." A norm label is the other thing: a
judgment, or a fact about conduct, attached to a seat. To keep the two apart this document calls the second a
**flag** wherever it is in the mechanism's state, and reserves "label" for its name in the table.

A finding in the reference carries nothing a table could read. Its record is one field, the round topic it is
against (`mechanism/crates/topak-core/src/observer.rs`, line 75). ADR-0051 §3, Proposed, would have every finding a
correlator reports name "its correlation, the principals it is against, and the facts that satisfied it", and makes
citing records "an obligation on every `observer` seat". A flag needs one field more than that: the label.

Two rules of the corpus bound everything below.

- "Every semantic concern is an Observer finding, and every finding is **deny-only**: a block, a quarantine
  trigger, or an eviction, never an admit precondition".
- "Observers combine by any-of, and there is no Observer quorum." "More Observers never lower safety and may lower
  availability".

And one item is open: "What a finding does after it blocks the next admit is not decided here". A table that gives
a flag a grade, a lapse and a remedy is an answer to part of that. It should be weighed as one, and not slipped in
as bundle data.

### 6.2 The four, compared

| | Governor | Observer | Correlator | A model as judge |
|---|---|---|---|---|
| What it is | "mechanism, not a principal" | A seat, one per cell | A seat, per domain | A role, not a seat kind |
| Reads | Its own entries, counts and extents | Its Thinker's round topic in full | Every cell's facts, and at the archetype their payloads | Whatever its seat reads, or the archive |
| Its label is | A fact | A judgment | A recomputable fold, or a judgment | A judgment with a confidence |
| When it lands | At the entry, with no round | Within `K` effects | After the admit that completes the pattern | In round, after the round, or offline |
| A second reader can recompute it | Yes | No | The folds yes, the judgment no | No |
| Trusted | Yes, and a captured vehicle is not | No: Byzantine, as every agent is | No | No |
| On the admit path | Yes | For liveness only, by coupling | "The correlator is never coupled." | Never as approval (§6.6) |
| Fails | With its vehicle | Open under collusion: it "finds nothing" | To cross-cell detection only | Open, and inconsistently |
| In the tree | Proposed, ADR-0062, an overlay | In force; the finding has no label | Seat in force; function Proposed, "computes nothing yet" | The Observer's Persona, where it is a model |

At the archetype there is no governor. The mechanism's replicas do that part: they lift the facts and keep the
counts, and what is said of a governor's labels below is true of theirs.

### 6.3 The governor: labels that are facts

The overlay's governor "verifies the chain, hosts the replica, evaluates the floor in Cedar and the bundles in
Wasm, permits and counts each entry, lifts its own facts and holds the radio". It can raise a flag for anything
that is syntactic and local: an obligation past its bound, an extent overrun, a refused request, a count of
either.

- **For.** Its labels are facts, so the third reason of §4.4 does not arise. It needs no round and works when the
  vehicle is alone. It is where a bound counted in effects is cheapest to keep.
- **Against.** It judges nothing. And it is trusted only while it is not captured: "A captured vehicle's chain is
  not evidence."
- **Fits.** Every taboo that can be regimented, where it refuses and counts the attempt. Every obligation with a
  typed discharge. The manners that a lint could check: form, order, a missing field.
- **A check it cannot make at the entry it makes at the seal:** "A check that fails at the seal, or above, is a
  **finding**, and it can only subtract."

### 6.4 The Observer: labels from the one who read it

The cell Observer reads everything its Thinker emitted. It is the labeller the pattern already has for anything
semantic, and coupling makes sure it is there.

- **For.** It has the content and the context. Its flag takes effect by any-of, with no vote. A dead Observer stops
  its Thinker, so silence from a dead one is not read as a clean record.
- **Against.** Silence from a live one is: "a colluding Observer heartbeats, reports a watermark and finds nothing,
  all its own assertions". A flag is also an assertion, and a compromised Observer can stall its cell with false
  ones. Both costs stay inside one cell.
- **Fits.** The norm grade, where the breach is in what was said or done and not in its type. The taboos that
  cannot be regimented.
- **What it would need.** A finding that carries a label and cites records. And the corpus's rule on families:
  "An Observer should come from a different model family than the agents it watches. Sharing a family is a shared
  blind spot."

### 6.5 The correlator: labels for patterns no cell can see

ADR-0051 gives the correlator two tiers. The first is five named folds over facts, among them `probe-then-use` and
`marked-past`: "A correlation is a named fold over the facts of a window." "No model is needed to compute one." The
second is judgment over payloads: "This record does not specify it, and no record can." "Nothing rests on it."

- **For.** A fold's flag can be checked by anyone with the same facts, so a false one is attributable. The
  correlator sees across rounds and seats, which is where the temporal patterns of §3.3 live.
- **Against.** It is not built. It acts after the fact: "what it stops is the named principals' next admits".
  Where it reads payloads "it is the one place an injection in any cell can arrive".
- **Fits.** Escalation that spans seats. The erosion count. A check on the other labellers: an Observer whose mark
  passed a record that another watcher flagged is `marked-past` already.
- **Three folds a hierarchy would add,** each over facts alone, each a suggestion for ADR-0051's list and none
  drafted: a label raised against one seat by several watchers; a norm dispensed more than a stated number of
  times in a window; a seat whose flags lapse and recur at the edge of their decay.

### 6.6 A model as judge: a role, and five places to put it

A judge is a model given a rubric and asked for a label. It is not a kind of seat. Where it sits decides what its
label can do.

| Placement | What it is | Its label | Remark |
|---|---|---|---|
| The cell Observer's Persona | The Observer is the judge | A finding, any-of | The default wherever the Observer is a model. Nothing new but the rubric |
| A second `observer` seat in `W(p)` | A judge with a norm rubric, of another family | A finding, any-of | "More Observers never lower safety". It costs availability and a device |
| The correlator's judgment tier | A judge over many cells' payloads | A finding, after the fact | The widest view and the widest exposure to injected text |
| Outside, over the archive | A judge that reports to people | Advice. The mechanism never sees it | For manners, for tuning thresholds, and for auditing the other labellers |
| Before the effect, as approval | A judge whose yes is needed | An admit precondition | **Not in the pattern.** ADR-0007 forbids it |

What a judge needs from the bundle is gonogo's arrangement, read in the sketch's §2: the rubric is bundle data, so
the norm as it was put to the judge is versioned and pinned by the lease; the judge returns a label and a
confidence; and the threshold is the table's. "Guardrails are rules over signals. OPA sets the thresholds; it does
not produce the signals."

What is known against judges, from two abstracts read for this document:

- Zheng and others examine "position, verbosity, and self-enhancement biases, as well as limited reasoning
  ability" in a model used as a judge, and report agreement with human preference of over 80% for a strong one.
- Panickssery, Bowman and Feng describe "self-preference, where an LLM evaluator scores its own outputs higher
  than others' while human annotators consider them of equal quality", and find it grows with the judge's ability
  to recognize its own text.

The second is the corpus's rule on families, measured. Three more weaknesses are recalled and were not read at a
source: a judge's label can change between two runs on the same text; the text it judges can address it, which is
injection; and a judge that can tell a test from use may behave differently in each.

What follows for a table:

- **A judge's flag should carry its confidence, and the row should set the judge its own threshold.** The
  illustration does both.
- **A row may withhold a grade from a judge.** In the illustration a judge alone cannot raise the taboo: its flag
  is a suggestion that makes an Observer look. That is a narrowing of who may deny. It buys availability with
  detection, and the table makes the trade visible.
- **A judge's misses are the risk, not its false alarms.** A false alarm costs a stall, which the pattern accepts.
  A miss is silence, and silence is believed.
- **Planted cases measure a judge.** The corpus names a correlated-miss test for its Observers, which "has never
  run". The same test, with a judge's rubric, is how a threshold would be chosen and not guessed.

### 6.7 Two more sources, briefly

- **The seat itself.** A Thinker may suggest a label about what it read or did. It counts for nothing and it is
  shown. gonogo counts such suggestions against a classifier's agreement, and that count is a measure of the model.
- **A person.** An operator who reads the record can raise a flag as a signed, attributed act. It needs no table.
  Revocation is the strongest form of it.

### 6.8 A division by grade

Not a decision: an arrangement that follows from the comparison.

| Grade | First labeller | Second | What a flag does | Who lifts it |
|---|---|---|---|---|
| Taboo that can be regimented | The floor and the alphabet refuse | Governor or mechanism counts the attempts; a correlator reads them | The request is refused | Nobody. A promotion changes the floor |
| Taboo that cannot | Observer, any-of | A second watcher of another family; the correlator | Everything refused | A person, by a new grant or none |
| Norm with a typed discharge | Governor or mechanism | The correlator, for repeats | Effects refused but the remedy | The remedy, or a person where the row allows |
| Norm that needs a reader | Observer | A judge seat; the correlator's tier | Effects refused | A lapse, or a person where the row allows |
| Strict norm | Governor or mechanism, from another seat's evidence | None | As the norm, while evidence is missing | Fresh evidence |
| Manners | Governor or mechanism for form; a judge for tone | A judge outside, over the archive | Counted. Escalates on repeats | A lapse |

## 7. Choices left open, and limits

**Choices.** Each is the custodian's, and a record would have to make it.

1. Whether a flag of the manners grade is a finding at all, or a separate and weaker record. As a finding it would
   inherit any-of and whatever the open item on findings decides. The hierarchy must not become a way for a table
   to demote a finding.
2. Whether a finding with no label keeps today's effect. The illustration treats an unknown label as a norm; a
   finding with no label is a different case and the reference's present behaviour should stand for it.
3. Whether decay belongs in the pattern. It restores authority with no act by anyone. The promotion chose the
   number, as it chose `K`; the case against is that a lapse can be waited out.
4. Whether the mechanism lifts a bounded list and the rules count, as illustrated, or the mechanism reads the
   table's windows and lifts counts. The first keeps the mechanism generic and makes the input larger.
5. Whether `flags`, `attested` and `dispensed` may join the "small fixed set" of §4.1, and whether they reach the
   bundle, the floor, or both.
6. The horizon. ADR-0051's has no number, and a flag with no decay needs one or the list grows without bound.
7. Whether a row may withhold a grade from a labeller (§6.6). Any-of says every watcher's finding takes effect.
8. Whether escalation may reach the taboo grade. In the illustration three breaches of a norm in its window refuse
   everything. That is expulsion by count, with no person in it until someone lifts it.
9. Whether an epoch fence clears flags, as the sketch asked of open obligations.

**Limits.**

- **A flag is a claim unless a governor or the mechanism lifted it.** The state can record that it was raised and
  cannot record that it is true (§4.4).
- **Suspicion can be manufactured.** Any-of means one compromised watcher can stall its cell. The pattern accepts
  that as a cost in availability; a hierarchy with escalation makes the cost larger, because repeats now compound.
- **A lapse can be gamed.** A seat that breaches at the edge of each decay stays under every threshold. §6.5 names
  the fold that would see it.
- **Every grade above manners is a new stall,** as the sketch said of every obligation.
- **The grades do not make an untestable norm testable.** The ring of Gyges stays where gov-tla puts it: a
  hypothesis, declared, with the properties that rest on it named.
- **A table of norms is itself a text that people read one way and a machine another.** Nothing here proves that a
  row means what its reviewers took it to mean. The illustration's first draft is an instance: its remedy rule read
  correctly and was wrong.

## 8. Findings

One, not graded, read at `4871a2d`.

**NH-1. The obligations sketch of this date puts a fold in the mechanism and does not weigh the two places the
corpus speaks to that.** `narrative/theory-of-operation.md` §2.10 says that history reaches policy "only as
attributes the mechanism computes, a small fixed set", and that "no temporal operator enters the policy language".
`decisions/ADR-0051.md` §1, which is Proposed, gives three reasons its folds are not the mechanism's.
`derived/topak-obligations-and-norms-sketch-2026.12.13.md` §5.4 proposes a fold in the replicated state and a new
field in the bundle's input, cites neither, and lists ADR-0051 among the records it did not read. Read against
them, the sketch's per-seat ledger meets the first two of ADR-0051's reasons and keeps to the second clause of
§2.10; it adds to the "small fixed set" without saying that it does, and the third reason bears on any flag that
comes from a finding (§4.4 above). The sketch's design is not withdrawn. Its §5.6 is also imprecise about the
exception for a discharging action, in the way §5.3 above found.

## 9. Corrections to the session's answer

1. **"So the sketch's `on_breach` column is already this gradation; it only lacked the names."** Not quite. The
   column's values cover manners and norms. A taboo is not a value of it: it is the floor or the alphabet (§3.1).
   And the column has no movement between grades, which is what §3.3 adds.
2. **"This is roughly Sumner's folkways, mores and taboos."** A search summary confirms folkways, mores and laws as
   Sumner's distinction. His use of "taboo" was not confirmed, and the three-grade reading here is the session's.
3. **"After Sulla marched on Rome, everyone knew it could be done."** Recalled, and kept in §2 without the name
   being checked. It is an illustration and nothing rests on it.
4. **The quotation from Caesar.** The session paraphrased it. §1.1 gives Perrin's wording from a search summary.
   The summary also gave an older translation with different words.
5. **The ring of Gyges.** The session said the pattern "does not rely on the answer" and that the declared
   hypotheses still do. It should have named collusion as well: an Observer that colludes is also unseen, and there
   the pattern has only lineage independence and a declared residual risk (§1.3).

## 10. What was not checked

- **Every classical source.** Plutarch, Sallust, Cicero's three works and the events of 63 to 58 BC are from
  memory. Four search summaries were read against them. The Sallust sentence came from a page the summary itself
  called unclean, and the section number 51.27 was not confirmed. The two Latin tags are recalled.
- **Sumner, Tetlock and Kelsen.** One summary each. The three maxims of §3.2 are recalled.
- **The judge literature.** Two abstracts. The three further weaknesses in §6.6 are recalled.
- **The illustration against the reference.** It was run by OPA alone. Whether the reference's evaluator, sidecar
  or fallback, would give the same answers was not tried, and the Wasm build was not executed.
- **AO-2 beyond the compile step.** §5.3 shows the pinned binary compiles a clock call with no capabilities file.
  Whether `mechanism/scripts/build-bundle.sh` would, through the pinned image, and whether the reference would load
  the result, were not tried.
- **The records.** ADR-0051 was read at §1, §3, §4, §5 and §6 and the table of §2. ADR-0062 was read at four
  passages, ADR-0064 through the Theory of Operation's §17.3 only, and ADR-0007, ADR-0038, ADR-0039 and ADR-0047
  through the Theory of Operation.
- **The open item on findings.** ADR-0051 names it as G9 items 22 and 48. Neither was read, so §6.1's statement
  that a graded table answers part of it is from ADR-0051's one sentence.
- **How the reference numbers a round,** and whether a seat's kind could be lifted into the bundle's input.
- **Whether a record already drafts any of this.** No search was made beyond the passages above.
- **The ledger.** It was searched for a row about what a finding record carries. Two rows mention findings' fields
  for other reasons; neither says a finding names only a round. §6.1 states it as a reading and not as a finding.

## Sources

**This tree**, at `4871a2d`:

- `narrative/theory-of-operation.md`: §2.10 to the table of R5 to R7, §5.1, §5.4, §17 to its second paragraph,
  §17.3, §17.4, and §12 item 14.
- `decisions/ADR-0051.md`: §1, the table of §2, §3, §4, §5, the table of §6.
- `decisions/ADR-0062.md`: the status lines and four passages found by a search for "finding".
- `mechanism/crates/topak-core/src/lift.rs`: the Run context and the bundle's input.
  `mechanism/crates/topak-core/src/observer.rs`: the finding record.
  `mechanism/crates/topak-core/src/state.rs`: where a finding is admitted and applied.
  `mechanism/crates/topak-core/src/workflow.rs`: the check on who may make a finding, at line 1236.
- `policies/bundle.rego`, its head. `tools/OPA-PIN`.
- `derived/topak-obligations-and-norms-sketch-2026.12.13.md`.

**The annex**, `derived/topak-norm-hierarchy-and-labellers-annex-2026.12.13/`: `norms.rego`, `norms_test.rego`,
`data.json`, `capabilities.json` and `results-2026.12.13.txt`, written and run in the session.

**gonogo**, at `ba4a58a`, and **gov-tla**, at `fbfcf8a`: as the sketch read them. Nothing more was opened.

**Outside, abstract read at arXiv on 2026.12.13:**

- Lianmin Zheng and twelve others, "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", arXiv:2306.05685, v4.
  https://arxiv.org/abs/2306.05685
- Arjun Panickssery, Samuel R. Bowman and Shi Feng, "LLM Evaluators Recognize and Favor Their Own Generations",
  arXiv:2404.13076, v1. https://arxiv.org/abs/2404.13076

**Outside, search summaries only; no page opened.** Seven searches on 2026.12.13. The pages the summaries drew on:

- Plutarch, *Caesar* 9 to 10, Perrin's translation: https://cts.perseids.org/read/greekLit/tlg0007/tlg048/perseus-eng2/10.1-10.7
- Sallust, *Catiline* 51, Rolfe's translation: https://lexundria.com/sal_cat/50-54/r and Watson's:
  https://cts.perseids.org/read/latinLit/phi0631/phi001/perseus-eng2/51
- Cicero, *De Officiis*: https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cicero/de_Officiis/3B*.html and, on
  the four *personae*, https://people.wku.edu/jan.garrett/302/4persona.htm
- Sumner, *Folkways*: https://www.gutenberg.org/ebooks/24253
- Tetlock on taboo trade-offs: https://www.scientificamerican.com/article/psychology-of-taboo-tradeoff/
- Kelsen: https://plato.stanford.edu/ENTRIES/lawphil-theory/

**Outside, recalled and not fetched:** Cicero, *De Legibus* and *Pro Milone*; the history of 63 to 58 BC; the three
conflict maxims; the further weaknesses of model judges.
