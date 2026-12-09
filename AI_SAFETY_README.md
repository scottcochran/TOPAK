# TOPAK — AI Safety Position

**2026.11.28**, revised 2026.12.02 · DRAFT · a statement of position, not a record: it decides nothing, and where it
and the records disagree, the records win

**Drafted by the assistant** at the custodian's request, and edited by the custodian. The position is the
custodian's to hold.

---

## 1. The position

TOPAK exists to make agents with real authority as safe as a design can make them, in every setting where they are
given that authority. That includes the settings where the stakes are highest and where many people, the custodian
among them, would prefer the agents were not deployed at all.

It does this in one way. It bounds what an agent can cause without trusting the agent, and it says plainly what it
leaves unbounded.

It does not decide which risks are acceptable. People do that, and TOPAK's presence in a system is no evidence that
they decided well.

## 2. Why every setting, and not only the comfortable ones

Agentic AI is being given real-world authority before anyone can verify that the models are aligned. TOPAK's premise
follows from that: every agent is treated as Byzantine, no model is in the trusted base, and no guarantee rests on
what a model means or intends ([Theory of Operation](narrative/theory-of-operation.md)).

A pattern built on that premise has no reason to stop at low-stakes work, and good reason not to. The deployments
with the most to lose are the ones that most need authority that is bounded, counted, revocable and recorded. A
safety architecture that declined to describe them would not prevent them. It would leave them to be built with
less.

So the corpus reads the pattern against hard cases on purpose. The
[scenario inventory](derived/scenarios-2026.11.12/README.md) takes 45 episodes from telecom, networking, cloud
operations, finance, control, game theory, industrial control, energy, robotics, aviation, space, medicine and AI
agents, and records where the pattern already answers each one and where it cannot yet.

"Every setting" is an aim. It is not a claim that the pattern covers them today.

## 3. What "as safe as a design can make them" means here

**What TOPAK offers a deployment.**

- An agent can request only the typed actions in its alphabet, and each request is admitted or refused by a
  mechanism the agent cannot change.
- Authority is granted for a bounded count and time, can be revoked, and leaves a record.
- A deployment that departs from the pattern declares which theorems it gives up
  ([ADR-0023](decisions/ADR-0023.md)), so a loss of safety is stated instead of being discovered.
- Each guarantee is a theorem of a specification, with its assumptions named.

**What it does not offer.**

- **It does not make a model aligned**, and it does not claim to. What it assumes about alignment, and where
  alignment work meets the design, is in [a companion paper](AI_ALIGNMENT_README.md).
- **It does not judge whether an act is right.** Of a person's irreversible act the records say: "Whether the act
  was right is the person's judgment, and the mechanism checks none of it"
  ([ADR-0066](decisions/ADR-0066.md) §5).
- **It does not bound everything.** A deceived person, a colluding observer, and an agent that can reach a shell are
  outside its guarantees, and the records say so.
- **It is not deployable.** It is a design corpus by one person working with an AI assistant, with a reference
  implementation of one path, and no independent review yet ([SECURITY.md](SECURITY.md),
  [Reviewer's Guide](REVIEWERS_GUIDE_README.md)).

## 4. Acceptable and unavoidable risk

TOPAK does not say which risks are acceptable or unavoidable. In the design those are decisions people make and
sign: a quorum votes the bounds an agent works inside, and a person's own act is the only path to an irreversible
effect in the records that address one.

What TOPAK adds is that the decision is explicit. The bounds are written down, voted, and enforced as written, and
what happens inside them is recorded. Someone who accepts a risk through TOPAK can be shown exactly which bounds
they accepted. They cannot be shown how much risk is left inside those bounds: the corpus has no measure of it.

That is all it adds. A deployment is not made acceptable by running on TOPAK.

## 5. The objection, and what is conceded

Safety tooling can make a dangerous deployment easier to approve. A system that would have been refused as
uncontrolled may be accepted once it has bounds, records and proofs, and the harm it does inside those bounds is
still harm.

This is a real cost and TOPAK does not escape it. Three things limit it, and none removes it:

- The corpus states its own limits beside its claims, so that a reader who wants to use it as cover has to ignore
  what it says about itself.
- The parts of the design that concern irreversible effects choose human control each time the choice arose (§6).
- The whole corpus is public, so anyone can check whether a system that claims the pattern meets it.

The code is under [Apache-2.0](LICENSE) and the documents under [CC BY 4.0](LICENSE-DOCS). Neither restricts the
field of use. The custodian cannot prevent a use the custodian would object to, and does not claim to.

## 6. High-stakes and defense-adjacent work in this repository

A reader should not have to find this by searching.

- **Authority over a fleet of autonomous vehicles when the link can be cut.**
  [ADR-0059](decisions/ADR-0059.md) to [ADR-0068](decisions/ADR-0068.md) design the authority layer of a fleet of
  autonomous vehicles that people direct at a distance: who may cause which effect, for how long, under whose
  rules, and what record it leaves. The design is a tree of control planes. The last plane where a person decides
  is the intent boundary, where an operator issues intents. Below it an autonomous plane runs among each group of
  vehicles, with no person seated and no path that adds authority, and a small trusted governor on each vehicle
  stands between its autonomy software and its actuators and radio. The custodian asked what would follow if the
  pattern were used that way. The records name the design the command-chain overlay and use that setting's words
  (commander, mission, captured vehicle); the response to DARPA below describes the same design in the words used
  here. All ten records are Proposed. Eight specification modules under them are proved, and nothing of them is
  built.
- **What those records decide about irreversible effects.** An irreversible effect is one person's signed act, for
  one vehicle, used once and fresh, and no agent's alphabet reaches it (ADR-0066). Two alternatives were considered
  and rejected there: a seat for such acts on a plane with no people, because "a plane with no people has nobody
  to seat", and an act that works with no link, because it "would be a standing grant of an irreversible effect".
  A vehicle that stops hearing its plane permits no actuation, and an ended lease leaves only its voted terminal
  behaviour.
- **What they do not decide.** Whether such a system should exist, what it may be used for, or whether a given act
  is right. The mechanism also "cannot tell a person from a program holding the person's key" (ADR-0066 §5, citing
  the Theory of Operation).
- **The DARPA request for information.** On 2026.11.30 the custodian submitted a response to DARPA Special Notice
  DARPA-SN-27-17 (FLASH), a request for information on generating varied, high-assurance cyber-physical systems
  from formal specifications. A request for information is not a funding application: nothing was asked for and
  nothing received. The response describes the TOPAK design, and its purpose is to inform the development of safer
  systems, in this domain and in others. The text as sent is in this repository, with the custodian's contact
  details withheld: [the response of 2026.11.30](derived/topak-flash-rfi-response-2026.11.30.md).

## 7. Funding and commitments

**Funding.** To date, TOPAK is self-funded. [FUNDING.md](FUNDING.md) keeps the list.

**Commitments.**

1. This corpus stays public under open licenses.
2. Every source of its funding is listed in [FUNDING.md](FUNDING.md), from the day an application is submitted.
3. No record will be accepted that lets an agent reach an irreversible effect except by a person's own act, and
   within bounds set in advance. This commits what the records decide. It does not make that person's act an
   informed one: the design assumes a trained person who can see what the act requires
   ([ADR-0068](decisions/ADR-0068.md), Proposed), and §6 says what the mechanism cannot check about them.
4. The corpus will always state how far its claims are established, as the Theory of Operation already
   requires.

## 8. If you think this is wrong

Say so. Use the private route in [SECURITY.md](SECURITY.md). An argument that the position is mistaken, or that the
corpus does not live up to it, is a finding and will be treated as one: it gets a row of its own in the
[findings ledger](findings/README.md), where anyone can see how it stands, and it leaves the undecided count only
when the custodian applies it, declines it with a reason, or carries it as named debt
([ADR-0078](decisions/ADR-0078.md), Proposed).
