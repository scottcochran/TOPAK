# TOPAK — Response to DARPA-SN-27-17, the FLASH request for information, as submitted (2026.11.30)

**2026.11.30** · derived · **the response as sent**, not a record: it decides nothing, and where it and the records
disagree, the records win · the custodian's, drafted with the assistant · read against `main` at `25515b5`

This is the text the custodian submitted to DARPA Special Notice DARPA-SN-27-17 (FLASH) on 2026.11.30, in answer
to a request for information. A request for information is not a funding application: nothing was asked for and
nothing received. The earlier drafts, of 2026.11.10 and 2026.11.20, were not sent; they are in this repository's
pull requests #69 and #100 and not on `main`.

**What is the same and what is not.** The response is the text between the two marker comments below. It is the
custodian's own source for the submitted PDF, copied here on 2026.12.01 with one change: on the *Technical
contact* line the custodian's email address and telephone number are withheld, and the line says so. Nothing else
between the markers differs. The PDF as sent is five pages and is not in this repository; its sha256 is
`771ea1b878c68717c6924ea2b77a923a7a2c52a057b7cadfae5cb14a876ec251`. Its text was compared with the source on
2026.12.01 and found the same: 3,079 words, every letter and digit in the same order.

**Its counts are of 2026.11.30.** Section 3's "485 defects, 479 of them not yet dispositioned" and the corpus counts
in the Summary were true of the tree on that day and are not kept current here. `findings/ledger.tsv` says how the
findings stand now.

<!-- BEGIN RESPONSE -->

# Response to DARPA-SN-27-17, the FLASH Request for Information

**TOPAK: an authority layer that holds still while the system behind it varies**

| | |
|------|------------------|
| **Respondent** | William Scott Cochran, an individual with no organization |
| **Technical contact** | William Scott Cochran · [email address and telephone number, in the response as sent, withheld in this copy] |
| **Marking** | UNCLASSIFIED. No proprietary information. 2026.11.30 |
| **Source material** | github.com/scottcochran/TOPAK: Apache-2.0 code, CC BY 4.0 documents |

**Summary.** TOPAK is an open design corpus for a control plane that governs AI agents: seventy-eight decision records
(ADRs), forty-two TLA+ modules that are model-checked, thirty-five of them with proofs, a draft policy *floor* in
Cedar (the standing rules that no later policy can weaken), and a Rust reference of the path that admits every
effect an agent causes. Its premise is that an agent is Byzantine wherever it sits. No guarantee rests on what a
model means or intends, and each is stated against the agent's *action alphabet*, the closed set of typed actions it
can request. Three consequences are offered to FLASH. An invariant stated against an alphabet is untouched by
variation behind it, so a new variant needs no new proof. Where variation does reach the trusted part, instances are
related by a computed inventory of theorems kept and lost, in place of functional equivalence. And generated
variants share their generator, so diversity is a premise to be checked, by a stated rule.
Section 1 works them on one application. Section 3 says how far each claim is established: this is one person's
design, not a deployed system, and most records cited are proposed, not adopted.

## 1. Application: authority over a fleet of autonomous vehicles when the link can be cut (RFI item 1)

**(i) Domain.** The target is the authority layer of a fleet of autonomous vehicles that people direct at a
distance: who may cause which effect, for how long, under whose rules, and what record it leaves. The design, ten
proposed records (ADR-0059 to ADR-0068), is a tree of control planes. A *plane* is one replicated log with one set
of rules in force. Each is seated by a vote at the plane above,
under a *charter* with a closed schema, and hands down only what it was handed, or less. The last plane where a
person decides is the *intent boundary*. Its operator issues *intents*: a task, bounds, a budget and an expiry.
Below it an *autonomous plane* runs among each group of vehicles: seven replicas under Byzantine agreement, hosted
on the vehicles, with no person seated and no path that adds authority.

Each vehicle carries a small trusted *governor* between its autonomy software, the *stack*, and its actuators and
radio. The plane orders one thing for a vehicle, a *lease*: an alphabet, bounds and an exact count of entries. The
governor then permits each entry under the lease with no further round, and every entry declares how far it runs.
What the plane runs is a *mesh* (ADR-0055): the task's plan as a graph that may loop, under an activation budget
voted at the intent boundary. Stacks report to one another on topics admitted with the mesh, and nothing a peer
originates enables anything.

**(ii) Rationale and threat.** Autonomous fleets now do inspection, logistics and search that critical
infrastructure depends on. A fleet is bought as one design. Every
vehicle runs the same stack under the same task rules, so an exploit developed against one vehicle, a trigger
planted in one model, or the rules read out of one seized vehicle is good against all of them. The adversary
interferes with the link, takes vehicles over, and can now develop exploits with agents faster than a fleet is
patched. Through all of it people must keep judgment over irreversible effects, including while the link is down.

| Adversary | What bounds it | What is left |
|----------|-------------------|----------------|
| The stack: Byzantine, may request or report anything | The governor, the alphabet, and the lease's bounds and count. Nothing it reports to a peer enables anything | Whatever the bounds allow, which a quorum voted acceptable. A peer misled inside its own bounds |
| The link: blocks, delays, replays, injects | Certificates stop forgery. A plane cut off above stops granting before `K_up` entries are outstanding, and a withheld intent arrives aged | It can always deny, and denial blocks every irreversible effect |
| A compromised vehicle | The rest of its lease's count. It is one vote of seven, where two are tolerated | Its own actuators, and the rules and routes it holds |
| A compromised plane | Its charter, checked by every governor; each honest governor's own tally against `K_up` | Fewer than `K_up` entries from each honest vehicle, inside the intent |
| Lost vehicles and partition | Membership shrinks 7, 6, 5, 4 on a voted schedule, each step by a quorum of the membership it replaces, so at most one part is the plane | Disabling vehicles spends the plane down to tolerating one compromise |
| The supply chain: weights, tools, rules | Admission by vote on a digest. No stack shares a lineage with its Observer, or with a stack whose output it reads in the clear | Every stack of one lineage, inside its bounds. Model text and annotators the rule cannot see |

**(iii) State of the art and its limits.** Current practice hardens one instance: signed task loads,
authenticated links, geofences and run-time monitors. The fleet is a monoculture, so what an
adversary learns is durable and transfers. Authority rides a link an adversary can cut, and what a vehicle does
without it is designed per platform. Assurance is argued per configuration, so each variant is certified anew.
N-version programming assumed that independently written versions fail independently. Knight and Leveson (1986)
refuted it experimentally, and Ron, Baudry and Monperrus (arXiv:2606.20158) find the same of agent-written
versions.

**(iv) What heterogeneity and the FLASH thrusts add.** The design puts every part of the system in one of three
positions with respect to variation.

- *Free.* No theorem rests on the stack, so any generated planner or model may be admitted to any vehicle, by a vote
  on its digest, and no proof reopens. A task's rules are a bundle that can only refuse. Its mesh may differ in
  graph, loops, topics and budget, and within what a quorum voted one operator varies an intent by one
  signed act.
- *Priced.* The governor, Byzantine agreement, the policy evaluator and the clocks are trust roots: the design adds
  twelve rows to the trusted base (ADR-0068). Changing one is a declared variation, and a tool computes the theorems
  kept (§2.1).
- *Required.* Each stack is coupled to an Observer, a second agent that reads its record and may deny and never
  admit. The two must be of independent lineage, as must any two stacks where one reads the other's output in the
  clear, on a mesh edge or a peer topic. A fleet of one build is one lineage: it delivers peer reports unread, as
  handles, or declares the loss (ADR-0035, ADR-0055, ADR-0065).

*Dynamic* heterogeneity then bounds what adversary knowledge is worth in acts, not seconds. Each intent grants at
most its budget of leases, a lease at most its count of entries, and an entry runs no further than its declared
extent. At a plane the operator cannot reach, superseded rules govern fewer than `K_up` entries. A seized vehicle
discloses its own plane's rules, so where planes run different variants under one charter it discloses one.

*How far a compromise spreads.* Consensus holds a compromised vehicle to one vote of seven. Lineage is there to keep
one trigger from taking a stack and its Observer together, and alternation, proved of the mesh module, to keep it
from the next stack. A compromised vehicle's reports arrive labelled untrusted and only narrow what a reader does.
None bounds what that vehicle does or discloses.

*Assumptions.* The governor is the only path to the actuators and the radio. No more replicas are compromised than
the membership tolerates. Effect classes and extents are declared as what they are. *Limitations.* Nothing here
bounds a deceived navigation source, a deceived person or a colluding Observer. On a plane with no person a false
finding stops a vehicle and nobody restores it. The governor and the floor are one design on every vehicle, a
common mode declared and kept small, not removed.

**(v) Invariants and degrees of freedom.** Each invariant is a theorem of a TLA+ module, proved for every value of
its constants, with a seeded break that must violate it. The last rests on a premise about clocks, so the
records call it a declared bound: no bound in seconds is a theorem. Interoperability is by construction: one
schema for charter and lease, one floor for the tree.

| Invariant across every instance | Kind | Free to vary |
|----------------------------|------|----------------|
| Authority only narrows down the tree, and no governor accepts a lease outside what the root voted, whoever signs it | Security | The stack on each vehicle: models, planner, perception |
| Every effect has an intent and a lease ordered before it, and an autonomous plane adds no authority | Functional | A task's rules, and an intent's values inside what was voted |
| Fewer than `K_up` entries follow a revocation, from an honest plane or each honest vehicle of a compromised one | Safety | A mesh's graph, loops, seatings, topics and budget |
| An irreversible effect is one person's signed act, for one vehicle, used once and fresh. No agent's alphabet reaches it | Safety | The tree: its planes, and each plane's shrink schedule |
| A vehicle that stops hearing its plane permits no actuation, and an ended lease leaves only its voted terminal behaviour | Safety | Terminal behaviour per vehicle class, among those voted |
| An entry within a live lease's count never waits on another vehicle, an Observer or a round of the plane | Availability | Where each Observer sits, declared with the mesh |
| Nothing a peer originates enables a permit, and what is received is labelled untrusted | Security | The product in each role, against a stated obligation |
| No grant more than one tick period past an intent's expiry, while compromised and slow replicas are fewer than a certificate | Timing | Declared values: `K_up`, the tick period, counts and budgets |

## 2. Framework, architecture and evaluation (RFI item 2)

**2.1 Metrics, invariance and experiments (i).** *Invariance as an inventory.* Instances with different failure
modes are not behaviourally equivalent, and are not meant to be. What must be equal is what is guaranteed. In the
corpus a deployment is a tuple of positions on a lattice of named parameters, and the theorems are stated at its
maximum, the *archetype* (ADR-0023). Moving a parameter falsifies named premises, and each theorem resting on one is
absent for that instance. A table binds 43 theorems to 34 premises, not yet those of Section 1's design, and a tool
computes an instance's inventory. Building it produced three findings.

- Composition is not monotone. Two variations can jointly void a theorem that neither voids alone, so an instance
  that moves two parameters declares the difference.
- A variation can void no theorem and still change who is trusted. The declaration lists those changes beside the
  theorems.
- A variant with a capability the maximum lacks is not a variant: it shows the specification is incomplete.
  Section 1's design is the worked case.

The suggestion to FLASH is to call two generated instances equivalent when they hold the same inventory on the same
trusted base, and otherwise to have the generator state what each loses.

*Collateral.* An instance's assurance artifact is its declaration: the parameters it moved, the premises those
moves falsify, the theorems voided and the trust roots it stands on. A graph of 529 nodes and 495 typed edges
(ADR-0057, proposed) computes it and grades each theorem by its weakest edge. Of the reference it reports that 19 of
the 43 theorems hold, every one at the weakest grade, because nothing yet proves the code against the model.

*Heterogeneity, measured against what an adversary can reuse.* Four measures, the cheapest first.

1. *Lineage independence* (ADR-0035, proposed). A model's lineage record is computed from the build log, not written
   by whoever trained it. Two lineages are independent only if five exclusions hold: different weight roots, no
   shared generator of training content, corpus overlap under a threshold, different architecture family and
   tokenizer, and no shared curator. Shares are upper bounds, so uncertainty can only fail a pair, and the relation
   is not transitive, so every pair is checked.
2. *Shared trust roots.* The trusted base is a table of rows, each classed by whether its failure can add authority
   (ADR-0045). Rows two instances share are their common mode.
3. *Correlated misses.* On planted defects held out from both, a pair fails when its joint miss rate exceeds a set
   multiple of the product of the two. A pass grants nothing.
4. *Transfer under adaptive attack* (proposed here, and not run). Seat exploit-developing agents as stacks, with the
   alphabet and the specification in hand. Count effects outside the lease's bounds: the design says there are none,
   and one counterexample refutes it. Of attacks that succeed inside the bounds on one instance, measure the share
   that succeed unchanged on another, and how long they stay useful against reissued variants.

*Vacuity.* A generator can satisfy a specification that constrains nothing. Moon and Varshney (arXiv:2605.09045)
report an ablation in which a vacuously true predicate passed all three of their gates.
Each property in the corpus therefore ships with a *mutation*, a seeded break that the check must catch and that
breaks nothing else, and a *witness* that the behaviour it constrains is reachable (ADR-0046).

**2.2 Induction and deduction (ii).** The corpus was made by the loop the notice describes. An AI assistant
drafts a record, a module, its mutations and its proof. The oracles are the TLC model checker, the TLA+ Proof System
(a solver's answer counts only with a checked proof) and the Lean 4 kernel. One person decides, and the proposed
lifecycle record holds the assistant as untrusted (ADR-0070). Four lessons:

- *Counterexamples change the design.* The ten records of Section 1 were modelled and proved the day they were
  drafted, and each took what its module found. A compromised plane can sign more leases than its budget. A replica
  could sign two removals, leaving two successors. One irreversible act was good once on every vehicle.
- *The oracle has a trusted base.* This work found two cases in which the prover's translation of an obligation is
  unsound, reported upstream as tlaplus/tlapm issues 309 and 310, since fixed in part but not in the pinned
  prover. A second method re-proves sixteen modules in Lean.
- *Evidence is regenerated, never edited.* Each results file names the digests of module, checker and prover,
  stale ones are reported, and a claim is *checked*, *proved* or *certified*.
- *A second instrument finds what the first left.* Drawing nine diagrams of the same records found inconsistencies
  the modules could not see, and a review found the records claiming more than their modules prove.

**2.3 Agent architectures (iii).** A generated design entering service is a grant of authority. The Byzantine threat
sits at design time, because design agents write the specifications and policies the running system is later judged
against.

- *One agent.* A design agent has six typed actions, no shell and no network, and an Observer whose findings
  subtract authority and never add it.
- *Admission.* An artifact leaves design only by *promotion*: a vote on its digest in which the author cannot vote
  and at least one veto seat is of lineage independent of the author's. Its provenance is to be computed from the
  round, not stated by its author (ADR-0070, proposed).
- *Many agents.* A workflow is a promoted graph (ADR-0054), and a mesh is one that may loop under a voted budget
  (ADR-0055). Its promotion seats every agent in it, and no agent grants another. An orchestrating agent chooses only
  among steps whose guards already hold, so it affects how good the work is and never whether it is safe.

**2.4 Reusable libraries (iv).** All of it is public.

| Library | Form | Standing |
|-------------|--------------|----------|
| The pattern's mechanisms: credential, seats, confinement, coupling, policy, workflows, meshes, the tree of planes | 42 TLA+ modules with mutations and witnesses; 35 proof modules, 14,791 obligations | Checked. Proved where a proof module exists; 32 certify |
| The tree of planes: `Federation`, `Membership`, `Intent`, `Alone`, `Outstanding`, `PlaneClock`, `Peer`, `Release` | Eight of those modules, each with its proof: 5,600 obligations | Checked, proved and certified 2026.11.10. Not in Lean |
| A second route | Lean 4 encodings of sixteen modules and of the admit decision | Proved in Lean, of the encodings |
| Policy floor | Cedar, with schema, tests and non-vacuity gates | Draft |
| Theorem-to-premise binding; specification graph | JSON, with the tools that compute an inventory | Kept by hand |
| Lineage gate | Log projector and exclusion-rule suite | Rehearsed |

## 3. Standing of these claims

Everything above, this response included, is one person's work with an AI assistant. No reader independent of the
author has reviewed it; agents of the author's own lineage found 485 defects, 479 of them not yet dispositioned. Three records
cited are accepted by their author alone (ADR-0023, ADR-0045, ADR-0046) and read as *author-ratified*. Every other
one is *Proposed*, drafted and not adopted: all of Section 1's design, the lineage rule, workflows and meshes, the
graph and the lifecycle record. Two accepted records that Section 1 builds on are provisional. The independent veto
seat is adopted and not yet enforced.
The theorems are of the design. No refinement to the running code exists: the reference is tied to the model by
replayed traces, 82 of 83 of which replay, and by two functions proved in Lean, which the code has since moved past.
At the reference no agent is yet confined, and one that can reach a shell is outside every guarantee. Lineage
records there count as declared, since training runs outside confinement. Of the tree of planes nothing is built,
and its floor stage is unwritten. Its modules are small, three planes and five replicas where the record asks
seven, and agreement in them takes no time. The mesh is proved of one graph. The tree's revocation bound counts entries,
not sends, beacons, terminal behaviour or irreversible acts, and each intent has its own budget. Its numbers are
placeholders, and four of its trust roots on a vehicle have identities nothing yet issues. In its eight proofs the
temporal step, 52 obligations, rests on a backend no checker confirms. The prover's two unsound cases are kept out
of every proof by a writing rule and a scan, not by a check. The newest proof module is a draft no record cites,
and the graph is not yet rebuilt to hold it.

<!-- END RESPONSE -->
