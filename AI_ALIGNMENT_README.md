# TOPAK — What it assumes about alignment, and where alignment work meets it

**2026.12.01** · DRAFT · a statement of position, not a record: it decides nothing, and where it and the records
disagree, the records win

**Drafted by the assistant** at the custodian's request, and edited by the custodian. The position is the
custodian's to hold. This paper is a companion to the [AI Safety Position](AI_SAFETY_README.md), which says in its
§3: "It does not make a model aligned, and it does not claim to." This one says what follows from that.

---

## 1. The position

TOPAK neither assumes alignment nor provides it. It bounds what an agent can cause, independent of what the agent
wants.

Alignment still matters to a system built on it, in one direction only. A better-aligned model does better work
inside its bounds and is refused less often. Nothing learned about a model's values widens the bounds. Evidence about
alignment can take authority away or inform a person's vote, and it can never grant anything.

This is not a view on how models should be aligned. The corpus has none.

## 2. What TOPAK assumes about a model

Nothing about its values.

> **The premise.** An agent is Byzantine at every deployment position. Safety therefore cannot depend on what a
> model means or intends. Models stay out of the trusted computing base (TCB), and every guarantee is stated
> against an agent that may do anything its alphabet allows.
> ([Theory of Operation](narrative/theory-of-operation.md) §1)

The rule that keeps it so is [ADR-0007](decisions/ADR-0007.md), accepted: "Semantic lift is prohibited in the admit
path. Classifier output enters as an Observer finding, and findings may only subtract authority, never add it." A
judgment about what a model means, intends or values is a semantic judgment. So the rule already covers any
alignment signal, however good the signal is.

## 3. What alignment still has to supply

TOPAK leaves these open, and its records say so. They are where a system built on it depends on the models, or on
the people, being better than the design can make them.

- **Harm inside the bounds.** An agent that stays within what a quorum voted can still do harm there. The safety
  position concedes this in its §5.
- **What a person in a seat comes to believe.** The people who vote, operate and release read what agents write. A
  finding in the ledger says it plainly: "Nothing protects what a person in a seat comes to believe" (FL-0891, not
  yet decided). Of voters the record itself says "Correlated review failure is untouched"
  ([ADR-0024](decisions/ADR-0024.md)).
- **Collusion between like models.** Coupling "cannot separate an honest Observer from a colluding one"
  ([ADR-0039](decisions/ADR-0039.md)). The only structural cover is that the two are of independent lineage, and
  the rule for that is Proposed ([ADR-0035](decisions/ADR-0035.md)).
- **The choice of the bounds.** People vote them. Nothing in the design says they chose well.

## 4. Being stopped

The question alignment research asks is whether an agent will let itself be switched off. In the Off-Switch Game
(Hadfield-Menell, Dragan, Abbeel and Russell; arXiv:1611.08219, 2016, revised 2017) the answer depends on the agent
and on the person. The abstract says that "for R to want to preserve its off switch, it needs to be uncertain about
the utility associated with the outcome". With a person who decides rationally, a robot that is uncertain what
they want never loses by leaving the choice to them, and its incentive to do so shrinks toward zero as its
uncertainty does. With a person who decides badly enough, the robot may do better by acting, or by switching
itself off, than by asking.

TOPAK does not ask the agent. Its answer is structural. A reading of the corpus, the boundaries assessment of
2026.11.14, put it this way: "An agent cannot reach the control alphabet, cannot write its own record, and cannot
turn its revocation into work for the mechanism" (FL-0892 in the ledger, not yet decided). The pieces are in the
records:

- The control alphabet belongs to an operator's seat, which only a person holds
  ([ADR-0050](decisions/ADR-0050.md), accepted and provisional).
- "The principal cannot end its own round" ([ADR-0042](decisions/ADR-0042.md)), and it cannot grant itself
  another: authority is a lease, and a lease is granted and revoked by others.

Two things this does not give, and the paper should not be read as claiming them:

- **It says nothing about what the agent wants.** An agent that would resist if it could is held by the structure,
  not persuaded by it.
- **It does not protect the decision to stop.** The same finding goes on: "Nothing addresses an agent shaping the
  decision to correct it through what the corrector reads." That is §3's second item again, and it is the part of
  the off-switch problem TOPAK leaves to alignment.

## 5. Where alignment work meets the design

Each place below takes evidence about a model. In every one the evidence can refuse, deny or inform, and in none
can it admit.

| Where | What can enter | What it can do | Standing |
|---|---|---|---|
| **Admission.** A model enters as a Persona, by promotion, which is a vote (ADR-0016, ADR-0024) | Evaluations, a lineage record, anything a voter will read | Inform a person's vote. A voter may refuse | Accepted. The lineage rule (ADR-0035) is Proposed |
| **The Observer's seat.** A second agent reads the first one's record (ADR-0038, ADR-0039) | A monitor's finding about what the agent did or wrote | Deny. "Every clause subtracts" (ADR-0039) | Accepted |
| **The correlator's judgment tier** (ADR-0051 §4) | A finding across cells: "a coordination signature, anything a correlation is too coarse to state" | Deny only, with evidence, attributed. "Nothing rests on it" | Proposed |
| **Lineage independence** (ADR-0035) | Whether two models share weights, training content, a curator | Fail a pairing. It grants nothing | Proposed |

What the table does not contain is a place where a model's good record earns it more. That is deliberate, and it is
ADR-0007 again. A deployment that wants to widen an agent's bounds because it trusts the model does so by a new
vote of people, on the record, and TOPAK treats the trust as theirs.

## 6. What TOPAK would offer alignment research

A place to run a model that nobody yet trusts, with what it can cause bounded and what it did recorded: a closed
alphabet of typed actions, authority that expires and can be revoked, and a record the model cannot write.

That is a description of the design. It is not available today. The safety position says TOPAK "is not
deployable" and has a reference implementation of one path. The latest checkpoint adds that at the reference "No
real principal is `Contained`" ([G12](checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md) §8).

## 7. What this paper has not done

- **The AI-control literature has been read in one paper, and against the corpus on one question only.** Greenblatt,
  Shlegeris, Sachan and Roger (arXiv:2312.06942, 2023) ask whether safety techniques "still ensure safety if the model
  is itself intentionally trying to subvert them", which is close to TOPAK's premise. Their method is different. They
  measure a protocol's safety against a red team's attacks, on one task, where TOPAK states theorems of a
  specification. They also assume a weaker model that can be trusted, and TOPAK trusts no model. One reading in this
  repository does take that paper against the corpus: [the Schelling-points reading of
  2026.11.13](derived/topak-schelling-points-2026.11.13.md), whose §4 reads its results on untrusted monitoring
  against the cell Observer and suggests entries, none made. That is one question, collusion between an agent and its
  monitor. The wider comparison is not made. An earlier assessment left it out, and the note of that omission was
  declined as out of scope on 2026.11.30 (FL-0126); what was declined is the note, not the comparison. This paper does
  not call TOPAK "control", so as not to borrow that literature's word before the wider comparison is made.
- **Two readings by an outside model are in the repository, unchecked.** On 2026.12.01 the custodian gave Qwen 3.8 the
  corpus and asked it to read the AI-control literature against it. Both answers are in `derived/` as received
  ([one](derived/topak-ai-control-reading-qwen-3.8-reasoning-2026.12.01.md),
  [two](derived/topak-ai-control-reading-qwen-3.8-reasoning-agentic-2026.12.01.md)). Nothing in them has been compared
  with the literature they cite, and this paper rests on neither.
- **The two outside papers were read in part**, by the assistant, from their arXiv text, on 2026.12.01: the Off-Switch
  Game through its Section 6.1, and the AI-control paper through its Section 5.1. Nothing here rests on the rest of
  either. The Schelling-points reading says in its own §9 which parts of the AI-control paper it used.
- **Two of the four interfaces in §5 rest on Proposed records**, as the table says. Nothing here is a claim that
  they are in force.
- **No independent reader has seen this**, as with the rest of the corpus.

## 8. If you think this is wrong

Say so, by the route the safety position gives in its §8. An argument that this boundary is drawn in the wrong
place is a finding, and gets a row in the [findings ledger](findings/README.md).
