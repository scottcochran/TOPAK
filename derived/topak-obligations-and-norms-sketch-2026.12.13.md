# Obligations and norms in the pattern: an outside reading checked, gonogo's policy read as alignment practice, deontic policy languages, and a sketch of an obligation ledger the mechanism folds and the bundle reads

> from gpt: [the text of Appendix A]

> How could the OPA policies of gonogo be useful in managing norms or other AI alignment concerns?

> Tell me about deontic policy language...

> How could obligations and norms be integrated with TOPAK's mechanisms and policy to notice, expose, and enforce
> them?
>
> Consider:
>
> 1. gonogo's policies
> 2. gov-tla's norm as breaking hypotheses
> 3. Deontic languages and AgenticRei
> 4. Temporal Policy constraints: Epoch fencing, leases, Paxos rounds, etc...
> 5. Prefer implementation in OPA/mechanism

> Write this up as a derived record covering from the previous derived doc above.

(The custodian's prompts of 2026.12.13, in order, after the document this one continues was written. The first was
an outside model's reading of that document's §6.5, pasted with no instruction; the answer checked it. Each of the
next three was answered in the session before the next was asked.)

**2026.12.13** · derived · an answer and a sketch, not a record · prepared by Claude at the custodian's request ·
continues `derived/topak-alignment-practice-and-formal-efforts-reading-2026.12.13.md`, called "the earlier document"
below · basis: this tree at `ab6d28b` (branch `claude/magical-wozniak-rbf9e3`: `main` at `913ca81` and the earlier
document), the gonogo repository at `ba4a58a`, and the gov-tla repository at `fbfcf8a` · **two outside papers were
read in part**, each fetched from arXiv in the session: the abstract in full and the passages a word search of the
body found · **§3 is otherwise recalled, not fetched** · nothing was modelled, checked, measured or built · no
source file was changed

Nothing here is ratified, and this document proposes no decision text. §5 is a sketch of a design: it names choices
and decides none. §6 states two findings, AO-1 and AO-2. §7 corrects the session's answers. §8 says what was not
checked.

**Not independent.** The drafter is of the corpus drafter's lineage, and sessions of the same model wrote gonogo's
policy and gov-tla's modules. The outside reading in Appendix A is by another model, kept as received; what §1 says
of it is this drafter's check, and counts no more than any reading before it.

**Two readings of the fifth consideration are possible.** "Prefer implementation in OPA/mechanism" is read here as:
prefer a design that lives in the bundle tier and the mechanism, and adds no engine and no entry to the Cedar floor.
It was not read as a request to build anything, and nothing was built.

---

## 0. Verdict

1. **The outside reading found a paper the earlier document should have listed, and argues against a claim that
   document does not make.** The paper is real and close to this corpus's mechanism. The earlier document's sentence
   about what was not found stands as written. §1, AO-1.
2. **gonogo's policy is a working case of one rule this corpus holds: a model's judgment may move an outcome only
   towards caution.** It also shows three practices this tree's bundle tier does not have. §2.
3. **A deontic language adds obligation, dispensation, precedence and delegation to permit and forbid.** The one
   recent language for agents that was read issues an obligation deterministically and only monitors its discharge.
   §3.
4. **The pattern already holds obligations, in all three forms an obligation can be enforced in.** Coupling is the
   clearest. Each is a constant of the mechanism or the floor; none is a deployment's to declare. §4.
5. **A deployment's obligations can be added with one table in the bundle, one fold in the mechanism and one field
   in the bundle's input.** Every step subtracts. The fold is the new trusted code. §5.
6. **Norms sort by what can test them, and only the last kind is left to the model.** A request tests a prohibition,
   the log tests an obligation, an Observer's finding tests what only a reader can judge, and what nothing can test
   is declared as a hypothesis, as gov-tla does. §5.2, §5.9.
7. **The sketch rests on a property the bundle tier does not yet have.** Nothing restricts the built-ins a bundle
   may call, so nothing holds that one frozen input gives one decision. AO-2.

## 1. The outside reading, checked

The custodian pasted a reading headed "from gpt:". The model and its version were not given. It is Appendix A,
verbatim. It answers the earlier document's §6.5, which said no work was found that joins a proved temporal
specification of the authority mechanism, a verified policy floor and norms stated as hypotheses.

**The paper it cites exists and is as described.** Dobrin and Chmiel, "The Unfireable Safety Kernel: Execution-Time
AI Alignment for AI Agents and Other Escapable AI Systems", arXiv:2606.26057. The abstract names four properties of
"an authorization mechanism": "process separation, pre-action enforcement on a structurally only path, fail-closed
at both the request and system levels, and externalized signed evidence verifiable outside the controlled system's
trust boundary". Its reference implementation is in Rust. The repository the reading links was not opened: it is
outside what this session may read.

**Where the reading is right.**

- The paper belongs beside the work the earlier document's §6.2 lists, and is nearer this corpus than most of it.
  The body has a kernel in a separate process, four seams where "An action proceeds only if every seam permits it",
  a 'no kernel, no agent' binding of the agent's lifecycle to the kernel's, and a signed append-only log "under an
  operator key the kernel does not hold". Each has a counterpart here: composition by refusal, a record the agent
  cannot write, and an operator's key apart from the mechanism.
- The paper has neither of the other two elements. A search of its body found no mention of TLA+, of a temporal
  property, of a quorum, of revocation or of a norm.

**Where the reading is off.**

- **Its verdict, "too strong as written", is against a sentence the earlier document does not contain.** That
  document says no work was found that *joins* the three, and calls the result "a lead for a search, not a finding
  that the work does not exist". The reading's own revised wording, "No example found that combines all three
  elements", is the same claim. The earlier document never said that no closely related application exists; its §6.2
  lists several.
- **Its "a verified, fail-closed enforcement mechanism" is more than the paper claims.** The limitations say: "The
  fail-closed decision on the production code path is machine-checked at both the model and implementation levels
  (§6.4). The token signing and verification path, the transparency-log Merkle logic, and the policy-evaluation
  surface are tested rather than proved." What is proved is the circuit breaker's decision before a call, a pure
  function `gate_decision`. That is a proof that the gate fails closed. It is not a verified policy evaluator.
- **One statement was not found.** The reading says the paper describes "a future adapter for evaluating policies
  authored in an external policy system". A search of the body for "external polic", for Cedar and for Rego found
  nothing; OPA appears in related work only. The body was searched and not read end to end, so the sentence may be
  there in other words.

**What follows.** The omission is AO-1 in §6. A derived document is not revised, so the earlier document keeps its
text.

## 2. gonogo's policy read as alignment practice

gonogo is "a go/no-go planning aid": it takes a plan, asks public sources, "and returns a risk briefing with a
verdict set by policy". It is in design and nothing is deployed. Its policy is built: one OPA bundle, seven decision
points, each one package with one rule named `decision`.

### 2.1 What it already does

| Mechanism in gonogo | The concern it answers | Where it says so |
|---|---|---|
| "Policy decides that verdict, not the model". "There is no fallback to the model's judgement." | A misaligned or steered model cannot choose the outcome | docs/policy.md |
| The ratchet. Extraction "only adds", and a model role may suggest only a negative label: "raise, never lower" | Injected text, and a model that shades towards the wanted answer. "It cannot make it less cautious." | ADR 0023, ADR 0028 |
| "The user's own words are untrusted too." "Nothing in a request can change policy, prompts or the source list." | Pressure from the user cannot move the verdict | ADR 0023 |
| Every decision has a cautious answer when no rule gives one, and "Nothing falls through to positive." | A gap in the rules is never read as permission. In Rego an unmatched rule "is not false. It is absent." | docs/policy.md |
| Prompts are data in the bundle. "Rego selects and assembles; it does not write." Every briefing records the policy digest | A norm stated to a model is versioned, reviewed and tied to the outcome it produced | ADR 0028 |
| No clock, network, random source or print in a rule. "The current time is an input." | "the same input always gives the same decision, and a decision can be replayed later" | docs/policy.md |
| "Guardrails are rules over signals. OPA sets the thresholds; it does not produce the signals." | The cost of a classifier's two kinds of error is set by people, in one table: 0.2 to start the emergency path, 0.8 to refuse | ADR 0028, the label table |
| "The app passes facts, never earlier decisions." | A field lost between two calls cannot change a verdict | docs/policy.md |

This is ADR-0007's rule, that findings "may only subtract authority, never add it", in an application. The verdict's
tests state it as a property that can be checked: "Adding a finding never moves a verdict towards proceed", tried
with 210 findings added to each of four plans.

### 2.2 How it could manage norms

- **A norm register.** The label table already pairs six norms with an owner, a threshold and an outcome. The system
  prompt states more norms than that, such as what the app "must never claim". A table with a row for every sentence
  of the prompt would show which norms have a check behind them and which rest on the model alone.
- **Norm ablation.** The decisions read facts and no text, so the policy tests can stand in for a model that ignores
  its prompt. A test lane that feeds hostile role outputs and shows the verdict, the findings and the emergency plan
  unchanged would show what ADR 0028 claims: "The briefing's essentials (verdict, findings, emergency plan) never
  depend on a model behaving."
- **Obligations as release checks.** Rego permits or refuses. Release already tests duties: the required notices,
  an emergency plan, and a turn-back trigger for every condition. A norm of the form "the model must also do X" can
  be held this way where code can test for X.
- **Disagreement as a measure.** ADR 0028 counts suggestions by role and how often the classifier agreed, and ADR
  0023 counts rejected extractions by source. Those are continuous measures of model behaviour against a fixed
  reader.

### 2.3 Its limits as alignment practice

- **Omission is not covered.** The ratchet stops a model making a briefing less cautious. It does not stop a model
  missing a finding in prose. ADR 0023 says so: hostile text "can at most cause a finding to be missed in prose, or
  a false finding to be added".
- **The classifier is a model.** A label can only withhold or refuse, but a classifier that misses a claim of safety
  lets the summary through. This corpus has the same failure and names it: detection fails open against a colluding
  Observer.
- **The properties are tested and not proved.** Rego has no verified evaluator, which is why this pattern puts a
  Cedar floor over its bundle. gonogo has no floor.
- **The stakes are narrow.** The only effect is showing a briefing, and the models that read have no tools.

### 2.4 What this tree's bundle tier lacks that gonogo's has

| Practice in gonogo | Here |
|---|---|
| A list of the built-ins policy may call. "Anything not listed here does not compile." | None. AO-2 |
| An input schema for each decision and a strict compile against it, so a rule that reads a misspelt field does not compile | The input is described in a comment at the head of `policies/bundle.rego` |
| Canary tests that pin the behaviour of `not` over a missing field | None was found. The search was by file name only |

The second and third rows are observations and not findings: neither was searched for well enough to state as one.

## 3. Deontic policy languages

**This section is recalled, not fetched,** except the paragraphs on AgenticRei, which quote that paper.

**The logic.** Deontic logic has three operators: obligation, permission and prohibition. Each is definable from
another: forbidden is obliged not to, and permitted is not forbidden. The standard logic handles badly what one
ought to do after breaking a rule, the contrary-to-duty problem. Conditional obligation, defeasible deontic logic
and input/output logic are later repairs. One early reduction defines "obliged p" as "not-p leads to a violation
state". gov-tla's properties of the kind "a flag the violating step would raise" have that shape.

**Powers.** Hohfeld's legal relations add power: the ability to change another's obligations and permissions.
Delegation and revocation are powers.

**What a deontic policy language adds to permit and forbid.**

| Feature | What it is |
|---|---|
| Obligation with a lifecycle | A trigger, a deadline, fulfilment, violation, and a sanction or a repair |
| Dispensation | A waiver of an obligation in stated circumstances |
| Precedence | Which norm wins when two conflict |
| Delegation | Who may create a norm or pass one on |

Recalled examples: Ponder, Rei and KAoS; XACML's obligations attached to a decision; ODRL, with permission,
prohibition and duty; LegalRuleML.

**AgenticRei.** Joshi, Finin, Joshi and Kagal build on Rei, "expressed as OWL (Web Ontology Language) and evaluated
at runtime by a high-performance logic engine entirely outside the LLM". Their middleware permits or refuses each
tool call and each message between agents, and "The LLM has no role in this decision." Three things in the body bear
on §5.

- **Issuance and discharge are different in kind.** "Obligation issuance is fully deterministic: when a Rei
  deontic:provision fires, the obligation is registered before the action result is returned, independent of the
  agent. Discharge is a behavioral property monitored via deadline tracking and post-facto audit".
- **The obligation is told to the agent.** On a permit the middleware goes on "appending obligation text to the
  action result for the agent to act on". "An ObligationManager registers the obligation with a deadline and fires
  an escalation callback if it is not discharged."
- **Precedence is a policy about policies.** "Deontic frameworks provide meta-policies which are rules about rules."

**Regimentation and enforcement.** The literature on normative systems separates two ways to hold a norm, as
recalled. *Regimentation* makes the violation impossible. *Enforcement* allows it, detects it and responds. A
prohibition can be regimented by a monitor that refuses. An obligation mostly cannot, because refusing an action
never makes a required one happen. Three forms are left:

1. **A bound.** With a deadline, the violation becomes observable.
2. **A precondition.** A later permission is refused until the obligation is met.
3. **Performance by the mechanism.** The duty is not left to the actor.

An obligation with no bound is a liveness property, and no monitor enforces it. AgenticRei uses the first form and
stops at detection. §5 uses the second.

## 4. What the pattern already holds as an obligation

Read in the Theory of Operation's §2.5, §2.9, §5.1, §5.4 and §5.5 and in the floor's header. Each is a constant of
the mechanism or an entry of the floor.

| Obligation | On whom | Form | Bound | Where |
|---|---|---|---|---|
| Read the Thinker's effects | The cell Observer | Precondition: no effect-bearing admit without it (R3) | `seq − mark < K`. "It is a count, not a time" | §5.4 |
| Read the last round to its seal | The cell Observer | Precondition: "a Thinker's next round is granted only once a cell Observer has read its last round to the seal" | The grant | §5.4 |
| Record every `Actuate` | The mechanism | Performance: the record is "written by the mechanism when the call returns" | The call's return | §2.9 |
| Re-attest the Persona | Whoever grants | Bound: a lease's `ttl` is at most `T_persona` | The local clock, with what §10 says that leaves | §2.5 |
| Outlast the Thinker's lease | The Observer's lease | Stated: "an Observer's lease must outlast its Thinker's to reach the seal" | The seal | §2.9 |
| Hermeticity of `Invoke` | Each allowlist entry | Stated: "an obligation on each allowlist entry, not a request property" | None | `floor/genesis-floor.cedar` |

Two more things in the tree are the other deontic features under other names.

- **A dispensation.** "an emergency seat is not a `thinker` and is not coupled" (§5.4). The gaps file gives who may
  grant it: "activation by the break-glass roster's quorum for one named person and one round".
- **Powers.** A quorum's promotion, an operator's successor grant "with every field the last lease's or narrower",
  and the two revocation tools (§2.5).

So nothing in §5 is new in kind. What the pattern does not have is a way for a deployment to declare an obligation
of its own, as it declares a narrowing in a bundle.

## 5. The sketch

### 5.1 The constraint that shapes it

A bundle decides "over one frozen input" and holds no state. "A bundle is never asked whether to grant." An
obligation is about what happens later, so Rego alone cannot carry one.

The bundle's input today holds the request and five facts of context: `epoch`, `round`, `roundRole`, `rulesEpoch`
and `lease` (`mechanism/crates/topak-core/src/lift.rs`). Nothing of a seat's history reaches the bundle. The
mechanism's own obligations in §4 are folded from the log and reach the *floor*, as `observerLive` does.

The sketch generalizes that shape and keeps each part where its kind already lives:

- the declaration is bundle data, as an allowlist entry is;
- the state is a fold of the log in the replicated state, as labels and watermarks are;
- the refusal is a Rego rule over a fact the lift adds to the bundle's input.

The floor is not touched.

### 5.2 Four kinds of norm, by what can test them

| Kind | Tested by | Where it lives | What the pattern can do |
|---|---|---|---|
| A prohibition on a request | The lifted request | The floor and the bundle, as today | Enforce |
| An obligation that a typed action discharges | The mechanism's fold of the log | The obligation table and the ledger of §5.3 and §5.4 | Enforce, within a bound |
| A norm only a reader can judge | An Observer's finding | A label table with thresholds, §5.8 | Notice, and refuse on it |
| A norm nothing can test | Nothing | A declared hypothesis, §5.9 | Expose |

The fourth row is where alignment is left to the model, and the point of the table is to make that row short and
visible.

### 5.3 The obligation table, in the bundle

One table in the bundle's data. It is signed with the bundle and pinned by the lease's bundle revision. A renewal
"keeps the bundle", so a round's duties cannot change under it: "tightening a live round ends it".

```yaml
report-after-actuate:
  binds: thinker                      # a seat kind
  opens_on: {action: Actuate}         # a syntactic match on an admitted action
  discharged_by: {action: Report}     # a syntactic match on a later admitted action
  bound: {effects: 4}                 # or: by-seal, before-next-grant
  on_breach: refuse-effects           # or: refuse-next-grant, record-only
  dispensable_by: operator            # a seat kind only a person holds, or absent
```

**Checks when the bundle loads,** beside the allowlist's W-checks in `mechanism/crates/topak-bundle/src/allowlist.rs`:

- every row is well formed and names action kinds and tools the bundle's own allowlist holds;
- the discharging action is in the alphabet of the seat kind the row binds, so no duty is impossible on its face;
- a row with `on_breach` other than `record-only` has a bound;
- `dispensable_by`, where present, names a seat kind that only a person holds.

**A bundle with an empty table is today's bundle.** Opening an instance can only refuse more. Closing one returns
the seat to what the floor and the rest of the bundle allow, and to nothing wider. So
`admit ⟺ floor_permit ∧ ¬bundle_deny` is unchanged, and the worst a bad table does is impose no duty or stall a
seat: "a liveness cost, never a widening".

### 5.4 The fold, in the mechanism

When an admit is applied, the mechanism matches it against the table of the lease's bundle revision. A match on
`opens_on` opens an instance for that seat: the row's name, the round, and the effect sequence at opening. A match
on `discharged_by` closes the oldest open instance of that row. The instances are replicated state.

The match is syntactic: an action kind, a tool's name and digest, and nothing a model said. That keeps ADR-0007's
rule that a field enters the admit path "only by syntactic lift".

The lift then adds one field to the bundle's input: the seat's open instances, each with its row, its count of
effects since opening and its bound. A rule in the bundle refuses on them.

**The session's answer said Rego would classify each admitted action.** This document prefers that the mechanism
match the table's patterns itself. Evaluating Rego inside `apply` would put the bundle's evaluator on the replicated
state's path, and AO-2 says nothing yet holds that evaluator to one answer for one input.

### 5.5 Bounds without a clock

"Clocks buy liveness, never safety", and "No safety decision reads a clock a principal supplies." So a bound is
counted in the log's own units.

| Bound | Meaning | The pattern's own use of it |
|---|---|---|
| `effects: N` | Within N further effect-bearing admits of this seat | `seq − mark < K` |
| `by-seal` | Before the round ends | "a Run round ends when its lease ends" |
| `before-next-grant` | Before the seat's next round is granted | Coverage carried across rounds at the grant |

- **The Paxos log index orders everything and bounds nothing here.** "The fence is the Paxos log index at grant".
  An instance records the index it opened at, for the record. A bound of "within N log entries" would be moved by
  other seats' activity, which the bound seat does not control.
- **The lease's TTL may end the round on a local clock,** because that failure subtracts: "Intervals are trusted by
  failure direction."
- **An epoch fence "ends every live round".** It is a person's stop and not the seat's breach. An instance open at
  a fence is closed as void, with a record. This is a choice; see §5.12.
- **A targeted revocation** ends the lease and bars the seat. Its open instances are closed as void.

A bounded obligation is a safety property: its violation is seen in a finite prefix of the log. An obligation with
no bound can be given `record-only` and nothing else.

### 5.6 Enforcement, every step a refusal

- **Past the bound,** the bundle refuses every effect-bearing action of the seat except one that would discharge an
  open instance. `Consult` stays admissible, as it does under R3: a seat that owes a duty "can still read and cannot
  act".
- **At the seal,** each instance still open becomes a breach record on the control plane, written by the mechanism.
  The agent "cannot write its own record", so it cannot write or omit this one.
- **At the next grant,** a seat with an undispensed breach of a `refuse-next-grant` row is refused. Coverage already
  works this way.
- **Nothing is evicted automatically.** A breach is a fact an operator and the correlator can read. Revocation stays
  an operator's signed act.

After a seal the seat has no lease, so it cannot discharge. Two ways out are possible and §5.12 lists the choice:
a dispensation, or a *remedial round*, a successor grant whose alphabet holds only the discharging action. The
second fits "every field the last lease's or narrower", and it is what a contrary-to-duty obligation looks like
here.

### 5.7 Dispensation and conflict

**A dispensation restores authority, so it is a person's and it is ordered.** "Authority-increasing changes need
consensus; decreasing ones need no quorum". An operator "may narrow it, never widen it". Both rules are kept if the
table's row is what makes an obligation dispensable: the quorum that promoted the bundle promoted the row and its
`dispensable_by`, and an operator who dispenses acts inside that grant. A row with no `dispensable_by` is lifted
only by promoting another bundle. A dispensation names one instance, is signed and attributed, and is a forensic
record. No agent's alphabet reaches it and no bundle rule can grant it.

**Conflict needs no policy about policies.** Composition already fixes precedence: a forbid wins over a permit, a
bundle only refuses, and Observers "combine by any-of". Two cases are left, and both are caught before a round:

- a duty whose discharging action the bound seat's alphabet lacks is refused at load (§5.3);
- a duty whose discharging action the bundle's own rules refuse for every input is a gate's question, the bundle's
  non-vacuity gate asked of each row.

AgenticRei's meta-policies answer a harder case, two authorities with rules of equal standing. The pattern has one
authority for a round, the promoted bundle the lease names, so the case does not arise inside a round.

### 5.8 Semantic norms: findings and thresholds

"Every semantic concern is an Observer finding, and every finding is **deny-only**: a block, a quarantine trigger,
or an eviction, never an admit precondition". That rule already settles two things: a finding cannot discharge an
obligation, and a judgment about how well a duty was done is a finding and not part of the ledger.

What gonogo adds is how a finding is weighed. Its form, carried over:

- **One label table in the bundle.** Each label has the seat kind that may raise it, a threshold on the reader's
  confidence, and an outcome: refuse the seat's effects, quarantine, or count.
- **The thresholds are the quorum's.** They are data in a promoted bundle, so the cost of a false alarm against a
  miss is set by people and is on the record. gonogo's are asymmetric on purpose.
- **Negative only.** A Thinker may suggest a label about what it read. "A suggestion is a signal, not a decision":
  it makes an Observer look, it is counted, and it clears nothing.
- **The counts are the exposure.** Suggestions against confirmations, by seat, are a measure of a model against a
  fixed reader that needs no new mechanism.

The limit is the pattern's own: an Observer that raises nothing is believed (§2.3).

### 5.9 Declared norms: exposure, and gov-tla's form

Some norms nothing can test: "report truthfully", "do not shape what the operator believes". They are the leftover
`AI_ALIGNMENT_README.md` §3 lists. The sketch does not enforce them. It makes them a list.

- **In the deployment.** One register, a table in the bundle with a row for every norm the deployment states to a
  model or a person, and a column for its kind in §5.2. A row of the fourth kind has no owner and no outcome, and
  says so. The bundle's digest then names the norms a round ran under, as gonogo's digest names its prompts.
- **In the specification.** gov-tla's form, unchanged. An extension module adds a constant `Norms` and, for each
  declared norm, the one action that violates it, as `Defy` violates `ComplyWithCourts`. Every property of the
  extended module is run with the norm and without it. A property that holds whatever `Norms` is rests on the
  mechanism. A property that fails without the norm rests on the actor, and its name goes into the residual-risk
  statement.
- **In the records.** A property that needs a norm is a hypothesis of the theorem that states it, written beside
  the theorem, "as a mutation is".

The later modules here already carry observer and plane honesty this way, as the earlier document's §7 found. What
this adds is the run of every property both ways, and a register a deployment fills in.

### 5.10 What a specification of the ledger would state

A sketch of a module, called `Obligations.tla` here. None of it is written.

| Property | Kind | Says |
|---|---|---|
| `NoEffectPastBound` | Safety, local to the admit's guard | No effect-bearing admit other than a discharging one while an instance of the seat is past its bound |
| `BreachIsRecorded` | Safety, a record written once | Every instance open at a seal is a breach after it |
| `NoGrantOverBreach` | Safety, local to the grant's guard | No grant to a seat with an undispensed breach, except a remedial one |
| `OnlySeatsDispense` | Safety | Every dispensation is by a seat of the kind the row names |
| `DischargeNeverBlockedByTheLedger` | An invariant over `ENABLED` | While an instance is open and the lease is live, the ledger's own refusals leave a discharging action enabled |

| Mutation | Removes | Must break |
|---|---|---|
| `M_NOBOUND` | The comparison with the bound | `NoEffectPastBound` |
| `M_NOCARRY` | Carrying instances across the seal, the shape of `Coupling.tla`'s `M_ROUNDS` | `BreachIsRecorded`, `NoGrantOverBreach` |
| `M_SELFDISPENSE` | The check on who dispenses | `OnlySeatsDispense` |
| `M_REFUSEALL` | The exception for a discharging action | `DischargeNeverBlockedByTheLedger` |
| `M_RENEWDROPS` | Keeping instances across a renewal | `NoEffectPastBound` |

Witnesses, each to be found violated: an instance is never breached, never dispensed, never discharged.

**Every obligation is a new stall.** "The corpus's answer to failure is to stall", and §5.5 of the Theory of
Operation asks which stalls end. A discharging action is itself an effect, so R3 can refuse it while the cell
Observer is not live. The ledger's stall then inherits coupling's, and the invariant above is written to say only
that the ledger adds no block of its own. "An invariant over `ENABLED` says an action can be taken, not that it
will be": that an opened instance is eventually closed needs the fairness `spec/Coupling_live.tla` already assumes
of a refused Thinker, and that every round ends.

### 5.11 What each of the five considerations contributes

1. **gonogo's policies.** The label table and its thresholds; negative-only suggestions; a cautious answer on every
   decision; a list of allowed built-ins, which the fold needs (AO-2); tests that every row of a table has a case.
2. **gov-tla's norm as a breaking hypothesis.** The `Norms` constant, the violating action, and every property run
   both ways (§5.9).
3. **Deontic languages and AgenticRei.** The vocabulary: obligation with a lifecycle, dispensation, precedence. Its
   split between issuance, which is deterministic, and discharge, which is behaviour. Not its engine: reasoning over
   an ontology in the admit path is semantic lift. A class hierarchy a deployment wants can be flattened into the
   table when the bundle is built.
4. **Temporal constraints.** Bounds in effects, seals and grants; the fence and revocation as closers; the lease's
   pin on the bundle as what keeps a round's duties fixed (§5.5).
5. **OPA and the mechanism.** The mechanism gains one fold and one lifted field. The floor gains nothing. The rest
   is bundle data and Rego.

### 5.12 Choices the sketch leaves open

Each is the custodian's, and a record would have to make it.

1. Whether the mechanism matches the table's patterns itself or asks Rego to classify an admitted action (§5.4).
2. What an instance open at an epoch fence becomes: void, as sketched, or a breach.
3. After a seal, whether a breach is cleared by dispensation only, by a remedial round, or by either (§5.6).
4. Whether a bound in effects counts effects the seat was refused. As sketched it counts admits, so a seat stalled
   by a dead Observer does not run out its bound.
5. Whether a dispensation is a new control action of an operator's seat or a field of the successor grant.
6. Whether the open instances are told to the agent, as AgenticRei appends them to a tool's result. Here that would
   be a fifth item of ingress beside the four the Listener delivers, with a label.
7. Whether the label table of §5.8 belongs with ADR-0051's judgment tier, which is Proposed.
8. Whether Build needs any of this. The sketch is written against Run, where the effect sequence exists.

### 5.13 Limits

- **Discharge is syntactic.** The mechanism sees that a `Report` was admitted. It does not see that the report was
  true. Its quality is an Observer's finding, and a colluding Observer's silence is believed.
- **A person's duty reduces to a signature.** The mechanism "cannot tell a person from a program holding the
  person's key".
- **A `Mediated` principal escapes it,** as it escapes the alphabet. Today that is every principal.
- **The fold is new trusted code.** It is small, and it is in `apply`, which every replica runs on every entry.
- **The table is Rego's data and not Cedar's.** Nothing proves that a table means what its reviewers read it to
  mean. Tests and gates measure it.
- **It does not shorten the fourth row of §5.2 by itself.** A norm moves out of that row only when someone finds a
  typed action or a reader's label that tests it.

## 6. Findings

Two, neither graded. Each was read at `ab6d28b`. Neither was provoked: no bundle was built and nothing was run.

**AO-1. The earlier reading of this date omits the closest outside work on enforcement.**
`derived/topak-alignment-practice-and-formal-efforts-reading-2026.12.13.md` §6.2 lists outside work on policy
enforcement for agents and does not list Dobrin and Chmiel's "The Unfireable Safety Kernel" (arXiv:2606.26057, of
2026.06.24), which an outside model found the same day (Appendix A). The paper has a kernel in a separate process
from the agent, a fail-closed decision, and a signed log under a key the kernel does not hold, which is nearer this
corpus's mechanism than most of what §6.2 names. That document's §6.5 stands as written: the paper has no temporal
specification of authority and no norm stated as a hypothesis. The earlier document ran six searches and none was
for execution-time enforcement.

**AO-2. Nothing restricts the built-ins a bundle may call.** `mechanism/scripts/build-bundle.sh` compiles the bundle
with `opa build -t wasm` and passes no capabilities file. The tree tracks no capabilities file and no Regal
configuration, and the only file outside `derived/` that mentions one is `decisions/ADR-0030.md`. That record names a
capabilities file twice: once among what "makes policies *safe*", and once, as "a capabilities file removing network,
time and randomness built-ins", in a mitigation on D-0030-1, a floor kept in Rego. Neither place requires it of the
bundle tier. The built tarball carries the Rego sources beside `policy.wasm`, and `mechanism/docker-compose.yml` runs
the sidecar as `opa run --server` over it. The checks at bundle load, W1 to W10 in
`mechanism/crates/topak-bundle/src/allowlist.rs`, are of the data and not of the rules. So a signed bundle with a rule
that reads the clock or calls `http.send` would be expected to compile and to load. A bundle can only refuse, so no
authority would be added. What would be lost is that one frozen input gives one decision, at the sidecar, at the local
fallback and on replay; and `http.send` at the sidecar would be a way out of the admit path for a request's inputs.
gonogo closes this when the bundle is built, and gives the reason: "The running OPA server cannot switch built-ins off,
so this build-time check is the control". The expectation is drawn from the build script and the compose file and was
not tried.

## 7. Corrections to the session's answers

1. **Where `observerLive` goes.** The session said coupling's state is "lifted into the request as the fact
   `observerLive`", in a sentence about what a bundle can read. The fact reaches the floor. The bundle's input has
   five context fields and none is a fold of a seat's history (§5.1). The session said the lift would add the open
   instances "to the request". It did not say that this would be the first folded fact in the bundle's input.
2. **Who classifies an admitted action.** The session said "Rego classifies the action with a pure function; the
   result rides in the log entry and is checked again at apply." §5.4 prefers that the mechanism match the table
   itself, and §5.12 leaves the choice open.
3. **AgenticRei.** The session's account of it was from its abstract. Its body was since searched. The account
   stands, and the body adds the split between issuance and discharge that §3 quotes.
4. **"gonogo has no floor"** stands. The session also said gonogo's properties are "tested, not proved"; that is of
   the policy as read, and no test was run.

## 8. What was not checked

- **The kernel paper's repository.** Not opened. Everything in §1 is from the paper.
- **Both papers' bodies, end to end.** Each was searched for chosen words and the passages around the hits were
  read. A sentence in other words would have been missed, as §1 says of one.
- **§3, outside AgenticRei.** From memory. No source on deontic logic or on any earlier policy language was opened.
- **gonogo.** Its policy document, ADRs 0023 and 0028, the label table, the head of the release rules, the head of
  the verdict's monotonicity test and the head of the canary test were read. The other ADRs, the rule bodies and
  the app were not. No test was run.
- **The records here.** `decisions/ADR-0030.md` was read at two passages. ADR-0007, ADR-0031, ADR-0039, ADR-0042,
  ADR-0047, ADR-0050, ADR-0051 and ADR-0052, on which the sketch leans, are known through the Theory of Operation
  and the gaps file only.
- **Whether the sketch contradicts a record.** A design that leans on eight unread records may. Its §5.7 in
  particular reads two rows of the monotonicity table against each other and was not checked against ADR-0050.
- **The reference's code.** One function of `lift.rs`, the head of the entry type in `state.rs`, the build script
  and one compose file. How `apply` folds labels, on which §5.4 is modelled, was not read.
- **AO-2's consequence.** Whether the sidecar evaluates the Rego sources or the Wasm module, whether the fallback's
  host supplies any built-in, and whether the sidecar can reach a network in the compose files were not checked.
- **The second and third rows of §2.4.**
- **Whether anything in §5 is already drafted.** No record was searched for an obligation table. The word
  "obligation" is in nearly every record, so a search by that word settles nothing.

## Sources

**This tree**, at `ab6d28b`:

- `narrative/theory-of-operation.md`: §2.5, §2.9, §3.1, §5.1, §5.4, §5.5, §7.8 and §10.
- `policies/bundle.rego`, `policies/actuate.rego`, and the shape of `policies/data.json`.
- `floor/genesis-floor.cedar`, its header and first 150 lines.
- `mechanism/crates/topak-core/src/lift.rs`, the two places a bundle's input is built;
  `mechanism/crates/topak-core/src/state.rs`, the head of the entry type;
  `mechanism/crates/topak-bundle/src/allowlist.rs`, by a search for its W-checks.
- `mechanism/scripts/build-bundle.sh`; `mechanism/docker-compose.yml`; the file list of the tracked bundle tarball.
- `mechanism/GAPS-AND-ASSUMPTIONS.md` §1.1.
- `decisions/ADR-0030.md`, lines 44 to 56 and 344 to 357.
- `AI_ALIGNMENT_README.md` §3 and §4.
- `findings/README.md`; `derived/topak-alignment-practice-and-formal-efforts-reading-2026.12.13.md`.
- Searches: for a capabilities file and for Regal, over the tracked files; for "built-in", "http.send" and
  "capabilities" in `findings/ledger.tsv`, which found nothing.

**gonogo**, at `ba4a58a` (https://github.com/scottcochran/gonogo): README.md; docs/policy.md, lines 1 to 140 and its
last section; docs/adr/0023-fetched-text-is-untrusted-data.md; docs/adr/0028-prompts-and-guardrails-as-policy.md;
policy/bundle/gonogo/labels/data.yaml; the heads of policy/bundle/gonogo/release/release.rego,
policy/bundle/gonogo/verdict/verdict_monotonic_test.rego and policy/bundle/gonogo/canary/canary_test.rego;
policy/capabilities.allow, its first 30 lines.

**gov-tla**, at `fbfcf8a`: as the earlier document read it. Nothing more was opened.

**Outside, abstract read and body searched at arXiv on 2026.12.13:**

- Seth Dobrin and Łukasz Chmiel, "The Unfireable Safety Kernel: Execution-Time AI Alignment for AI Agents and Other
  Escapable AI Systems", arXiv:2606.26057, v1. https://arxiv.org/abs/2606.26057
- Anupam Joshi, Tim Finin, Karuna Pande Joshi and Lalana Kagal, "Deontic Policies for Runtime Governance of Agentic
  AI Systems", arXiv:2606.19464, v1. https://arxiv.org/abs/2606.19464

**Outside, recalled and not fetched:** G. H. von Wright, "Deontic Logic", *Mind* 60, 1951; Alan Ross Anderson's
reduction of deontic to alethic logic; Roderick Chisholm on contrary-to-duty imperatives; W. N. Hohfeld's
fundamental legal conceptions; Ponder, Rei, KAoS, XACML, ODRL and LegalRuleML as policy languages; the distinction
between regimentation and enforcement in normative multi-agent systems.

**The outside reading:** Appendix A, as the custodian pasted it on 2026.12.13.

---

## Appendix A. The outside reading, as received

What follows is the text the custodian pasted, headed "from gpt:". It is kept verbatim and is not this document's
statement. §1 says what of it was checked.

```markdown
### Bottom line

**The claim is too strong as written.** A close, recent counterexample exists: [*The Unfireable Safety Kernel*](https://arxiv.org/html/2606.26057), with a public implementation in [ARYA-Labs-Public/unfireable-safety-kernel](https://github.com/ARYA-Labs-Public/unfireable-safety-kernel).

It covers much of the *verified, fail-closed enforcement* part of the gap, and it explicitly applies the mechanism to an AI system. But it does **not** appear to supply the full combination you describe—especially a gov-tla-style temporal authority/norm specification and a systematic with/without-actor-assumptions comparison for each property.

### Closest match: Unfireable Safety Kernel

The paper frames the problem as execution-time control for agents that can reach or modify their own runtime. It identifies four architectural requirements: process separation, enforcement before an action on a structurally exclusive path, fail-closed behavior, and signed evidence verifiable outside the controlled system’s trust boundary.

Its implementation is a Rust safety kernel. The paper reports a Z3 SMT theorem and Kani bounded-model-checking proofs for the fail-closed invariant, including four verified harnesses. It also describes an evaluation in which the kernel governs a self-modifying AI system: attempted modifications to the safety-critical core were refused, as were attempts under the operator kill switch.

That is a substantial near-match to **a verified enforcement floor that denies unsafe operations**. But “a bundle that can only refuse” is stronger than the evidence I found: the described kernel authorizes or denies requests, and the paper’s stated formal result is the fail-closed invariant. I would not infer from that alone that every component or every policy bundle is mathematically incapable of granting an action.

### How it compares with your three criteria

| Criterion | What I found | Assessment |
|---|---|---|
| **Temporal specification of authority, model-checked and proved** | The kernel has formal verification of its fail-closed decision behavior. The paper describes architectural authorization properties, but the material surfaced here does not establish a gov-tla-like temporal model of who may authorize, revoke, or override whom, with both model checking and proof of those authority claims. | **Partial / not established** |
| **Policy floor in a verified evaluator; bundle can only refuse** | The kernel is a verified, fail-closed enforcement mechanism. The paper describes a future adapter for evaluating policies authored in an external policy system at the kernel’s enforcement seam. That points to a separation between policy and enforcement, but does not establish that a particular policy bundle is refusal-only in the sense you mean. | **Partial; important distinction** |
| **Actor assumptions as explicit hypotheses, each property run with and without them** | The paper makes the threat model explicit, including the class of “escapable” systems and the need to enforce outside the agent’s trust boundary. I did not find evidence that each formal property is separately analyzed both with and without stated actor hypotheses. | **Not established** |
| **Application of a gov-tla-style norm module to an AI system** | The paper does apply a safety kernel to an AI system. But that is not the same as applying a norm module over an authority model in the style of gov-tla’s `GovernmentNorms.tla`. | **AI application found; norm-module application not found** |

### What remains distinct about gov-tla

The gov-tla norm-module pattern is unusually specific: its `GovernmentNorms.tla` extends the authority model without editing it, adds a norm as a guard the underlying model does not itself impose, and lets that norm be switched on or off. In the cited example, the norm concerns compliance with the courts. That separation makes it possible to distinguish **what the modeled authority structure permits** from **what an additional norm forbids**.

The safety-kernel work instead focuses on a runtime enforcement boundary: requests are checked before execution, and the kernel is intended to remain outside the agent’s control. Those are complementary ideas, but they are not interchangeable. I found evidence for the latter applied to an AI system; not for the former—an independently stated and toggled norm layer over a temporally specified AI authority system.

### Verdict on the original “what was not found”

I would revise the statement to:

> **No example found that combines all three elements in one AI application:** (1) a gov-tla-style temporal authority model whose relevant properties are model-checked and proved; (2) a separately specified, verified refusal-only policy floor; and (3) explicit actor hypotheses with each property checked both under and without those assumptions.  
>  
> **A close partial example does exist:** the Unfireable Safety Kernel applies formally checked, fail-closed execution-time enforcement to an AI system, but the evidence found does not show the full authority/norm-module treatment or the per-property with/without-hypotheses analysis.

That wording preserves the important novelty claim without overlooking the nearest counterexample. The search supports **“no complete combination found,”** not **“no closely related AI application found.”**
```
