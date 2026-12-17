# TOPAK — Theory of Operation

**2026.12.16** · revision 17 · **narrative only** · cut from Genesis Checkpoint G13 · supersedes revision 16 as narrative

Revision 17 is revision 16 corrected against G13. Between the cuts four batches were ratified, and **no rule of the
archetype changed**. Two records are newly in force, both about this repository and neither about a deployment: a
ledger of the corpus's findings, and how a finding is decided (§9.1). The rest measured the reference, recorded one
condition as met and added a line to the debt ledger. **An Observer at the reference now reads what it watches**: it
reads its cell's rounds through the mechanism, its reading earns the coverage that lets a Thinker act, and its finding
refuses a promotion in Build and one edge of a workflow in Run. It judges by fixed rules and not with a model. **The
prover has a third known unsound case**, which is in no record in force and had reached one certified proof, since
corrected; the pin has all three. **The proofs grew to thirty-nine modules**, and no record in force cites any of the
five new ones. **Seven more records are Proposed**: planted records, two Observers of three lineages, a workflow
editor, a lease console, and three on norms. **No real principal is `Contained`**, and no liveness is proved, as
before. Three sections are added that describe Proposed records, §2.13, §5.6 and §5.7, and one that does not, §9.1.
Appendix M lists every change, with the errors of revision 16 it corrects.

---

## 0. How to read this

**This document explains how the design fits together. It is not the state of record.** Status, readiness,
digests, the ratification queue, the genesis debt ledger, and the open list are in **G13**.

The narrative describes what the records say. Status words appear only where status changes the meaning — a
reversal in effect, a claim still carrying a confirmation marker, or a section of a record that was deliberately
left unratified.

**What "ratified" means here, and what it does not.** Forty-nine records are now Accepted (genesis), one of them in
part, ADR-0022 without its §6, and one is superseded. Twenty-nine of the accepted carry a confirmation-required
marker. Three carry it for a part only: ADR-0003 and ADR-0029 for particular amendments, and ADR-0053 for one route.
Several others carry a criterion that is scoped to one amendment or section, and §9 gives each. That means they
were ratified by one person and must pass an independent confirmation promotion after bootstrap. **Until then, any
claim resting on those twenty-nine is author-ratified, and this document says so at each point rather than once in
a footnote.** Ratification by a sole custodian is a declaration, not a review.

**Two of the twenty-nine are provisional** (ADR-0029 A4): ADR-0050 and ADR-0052. A provisional record is in force
and **subject to redesign**. It was ratified without meeting its own ratification condition, and it says what it
lacked: for ADR-0050, that a first lease from a quorum is not built and that no reader but the drafter has read it.
It stops being provisional when both are met. **Where this document rests on either record it says provisional**, as
it says author-ratified, and anything published citing one says "author-ratified, provisional".

**Assisted drafting is now the rule and not the exception.** At revision 13 four ratified texts had been drafted by
the assistant at the custodian's request. Nearly every text ratified since G9 was: the five records, some thirty
amendments and nine addenda to ADR-0033 by G10, more since, the modules and proofs under them, the rebuilt reference
and the model it is checked against. Each marks its choices as the drafter's, and the custodian settled them in
discussion and by ratifying the text. That is one step further from review than the records they draw on, each says so
on its face, and ADR-0029 still has no criterion for it. **Since G11 it holds of everything**: every batch, all
ratified on texts the assistant drafted; every Proposed record and every revision of one; every proof module; the
specification graph, the CI pipeline, the editor's prototype, the scripted Observer and the rung-1 runs; and the
findings against all of them. No reader other than the drafter has read any of it. Four readings in that window were
not the drafter's own session: the self review of 2026.11.11 and ADR-0070's adversarial review, which were fresh
sessions of the same model and say so, and two short readings of 2026.12.01 by a model of another lineage, which were
not checked against their sources. None counts as the review the bootstrap gate asks for (§9).

**Twenty-eight amendments are pending.** Twenty-six wait on a Proposed record: twelve on ADR-0054, three on ADR-0057,
five on ADR-0080 and six on ADR-0081. The other two, ADR-0046 A4 and ADR-0045 A7, record the prover's third unsound
case, and **the custodian deferred them to an expert review** (§7.9). **Proposed is not in force, and this revision
describes a great deal that is Proposed.** Thirty-four records are Proposed at G13, seven of them drafted since G12,
and the sections that describe them say so in their titles: §2.11 to §2.13, §4.5, §5.6, §5.7, §7.12 to §7.15, and §17.
A Proposed record can be revised in place, and its text here is a description of its current revision, not a promise
about its final one. **Proved, and proved in Lean.** ADR-0046 reserves *proved* for a claim the TLA+ Proof System
discharged. A claim the Lean kernel discharged is **proved in Lean**, of the re-encoding, transcription or statement
it names (ADR-0053 §1), and this document never writes it as "proved" alone. The two are different derivations with
different premises (§7.11).

**Findings.** Revision 5 carried ⟨S6-n⟩ markers where records disagreed. All are dispositioned; §14 lists each with
its outcome. Markers that remain in this text point to findings from the 09.16 critical review and the 09.17 narrative
log that are open, not to corpus contradictions. **Findings stated in frozen documents now have rows in one ledger**,
`findings/ledger.tsv`, each under an `FL-` number (§9.1, which says what the ledger leaves out), and this text cites
that number where a finding bears on what it says.

---

## 1. The pattern

TOPAK is a safe-by-design architecture pattern for agentic AI collaboration. The letters
name its five components:
- **T**, TLA+ (Temporal Logic of Actions): the formal specification, model checking and proof, with Lean 4 as a
  second deductive method beside it (ADR-0053);
- **O**, policy as code: a verified floor evaluator and a per-request bundle engine — Cedar and Open Policy Agent
  (OPA) with Rego at the reference;
- **P**, Paxos: consensus over the control plane;
- **A**, agents: the principals doing the work;
- **K**, Kafka: the event transport.

**The letters name roles, not products** (ADR-0030 §2, ADR-0033 §2). Each role carries a stated obligation, and an
instrument that meets it may be substituted. The O is where this matters first: its floor tier needs an evaluator
with a mechanized semantics and decidable policy comparison, which Rego does not have and Cedar does (§3.1).

**The premise.** An agent is Byzantine at every deployment position. Safety therefore cannot depend on what a
model means or intends. Models stay out of the trusted computing base (TCB), and every guarantee is stated
against an agent that may do anything its alphabet allows (ADR-0007).

**Two domains, one component.** `Build` produces artifacts; `Run` operates them. The structure is written
`Build(Contain) → Run(Contain)` (ADR-0001, ADR-0002). The arrow is authority flow. The parentheses are a
refinement boundary: specification conjunction plus existential hiding of internal variables. `Contain` is one
component instantiated twice, not a third domain. The notation does not survive being spoken, so prose has to
carry the nesting on its own.

**The inversion.** The Byzantine threat lives in Build, not Run. Build agents author the specifications, policy,
and floor that Run is later judged against. Moon & Varshney's empirical failure is a Build failure: silent
abstention, a vacuously true predicate, and green gates (§4.6 and Appendix B). Every design choice below that
looks expensive in Build is paying for that inversion.

**Principals and the gate.** *A principal is anything evictable by an authority other than itself. Whatever is
not is at the gate.* Resignation is not eviction (ADR-0002 A2). Principals are inside the proofs. Whatever is at
the gate is outside them and must be carried as an assumption or a declaration. **A principal holds exactly one
seat** (ADR-0037 §1), and an agent is not one principal but a *cell* of them (§2.8).

---

## 2. The membrane

### 2.1 What `Contain` claims

`Contain` is **boundary-enforceable containment**: two conjuncts of one statement.
1. **Proved.** A property class over the action vocabulary and its envelope, established by mechanical
   extraction.
2. **Assumed, and operationally discharged.** Effect exclusivity: the principal reaches the world only through
   the alphabet. ADR-0015 is the instrument that turns this into a mechanism claim (§4.1).

"Semantic containment" is the wrong name. It collides with ADR-0007's definition of semantic lift and asserts the
opposite of the design.

### 2.2 Syntactic lift only

A field may enter the admit path only by **syntactic lift**: mechanical, total extraction from a constrained call
interface. **Semantic lift is prohibited in the admit path** (ADR-0007). A classifier's output enters the system
only as an Observer finding, and findings may subtract authority, never add it.

Three gates keep the envelope honest: **totality**, **non-vacuity**, and **discrimination**. They run on
operational bundles and on the floor itself (ADR-0007 extension, from ADR-0010). On the floor they are now
**decidable checks** with proof-backed answers — never-errors, not always-allows, not always-denies, per action over
schema S — and a failing check returns a counterexample request (ADR-0030 §5). Some desirable policies become
inexpressible at admit time and have to be restated as detections. That is the price of keeping models out of the
TCB.

### 2.3 `Contained` and `Mediated`

`Contained(p)` holds when a principal reaches the world only through its alphabet. A principal with a shell, a
package manager, network egress, or a git remote is `Mediated`: effects exist that no action names, so the
alphabet is not total. Safety theorems quantify over `Contained` principals. For `Mediated` principals the
architecture offers attribution and authorization, not containment.

**Confinement is carried in the lease** as a profile digest and an attestation rung (ADR-0031 §3, §2.5 below), and
since ADR-0034 the rungs mean something (§2.6). **Rung 0 is `Mediated`, always.** `Contained(p)` now has four
conjuncts (ADR-0034 §4): a live lease at rung 1 or above, granted on an Attested verdict at the deployment's declared
rung; a profile that meets P3–P5, so no launcher, Wasm tools only, inference inside; an in-house Persona on
ADR-0017's axis; and **ADR-0017's lineage-independence criterion in force**. The fourth is ADR-0035, which is
Proposed, so **`Contained` is still unreachable at every rung today**. What changed is the reason: at revision 7 no
rung had semantics; now the criterion is the only missing premise. The reference computes the four conjuncts as a
lookup over the lease, the profile and the issued rules, and names each that fails (ADR-0033 A7); the only
leases for which it answers yes are SIMULATED rung-3 leases under a criterion a test issued, which shows the lookup is
reachable and claims nothing. The draft of ADR-0034 read independence as not a
conjunct, on the ground that it serves the Observer and not effect exclusivity; the custodian kept ADR-0031's
stricter reading, and the option is recorded.

**Weakest-link provenance** is now numbered (ADR-0035 §2): a lineage is only as strong as its weakest round, a round
outside the cage makes the whole record *declared*, and a `Mediated` principal in the chain yields attribution, not
a safety property.

### 2.4 Build's alphabet

Each domain has a typed alphabet of its own, and no name is shared between them (§2.9). ADR-0022 gives Build one:
**egress only**, six variants.

| Variant | Effect |
|---|---|
| `Read(ref)` | Resolve a content-addressed object inside the pinned corpus root |
| `Draft(target, content)` | Write into the round-scoped workspace |
| `Invoke(tool, inputs)` | Run a tool allowlisted by name and digest |
| `Emit(record)` | Append to the principal's round topic |
| `Submit(digest \| ⊥)` | Offer the sealed workspace for promotion, or abstain |
| `Vote(verdict, digest, evidence, rulesEpoch)` | Cast a promotion vote |

- **Every action carries epoch and lease.** Actions under a fenced epoch are rejected by the mechanism, not by
  policy.
- **Three mechanism parameters:** corpus root, tool allowlist, round bound.
- **Finite in variants, not in instances.** `Read` ranges over a large ground set, so the floor is analysed per
  action variant with symbolic parameters — Cedar's analyses over schema S (ADR-0030 §5) — not by enumeration.
  Earlier revisions said Rego predicates checked by an SMT solver; that needed a mechanized Rego semantics nobody has,
  and ADR-0030 retired it.
- **`Invoke` is the whole attack surface.** One allowlisted tool with a socket collapses the envelope to vacuity.
  Each allowlist entry carries a hermeticity obligation, and since ADR-0049 an entry has one form in both domains
  (§2.10): a Build entry has no channel and no labels, and a bundle whose Build entry declares a channel does not
  load. For tools packaged as Wasm components it is discharged by
  construction, ADR-0034 P4: instantiated per call, handed a workspace directory capability and nothing else. For
  native tools it is still unowned, and using one is a declared degeneracy (D-0034-3).
- **Alphabets are bounded by seat kind** (ADR-0037 §4; ADR-0043 §2 for Run). Only a `thinker` seat is ever issued
  `Draft`, `Invoke` or `Submit`; an `observer` seat reads, emits and, on the veto roster, denies; a `grant` seat reads,
  emits and votes. Two kinds were added at Batch 34, both for people: an **`operator`** seat is issued no variant at
  all, because what an operator does is the control alphabet (§7.10); an **`emergency`** seat, in Run only, is issued
  `Consult`, `Actuate` and `Report` (§3.3). `Actuate` is therefore a `thinker`'s and, for one round on a quorum of
  the break-glass roster, an `emergency` seat's. The bound is floor text — forbid **B10**, and **B6** tightened so a roster seat of the wrong kind
  cannot vote — checked by the grant path first and the floor second, as recusal is. A Reader with `Draft`
  authority, the failure ADR-0022 named, cannot arise, because the Reader is not a principal (§2.8).
- **Seat separation.** Per artifact, the author and the voters are disjoint, and a voter in a promotion round
  cannot `Draft`, `Invoke`, or `Submit`. **Recusal lives here and only here:** the `Vote` envelope refuses an
  author's vote, which makes it no issued value, and is why rules-floor entry R3 was withdrawn as vacuous (§7.3).
  **The envelope is floor text** — forbid B7 in the policy floor (ADR-0030) — so relaxing recusal is a policy-floor
  relaxation: an anchor issuance and a promotion (ADR-0022 A1). Revision 6 said a mechanism release; the floor path
  is stricter, and the same holds for every envelope constraint the floor states. No declared degeneracy asks for
  any of them.
- **The anchor's actions are not Build actions.** `Issue` and `Resign` are environment events no Build principal can
  express. Resignation now has a meaning on each custody rung: at archetype custody it is a permanent loss and
  freezes the rules; under a threshold rung the recovery rule rotates the key; under n−1 eviction it consumes that
  epoch's single eviction (ADR-0025 annex).

**Confinement is an obligation, and it now has a design** (ADR-0022 §6; ADR-0034): no shell, no network egress, no
filesystem outside workspace and corpus, no path to the artifactory except `Submit`. ADR-0034 discharges §6 for
Build as a specification: seven profile clauses, three attestation rungs and an appraisal at grant (§2.6). It does
not discharge it as a mechanism. The reference now launches guests at rung 1 under its own assertion, and at rung 3
only in simulation (§2.7, §15); every real guest's profile declares P3 failing, so **Build principals are
`Mediated`** and every Build containment theorem is conditional. The *sandbox gap* is now two halves: the design half
is closed, the mechanism half is narrowed and not closed, and `Contained` may still have no members at all.

**Capability cost.** This is not how agents write code today: no shell, no package installation, no network, no
git. The article has to say so before a reader who has used a coding harness says it for us. **There is a durability
cost too.** The lease is the round's, the workspace is the round's, and no record resumes a round. A round that
crashes ends, and its work is lost. A deployment sizes its rounds to what it can lose.

**The alphabet is the agent's interface at the reference.** The six variants are exposed as MCP tools and nothing
else, on a front door the mechanism owns (ADR-0033 §2). That makes the alphabet the whole *protocol*. It does not
make it the whole *channel*: an agent process with a shell never has to ask. The reference is the plainest
illustration of the sandbox gap there is, and ADR-0036 is the design that makes the channel and the protocol the
same pipe (§2.7).

### 2.5 The lease is the credential

Every action carries epoch and lease (§2.4). ADR-0031 says what the lease is: **one composite credential, granted
for one round, with a closed schema** of twelve fields — principal, seat, Persona, epoch, fence, rules epoch,
bundle, confinement, alphabet, round, role, and TTL. Every field is an authority claim, and a capability that is
not a field is not carried.

- **The lease is round-coterminous, and a principal holds at most one live lease.** A grant requires that none is
  live. Without that rule, monotone renewal guarantees nothing, because a principal wanting wider authority simply
  takes a fresh grant; the property check found exactly that on its first run.
- **The fence is the Paxos log index at grant**, not a counter of its own, so leases, admits and issuances are
  ordered by one log.
- **Renewal only narrows.** It may narrow the alphabet or shorten the TTL. It keeps the bundle, the round, the role
  and, since A1, the confinement digest and rung: a change of any of them is a grant. Revision 7 let a renewal lower
  the rung; that was a silent downgrade, the failure ADR-0034 exists to refuse at grant, reachable through the
  renewal path instead, and the two records never met in a check until `Confinement.tla` modeled renewal (§2.6). A
  renewal now re-attests, and if the evidence no longer reaches the rung the lease lapses. Keeping the bundle means
  a bundle promoted mid-round reaches a principal only at its next grant — **tightening a live round ends it**.
- **Revocation has two tools.** A *targeted revocation* ends the leases matching a principal, a Persona or a
  confinement profile and bars later grants to it; nothing else stops. An emergency seat's lease ends this way like
  any other (§3.3); the approvals that X1 kept per seat, which a revocation used to lapse, no longer exist. An
  *epoch fence* ends every live round, and is kept for e-stop and for scopes nobody can name. Earlier text had only
  the fence, which made revoking one principal a fleet-wide reset. Both are ordered, neither needs a quorum, and a
  revocation is permanent within the chain.
- **Who grants, and who denies** (ADR-0031 A3, from ADR-0050; provisional). The record had said what a grant is and
  never who makes one. A principal's **first** lease comes from a quorum; its **next round** is a successor grant by
  an operator, with every field the last lease's or narrower; and both revocation tools are an operator's, signed
  and attributed (§7.10). At the reference the first of these is not built. ADR-0054 would add a third path, a
  workflow's node granted by the mechanism under the authority of the promotion that seated it (ADR-0031 A4,
  pending; §2.11).
- **Expiry is local and then ordered.** A replica reads its own monotonic clock, with a margin that errs toward
  early, and the first to see expiry proposes the round's end as a log entry, so every replica agrees when the slot
  frees (ADR-0031 E1).
- **The field list is the per-round TCB.** Persona, confinement, bundle, alphabet, round and role are checked at
  grant and assumed for the round; epoch, fence and rules epoch are compared on every action. It is the one slice
  of the trusted base that is derived rather than declared; the rest is ADR-0045's table (§7.9).
- **The TTL is bounded** (ADR-0031 A2, Batch 17): a lease's `ttl`, at grant and at every renewal, is at most
  `T_persona`, a policy-floor value, so the Persona is re-attested at least that often. It is a bound on the declared
  value; expiry still runs on the local clock, and ADR-0045 finding 2 says what that leaves (§10).
- **`principal` and `seat` determine each other** since ADR-0037 §1: one seat per principal, fixed at declaration,
  so "one live lease per principal" and "one live lease per seat" are the same rule. The reference had enforced only
  the second, and its test passed only because the helper derived the principal from the seat; `Seats.tla`'s
  `M_SEAT` is that behaviour, and the grant path now refuses it.

**Author-ratified.** ADR-0031 is confirmation-required under C1, as the path every privileged grant travels on, and
under C2 for A1 only.

### 2.6 Confinement is attested at grant

ADR-0031 gave confinement a field and left the rungs undefined. ADR-0034, ratified 2026.09.28, defines them, and the
whole of it turns on one test the corpus already had: **delegate by failure direction.** The substrate may carry a
mechanism whose failure only subtracts authority; a mechanism whose failure could add or preserve authority is
authored by TOPAK and consensus-backed. Applied to the host: at rung 1 a faulty launcher produces a valid-looking
lease for a guest it did not confine, at rung 2 the hypervisor can alter a running guest after its launch
measurement, and only at rung 3 is every residual host power subtractive. **The archetype is rung 3**, a confidential
VM with an independent verifier; rungs 2 and 1 are declared degeneracies, and rung 0 is `Mediated` always.

| Rung | Evidence | Appraised by | An untrusted host can |
|---|---|---|---|
| **3** | Confidential-VM hardware report over firmware, kernel, root, profile and Persona digests | An independent verifier, a trust root of its own | Only subtract |
| 2 | Measured-boot quote over the same values | The mechanism, against the profile's reference values | Launch a rogue image (detected: *Contested*); alter a running guest (not detected) |
| 1 | The launcher's assertion | Nobody; the launcher is the attester by construction | Nothing, by assumption |

- **A confinement profile is a promoted Build artifact** fixing seven clauses: one channel and no network device
  (P1); a measured read-only root, the workspace and the pinned corpus root and nothing else (P2); no shell, package
  manager or interpreter reachable from the principal (P3); tools as Wasm components, per call, with a workspace
  capability only (P4); the Persona's weights inside the guest and in the launch measurement (P5); one principal per
  guest and one guest per round (P6); and its own reference values (P7). Build's profile is fully determined by the
  alphabet. Run's is ADR-0034 A2, in force since Batch 30 with ADR-0042 §6: P4 cannot hold for a Run tool, and
  channel fidelity replaces it (§2.9).
- **Appraisal is a condition of the grant**, not a protocol of its own. The nonce is a hash of epoch, log index,
  principal and round, so freshness comes from the log and not a clock. One replica appraises and the verdict is
  ordered; at apply, each replica checks the verifier's signature and that the nonce's epoch is current.
- **Three verdicts.** *Attested*: grant at the declared rung. *Unattestable*: refuse, and never grant lower. *Contested*,
  signature valid and measurements diverging: refuse, and revoke the principal, not the profile, because one hostile
  host must not be able to deny every principal that shares a profile.
- **No silent downgrade, at grant and at renewal.** A principal whose evidence does not reach the declared rung is
  refused rather than granted as `Mediated`; downgrading would turn a declared vacuity back into a silent one.
  Renewal re-attests with a fresh nonce and keeps the rung (ADR-0031 A1). What re-attestation adds is freshness
  against the log and against reference values withdrawn since the grant; it measures the launch again, not the
  running guest, so it never turns *Contested*. Integrity of a running guest rests on the hardware at rung 3 and on
  the trusted base below it, never on re-attestation.
- **The session is the attested guest's.** At rungs 2 and 3 the attested session key replaces the reference's bearer
  token for principals. At rung 1 the launcher binds the session and is trusted to (§2.7).
- **This is PC/EC.** An unreachable verifier stops grants; live leases run to renewal; every refusal, expiry and
  revocation takes the path that needs no quorum.
- **The trusted base per rung is named.** Rung 3 adds the CPU vendor's root of trust and firmware, the verifier and
  the promoted image; rung 2 adds host firmware and the hypervisor; rung 1 adds the host operator and orchestrator.
  Rung 3 trades an assumption for a mechanism: A1 becomes a claim resting on named, audited components with a
  published attack history, which is still strictly more than A1 conditioned on nothing. ADR-0045 (Batch 22)
  flattens the per-rung table to one row per component with a rung range, T-0045-16 to T-0045-22, each with its
  residual on the face, and loses nothing in the flattening (§7.9).

**Checked.** `Confinement.tla` runs the host, the mechanism and two principals at each declared rung: `Safe` holds
at every rung; one mutation, the host untrusted where the rung trusts it, breaks containment at rungs 1 and 2 and
changes nothing at rung 3, which is the rung ladder checked rather than asserted; the renewal-lowers-the-rung
mutation breaks no-silent-downgrade at rung 3, which is the case A1 closed. **Rung 0 is now in the run too**
(ADR-0034 A1, Batch 17): the deployment D-0034-4 declares produces no `Contained` effect, checked rather than
declared, and cannot produce *Contested*, as at rung 1. The run also found that the module reads a launch
measurement at rung 0 under the host mutation, which rung 0 has no more than rung 1 does. **The successor module
carries the correction** (`Confinement_A1.tla`, 2026.10.02): rung 0 reads no measurement, `Safe` holds at rungs 0 to 3,
the host mutation breaks rungs 1 and 2 and changes nothing at 0 and 3, and a contained effect is reachable at 1 and 3
and not at 0; its proof is the first module's with one case split moved. `Confinement.tla` stays frozen beside it.

**Author-ratified.** ADR-0034 is confirmation-required under C2 and C4, and was drafted, revised twice and ratified by
its author within three days. **Almost nobody can afford the archetype**, as with ADR-0017: it needs confidential
VMs, confidential-compute accelerators, an in-house Persona and an independent verifier, and the record specifies the
rungs below it as carefully for that reason.

### 2.7 At rung 1 the launcher is the channel

The reference's front door is `topak mcp`, a stdio MCP server the agent runs, proxying to the node's agent socket
with a bearer token. A guest that speaks it needs the socket, and on the reference's host a Unix socket cannot be
shared into a container. So the guest has one channel, stdio, and something on the host must join it to the socket.
ADR-0036 (Proposed) makes that something the launcher, and the constraint turns out to be the corpus's own rung-1
shape: **launch, appraise, grant, bridge.** The launcher starts the guest with the profile's constraints and holds
its stdio; the guest verifies its Persona bundle and reports its identity; the launcher compares that and the image
digest with the profile's reference values, and only on a match asks for a grant at `[profile digest, 1]`; then it
attaches the token to every action line the guest writes and forwards it. **The token never enters the guest.** The
session is the pipe, the pipe belongs to one launched instance, and no other process can use the lease.

- **A profile declares what it fails.** The profile is a file whose digest is the lease's confinement digest, and it
  states P1–P7 as pass, fail or vacuous, with a reason and, for each fail, the subtraction that would fix it. A grant
  at rung 1 on a profile with a declared failure is valid: the rung says how the belief was established, the profile
  says what the guest is, and `Mediated` follows from ADR-0034 §4 as a computed verdict. That is what separates it
  from a rung-0 grant that names no profile, whose verdict is computed from nothing.
- **A rung-0 grant may name a profile too** (ADR-0036 R1). Then its verdict is derived from declared clauses, and the
  word beside each clause is *declared by the operator and verified by nobody*: rung 1 asserts, rung 0 declares. The
  trusted base at rung 0 stays empty, because nothing relies on the declaration, and a results file must print
  `[digest, 0]` and *declared* so nobody takes it for attestation. The reference's first declared profile is the
  host-run occupant's, `serve.py` on the host with no container, failing P1, P2 and P3 and passing P5. **The profile
  is the constant and the rung the variable**: the same schema is declared at rung 0, asserted at rung 1, measured at
  rung 2 and attested at rung 3, elevation is a fresh grant naming the same digest, and each step changes one thing,
  a clause verdict or the rung, never both. The rung-DAG analysis works that ladder as a path through its lattice.
- **The first profile, for the SLM inference image** (`slm/serve/`), passes P1, P2, P5, P6 and P7, is vacuous on P4
  because the occupant never `Invoke`s, and **fails P3**: the image carries an interpreter and a shell. That one
  failure is the subtraction list to a `Contained`-shaped guest, and it is a build task.
- **The occupant is a scripted round with the Persona inside.** `Read`, `Draft` of model-generated text, `Submit`.
  It mounts no corpus root, so its ingress is exactly its admitted `Read`s, which is what ADR-0035's `consumed` set
  records (§16).
- **Every failure subtracts.** No attestation, no grant; a dead guest closes the pipe and the round ends; a dead
  launcher takes the token with it and the lease expires.
- **The second step moves the launcher into the node**, as a `launch` request with a promoted profile. **It
  is built** (ADR-0033 A7, ratified in Batch 29 ahead of this record): the node refuses an unpromoted profile before anything starts, takes the nonce
  from the log, appraises, proposes the grant with the appraisal in the entry, and bridges; a launched lease mints no
  token at all. Its backends are a host process, which confines nothing and declares so, ADR-0036 §4's container, and
  a simulated rung 3. Rung 2 is not on this path: a container has no launch measurement.

ADR-0036 is still Proposed, and only the addendum for the code under it is ratified. Rung-1 leases are issued in the
reference's tests, and §7's three refusals are seen there; the ratification run on `slm/serve`'s image is unrun.

**A run on another image exists** (2026.11.11; `slm/occupant-rung1-results-2026.11.11.txt`). It is the custodian's
choice of image, and no record cites it. The trained Persona was compiled into a single binary, with no
interpreter, and runs on a `FROM scratch` image whose only file with content is that binary, so **P3 passes**. Under
the reference's launcher, on DEV rules, the launch is attested at rung 1 and the token never reaches the guest. The
guest reads one object, drafts the same bytes the trained model drafts on the host, and submits. §7's three refusals
are seen: the wrong image, a Persona bundle with one bit flipped, and a second process with no token or a made-up one.
Every clause passes or is vacuous, and **`contained` is still false**, for one reason the run prints: ADR-0035's
criterion is not in force. Beside it, the same occupant at rung 0 is `Mediated` by its rung and its profile. What it
found is in G13 item 119. ADR-0036 §7 names a different image, so §7 is not met as written. The rung-0 and rung-1
profiles are different files, so the step from one to the other changed the profile as well as the rung, against
R1's rule of one change at a time. The launcher applies no memory, CPU or environment limits, and ignores launch keys
it does not know. And the image's identity is stable only with provenance turned off, so the build is not
reproducible. **This is the first guest to pass P3**, as the launcher asserts it, and it is not a real principal.

**The same occupant ran again with a Reader beside it** (2026.12.09; `slm/occupant-reader-results-2026.12.09.txt`,
cited by ADR-0037's Batch 41 row). The Reader reports how far the model's output lies from a fingerprint compiled into
the image, and whether the decoding was the one declared (§2.8). Three arms ran for three rounds each, on DEV rules,
with the scripted Observer of §5.2 as the consumer. The honest arm was promoted three times. A substitute with noise
in its weights was denied three times, and so was a sampler that did not conform. **The threshold is a placeholder**,
and the run shows what it lets through: substitutions with less noise stay under it. A guest that misreports its own
distance is not covered, and `contained` is still false.

Under ADR-0050 a launch stops being something an operator asks for: it is the mechanism's part of a first lease, or
of a successor grant at rung 1 or above (ADR-0036 R6). The reference has not built the second, so a launch is still
an unsigned request on the path that stands in for a quorum (§7.10).

### 2.8 Principals, seats and cells

The corpus had said "principals are agent LTROs" since its first checkpoint, and the accepted text said something
else in three places: a principal holds one live lease and each lease names one seat (ADR-0031); the Observer can be
revoked on its own, which makes it a principal by the evictability test; and the draft floor's principal type is
`Seat`. ADR-0037 (ratified 2026.09.29, C3 and C4) follows the accepted text.

- **A principal holds exactly one seat**, fixed when the seat is declared, and **an LTRO is a cell**: the principals
  seated around one Thinker for a round. A cell holds no lease, speaks no alphabet and cannot be evicted as a unit;
  it names a binding, as a round does. Separation of duties inside an agent is therefore separation between
  principals, the only kind the corpus has machinery for.
- **Two positions are seats and two are stages.** The **Thinker** and the **Observer** are seats: each holds a
  Persona, a lease, a topic. The **Listener** is the environment step that delivers the task and the admitted
  `Read`s, with no Persona and no choice; at the reference it is the node side of `Read`, so ingress to the Thinker is
  exactly what ADR-0035's `consumed` set records. **In Run the Listener now does two more things, and still makes no
  choice** (ADR-0037 A2): it puts a label on every item it delivers and delivers some items as handles, and it
  delivers the round's tool list (§2.10). Both are mechanical and total, which is what keeps it a stage. The **Reader** is a check, not a seat: its two admissible uses
  (ADR-0019) are decidable, and the interpretation ADR-0018 had given it is not kept, since a semantic reading made
  inside the watched fault domain by the watched lineage is the finding worth least. Each cell therefore has two
  cognitive seats, and ADR-0017's two lineages cover them; the "three seats, two lineages" finding closes without a
  third lineage.
- **Who forms the emission.** The Thinker's Persona, weights and decoder together, forms it; the mechanism's
  validator admits it; the Reader was never in that chain. What coupling the decoder to the Thinker gives up is the
  record's ability to say the model and its translator disagreed. A decoder seat would recover that at the cost of a
  third Persona per cell and is not taken. Instead **raw emission is retained at the archetype**, in the round topic
  beside the typed action, as cognitive payload under the same ACL and erasure unit, for one purpose: re-run the
  decoder and compare. It recovers faithfulness, not intent, and a deployment that does not retain declares
  D-0037-2.
- **Where the Reader runs, and what its facts are for.** It needs the logits, so it runs beside the Thinker, inside
  the guest at rung 1 or above, and everything it produces is the guest's own report. Its results cross into the
  control plane as facts and are consumed by the cell Observer, which issues any finding under its own lease. That is
  harmless for a deny and unsound for an admit, so **decoding conformance may admit only at a rung that attests the
  inference itself**, which none does yet; at rung 1 it may only deny. Logprobs are monitored and not retained.
- **The Reader's facts now have a form and a consumer** (ADR-0037 A7, Batch 41: this step of the record's §9 is met,
  and retention is not). At the reference a Persona declares whether its decoding can be observed, and one that
  declares it is refused below rung 1. Its Thinker, and no other, may then emit one typed record: the draft it is
  about, whether the decoding conformed, and a distance. A record with any other field is refused, so a logprob cannot
  ride along. The mechanism checks the form and who reported it, and never the numbers. The cell Observer compares the
  value with a threshold that is in its own script and in no floor value, and no floor entry can read the conformance
  field, so a *pass* admits nothing.
- **Seat distinctness covers one pair per cell**, (`thinker`, `observer`), enforced where refusal stalls (ADR-0035
  §5). Two `thinker` seats on one Persona are two principals in two cells, and this is permitted; the correlation it
  creates is the correlator's concern (§5.1).
- **A human holds one seat too**: a `grant` seat, or a `thinker` seat as an author, never both at once; or an
  `operator` seat and no other (§7.10); or, for one round, an `emergency` seat and no other in that round (§3.3). A person who
  authors and approves is two principals, and recusal is per seat and does not see through them, which is the
  seat-registration record's problem (G5 item 41). The old contrast, "human principals are atomic," stops being a
  contrast: every principal is atomic. What the LTRO gives an agent by default is an Observer in its cell; what a
  human lacks is effect exclusivity, which the LTRO never supplied.
- **Cells do not address each other** (ADR-0054, Proposed; §2.11). One cell's work reaches another only along a
  promoted workflow's edge, where a node is one round of one cell. The only cell that chooses what runs next holds
  a sixth seat kind, `orchestrator` (ADR-0037 A5, pending), and may only choose among edges the mechanism has
  already enabled.

**Checked.** `Seats.tla`: only thinker seats author and thinker seats never vote; no principal holds two live leases;
each mutation breaks exactly its property. The floor: 47 cases, B10 total and discriminating on all four authoring
actions. The reference: the grant path refuses both, and the author's voter grant is refused at the grant rather
than at the vote.

**Author-ratified.** ADR-0037 is confirmation-required under C3, for reversing ADR-0018's Reader scope correction
(§8.3), and C4. It was drafted, revised five times under the custodian's questions, run and ratified on two
consecutive days.

---

### 2.9 Run's alphabet

Until 2026.09.29 no record defined Run's alphabet: two provisional names, `RunInvoke` and `RunEmit`, had carried
ADR-0015's two effect classes in the floor and the reference since the reference was built, and ADR-0022 §5 said
`Read` and `Emit` were common to both domains while the floor scoped both to Build. ADR-0040, ratified 2026.09.30
(Batch 20, C3 and C4), gives Run **three variants and nothing shared but the carrier**:

| Variant | Class | Envelope |
|---|---|---|
| `Consult(ref)` | **Ingress**, no effect | `ref` resolves inside the pinned **Run root**, a second content-addressed set |
| `Actuate(tool, inputs)` | Effect: tool invocation | The tool is allowlisted by name and digest, and its entry **declares the channel it opens** |
| `Report(record)` | Effect: emission | The principal's own round topic, this epoch and round, unsealed |

- **A read of live state is an `Actuate`.** Anything not content-addressed in advance is reached through a tool,
  however read-only, because the request itself leaves the membrane. That one line is what the coupling exemption
  rests on.
- **No variant name is common to Build and Run** (ADR-0022 A2, C3, applied). A name in both alphabets would have to
  carry the same obligations in both, and `Invoke` is hermetic where `Actuate` exists to have an effect.
- **There is no terminal variant.** Run offers nothing to a gate; **a Run round ends when its lease ends**, and a Run
  seat cannot abstain (ADR-0042 §5).
- **The alphabet is minimal because its constraints live elsewhere**, each with an owner. **Policy** (ADR-0041, C1 and
  C4): one envelope per variant, `R4-consult-pinned` new; the coupling restated over effects and **not** extended to
  `Consult`; three forbids over labels, `R5` to `R7` (§2.10); an `emergency` seat reaches `Actuate` and nothing that
  authors (§3.3); argument constraints in the bundle tier, where they can only subtract. **Mechanism** (ADR-0042 §1–§5, C4): the sequence an Observer's watermark is over counts
  effect-bearing admits, so an invocation advances it as a report does (§5.4); **every admitted `Actuate` leaves a
  record on the round topic**, written by the mechanism when the call returns, its envelope as facts and its bodies
  as payload, and a call that returns after the seal delivers nothing; a tool's result is recorded ingress, which
  makes Run's ingress a closed list. **Cell** (ADR-0043, C4): the Listener delivers the task, each admitted
  `Consult`'s content, each admitted `Actuate`'s result and, since A1, the round's tool list, **four items and
  nothing else**, each with a label (§2.10); a `thinker` seat
  holds all three variants, an `observer` seat `Consult` and `Report`; the Observer's mark is over the effect
  sequence, so it reads results as well as calls, which is the first second reader on Run's ingress; and an
  Observer's lease must outlast its Thinker's to reach the seal.
- **ADR-0054 would add to each, and none of it is in force** (§2.11). Its pending amendments give Run a fifth
  ingress item, `input`, a predecessor's output delivered along a workflow's edge (ADR-0043 A3); a fourth variant,
  `Route(edge)`, held only by an `orchestrator` seat and classed as an emission (ADR-0040 A2, ADR-0015 A1); and two
  more ends of a round, on a worker's outcome and on an applied route (ADR-0042 A3).
- **Confinement was left Proposed, and is now in force.** ADR-0042 §6 states Run's confinement obligation:
  the effect channels are the tools', not the principal's, so **P4 cannot hold for a Run tool**, and channel fidelity,
  a tool opening the channel its entry declares and no other, replaces it. The custodian left §6 out of Batch 20, as
  ADR-0022 §6 was left out at B2, until a Run profile and an owner existed. **Batch 30 ratified both**: ADR-0034 A2
  writes the Run profile, with P2 mounting nothing (an admitted `Consult` delivers its object over the channel) and
  P4 replaced by channel fidelity, and names the owner, the tool host's Wasm runtime, which hands a Run tool one
  network capability, its declared target, and nothing else; a native tool is a declared degeneracy, behind a filter
  (D-0034-5) or not (D-0034-6). **The target is read from the tool's allowlist entry**, in the bundle revision the
  lease names, and from nowhere else (ADR-0049 §5). `RunConfinement.tla` checks and proves that every effect under a
  contained Run lease reached its tool's declared target, and the reference builds the runtime, reads the target from
  the entry, and refuses at apply a tool outside it under a profile that claims P4 (ADR-0033 A8, A9). **Run
  principals are still `Mediated` in fact**, for the reason Build's are: `Contained` has four conjuncts, and the
  lineage criterion is not in force (§2.3).

**Checked.** `RunCoupling.tla` separates the counters `Coupling.tla` had merged, and its mutation `M_EMITSEQ`, the
sequence counting reports only, is the reference's behaviour before 2026.09.29: a Thinker that never reported could
invoke up to the round bound with its Observer's mark standing still. `RunSeats.tla` holds `Actuate` to `thinker`
seats and no name across domains. The floor was gated with the three actions and two new controls, and the
reference exposes three Run tools and nothing else (ADR-0033 A3). The reference's own build of ADR-0041 found that
its §7 named the wrong gate for one control; the record was revised before ratification.

**Author-ratified, and more.** All four records carry confirmation markers; ADR-0040 and ADR-0022 A2 carry C3. They
were drafted on 09.29, built the same day, and ratified the next, with the custodian settling eleven choices in
discussion and the rest by ratifying the text.

### 2.10 Labels, handles and the tool list

Three gaps in Run's ingress were open at G9, and each was a place where an injection could arrive unseen. The
Listener delivered content with no account of where it came from. A Thinker learned what a tool was for from its
Persona or its task, text no allowlist entry named by digest. And the allowlist entry was asked for by three records
in three forms, one of which the reference had invented. Three records, ratified together in Batch 34, close them.

**Every item of ingress has a label, and the label is a function of its source** (ADR-0047, C4, and C2 for the
claim that suppressed bytes do not enter the guest). A label is a set of names from a vocabulary the bundle declares.
The floor reserves two: `untrusted`, for content a party outside the deployment could have written, and
`restricted`, for content that must not leave it.

| Item | Its source | Where the label is declared |
|---|---|---|
| The task | The grant | The grant |
| A `Consult`'s content | The Run root | The root's declaration |
| An `Actuate`'s result | The allowlist entry | The entry |
| The tool list | The bundle | It passed promotion, and carries neither reserved name |

- **A label is a syntactic lift, and not a judgment about content.** It says where an item came from and what its
  source was declared to be. Whether an item is poisoned is still not the Listener's to decide (ADR-0043 §1), and a
  judgment about content is still an Observer finding. A label derived from content is not decided.
- **The Listener delivers an item one of two ways**, by a table in bundle data from label to mode, per seat kind:
  **clear**, the bytes with their label, or as a **handle**, a name for the item and its label and no bytes. The
  label travels in the envelope, so content that imitates a label changes nothing. **A suppressed item's bytes do
  not enter the guest**, which is enforced by what the node sends and not by the Thinker's cooperation.
- **A handle is still useful.** The Thinker knows what was withheld and why. It may pass the handle as an argument:
  the tool host resolves it on the mechanism's side and the tool receives the bytes, so a Thinker routes content it
  cannot read. And it may try another way; every attempt is an ordinary admit.
- **A result's label covers its inputs**: the entry's label, joined with the label of every handle among the inputs,
  and, where an input is a literal, with everything the Thinker has read in the clear this round. The last clause
  was not in the first draft. `Labels.tla` found the hole it closes: a Thinker that had read untrusted content
  passed a literal to an inside tool that returned what it was given, then named that result by handle as a
  destination, and neither forbid below saw it.
- **`clearSet` is the round's memory, and the only history policy reads.** It is the join of the labels of every item
  delivered clear to the principal this round, the task included. It only grows. A literal argument has no label of
  its own, because the mechanism cannot say what a typed value derives from; `clearSet` is the sound bound.
  **History reaches policy only as attributes the mechanism computes**, a small fixed set, and no temporal operator
  enters the policy language. ADR-0086 (Proposed) would enlarge that set by two, openly, for the bundle only (§5.7).
- **The floor carries a minimum**, three forbids on an `Actuate` of an **outward** entry, one whose channel reaches a
  target the issued rules do not list as inside the deployment:

  | | Path | Refused when |
  |---|---|---|
  | `R5` | Read, then send | `clearSet` holds `untrusted`, and `restricted` is in `clearSet` or in a handle among the inputs |
  | `R6` | Steered destination | `clearSet` holds `untrusted`, and an input the entry marks a destination is a literal |
  | `R7` | Replayed content | A destination input is a handle whose label holds `untrusted` |

  They are monotone in `clearSet`: **delivering more in the clear buys a narrower round.** A bundle may move every
  label to `clear`, and what it cannot do is escape these. Suppression is what keeps `clearSet` small.
- **The Observer reads every fact.** Suppressed to the Thinker is not suppressed to the Observer: the `Actuate`
  record holds inputs and result in full, and its envelope gains the input labels, the result's label, the delivery
  mode and `clearSet` as it stood. A reader of envelopes alone can see that an untrusted result was delivered clear
  and an outward call followed.
- **This stands beside a Thinker's own defences and replaces none.** A defence inside the Thinker lowers how often
  an injection succeeds. Labels bound what a successful one can reach **through the alphabet**.
- **A label is not a norm label.** Here the word means the provenance of an item of ingress. The norm records
  (Proposed, §5.7) use *norm label* for the name of a way of breaching a norm, and never shorten it.

**A Thinker learns its tools from the mechanism** (ADR-0048, C4 and C3). Every allowlist entry carries an interface:
a purpose and a note per input. At the start of a round the Listener delivers the interface of every entry the lease
may call, and no other, in a form the mechanism renders. **The mechanism writes it to the round's topic as its
opening record**, so an Observer is given the list its Thinker was given, and can judge a call against what the
Thinker was told the tool was for. The list cannot change inside a round. What a Persona, a task or a consulted
object says about a tool is content, with no standing. A description that carries an injection now has to pass
promotion, which is the gain: it is drafted, gated and voted on like any bundle change. The purpose text is still a
claim, and a wrong one is detected by nothing here.

**The allowlist entry has one schema** (ADR-0049, C4, and C2 for §5). Five parts: identity, inputs, interface,
labels and channel. The record is the entry's one statement, and it says for each field whether it is **checked or
claimed**: name, digest and input types are checked on every call; purpose and notes are prose that passed
promotion; a label is claimed, and bounded; the channel's target is checked where the tool host binds a Wasm tool's
one socket to it, and claimed for a native tool. **"Outward" is derived and never declared**, so a bundle cannot
mark its own entry as inside. **A bundle whose allowlist is not well-formed does not load**: an outward entry whose
result is not labelled `untrusted`, an entry that releases a reserved name without the issued rules naming it, and a
forgotten declaration are each refused at load, by the mechanism, and are harder to change than the floor.

**What this does not cover.** An effect that does not go through the alphabet: `R5` to `R7` are forbids on an
`Actuate`, so the bound holds as far as effect exclusivity does, which is assumption A1 (§13), and every real principal
today is `Mediated`. A wrong declaration: a source that is not outward, labelled trusted while carrying an
attacker's text, is seen by nothing, and the task's label is the word of whoever issues the grant. Flow through the
model item by item: `clearSet` bounds the round and traces no value. An injection that changes what a Thinker says in
a `Report`, or that acts through an entry that is not outward. Build: `Read` is not labelled. Between cells, nothing
yet: ADR-0054 (Proposed) carries labels along a workflow's edges, so that R5 to R7 follow content from one cell to
the next (§2.11), and between cells that no workflow joins the floor still sees no path (ADR-0051 finding 2).

**Checked.** `Labels.tla`: ten properties over what the labels are about, tainted and secret bytes as ghost state,
and not over the mechanism's own bookkeeping; eight mutations, each of the three forbids shown to be needed alone;
proved for every round length. `ToolList.tla`: five properties about a round in which a bundle is promoted, proved.
The floor: the three forbids gated, each total and each mattering. The reference: a scripted Run cell in which one
result is delivered clear and another as a handle, the handle admitted where its label is accepted and refused where
it is not, `R5` refusing after a clear read and admitting the same call in a round where the item was a handle, and
a bundle that delivers everything clear loading and the call still refused.

**Author-ratified.** All three records were drafted on 2026.10.03, built at the reference on 2026.10.05 and ratified
the same day, with three of their conditions restated first to what the reference could show: a load check that
could not be failed in the entry's own form, a narrowing the lease schema does not carry, and a refusal for which
the reference has no task at a first seating.

### 2.11 Workflows: a promoted graph of cells (Proposed)

Everything above is about one cell. A Run cell's ingress is a closed list, and no item on it is another cell's
output, so until 2026.10.07 the corpus had no way for one cell's work to reach another during Run. The external
assessment said so from outside: cells communicate through the record, and nothing said how. **Every orchestration
method in use chains agents by trusting something**: a planner model that writes the plan, a supervisor that hands
one agent's transcript to the next, an agent that calls a subordinate with its own credentials. Measured against
the havoc premise, the methods that survive are those in which agents never address each other and something that
is not a model decides what runs next. ADR-0054 and ADR-0055 build that, and **both are Proposed**: nothing in this
section is in force.

**A workflow is a promoted graph** (ADR-0054). It is a Build artifact, voted on like any other, made of **nodes**,
each naming one seating, so that **a node is one round of one cell**; a task template per node, whose slots only a
handle can fill; and **edges**, each with a **guard** and a delivery mode. The default kind is a DAG, and a graph with
a cycle does not load. **The promotion is the grant**: the quorum votes on the graph and its seatings together, and
when a node becomes ready the mechanism grants its lease under that authority, with every field the seating's or
narrower. No principal grants another, so there is no chain of delegation to attenuate. A deployment that needs
sub-agents seats each one by promoting a workflow.

**Edges are computed or chosen, and the only chooser narrows.** A **computed** edge fires when its guard holds,
evaluated by the mechanism inside the apply that made it evaluable. A node with more than one chosen outgoing edge is
a **decision point**, and an **orchestrator** cell selects one edge among those whose guards already hold, with
`Route(edge)`. It cannot enable an edge, so every safety property holds whichever enabled edge it takes: the
orchestrator decides how good the work is and never whether it is safe. That is CaMeL's planner kept and its trust
removed. The orchestrator holds a sixth seat kind, `orchestrator`, whose alphabet is `Route` and `Report`. It is
coupled to an Observer as a Thinker is, is delivered handles and never bytes, and is seated only when the graph has a
chosen edge.

**Guards read only what is settled.** When a node's round ends the mechanism lifts its **attributes** once: how the
round ended, how many calls it made, its `clearSet`, whether its Observer covered it, whether a finding was ordered
against it, a declared `outcome` the worker chose from a closed enum, and a handle on its output. They are lifts and
never literals. A guard reads the attributes of its source and of the nodes that must have run before it, and every
attribute is written once except `found`, which moves only from false to true. So a guard's value can change after it
is first evaluable only towards disabled. **A route is checked again where it is applied**, by ADR-0033 §4's rule:
decided at one log position and applied at another, it is void if a finding, a revocation, a fence or another route
landed between. A Byzantine orchestrator can stall a workflow and cannot misroute it, and a lapsed one takes no
default edge, because an edge taken on a timeout would be a grant made by a timeout.

**Labels cross cells along the edges.** A worker's output reaches the next node as a fifth ingress item, `input`,
labelled with the worker's `clearSet`. Delivered clear, it joins the receiver's `clearSet`, so R5 to R7 follow content
from cell to cell along the workflow (§2.10). An edge into a node that can reach an outward entry is disabled when a
guard reads an attribute labelled `untrusted`. **Lineages alternate where content is read in the clear**: the Thinkers
at the two ends of a clear edge must be independent under ADR-0035, checked at the tally. ADR-0035 is Proposed, so
every deployment declares that alternation instead (D-0054-1). With ADR-0081's three lineages (Proposed, §5.6) the
condition would be that the cells joined by clear edges can be coloured with three lineages, where today it is two. An
edge also waits for its source's coverage, which lets a cell Observer's finding land before any successor runs. It
does not close the race the re-check closes.

**A mesh may loop, under a budget** (ADR-0055). A workflow of kind `mesh` may have cycles, for a loop whose number of
turns is decided at run time, and does not load without an **activation budget**, a bound on the leases the
promotion may ever issue, the orchestrator's included. A budgeted mesh is a DAG unrolled to the budget's depth, which
is what lets ADR-0054's argument apply to it. Running out of budget fails the workflow. The unit becomes the
**activation**, one run of a node, with its **causal history**, the activations that led to it, recorded by the log.
A guard reads the history and never a node's latest value, and a finding against any activation in the history
closes every edge downstream. **The mechanism tracks; the orchestrator holds no state.** It gets one round per
**decision event**, is delivered the track as typed facts, and keeps nothing between rounds, because a long-lived
orchestrator would need successor grants, would be persistent agent memory, and would route onto the wrong
activation. **Event-driven means the mechanism is the bus**: the events are log entries, Kafka orders nothing, and
choreography, cells reacting to each other with no one deciding what runs next, is not supported.

**What it costs.** Completion says the graph was traversed, not that the work is right. Taint on a loop only grows,
so an honest loop that reads untrusted content once loses its outward edges for good. The interpreter, the guard
evaluator and the orchestrator's Listener are mechanism code on the path every workflow grant travels, which the
custodian accepted. A denial count was dropped from the attributes: a denial is never ordered (§4.1), so no replica
holds a count every replica agrees on (ADR-0054 R6).

**Checked, and since 2026.11.11 proved.** `Workflow.tla`: ten properties hold, nine witnesses are reached, and nine
mutations each break their property and nothing else. Among them is a re-check skipped at apply, which lets a finding
be overtaken. Without write-once attributes an orchestrator can loop for ever: one unbounded run reached depth 665
after thirteen hours, and that remainder is checked under a stated cap. `Mesh.tla`: seven properties, seven
witnesses, seven mutations, and a budget that does not charge the orchestrator leaves it unbounded. **Both are now
proved** (ADR-0054 R7, ADR-0055 R3): `Workflow_proof` proves the ten properties and their conjunction in 1,136
obligations, and `Mesh_proof` the seven and their conjunction, at the module's mesh and a budget of six, in 1,470;
both certify, with their temporal steps unchecked as for every module (§11.1). **Neither proof needs a state
constraint**, so the properties TLC could check only under a cap hold without one. Writing them changed no pairing of
a property with the mutation that breaks it. The proofs change no decision text: they meet one item of each record's
condition, and the records stay Proposed (§9). The floor's `workflow` stage is gated (§3.1), and the reference runs
both records (§15).

**One state was missed, and a checker's switch had hidden it.** ADR-0054 §9 says a fenced epoch fails a workflow. In
`Workflow.tla` a fence can leave a workflow marked as running when its nodes have ended and its sink is idle, with no
step of the workflow enabled. The run script passed `-deadlock`, which turns TLC's deadlock check off. A successor,
`Workflow_A1.tla`, makes the fence a cause of failure; it is checked, proved and certified (1,169 obligations).
**ADR-0054 does not yet cite it**, and whether the reference can reach the state has not been examined (G13 item 131).

**Proposed, and followed.** Both records were drafted on 2026.10.07 from a design discussion in which the custodian
settled fourteen things, each marked where it is used, and every other choice is the drafter's. The reference was
built to them the next day and links their floor stage, as it was built to ADR-0047 to ADR-0052 before Batch 34. How a
person would draw one, and watch its leases, is §2.13.

### 2.12 A user behind the call (Proposed)

A Run tool that reaches a system holding per-user data acts as somebody. Until 2026.11.06 the corpus said only who
the principal was, and ADR-0037 listed acting on behalf of an end user as not owed. **ADR-0056 proposes user scope**,
and its title, in short, is the decision: **a call's user scope is enforced downstream; the membrane decides only which user, and whether.** The custodian settled two things, that scope is not carried in the lease (⟨U1⟩) and that the
mechanism and policy, not the model, decide which user (⟨U2⟩), and the rest is the drafter's.

- **Four questions, four owners.** The mechanism binds the **subject**, by a syntactic lift from a signed assertion;
  policy decides whether a call may use it; the downstream system decides what the credential may do; and nobody
  chooses the credential, because the tool host injects the one for the round's subject. A subject is the party whose
  downstream authority a round's calls may use. It is not a principal, and holds no seat, no lease and no alphabet.
- **One subject per round, evidenced and fixed.** A grant may carry at most one, beside the lease and not in it, with
  an assertion signed by a provider on the issued rules' list, naming the subject and the fence of the grant. No wall
  clock is read: the fence is the freshness. The seating bounds which providers it accepts.
- **Every Run entry declares a credential mode**, `none`, `service` or `subject`, with no default; two floor forbids
  refuse a `subject` call with no subject or an unaccepted provider; and the host obtains the credential, preferably by exchange rather than storage (the drafter's choice; a store of per-user credentials is D-0056-2), and presents it on the tool's one channel.
- **The downstream system is assumed to authorize on the credential's subject, never on one named in the request.**
  That is an assumption of use, owed to §13, and the record says it carries the weight for free text. A subject
  provider is a proposed trust-root row (T-0045-38), and a downstream system's authorization an excluded one
  (T-0045-39): that is the position, not a gap.

**What it finds against itself.** A deployment serving users at volume reopens the rate problem ADR-0050 assumed away,
since a subject round needs a grant per user. Freshness by fence excludes work for an absent user. The `service` mode
is where the OWASP excessive-agency example the record starts from survives, and nothing checks the declaration. And
a workflow edge could carry one user's data into another user's round (§2.11). **Nothing is built**: no module, no
floor stage, no code, and none of its dependent entries is drafted.

### 2.13 Two instruments for a person: an editor and a console (Proposed)

A workflow is a file that a quorum votes on, and an operator's requests are bytes that a key signs. Nothing said what
a person looks at while writing the one or composing the other. **ADR-0082 proposes an editor and ADR-0083 a console**,
and the two are kept apart on purpose. The editor opens untrusted files and the console composes requests an operator
signs, so they share no origin, no state and no credential, and a defect in the first is not a way into the second.

**The editor drafts, and decides nothing** (ADR-0082).

- **It reads and writes files in a working tree.** It holds no key, no lease and no session, and has no control named
  run, deploy, load, grant or vote. What it saves is a draft until the promotion pipeline has carried it.
- **The canvas shows what the quorum votes on**: the reference's own workflow definition, field for field. A computed
  edge and a chosen one differ by shape and by a word, not by colour alone, because which kind an edge is decides
  whether a model takes part in routing. Drawing a cycle in a DAG does not make it a mesh. It gives the load error.
- **It runs the gates' programs, and may refuse and never admit.** The checks are the reference's, called and not
  rewritten. A result in the editor is not gate evidence.
- **A bundle is edited as its files, and every edit is a new bundle.** Removing a rule can only widen what is admitted,
  up to the floor, and adding one can only narrow it. The editor runs the bundle's tests against both revisions and
  lists each case whose result differs. A node's lineage is shown with the record behind its tag, and independence is
  looked up in a table the author supplies and never computed.

**The console adds no path** (ADR-0083).

- **It reads a plane's state and composes one of ADR-0050's six requests** (§7.10), and nothing else. The operator's
  key stays with the operator, who signs outside it. The mechanism checks each request as if the console were hostile,
  so the console can do nothing its operator could not do without it.
- **A workflow's leases are shown against the promotion that grants them**, and for those leases only the three denies
  are offered. There is no retry, skip, force or top-up, because none exists to compose. A deny is shown with its
  reach before it is signed.
- **It shows control facts and not payloads.** Under the command-chain overlay (§17) it shows, below the intent
  boundary, only what has been heard from a plane and how long ago, and composes nothing there.

**What they find against the corpus.** A grant seat that reviews a draft through the editor relies on the editor for
what it was shown, and whether that makes the editor a trusted-base question is the custodian's to say. No file gives
a Persona's record (§6) a form. No program in the tree runs the gates of §2.2 on a bundle, on the drafter's search.
And no record says who may read a plane's state: at the reference, whoever can open the operator's socket.

**The editor's first slice is built** (`editor/`): a workflow file is opened, drawn, edited and checked by the
reference's own parse and load check, compiled to run in the page, with no helper beside it and no bundle editing. The
console is not built. What the reference has for it is one read of a workflow's run that carries no session token. No
module states a property of either, and neither record has a reader but the drafter.

---

## 3. Policy

### 3.1 The verified object and the policy floor

Moon & Varshney put boundary policy inside the verified artifact. TOPAK externalizes it into signed bundles that
change at runtime, and bounds them (ADR-0010).

**The verified object** is the enforcement mechanism, its version pinning, its epoch fencing, a **minimal policy
floor**, and (per ADR-0010 A1) a **minimal rules floor** (§7.3). Operational bundles are versioned parameters. They
may subtract authority, never add it. **And a bundle is trusted by its signature, not its file name** (ADR-0044,
Batch 17, C1): the signing key is carried in the issued rules, the signature covers the content revision, the
mechanism loads a bundle only when it verifies, and signing happens at promotion. The record is in force and the
reference implements it since ADR-0033 A6 (Batch 23): a bundle loads only under a signature that verifies against
the rules' keys, today a dev key with custody (1, 0), and signing at promotion is a script step because no promotion
pipeline exists (§15).

**Refinement is a property of composition, not of the bundle** (ADR-0030 §1). For every admit decision, over one
frozen input,

> **admit ⟺ floor_permit ∧ ¬bundle_deny**

- **`floor_permit`** holds only when the floor returns Allow with no evaluation error. Cedar skips a policy that
  errors, so an erroring `forbid` would not fire; any error is therefore a deny.
- **`bundle_deny`** holds unless the bundle affirmatively allows — a deny, an error, undefined, absent, or unreachable
  are all refusals. A bundle is never asked whether to grant.
- **A bundle decision counts only from the revision the lease names.** Where the tier runs a sidecar and a local
  engine, the local engine decides only when the sidecar cannot answer and it holds that revision; otherwise the
  bundle is unreachable and refuses. Without the binding, a sidecar outage would lift every narrowing pushed since
  the local copy was built.
- **A floor deny names its reason**: the forbids that fired, or *no permit matched*. Without the second case most
  denials would answer "why?" with nothing.

So `bundle ⊑ floor` holds of the composed decision for **every** bundle at **every** age: it is no longer something a
bundle can fail, and nobody has to decide it at promotion. What that buys:
- **Containment is checked against the floor** and no bundle can weaken it.
- **Stale bundles are monotone-safe**, now with no refinement premise at all. Local enforcement under partition
  (EL zone 1) survives, sound by construction rather than operational care. This is the same shape as the lease
  argument.
- **No cross-language check.** Earlier revisions decided refinement at promotion with an SMT solver over Rego. That
  check needed a mechanized Rego semantics and an analyzer proven against it; composition removes the need.

**One step at the gate was trusted, and is now checked.** The routing of a floor change (§3.2) rests on two
"implies" answers, and an "implies" that holds is an UNSAT result from the solver. The encoding is sound by proof;
the solver is not, and a wrong `holds` classes a relaxation as a tightening, which then passes by promotion alone.
ADR-0045's admission rule (§7.9) refuses that: the solver's failure adds authority and no issuance fixes a solver's
honesty. **ADR-0030 A1 (Batch 24)** keeps the routing table and moves the trust: a `holds` verdict counts only with
the query it answered, the proof the solver produced and a pinned, independent checker's acceptance, their digests
in the gate evidence; a `refuted` verdict needs none, since it can only subtract. The gate run invokes the solver
through a wrapper that keeps the query, prefixes the proof with declarations derived from the query's own text,
requires every assumption the proof makes to be one of the query's assertions, and forwards `unsat` only after the
checker accepts; the checker is `ethos` at a pinned commit, checking cvc5's proofs against cvc5's own rule
signature, which is tracked and measured, so the trust has moved from a solver's search to a rule set read as
written. What the checker does not reach is said: cedar decides most of the totality gate by folding the authorizer
term without any query, and those verdicts rest on the engine's faithfulness (T-0045-3), not on a proof. A
deployment that runs the gates without the checker declares **D-0030-2**, routing verdicts unchecked, whose
subtractive mitigation is to make every floor change two-key; every gate run before 2026.10.01 was one.

**What is given up.** A bundle cannot establish that something is allowed. Over-denial by a bundle is a modeled,
attributed local event, and a bad bundle can disable an emergency seat's tools — a liveness cost, never a widening.

**Two things about the bundle tier were found by running it** (2026.12). The engine linked into the mechanism, which
decides when the sidecar cannot answer, raises an error on ten of 36 test cases where OPA's evaluator gives an answer,
because its `sprintf` lacks a verb, `%q`, that the rules use to write a message. Each error is a refusal and none of
the ten would have been allowed, so the engines agree on every decision and the linked one loses the reason. And **a
bundle whose entrypoint says "allow unless refused" fails open when the package that refuses is absent or renamed**
(FL-0984). An undefined refusal is not a refusal, and the default does not catch it. The corpus's simulator and its
authoring guide had written that form, and are guarded. A rule that subtracts has to be present to subtract.

**The floor runs on a verified evaluator, linked into the mechanism** (ADR-0030 §2, §3). The floor tier's obligation
is an evaluator with a mechanized semantics, an implementation checked against it, and a decidable comparison of
two policy sets. Cedar meets it; the reference links the Rust engine, whose chain to the Lean model is shortest. The
bundle tier stays OPA and Rego, because deployments already run it. The floor is a library, not a service — no
process, no socket, no fetch — and its only inputs come from the typed lift and the issued rules, so no bundle can
write a value the floor reads. **Schema S** is the lift's type and is enforced on every request; an analysis about a
schema the running system does not enforce proves nothing about it (ADR-0030 §4).

**Nothing translates.** Neither Rego → Cedar nor the reverse is in the archetype: a transpiler is a Build artifact
whose output becomes the enforced floor, and a silent mistranslation is exactly the failure this is meant to rule
out (ADR-0030 §6). A deployment that keeps a Rego floor declares **D-0030-1**: floor non-vacuity and revision
classification become measured rather than proven. `bundle ⊑ floor` survives it, because composition does not
depend on the floor's language.

**The floor exists, gated, and is not ratified.** The genesis draft is seventeen Cedar policies, schema S and, since
ADR-0039, a **values file**. Since Batch 34 the entries in force are more than that draft holds, and the text that
states them is built from it in three gated stages under `floor/proposed/`: three forbids over labels (§2.10), nine
control entries for an operator's requests (§7.10), and the removal of the break-glass exception (§3.3). The third
stage, `emergency`, is the floor in force: twenty-eight policies, gated on 2026.10.04 with proofs behind it: every
policy never errors on every action it covers, every action is neither always-allowed nor always-denied, removing any
one policy changes the floor, and each new entry is classed a relaxation when dropped or weakened. The values file
holds the numbers the typed lift reads that Cedar text cannot, `K`, `T_obs`, `T_persona` and the unset θ, and its
digest is pinned with the floor's and the schema's; every number in it is a placeholder and says so.

**The floor is genesis-provisional** (ADR-0030 A3). ADR-0030 ratified the language and the machinery, not a floor;
ADR-0041 ratified what the floor must contain, entry by entry, not a text. No batch ratifies the text. It is
ratified when **the bootstrap reviewer establishes that it is fit** (ADR-0029 A4; §9). That gives floor fitness,
the fourth gate, an owner and a time for the first time. It does not give it a test: the gates show a floor is
consistent, total, non-vacuous and minimal, and whether it is the right floor is a judgment nobody has written a
procedure for.

**The floor in force is stated in Lean** (ADR-0053; ADR-0030's dependent entry, Batch 36). `floor/lean/` writes the
genesis floor, the floor in force and the floor the reference links in cedar-spec's abstract syntax, generated from
their own files. For each it proves in Lean that the floor validates against S under the model's validator, and so,
by cedar-spec's proved soundness, never errors on a conforming request; that it neither always allows nor always
denies; and that every case of its tests is decided as the case says. The totality claim moves from cedar's folding
of the authorizer term to the model's proved validator plus T-0045-3, the engine's faithfulness to the model, which
that row already carried. **It ratifies nothing**: it is a claim under the model, and a floor stated in Lean is not a
floor found fit.

**A fourth stage is built, and the reference links it.** `workflow` adds the action `Route` with one permit, for a
route out of the seat's own decision point, and one forbid, which keeps it to the `orchestrator` kind, and widens `R3`
to that kind: thirty policies, 123 cases, every gate passing on 2026.10.08. It is Proposed with ADR-0054 (ADR-0041 A4,
pending). The custodian directed the reference to link it, so **since 2026.10.08 the floor the reference follows is
not the floor in force** (§15).

**The floor is resident.** The default-deny bundle is pre-blessed, staged, and instantiated rather than fetched,
so fail-closed works at cold start and under partition with no network dependency (ADR-0012). It was accepted
ahead of its parent on that availability argument alone.

**The floor must stay minimal.** Its reviewability by humans at deploy cadence is the basis for trusting
promotion. A vacuous floor admits every bundle and discharges every property over nothing, invisibly: the
silent failure with the widest blast radius in the system. The gates in §2.2 run on it for that reason.

### 3.2 Changing the floor

| Change | Authority |
|---|---|
| Tighten the policy floor | An ordinary promotion |
| Relax the policy floor, or add an exception | An anchor issuance **and** a promotion |
| A revision that is neither tighter nor looser | **Routed as a relaxation**: an anchor issuance and a promotion |
| Any change to the rules floor | An anchor issuance **and** a promotion |

**The classification is computed, not asserted** (ADR-0030 §5). Between the deployed floor F and a candidate F′, the
analyzer decides `F′ ⇒ F` and `F ⇒ F′`, and the answer picks the row. A Build author — Byzantine by premise — cannot
relabel a relaxation as a tightening to choose a cheaper authority path for its own change. The analysis results go
into the gate evidence that votes already bind to. **What a Byzantine author cannot do, a wrong solver could**, until
ADR-0030 A1 (Batch 24): a `holds` now counts only with a proof the pinned checker accepted, and the solver is trusted
for nothing (§3.1).

The policy floor ships inside the mechanism, and mechanism releases are promoted like any artifact (ADR-0024 §1).
Earlier text described the floor as "the one artifact verified rather than promoted." Both are true in sequence:
the floor is verified with the mechanism, and the release carrying it is promoted. The only artifact that is
never promoted is the genesis bundle (§9). The older phrasing survives in two records' consequences and was left
there deliberately: their decision text stays true, and the amendment test changes a record only where its decision
becomes false.

### 3.3 Exceptions

**One privileged path cannot be written as a subtraction, and it is the floor's one exception. Until Batch 34 there
were two.** **Erasure** (ADR-0006) destroys authority-bearing evidence, and stays a **floor exception**: a carve-out
inside the verified object, behind a quorum the floor reads as an input. What is checked in TLA+ is that it does not
compose with break-glass (below), and not the quorum: no module states one. **Break-glass** (ADR-0009) adds authority,
and was the other, X1. It is no longer an exception at all.

ADR-0013 writes the exception mechanism once:
- **Exceptions are declared floor entries**, each with an envelope, a roster reference, and non-composition
  obligations. Adding one is a floor relaxation. Since ADR-0030 they are **Cedar policies inside the floor**, as are
  the six forensic classes, so composition applies to them uniformly: a bundle can narrow a floor exception and
  cannot widen it.
- **The exception count is bounded** by rules-floor entry R6. The current count is one.
- **Privileged grants share one authorization model:** a quorum on an anchor-issued roster, bounded by the rules
  floor. **Privileged** is load-bearing: ordinary Run admits are grants too, and they are decided against a bundle,
  not a roster.
- **Demand type 5 is declined.** "Hide that a record ever existed" conflicts with NC-2, because the erasure event is
  itself a forensic class. The archetype does not support it, and compartmentation — narrowing the reader set while
  the audit authority still reads — is not the same thing. A deployment needing type 5 in full is outside the
  archetype's declared demands.

**Break-glass is an emergency seating** (ADR-0052, provisional; C1, C3 and C4). X1 let a quorum of the break-glass
roster approve a seat for an epoch, after which that seat, an agent's included, could `Actuate` inside an issued
envelope until the epoch ended, with no clock and no end. Four things were wrong with it, and the record answers
each.

- **The actor is a person.** A seat of kind `emergency` is held by a person, with a key, and by nobody else in the
  round. Every action under the lease is signed with that key. No model's Persona binds to the kind. The mechanism
  cannot tell a person from a program holding the person's key, and the record says so.
- **The grant is one round.** The roster's quorum **activates** a seating: one lease, for one named person and one
  round, with the round's task. It ends with its round, at the round bound or its `ttl` or when an operator stops
  it, and it has no successor and no renewal. Another round is another quorum. That is the time box, on the clock
  the corpus already accepts for a lease, and it is why **R8, the break-glass TTL, was withdrawn**.
- **The envelope is an ordinary allowlist, so the floor needs no exception.** A seating is prepared in advance,
  with its envelope. By default the envelope is **the domain's**: every Run allowlist entry in force, computed at
  activation, so it cannot go stale, together with emergency-only tools promoted ahead of time. The seat's calls are
  admitted by the ordinary allowlist permit. The label forbids apply to it like anyone.
- **It does not wait on an Observer.** The coupling rule is a `thinker`'s (§5.4), and an emergency seat is not one.
  What goes uncoupled is a person, seated by a quorum, for one round, whose topic the domain's operators read and
  any of whom can stop.
- **The reason is unknown to the mechanism, by construction.** Why the quorum acted is a claim about the world. What
  is recorded is who approved, whom, on which seating, for which round and with what task; a field for the reason
  would be prose nothing checks.
- **The path is exercised.** A drill is a real activation, by the real roster, of a seating whose envelope holds one
  inert tool. It is an obligation with evidence and gates nothing.

**Non-composition** is stated as TLA+ invariants with mutations, checked on 2026.09.23 (`spec/NonComposition.tla`)
and restated for the seating on 2026.10.05 (`NonComposition_A1.tla`). **NC-1:** break-glass chained with erasure
never yields an effect that is authorized, erased, and unattributable. **NC-2:** erasure never removes a
forensic-floor record under any composition with break-glass. Both hold; both fail under a mechanism that lets
erasure reach admit decisions, or that lets a live emergency lease widen the erasure envelope; and both fail under a
third mutation the seating made possible, **an activation's record kept only while its round is live**. Under X1
there was no "after the round" in which to lose it.

**The escape hatch is a property, not only a witness** (2026.10.07). That an emergency call is admitted with no live
Observer had rested on a TLC reachability witness, which shows the call can happen in some run. `Emergency_live.tla`
states it as two invariants over `ENABLED`: while an emergency lease is live, every tool in its envelope can be
admitted, whatever any Observer is doing; and with no live Observer, some call can still be admitted. Both are
proved, through Isabelle, and proved in Lean of the encoding (§5.5).

Every carve-out works against floor minimality. That tension is why the count is bounded, and one carve-out fewer
is the direction it should move.

**Author-ratified, and provisional.** ADR-0013 and ADR-0028 were ratified in genesis on 2026.09.23, both
confirmation-required under C1, and ADR-0030, which re-expresses both as floor entries, on 2026.09.25 under the same
criterion. ADR-0052 was drafted on 2026.10.04 and ratified provisional the next day. **X1's retirement is in force
on a record that is subject to redesign**: if ADR-0052 is redesigned, break-glass has no settled form until the
redesign is ratified. The checks above were run by the author, and they are evidence, not attestation.

### 3.4 One floor or one per class?

ADR-0010 specifies one floor shared by Build and Run. ADR-0022 shows the two domains have partially disjoint
alphabets, so a single floor is either vacuous on the variants a domain lacks, or two floors under one name. The
evidence points to **per-class floors sharing a verified core**. The same question now applies to the rules floor.
It is unresolved. Cedar scopes policies per action, so either answer can be stated in the floor language; ADR-0030
deliberately does not choose.

---

## 4. The record

### 4.1 Effects and authority changes are enumerated

ADR-0015 replaces an assumption with two exhaustive sets.
- **Effects:** exactly {tool invocation, principal emission}. For each, the **admit decision**, not the emission, is
  the orderable event. In Run the variants are `Actuate` and `Report`; `Consult` is ingress and no effect (§2.9).
- **Authority changes:** exactly {promotion, anchor issuance}. A promotion is an admit under ADR-0024. An issuance
  is an environment event validated by `Authentic` and the rules floor.

Every effect therefore has a consensus-ordered, signed, authorizing predecessor in the Paxos log. The audit chain
is

> effect → admit → floor ∧ bundle, at the lease's bundle revision → rules epoch → issuance → ADR-0025's intent axiom

and no link is assumed except the last. **Denials are not ordered:** a denied effect never crosses the boundary,
and absence of effect is not an event.

**Deciding and ordering are separated in time** (ADR-0033 §4, to which ADR-0015 now points). An admit decided under
epoch *e* can commit after a revocation has moved the epoch on. So the mechanism checks run twice — before the floor
is consulted, and again at the entry's log position when it is applied — and an admit that fails the second run is
**void**: ordered, recorded, without effect. The floor and bundle are not re-run; their decision is recorded with the
digest of the frozen input it covers. The effect runs only after commit, and a crash between commit and effect
leaves no effect, which is safe.

**Ordering is not authorization.** Revocation, expiry, abstention and the end of a round subtract authority, so they
need no quorum — but they change replicated state, so they must be ordered, or replicas disagree about what is live.
The corpus had used the two properties as one; the reference could not run until they were separated.

**Denials are not ordered, and they are recorded** (ADR-0020). "Actions attempted, including those denied" is part
of a round's replayable record: without them the trail shows a clean system and cannot tell *behaved* from *was
prevented*. ADR-0020 named this the clause an implementer optimizing topic volume is most likely to drop, and the
reference dropped it; review caught it (§15). A denial is written, unordered, to the principal's round topic by the
replica that decided it, with content reduced to digests.

**Break-glass and erasure are not a third kind.** Erasure is invoked as an admit decision against its declared
floor-exception entry, so it is already an effect. Break-glass is a lease: its calls are admits like any other, and
its activation is a grant made by a roster's quorum, as a promotion is a grant made by another. It grants authority
*within* the rules in force and cannot alter them, because an emergency seat's alphabet holds no authority act, by
its kind, and R7 refuses an activation that would grant one. The qualifier that keeps the authority-change set at
two is therefore **change to the rules in force**, not "adds authority". That classification rests on ADR-0013 and
ADR-0052, both confirmation-required, the second provisional.

**Nor would a route be** (ADR-0054 §3, Proposed; ADR-0015 A1, pending). `Route(edge)` is classed as an emission: a
typed record on the orchestrator's round topic, admitted and ordered. The grant it leads to is the workflow's
promotion's, made when the quorum voted (§2.11). The record names the strain itself: a route is ordered like an
emission and has a grant as its consequence, and a C2 reviewer may read it as a third kind (ADR-0054 finding 3).

This makes **effect exclusivity a mechanism claim** — TOPAK's sharpest differentiation from Moon & Varshney's
assumed version once the confinement obligation (ADR-0022 §6) is discharged, and identical to it in strength
until then (ADR-0015 E2). The design of the discharge now exists (§2.6) and the mechanism does not (§2.7), so the
two positions are still identical in strength. Any sideways effect path falsifies the enumeration rather than
degrading it.

### 4.2 What Kafka is

Kafka is **neither the ordering authority nor the system of record** (ADR-0005). It is a transport with a
durability window (`acks=all`). The causal frame comes from the Paxos log. The archive is the system of record.
An emission is written only after its admit commits, and carries the admit's log index, the lease fence and a
per-lease sequence number.

ADR-0015 shrinks the remaining ordering problem to one residual: effects admitted in the same round but emitted at
different times. A sequence number the log assigns covers it, and closes it. Revision 13 said the residual waited
on whether the Observer's quarantine gate is a modeled event, and that the question gated ADR-0005. **It no longer
does**: ADR-0005 was revised to say what orders admits, effects within a round, emissions and denials, with no
vector clock, and **ratified 2026.10.04 (Batch 27, C4)**. The quarantine-gate question stays open on its own
account. The debt ADR-0033 carried against this record since Batch 7, for the reference's choice of Kafka, is
discharged.

### 4.3 Topics, payloads, erasure

**Topics.** One topic per principal per epoch or round, sealed on emit completion, with per-topic access control,
per-use-case retention, explicit replay authorization, write-time masking by wrapper Rego, and no tiered storage
(ADR-0003). Since A3 (Batch 17) the last clause is scoped: one store for a topic's whole retention, never a
retention length, which is per use and per domain, and the archive is not a tier. The **topic is the unit of
erasure**. Deleting a sealed container never edits a signature or a hash
chain, and a masking miss has a blast radius of one round. The cost is topic count, principals × rounds.

**Two amendments, both from running code** (ADR-0003 A1, A2).
- **A topic's identity includes its rules-epoch chain.** Re-genesis restarts epochs and rounds at zero, so without
  the chain a successor's first round names its predecessor's — shown live when two development resets wrote into
  the same Kafka topic. A sealed topic must never be written again, so the chain is part of the name.
- **A round has one companion topic, `after`**, for denials under the round's lease once its topic is sealed: a
  principal whose round was submitted, expired, revoked or fenced, still holding its token and still trying. After a
  revocation, that is the most valuable evidence the round has, and under the unamended text it had nowhere to go.
  The companion carries denials only, belongs to the same subject and round, and is erased with it. It is bounded:
  past a limit, one marker records that attempts continued, so a misbehaving agent cannot turn its own revocation
  into an unbounded write. **Author-ratified**: A2 is confirmation-required under C1, and the rest of the record is
  not.

Crypto-shredding was considered and rejected: it leaves a verifying envelope over unreadable ciphertext, a hole no
auditor can tell from suppression. Three documents said the opposite as recently as 2026.09.15; the records are
corrected, and the derived documents are still to be regenerated.

**Control-plane facts and payloads.** Trace conformance needs actions, identities, and ordering, not prompt text.
Forensics needs the text. In the archive, the control-plane record keeps a hash and a pointer, and plaintext lives
in a separately governed store built for deletion (ADR-0004).

**Erasure is a modeled event** (ADR-0006): consensus-ordered, modeled in TLA+, recorded in the log it modifies. Its
authorization predicate lives in the verified object, not in a bundle. Its mechanism is deletion of sealed topics
and of plaintext-store entries. The spec obligation is a safety property that separates lawful erasure from history
rewriting.

**Replay reconstructs what crossed the membrane**, not what happened inside it (ADR-0020) — including the attempts
that were refused (§4.1). The Observer and replay read the same stream, so an investigator can never be shown
something the Observer lacked at detection time. That keeps detection latency `L` an honest number.

### 4.4 Legibility and the forensic floor

**Legibility replaces immutability.** "Immutable" lets a deployment claim conformance after erasing evidence. The
archetype property is that *every admitted boundary event remains readable by the declared audit authority for the
declared horizon.*
- HIPAA-style regimes subtract the **record** (erasure).
- SCI-style compartmentation subtracts the **reader set**, and is archetype-conformant except at spill remediation.
- The archetype log is the maximum projection each regime derives from.

**The forensic floor** (ADR-0028) makes authority facts survive erasure and break-glass. Six classes are
non-erasable for the declared horizon: **F1** admit decisions · **F2** stop attribution (e-stop, lease-expiry
eviction, `deny=all`) · **F3** promotion votes · **F4** anchor issuances, including genesis · **F5** break-glass
invocations, which are now activations of an emergency seating and the calls made under them · **F6** erasure
events themselves.

- All six are control-plane facts and boundary events. **No cognitive payload is in the floor.**
- **No new primitive.** Each class is a policy-floor denial on the erasure envelope, so bundles can only narrow
  erasure further, and removing a class is a floor relaxation.
- **Compartmentation is not erasure**, provided the audit authority stays a reader.
- **Demand type 5** ("hide that a record existed") is structurally excluded at the archetype, because F6 records
  the erasure.

**Where a vote actually lives.** The authoritative vote is the admit decision in the consensus log, which is what
F3 retains. The voter's round-topic emission carries the vote together with a hash-and-pointer to its commentary in
the separately governed store; the commentary is what erasure removes. Without that split the record contradicts
itself: the sealed topic is the unit of erasure, so a topic holding both a vote and its commentary is either
erasable as a unit, losing F3, or permanently unerasable, losing the erasability of commentary. Neither the topic
nor the emission is the record; the log is.

**One seam remains.** The horizon is the lifetime of the rules-epoch chain, and re-genesis starts a new chain — so
the authority record lapses exactly when it matters most, since re-genesis follows anchor loss or capture. The rule
that a successor inherits read access to its predecessor's forensic classes is carried as a re-genesis migration
obligation and must be settled before ADR-0028's confirmation promotion. ADR-0003 A1 removes one precondition — a
successor can now tell its topics from its predecessor's — and settles nothing else. ADR-0075 (Proposed) would keep a
closed chain's holdings down the line of succession, and leaves who reads them, and their erasure, open (§4.5).

**Stop attribution is non-erasable because it is a feedback path, not just evidence.** In system-theoretic terms
(STPA), the Observer is a controller, not a probe.

**At bootstrap, genesis rules issue no erasure roster.** Both records were ratified on 2026.09.23, and that does
not change the position: the roster is withheld by the ceremony itself, not by either record's status. Erasure is
therefore disabled from epoch 0, and the first erasure roster is issued after bootstrap under the two-key rule, by
which point both records have been through confirmation. This is fail-closed and costs nothing, since there is
nothing to erase yet — but it does mean ADR-0006 stands ratified with no path to exercise it until then.

### 4.5 The archive of record, and the documentation (Proposed)

The records in force say that the archive is the system of record (ADR-0005 §1), what it must keep (ADR-0028), and
that payloads live apart from facts (ADR-0004). None says what is in the archive, how anything gets there, how long
it stays, or how a reader can tell a true copy from a false one. **Six records drafted on 2026.11.16 propose
answers**, from one request of the custodian's that settled twelve things (⟨K1⟩ to ⟨K12⟩, numbered once across the
six). Three are about the archive (ADR-0074 to ADR-0076) and three about the user documentation that will be kept in
it (ADR-0071 to ADR-0073). **All six are Proposed, and none is modelled, checked or built.**

**The archive keeps copies and creates nothing but its own journal** (ADR-0074). Every other item is a copy of something with a position in a source: a log entry, a sealed round topic, an object a fact cites by digest, or a file a manifest measured. That
reconciles two accepted sentences. ADR-0005 makes the archive the system of record, and ADR-0024 says the log is:
the log is about authorship and the archive is about keeping, so where they disagree **the log is right and the copy
is a finding**. There are five **holdings**: facts (every log entry, in complete **segments**), round units (a
sealed topic with its `after` companion, whole), the corpus (every file a manifest measured, so that each manifest
still verifies as cut with no carrier), evidence a fact cites by digest, and the archive's journal of itself. Payload
is only ever in the second. Each holding is filled by one **feeder**, a program named by digest that reads one source
and judges nothing; a cited object that cannot be found is recorded as *missing*, not skipped. **The archive mark**
ties the archive to the log. When a segment is stored in every declared fault domain, a replica recomputes the
segment's root from its own log and proposes a mark naming the range and the root; a wrong root is refused. The mark
enables nothing, and **no replica may discard a log entry above the newest mark**, so if the archive is down the log
grows. That is a rule about compaction, which no record in force decides; a mechanism record owes it. One consequence
the record states: a denial is in the round unit and not in the log, so **denials die with their round**.

**How long, and how a thing leaves** (ADR-0075). A deployment declares one retention schedule, a line per class, each
with an *at least* that protects evidence and an *at most* that limits exposure. No record fixes a length in any unit
of time, and this one fixes none. Facts are never erased. **Erasure reaches the archive only as the logged F6
fact**: the governed store drops the named units whole, in every fault domain, and the erasure is complete only when
the mechanism orders an *erased* mark on the archive's report. Until then it is listed as ordered and not complete.
**Every absence is explained**: a unit's container is present, or a fact says it was erased, disposed of, or never
captured, and anything else is a finding, a loss or a suppression. Disposition follows the schedule in force and never
a person's choice, and **errs towards keeping**: R2 reads an *at most* as elapsed late, so a period is a limit a
deployment can overrun and **not a guarantee of deletion by a date**. A **hold** may only preserve. A closed chain's holdings are kept down the line of succession (the drafter's choice), a proposed answer in part to §4.4's seam, which leaves who may read them, and their erasure, open. R2, written against ADR-0070, makes placing a hold a recommended operator's deny, owed
to ADR-0050, so that a hold need not wait for a quorum an erasure could beat, and adds, as the drafter's choice at the archetype, a rule that **no body of a round unit is read into a drafting session**; R2 rests on a thirteenth instruction of the custodian's, for that record only (⟨K13⟩).

**Two stores and an index; the log orders the roots** (ADR-0076). A **locked store** holds facts, the corpus,
evidence and the journal, content-addressed and under a lock no credential can shorten, in at least three fault
domains under two administrations. A **governed store** holds the round units, with no versions and no lock, so that
a deleted unit is gone from every read at once. They share no bucket, credential or administrator: on the common
object-store interface a locked bucket must keep versions, and a versioned bucket keeps what a delete removed. The
**index** is a projection of both and can be rebuilt. A chain's facts form one Merkle tree, and each *held* mark puts
its root in the log. **Nothing that decides reads the archive without a proof**: a gate that needs a compacted entry
gets it with an inclusion proof against a root the log ordered, or treats it as absent and fails. So an archive that
fails in any way, lying included, produces no admit, promotion or issuance the mechanism would otherwise refuse.
Reading is by **reader sets**, declared per holding and promoted as policy, and every read but the corpus's is
journalled. The record proposes a new trusted-base row, **T-0045-40**, delegated, for the governed store, with
T-0045-7 narrowed to the locked store; it asks that an external auditor role be defined, which ADR-0028 owes.

**User documentation is derived and decides nothing** (ADR-0071). A **unit** states what records, modules, policies
and code already state, for a named reader, and where it and a record disagree, the record wins; documentation ranks
with the derived layer, below this narrative. The record lists twenty-one readers and forty-three documents owed, each with what the records do not yet decide for it, where anything, and writes every unit at three levels, MI, SI and DI (the
drafter's reading of the custodian's terms), where a level may leave out and never adds, and a limit travels with the
guarantee it limits. Every DI statement is **bound** to the artifact that makes it true by a pinned citation; when a
pin moves the unit is **stale**, served marked as stale, and only a person's reading clears it. A release is a fifth
kind of manifest, `documentation`, under seven gates; no gate checks that a unit says what its clause says. **The
documentation service** (ADR-0072) is a projection of the corpus that can be dropped and rebuilt to the same
digests, serves every past view equal to `latest`, and is not a system of record for anything; the recommended engine
is months old and declares itself unfit for production, and nothing in the corpus has run it. **The reference
reader** (ADR-0073) is a client of that service with no privilege and no content of its own, with a reading mode that
needs no script and may hide navigation but never a status mark. Its accessibility target is WCAG 2.2 AA, the
drafter's choice, and a release says *checked* only when someone who did not write it has examined it, and *claimed*
otherwise. Those two words are ADR-0049's, not TLC's.

**What it costs, and what is owed.** Every condition of the six is Not met: no module (fifteen properties are named,
with their mutations), no mechanism record for the mark and compaction, no holding of G1 to G11, no external auditor,
no dependent entry drafted, no product run, and no reader but the drafter. ADR-0075 R2 asks an R-revision of
ADR-0070, which has not been made. If they are ratified, this section and the glossary owe their terms: holding, segment, unit, cut, feeder, archive mark, schedule, disposition, hold, closed chain, locked and governed store, root, inclusion
proof, reader set, unit, level, binding, stale and view. They are in the glossary now, marked Proposed.

---

## 5. Detection

### 5.1 The Observer

Every semantic concern is an Observer finding, and every finding is **deny-only**: a block, a quarantine trigger,
or an eviction, never an admit precondition (ADR-0007).

**Scoping, decided.** ADR-0008 was accepted with a shared, orchestrator-level Observer group; ADR-0023 found that
neither that nor per-principal Observers dominates, and owed a superseding record. **ADR-0038 (ratified 2026.09.29,
C3 and C4) is that record, and ADR-0008 is superseded.** The archetype is **one `observer` seat per cell plus a
correlator**: the cell Observer watches its Thinker and reads its round topic in full; the correlator is ADR-0008's
shared group under a new name and a narrower job, watching every cell in its domain for what no single cell can see,
and carrying none of any cell's own detection. A compromised cell Observer costs one cell's detection; a compromised
correlator costs cross-cell detection only.

- **The watched-by relation is the ACL.** `W(p)` is the set of `observer` seats whose lease holds a read
  authorization on `p`'s round topic: its cell Observer and the domain's correlators. It is a fact in the mechanism's
  state, and it is the relation coupling (§5.4) is written against, so either record can be superseded alone. **At the
  reference the relation is now checked on every read** (ADR-0033 A21): an Observer reads a round topic through the
  mechanism, which gives it the live and the last sealed round of each seat it watches and refuses any other topic,
  whether or not that topic exists. A read is not an admit. It is not ordered, and the heartbeat that reports it is.
  **The transport itself has no ACL**: whoever reaches the brokers reads every topic, so the relation holds for reads
  made through the mechanism and for no others.
- **What the correlator reads.** At the archetype, everything the shared group could: every cell's admits and
  denials with their sequence numbers, cell Observers' findings and the Reader's facts as control-plane records, the
  typed envelopes, and the payloads under the ACL. A facts-only correlator is a permitted narrowing, declared as the
  mitigation on D-0038-2, that gives up cross-cell semantic detection for immunity to injected content. Its detection
  *function* has a draft: ADR-0051, Proposed, names five correlations as folds over facts that a second reader can
  recompute, with a judgment tier beside them, and is not built. Labels give a facts-only reader more than it had:
  that an untrusted result was delivered clear and an outward call followed is visible in envelopes alone (§2.10).
- **Placement**, ADR-0008's rule carried forward for seats: no `observer` seat shares a device with a Thinker it
  watches, and no two members of `W(p)` share a device. The reason no longer rests on a quorum. It is correlated
  failure and an effect path through device memory, and both hold whether or not anyone votes. The Reader stage may
  still colocate.
- **Observers combine by any-of, and there is no Observer quorum.** Every Observer output is a denial or a trigger for
  one, so a finding from any member of `W(p)` takes effect and no agreement is sought. ADR-0008's replicas become
  additional seats. More Observers never lower safety and may lower availability, which is the monotone direction; a
  quorum, by contrast, would let a compromised majority suppress an honest finding, and `Observers.tla`'s `M_QUORUM`
  shows exactly that trace.
- **The veto roster holds cell Observers and correlators** (ADR-0038 §6, applied to ADR-0024 by A2 during genesis,
  which is what avoided reaching a bootstrap record through a post-bootstrap promotion). A veto seat's alphabet is
  unchanged: `Vote(deny)` only.

**Monoculture.** An Observer should come from a different model family than the agents it watches. Sharing a family
is a shared blind spot. Since ADR-0037 the predicate has one pair per cell to cover. ADR-0081 (Proposed) would make it
three (§5.6).

**Author-ratified.** ADR-0038 is confirmation-required under C3, for the supersession, and C4. Its correlator reads
every cell's payloads at the archetype, so it is the one place an injection in any cell can arrive; the bound is on
what a compromised correlator costs, not on whether it can be compromised.

### 5.2 Build has an Observer

A hostile domain with enforcement and no detection was the sharpest contradiction on the board. ADR-0021 closes it
by reusing Run's round-topic scheme:
- **A Build round is one pipeline invocation.** Each principal seat holds its own topic.
- **Sealing moves to submission.** The principal's topic set is sealed when the artifact is submitted.
- **Retention diverges by parameter.** Build topics live as long as any artifact promoted from them. The mechanism
  is the same.
- **Build's Observer follows ADR-0038 placement**: one per author's cell, more by any-of, cross-family, deny-only.
- **A promotion needs coverage** (ADR-0039 §3; ADR-0024 A2.3): the author's cell Observer must have reported reading
  the author's round to its seal, or the round stalls. Coverage is a fact, not a "no finding" attestation; whether the
  Observer objected is still only `Vote(deny)`, and its silence is still not a veto. A2.2 adds that the veto seat must
  be leased with a Persona independent of the author's, which the reference cannot yet check (`mechanism/` G18).

**Timing runs the right way.** Run's budget is hard: the propagation window `W` is about a second and no human fits
inside it, so Run is human-on-the-loop (HOTL). Build favors consistency over latency and its promotion
gate blocks, so Build detection only has to finish before the gate clears. Detection is cheaper in Build, which
makes its absence harder to defend. ADR-0021 was corrected for quorum promotion — every vote covers the artifact
digest and the sealed topic-set digest, and the grant seats authorize, not a human key — and held for eighteen days
on one clause: its long Build retention against ADR-0003's no-tiered-storage rule. ADR-0003 A3 scoped that rule to
the store rather than the length, and ADR-0021 was **ratified 2026.09.30 (Batch 18, C4)** after a read-through
for the ADR-0008 vocabulary ADR-0038 had retired. The reference emits Build rounds to sealed topics and seals at
`Submit`, which is §1–§3 as written.

**The reference now has a Build Observer that reads** (ADR-0033 A21, Batch 41). It is a small program in an `observer`
seat, launched at rung 1 or run at rung 0 on the agent socket. Its watermark on a round is the longest run of records
from the first that it has read with no gap. It judges by **deterministic rules**, over a record's kind, number, tool
or payload. A match is a `Deny` vote on the round's artifact, and the Observer withholds its heartbeat on that round
until it has voted, so coverage cannot run ahead of the finding. A promotion waits until it has read the author's
round to the seal. In Run the same program reports a typed finding, which disables a computed edge of a workflow and
does nothing anywhere else, although the check ADR-0038 §8 asks for has a finding block the watched seat's next admit.
What a finding does in Run outside a workflow is still to be settled (G13 item 130). Three things about its own seat
were learned by running it. **An Observer's round is bounded like any other**, and each heartbeat is an admit, so a
round lasts at most `R` heartbeats whatever its `ttl`. A Build Observer's one `Deny` ends its round, so a round can
deny one artifact. And a Run Observer sits at rung 0 only, because a Run seat launches nothing (ADR-0042 §6).

### 5.3 What logprobs can and cannot do

Interpretability can make `L` measurable, but only statistically, which turns a hard bound into a confidence
bound. White-box Observers also raise model-family coupling, against the monoculture rule. ADR-0019's narrow form
(§6) guards against drifting there by accident. Since ADR-0037 the logprobs are consumed by the Reader *stage*, whose
two results are facts for the cell Observer, and the admitting use, decoding conformance, waits on a rung that
attests inference (§2.8). The facts are built at the reference and were rehearsed with a trained model (§2.7). What the
rehearsal measured is how far apart an honest model and a substituted one sit on that image, and not a bound.

### 5.4 Liveness is coupled to admission

Detection failed open: an Observer that was dead, partitioned, starved or colluding produced the same observable as
a clean system, and no record said whether that was accepted (the 09.16 review's CR-2). **ADR-0039 (ratified
2026.09.29, C4) couples, and declares the part coupling cannot reach.**

- **Liveness is progress, not presence.** An `observer` seat reports by emitting a **heartbeat**, a fixed-schema fact
  naming a watched round topic and a **watermark**, the sequence number through which it says it has read. The
  mechanism keeps `heard(o)`, when it last admitted one, on its own clock and per replica, as it keeps lease expiry;
  and `mark(o, round)`, replicated from the log, rising and never falling. `live(o)` holds when the lease is live,
  fewer than `T_obs` have elapsed since `heard(o)` with the asymmetric margin, and `seq − mark < K`: the strict form,
  so that after the admit being decided at most `K` emissions are unread. `≤ K` admits a `K+1` backlog, which the
  model found. **In Run the sequence counts effects, not emissions** (ADR-0039 A1, ADR-0042 §2, Batch 20): an
  `Actuate` advances it as a `Report` does, and `Consult` advances nothing. The record's bound had been written for a
  Run whose two variants were both effects; the reference had counted emissions only, so a Thinker that never
  reported could invoke up to the round bound unread, and its round sealed at zero.
- **Run: every effect-bearing admit under a Thinker needs a live cell Observer**, the floor entry **R3**, deny-only,
  scoped to `thinker` seats so that an Observer's own heartbeat is not refused by the rule it exists to satisfy, and
  not extended to `Consult` (ADR-0041 §2): a read of pinned content adds nothing to the backlog and can be
  reconstructed from its digest at any later time, and a principal with a lagging Observer can still read and
  cannot act, which is the direction that fails closed at the lower cost. A dead or slow
  Observer stops its own Thinker and nothing else; the Thinker waits and is not evicted. **Coverage carries across
  rounds at the grant**: a Thinker's next round is granted only once a cell Observer has read its last round to the
  seal. Without that, the sequence and the watermark both restart with each lease and the check passes at the start
  of every round, which is how the first draft read; the custodian's question "isn't `K` bounded by the round's
  lease?" found it, and the answer was: within a round, by `R`, and across rounds by nothing.
- **Build couples the gate, not each admit** (§5.2), because the gate blocks and detection only has to finish before
  it clears.
- **The correlator is never coupled.** Coupling to it would make one seat's liveness a precondition for every admit in
  its domain, the fleet-wide stall ADR-0038 exists to avoid. Its absence is visible, since it heartbeats too, and costs
  cross-cell detection only.
- **What this bounds.** `L` stays unmeasured. What coupling bounds is next to it: at any moment at most `K` of a
  Thinker's emissions are unread by an Observer that has reported in within `T_obs`, all of them in its current
  round. It is a count, not a time, and it holds only for an Observer whose watermark is honest.
- **What it does not cover.** Coupling closes three of CR-2's four cases and leaves **collusion** open: a colluding
  Observer heartbeats, reports a watermark and finds nothing, all its own assertions. Lineage independence is the
  cover the corpus has, the correlated-miss test measures it, and the residual-risk statement must say *detection
  fails open against a colluding Observer*. ADR-0080 and ADR-0081 (Proposed, §5.6) bear on this case, and ADR-0081 on
  the next one too.
- **"At least one live Observer" is weaker than it reads.** An admit needs *a* live cell Observer, so in a cell with two
  the bound is met by whichever is further ahead. `DualCoupling.tla` (§5.6) shows the Thinker going on while a second
  Observer, honest and slow, falls further behind than `K`, with no adversary in the run. With one Observer in a cell,
  as the archetype has it today, the two readings are the same.
- **The costs are stated.** The Observer is on Run's hot path for liveness, not judgment; a cell's availability is the
  product of its Thinker's and its Observer's; and heartbeats are admits on the consensus log. Revision 13 listed a
  fourth cost, that R3 coupled break-glass too, so an emergency path waited on a dead Observer, and called it the
  first thing a reviewer should reopen. **It was reopened and decided**: an emergency seat is not a `thinker` and is
  not coupled (ADR-0039 A2; §3.3), provisional with the record that makes the seat.
- **The numbers are placeholders, and have now been measured against.** `T_obs` 5000 ms, `K` 8, Run's `R` 64 were
  chosen for order of magnitude so the runs had values; deployment or rung choices, declared per deployment, not the
  pattern's. With the scripted Observer, on one host and in debug builds, an admit was covered by a heartbeat within
  about 0.4 s at the 99th percentile at every rate tried and within 0.7 s in the runs that stop the Observer, the
  longest silence between heartbeats was about 1.1 s, and a Thinker was refused between 4.51 and 4.56 s after its
  Observer's last heartbeat, where `T_obs` less the margin is 4.5 s. After the Observer stopped, exactly `K` more
  admits went through. **These are evidence and not values**: setting them is the custodian's, and a scripted reader
  says nothing of how long a model takes.

**Checked.** `Coupling.tla` over two rounds: no admit without a live Observer, the unread bound, and the correlator
never gating, each broken by exactly its mutation, and uncoupling breaks the bound as well as the property, which is
D-0039-1 as the record states it. `RunCoupling.tla` repeats it with three actions in place of one, and its `M_EMITSEQ`
is the reference before ADR-0042 (§2.9). The reference shows every refusal, **and since 2026.12.08 each of the four
that ADR-0039 §8 asks for is caused by what a running Observer does**, where a test had written the heartbeats itself:
no Observer lease, a backlog of `K`, staleness after `T_obs`, and a second round refused while the first is unread. So
is a promotion that waits until the Observer has read to the seal. The other refusals, a dishonest heartbeat for one,
are still shown by tests that write the heartbeats.

**And of a model of the code** (ADR-0053; ADR-0039's dependent entry, Batch 36). A model of `State::apply` built on
the Seats-shaped one (§7.11) keeps coupling's properties at any number of seats, proved in Lean: a Run Thinker's live
round has at most `K` effects unread by some cell Observer, and its last round was read to the seal before the next
was granted. The reference's 82 recorded traces replayed through it at Batch 36, and 97 of 100 on 2026.12.09, the
three being workflow traces; the package is stale since (§7.11). Writing it raised a question the module, with one
Observer, could not: **with several Observers in a cell the two halves of the bound have their own witnesses**. What
no Observer has read is at most `K`; what one Observer has not read is not bounded. Whether ADR-0039 means the
collective bound or the per-Observer one is its question (ADR-0053 finding 10).

### 5.5 Stalls that end

The corpus's answer to failure is to stall. A Thinker without a live Observer waits, a promotion without coverage
waits, and a domain without an operator waits. Every check before 2026.10.07 was of safety, and a stall is safe; so
is a stall that never ends. The 10.02 critical review's CR-37 found that no record asked which stalls must end. The
liveness plan (`derived/topak-liveness-2026.10.07.md`) sorts them: what is already safety, invariants over `ENABLED`
that say one party cannot block another, leads-to properties to model and prove, and what to declare and leave
unproved.

- **Liveness is stated in an extension, not a successor.** `Coupling_live.tla` and `Emergency_live.tla` extend frozen
  modules and add what those cannot state: fairness, leads-to properties and invariants over `ENABLED`. Under every
  mutation of the base, the extension's next-state relation is the base's, so the state graphs and the safety results
  carry over, and each one's proof module proves `SpecL ⇒ Spec`. Both certify.
- **An emergency call cannot be blocked by an Observer** (the plan's Tier 0; §3.3): two invariants over `ENABLED`,
  proved, and proved in Lean of the encoding. Three more of the same shape are proved under the command-chain overlay,
  which is Proposed (§17.7): two in `Alone` and one in `Release`. Each is proved in one step from its expansion, with
  no `ENABLED` under a binder, which is the form the prover's first unsound case cannot reach (§7.9). Other modules
  prove invariants of this shape too, such as `ConsultNeverCoupled`, and three were added since G12: no plant gates an
  effect, no correlator does, and a fenced workflow can always be settled (§5.6, §2.11). An invariant over `ENABLED`
  says an action can be taken, not that it will be: none of them is a leads-to.
- **The coupling stall ends** (Tier 1, its first item). `Coupling_live` states four leads-to properties: a Thinker
  refused for its backlog is eventually admitted again, and a sealed round is followed by the next round's grant, each
  under the conditions it needs. **TLC checks them, and nothing proves them.** The fairness they assume is A12, the
  Observer regranted and keeping up, and two conditions beside it, now A18: a refused Thinker asks again, and grants
  are made (§13).
- **A mutation can pass every safety check and every witness.** Under `M_HBLIVE` an Observer may heartbeat only while
  its Thinker's lease is live, so a round that ends unread is never read and the next round is never granted. `Safe`
  holds, every witness is reached, and `GrantStallEnds` fails. Only a leads-to property sees it, and that is the case
  for stating them.
- **Proving them is owed.** Two of the four properties are quantified and all four have `ENABLED` premises, which is
  where the prover's first known unsound case lives (§7.9). A proof in Lean cannot meet either case. In TLAPS no route
  for a measure step under the rule that avoids the cases is known yet (ADR-0046 A2).

**What is not stated.** The promotion stall, whose proof will need a premise the corpus lacks, that the rules epoch
eventually stops changing; a seal for every ended lease; a lapsed operator seated again; detection itself. Each is a
Tier 1 item of the plan, unmodelled.

### 5.6 Planted records, and two Observers of three lineages (Proposed)

Coupling leaves one case open, the Observer that reports progress and finds nothing (§5.4). Two records drafted on
2026.12.02 bear on it, and **neither is in force**. **ADR-0080 tests a watcher's silence against something the
mechanism knows. ADR-0081 gives a cell a second opinion.** Neither claims that a colluder is caught.

**A planted record is a defect the mechanism puts in a watcher's reading** (ADR-0080). In Run, the mechanism adds to
what a watcher reads, at a declared rate, records in the form of an `Actuate` that describe calls nobody made. Each is
drawn from a promoted suite and carries a defect that the floor would admit and an Observer should find. No call runs,
no Thinker is shown one, and a plant counts against neither `K` nor `R`.

- **The plant is in the reading and never on the topic.** An auditor who opens the topic sees only what happened. So a
  watcher reads through a **reading stage**, a part of the mechanism, and holds no read on the topic itself; an
  Observer that read the topic could tell every plant.
- **Each watcher has plants of its own, in a numbering of its own**, and the mechanism keeps the map from that
  numbering to the round's. A watcher cannot copy another's answer.
- **Silence is recorded.** When a watcher's mark has passed a plant by a declared grace with no finding that cites it,
  the mechanism writes a **miss**. A finding that cites only a plant is an answer, and takes nothing from the Thinker.
- **Misses add up to a finding and never to a refusal of an admit.** `planted-past` joins the correlator's folds
  (ADR-0051, Proposed): it names the watcher whose misses in a window reach a threshold, and it only denies.
- **Every record passes through a canonicalizer**, a fixed function and not a model, which strips some of what a
  Thinker could use as a mark. It narrows that channel and does not close it. What it strips, an honest Observer
  cannot find against, so its profile is a trade.

**That a colluder is caught is not claimed, because it would rest on two assumptions that nothing establishes.** That
after the canonicalizer a watcher cannot tell a plant from a real record beyond a rate the deployment has measured
(A-0080-1), and that a Thinker has no other channel to its watcher (A-0080-2). If the first fails, the colluder
answers the plants and is silent on the rest, and detection fails open as it does today. A defect the suite does not
hold is never tested. And **a watcher that stops moving its mark is never charged**. Coupling stops the Thinker of a
cell Observer that does so, and nothing does the same for a correlator.

**ADR-0081 would make two cell Observers the archetype's value**, and takes three more steps from it. Two in every
cell is the custodian's choice; that this is the archetype's value is the drafter's reading.

- **Three lineages, independent pair by pair**: the Thinker and its two Observers. No rule today asks the Observers to
  differ from each other.
- **An admit in Run needs every declared cell Observer live**, and not at least one; the next round's grant needs
  every one's coverage, and so does a Build promotion (the drafter's choice). A seat whose lease has lapsed still
  counts as declared.
- **Two correlators in a domain**, of different lineages where each holds a model. They are still never coupled.

Findings still combine by any-of, and there is still no quorum of Observers. **The record reverses one sentence of
ADR-0039**, that a second Observer raises a cell's availability: the cell would now stall when any of three seats does.
With both Observers silent the case is open as before, and only a plant would show it.

**What was checked.** `Planting.tla`: twelve properties and fourteen mutations in 183 rows, and 829 obligations
proved. Its first run found that the draft would charge a miss to a watcher that had had no chance to answer, when a
round sealed just after a plant; such a plant is now settled at the watcher's first heartbeat after the seal that
reports the end of its reading. `DualCoupling.tla`: four properties and four mutations in 30 rows, and 424 obligations
proved. The mutation that restores the rule in force breaks three of the four, **with two honest Observers as well as
with a colluder**. Both certify. The models hold no lineage, no model's judgment and no Build promotion.

**What is owed.** Nothing is built: the reference has no reading stage and no canonicalizer. The four values ADR-0080
declares have no bounds, its suite does not exist, and its rate has been measured nowhere. Whether three lineages
exist at a size where each is a usable Observer is not known. Eleven amendments to records in force wait on the two
(G13 item 124).

### 5.7 Norms a floor cannot state (Proposed)

The floor and the alphabet say what cannot be done. Much that a deployment cares about is not of that kind: it is
wrong, only a reader can see it, and how wrong it is depends on how often. A finding is meant to block the next admit
(ADR-0038 §8), and no record in force says what it holds after its round ends or who may lift it (G13 items 22 and
48). **Three records drafted on 2026.12.14 propose an order for such norms**, and none is in force: ADR-0084 says how
a breach is raised, ADR-0085 what it costs, and ADR-0086 what is remembered.

**A breach is raised as a finding that names it** (ADR-0084). A finding may cite the records it is about, name a
**norm label**, and give a confidence. Leaving any of them out never weakens the finding. A watcher that wants to
remark and not deny writes a **note**, which is only counted. The mechanism's record that a norm label was raised
against a seat is a **flag**. A flag can come from the mechanism, on a condition it evaluates without reading content;
from a cell Observer; or from a correlator. Which one it was is derived from the seat and never claimed. A seat may
also write a note about itself, which is shown and counts for nothing. **A model used as a judge is a role in an
Observer's or a correlator's seat, or advises people from outside**, and its approval is never needed for anything.

**A norm label takes its effect from a row in a table, and the row has a grade** (ADR-0085). The table is data in the
bundle, so a quorum votes on it. A finding whose label has no row is treated as one with no label.

| Grade | A breach is | The pattern |
|---|---|---|
| **Manners** | A signal about the seat | Counts it and shows it |
| **Norm** | Wrong, and sometimes excusable | Holds the seat's effects until it is remedied, lapses or is dispensed |
| **Taboo** | Not to be done | Refuses everything until a quorum seats the principal again |

- **A taboo the alphabet or the floor can express stays there**, and has no row. The table's taboos are the ones only a
  reader can see.
- **The grade is the row's and the level is the flag's.** A flag is noticed, held or barred, and repeated breaches
  raise the level and not the grade. One rule decides a request: it is refused unless it is the **remedy** of every
  standing flag whose level reaches it. So a further flag never admits anything.
- **The table only subtracts.** No row takes a watcher's deny away, a labelled finding never does less in its round
  than an unlabelled one, and a finding is weighed against a threshold only if its author gave it a confidence.

**The mechanism remembers two things for each seat** (ADR-0086): the flags raised against it, and for a row that asks
for evidence, when that evidence was last recorded. They are the additions to ADR-0047 §4's set that §2.10 points to,
and they reach the bundle and not the floor. **The state records that a flag was raised, and never that it is true.**
Time is counted in the seat's own grants and no clock is read. A flag escalates or lapses as its row says, is closed by
the remedy's admit, or is dispensed by a person on an operator's successor grant, where its row allows that. A row
marked strict treats missing evidence as the breach, and no seat supplies the evidence asked of itself.

**What was checked.** `NormFold.tla` states the fold: sixteen properties in 76 rows, 1,283 obligations proved.
`NormFoldNorms.tla` runs every property with and without each of four declared norms that the mechanism does not
impose: 135 rows, 688 obligations. The fold's properties hold whatever norms are in force. **That a seat which breaches
a row is held rests on a watcher, and so does that a seat which is held breached one.** The proof of the first module
is where the prover's third unsound case was found (§7.9). A policy that reads the fold was written and tested outside
the reference.

**What it does not settle.** Whether a norm label is right, which is a judgment. What an unlabelled finding does after
its round, for which items 22 and 48 stay open; whether these records answer the rest of those items is the
custodian's decision. A bound on how many flags can stand. A duty to act within a time, such as a report that is owed,
which has no form here (FL-1021). None of ADR-0084's four properties is in a module, nor are two of ADR-0085's five;
no dependent entry is drafted, no threshold has a value, and nothing is at the reference.

---

## 6. The model is pinned

Before the Persona series, everything in the system was pinned except the model. ADR-0016 to ADR-0020 close that
asymmetry.

- **The Persona** (0016) binds a model to its complete runtime configuration: provenance and cryptographic
  identity, system prompt, decoding parameters, decoder identity and hash, decode-observability class, and seat
  binding, whose values are now `thinker` and `observer` (ADR-0037). It is a verified artifact.
- **The archetype admits only in-house pre-trained Personas** from two independent lineages (0017). Overlapping
  public corpora do not count as independent. The admission clause stands; its ordering-primacy clause is reversed
  in effect by ADR-0023 (§8.3).
- **The typed lift splits** (0018). The model-specific decoder ships in the Persona; the model-agnostic validator
  lives in the mechanism. This is the ADR-0010 move (verified core, parameterized edge) applied to syntax. Its Reader
  scope correction is reversed in effect by ADR-0037 (§2.8): the Reader is a stage, not a cognitive seat. The split
  itself stands.
- **Decode observability is narrow** (0019). `none` is the only unconditional value. `topk_logprobs` is admissible
  for decoding conformance and substitution detection only, never for claims about `L`.
- **Replay scope is boundary events only** (0020), with explicit revisit triggers.

Havoc semantics still make a *worse* model harmless for containment. What changes is that silent substitution
becomes a detectable identity mismatch instead of an unmodeled event. None of these records adds a floor
exception: revocation, decoder failure, and subtraction are all denies. The Persona is a lease field (§2.5), so a
revoked Persona is a targeted revocation: its leases end, it is barred from later grants, and no other round stops.

**Lineage is a projection, not a claim** (ADR-0035, Proposed). ADR-0017 required two independent lineages and left the
criterion outstanding; the obvious criterion, compare two training manifests, checks what the author claims, and
Build is where the Byzantine threat lives. So the lineage record is computed by the gate from the consensus log: the
artifact DAG under the weights, with what each round could read (`ingress`, over-approximated) and what it did read
(`consumed`, never over-approximated), which models generated or curated its data, its tokenizer, architecture family
and trainer, and the lowest confinement rung in the DAG. An authored manifest is kept only as a cross-check, and a
divergence is *Contested*. Independence is an exclusion rule over two records, E1–E5: distinct weights, no common or
cross generator, corpus overlap under threshold, different architecture and tokenizer, no common curator, plus a
distillation rule. The thresholds are policy-floor values. **Every share the gate computes is an upper bound**:
numerators over what the rounds could have read, the denominator the smaller consumed set, so charging a round with
more corpus can only fail it. It is enforced where refusal stalls, at the promotion tally and the deployment
declaration, never at grant, because an empty veto seat vetoes nothing. §16 records what rehearsing it found.

---

## 7. Authority

### 7.1 Promotion is a quorum grant

The single promotion signing key was the last privileged human grant. ADR-0024 replaces it.

- **Promotion is a grant.** Everything crossing from Build to Run is promoted: bundles, mechanism releases
  (including floor changes), and Personas.
- **The quorum rule is read from issued rules.** `quorum` is either `"all"` or a grant-vote threshold *k*. At the
  archetype it is `"all"`: every counted grant seat must grant, and a grant-seat deny or abstention denies. **A
  timeout is never a grant**, as a mechanism constant. The earlier `"any"` value is withdrawn — it is *k* = 1, which
  tolerates no Byzantine approver and was never the k-of-n degeneracy it appeared to be.
- **Seat classes.** *Grant seats* are human `Mediated` principals with named organizational roles. *Veto seats* are
  held by every cell Observer and every correlator in Build (ADR-0024 A2.1, from ADR-0038 §6) and can only deny. Under
  unanimity every seat is a veto; a veto seat is one whose alphabet lacks `grant`.
- **Veto-seat silence is not a veto.** Requiring an Observer "no finding" attestation would make semantic judgment an
  enabling condition, which ADR-0007 forbids. **But an absent Observer now stalls rather than vetoing nothing**
  (A2.2, A2.3): a promotion completes only if a veto seat independent of the author was leased for the round and
  the author's cell Observer reported coverage to the seal. Both are mechanism constants in the tally, as recusal
  is, and both add a liveness assumption about an Observer beside the one about people.
- **Votes bind to (artifact digest, gate-evidence digest, rules epoch).** Any rules-epoch change voids in-flight
  votes: fencing, the same shape as leases.
- **Gates enable voting; they do not vote.** `Vote` is enabled only after the ADR-0007 gates pass. `bundle ⊑ floor`
  no longer needs checking here, because composition makes it hold for every bundle (§3.1).
- **The author is recused**, as a mechanism constant rather than an issued value: the author is removed from the
  counted seats, and the `Vote` envelope refuses the vote itself (§2.4). If recusal leaves fewer seats than the
  floor minimum, promotion is denied.
- **Runtime subtraction is not promotion.** E-stop, lease expiry, revocation and `deny=all` need no quorum and are
  attributed. Where they change replicated state they are still ordered (§4.1).

Promotion now obeys consensus-for-grants like every other grant, and no strict subset of grant seats can promote.
Two costs are stated in the record. **Liveness equals the availability of every grant seat.** **Correlated review
failure is untouched:** unanimous humans reading the same vacuous gate output fail together (Knight & Leveson; the
vacuous gate output is Moon & Varshney §4.6 and Appendix B, which say nothing about human reviewers). Floor fitness, a
fourth gate (NIST MEASURE 2.13), now has an owner and a time, the bootstrap reviewer at bootstrap, and still has no
test (§3.1).

**A promotion seats** (ADR-0024 A3, from ADR-0050; provisional, and in the bootstrap set). What is promoted may be a
**seating**: an artifact naming a principal, its seat, its Persona, its bundle revision, its confinement and its
alphabet, and the labels a task for it may carry. When the tally completes, the mechanism grants the first lease.
That is "promotion is a grant" taken literally, and it is not built at the reference (§7.10). **A workflow is a set of
seatings and a graph** (ADR-0024 A4, pending with ADR-0054): one promotion seats every cell in it, and the mechanism
grants each node's lease when the node is reached, under the authority of that one tally (§2.11). For a mesh the
quorum also votes on a budget, the most leases the promotion may ever issue.

**A promotion is a round**, keyed by artifact digest. It does not depend on the Build effect-stream scheme: what
promotion requires is the vote record in the consensus log (§4.4), which is not a property of any topic scheme. A
bootstrap record therefore rests on nothing that is still unratified.

**Author-ratified.** ADR-0024 is Accepted (genesis) without a confirmation marker, because the bootstrap set cannot
carry one — confirmation runs under this record, and confirming it under itself would be circular. A2 was ratified
in genesis for that reason too: after bootstrap it would have reached a bootstrap record through an ordinary
promotion. Its safety rests
on the genesis attestation and the intent axiom until bootstrap, when ADR-0029 A2's full-corpus review reaches
it — a reader, not a confirmation promotion, which it can never have (§9).

### 7.2 The trust anchor is a havoc issuer

Promotion moves the gate up one level: the authority defining who votes cannot itself be voted in without regress.
ADR-0025 weighed three treatments of that authority, the **trust anchor**: infallible (an oracle), havoc (any
authentic issuance, bounded by a verified floor), or characterized (havoc plus a model of how members decide).

Under havoc, safety must hold for every issuance the anchor could make, so the anchor's composition never enters
the proof. The decision is **havoc, with "infallible" split three ways**:

| Property | Treatment |
|---|---|
| **Intent** | **Assumed**, the sole axiom: *an authentic issuance at the current anchor epoch is what the anchor intended.* |
| **Integrity** | **Modeled**: `Issue` is an environment action bounded by an opaque `Authentic`, epoch increment, and the rules floor |
| **Custody** | **Declared** per deployment position: the pair (capture threshold, loss tolerance) |

**Rules** are the authority-defining set: the promotion roster and its parameters, the break-glass and erasure
rosters, the anchor's own key set, any relaxation of the policy floor or new exception, **any change to the rules
floor in either direction**, and, since A1 (Batch 17), **the keys the mechanism accepts a signature from in place of
its own check**: the rung-3 verifier's appraisal key, the bundle-signing key and, since A3, an identity provider's
key, under which an operator's sign-on is accepted (§7.10). Each decides what the mechanism will admit on the strength
of a signature, so replacing one adds authority and is an issuance. **The independence criterion in force is one as
well** (Batch 29), since setting it decides which principals may be `Contained` (§2.3). Since A2 the rules also carry
**two lists a bundle's load checks read** (§2.10): the channel targets inside the deployment, and the allowlist
entries allowed to release a reserved label. Each widens what a bundle may declare, so adding to either is an issuance
too. The break-glass roster and its quorum are what the rules now carry for break-glass; its envelope of tools is an
emergency seating's (§3.3). Tightening the *policy* floor is not a rules change — it is an ordinary promotion. The
rules floor is the exception, because tightening it constrains the anchor itself, so the anchor must consent (§7.3).

**Custody is a declaration axis** (anchor recoverability):

| Record | Custody model | (capture, loss) |
|---|---|---|
| A-0025 (archetype) | Strict unanimity, n ≥ 3 | (n, 0) |
| D-0025-2 | n−1 eviction with replacement | (n−1, 1) |
| D-0025-1 | Threshold with recovery, in the shape of The Update Framework (TUF) root role | (k, n−k) |
| — | Single custodian | (1, 0) |

At the archetype, **loss freezes the rules**: the system runs and subtracts but cannot change, and the only exit is
**re-genesis**, which creates a successor system. That fragility pushes operators toward degenerate custody, which is
correct as long as it is declared. **The headline residual:** a coalition at the capture threshold can issue any
rules-floor-conformant roster. No safety theorem covers anchor intent.

### 7.3 The rules floor bounds the anchor

Havoc over rules without a bound is havoc over authority: an issuance could set a roster of one. ADR-0026 applies
ADR-0010's move one layer up. The rules floor joins the verified object, and the mechanism rejects any issuance
that violates it.

| Entry | Bound |
|---|---|
| R1 | `quorum = "all"` over counted grant seats |
| R2 | `minGrant ≥ 2` |
| R3 | *Withdrawn*: recusal is enforced by the `Vote` envelope, so no issued value exists to bound |
| R4 | *Withdrawn*: a timeout never grants, now a mechanism constant |
| R5 | No key both in the anchor key set and on the promotion roster |
| R6 | Exception-count bound. The count it bounds is one, erasure, since Batch 34 |
| R7 | No activation of an emergency seating grants a lease whose alphabet holds an authority act (A2). It read "no break-glass grant may authorize `Issue`, `Vote`, or promotion"; the kind's alphabet now makes that true, and R7 is kept for the day the kind changes |
| R9 | `quorum = "all"` or `quorum ≥ 2` — a **conditional entry**, binding only once R1 is relaxed |
| R8 | *Withdrawn* (2026.10.04) before it was ever in force: a break-glass grant TTL. It needed trusted time, which the corpus refuses. A grant now ends with its round (§3.3) |

**Why R9 exists.** Relaxing R1 alone yields a threshold *k*, and without R9 that threshold may be 1 — single-signer
promotion entering as though it were k-of-n. R9 keeps the two declared degeneracies distinct. It is the corpus's
first entry that bounds *degeneracies* rather than the archetype, and it does not pass the independence test as
that test is written: every rule set R9 excludes is also excluded by R1. Its independence is stated relative to a
floor without R1, which is the only situation in which it binds.

**Parametricity is load-bearing, and so is its converse.** A floor entry bounds something only if the mechanism
reads that value from issued rules; a value the mechanism fixes as a constant cannot be bounded by a floor entry at
all. Two runs establish both halves.

The 2026.09.15 run (`RulesFloorNV`) showed the first:
- Against ADR-0024 revision 3, which hard-coded the values, R1–R3 constrained nothing.
- **Dropping R2 promotes with zero votes.** A havoc issuance sets an empty roster, and unanimity over the empty set is
  vacuously true. R1 alone does not protect against an empty roster.

The 2026.09.23 rerun (`RulesFloorNV_rev5`) checked the mechanism as it now stands, and modeled the `Vote` envelope
for the first time. Every entry has a mutation that fails, promotion is reachable, and all six properties hold. It
returned two results the drafting did not anticipate:
- **R9's independence is conditional**, as above.
- **The earlier model was too small to check R1 once `quorum` became a threshold.** With four humans, the anchor
  key-holder is off the roster and the author is recused, leaving exactly two counted seats — and a threshold of
  *k* ≥ 2 over two seats *is* unanimity, so dropping R1 changed nothing and the mutation held vacuously. Five
  humans fixes it, which is independently the archetype headcount (§9). **A threshold mechanism needs at least
  three counted seats before any threshold property means anything.**

Withdrawing R3 is safe on evidence rather than on argument: with recusal removed from both the counted seats and
the `Vote` envelope, the author self-grants and the property fails.

**Two keys, both directions.** A rules-floor change needs an anchor issuance and a promotion under the rules being
replaced. Tightening needs both too, because a tightened rules floor constrains the anchor, which must consent. That
is where the rules floor differs from the policy floor.

### 7.4 Genesis rules are resident

At cold start or under partition the anchor may be unreachable. If genesis rules were fetched, every grant path
would block. ADR-0027 applies ADR-0012's argument to rules: **genesis rules ship with the mechanism release and are
fetched from nowhere.** Anchor unavailability blocks change, never operation. Epoch 0 is the root of the rules-epoch
chain.

**How the genesis floor check actually happens.** At epoch 0 there is no roster to promote under except the one the
genesis rules themselves define, and the genesis bundle is the only artifact never promoted. The check is therefore
the `GenesisSatisfiesFloor` invariant in the bootstrap specification, not a promotion; a later mechanism release
carrying resident rules is checked at its promotion, as normal. **An admitted issuance is persisted with the same
residency as genesis rules** — without that, "the last resident rules" would name nothing after epoch 0.

The cost is stated: a compromised genesis is a compromised system, covered only by the intent axiom.

### 7.5 Who is at the gate

- **At archetype custody,** anchor key-holders are removable only with their own consent, so they sit at the gate.
  They are attributable non-principals; `Mediated` applies to them as attribution only.
- **At degenerate custody,** the genesis threshold or eviction rule can remove a key-holder, so key-holders become
  principals and the gate moves to that rule. That is a type change, and it moves the TCB (§8.2).
- **Operators are principals** (ADR-0050; provisional). An operator was whoever could reach a socket, which is
  neither a principal nor at the gate: it is unmodelled. It now holds a seat, is seated by a quorum, and can be
  revoked by a peer, so the evictability test puts it inside (§7.10).
- **Promotion voters are principals on every rung**, because the anchor can evict them. Promotion therefore gains
  what ADR-0024 says it gains: attribution and authorization, with every voter `Mediated`. It does not gain safety:
  no containment theorem covers a vote, and a vote is a grant like any other.

ADR-0002's amendment, ratified 2026.09.23, carries the custody qualifier: *at archetype custody, the anchor's
key-holders are at the gate.* The unqualified sentence would have made an archetype-only claim on every deployment,
in a record that is rung-agnostic.

The system-under-test versus system-testing cut runs *inside* each domain, and the evictability test is its carrier
at boundary B14. Casting Build as the test apparatus would invert the trust relation ADR-0010 refused.

### 7.6 How the regress ends

The corpus has described the end of Build's trust regress three ways, and they are stages of one argument.

| Record | Terminus |
|---|---|
| ADR-0002 (09.12) | A declared axiom set |
| ADR-0010 (09.12) | A verified artifact, the policy floor, rather than an axiom set |
| ADR-0025 with ADR-0026 | **One axiom (anchor intent), bounded by two verified floors** |

The authority regress now ends the way the policy regress does: a verified floor, with a single sentence assumed
above it.

### 7.7 Modeled versus declared

**A promotion degeneracy is a mechanism release; a custody degeneracy is a declaration.** The quorum's archetype
values live inside the rules floor, inside the verified object, so degrading them changes what the mechanism admits
and reopens the promotion theorem. Custody instantiates the opaque `Authentic` outside the model, so degrading it
reopens nothing. The two axes, approver fault tolerance and anchor recoverability, are declared independently.

### 7.8 Monotonicity, layer by layer

| Layer | Statement | Source |
|---|---|---|
| Decision | Consensus for grants, local for denials | Established |
| Policy | Bundles only subtract from the floor — by composition, for every bundle | ADR-0010, ADR-0030 |
| Change | Authority-increasing changes need consensus; decreasing ones need no quorum, are attributed, and are ordered when they change replicated state | Floor-rollout session; ADR-0033 §4 |
| Deployment | Degenerate forms lose theorems, never gain capability | ADR-0023 |
| Authority | Relaxing rules needs the anchor; operating within them does not | ADR-0025, ADR-0026 |
| Evidence | Authority facts survive erasure and break-glass | ADR-0028 |
| Credential | Renewal only narrows and keeps the rung; widening needs a fresh grant after the round ends | ADR-0031, A1 |
| Confinement | A principal below the declared rung is refused, never granted lower; every host failure the archetype tolerates subtracts | ADR-0034 |
| Lineage | The projection over-approximates what a round could read, and adding to it can only fail a pair | ADR-0035 (Proposed) |
| Time | An interval whose failure subtracts may use a local clock; one whose failure preserves authority needs trusted time | ADR-0032 |
| Seat | Only a thinker seat is issued a variant that writes, runs or offers; adding a seat to a cell never adds authority | ADR-0037 |
| Detection | Observers combine by any-of, and coupling only refuses: more Observers never lower safety, and an absent one stalls | ADR-0038, ADR-0039 |
| Bundle | A bundle loads only under an issued key's signature; a file name is evidence of nothing | ADR-0044 |
| Trusted base | A component enters only if its failure can only subtract, or its identity is issued; what can add and is fixed by nothing is refused | ADR-0045 |
| Ingress | Suppression only subtracts, and the label forbids are monotone in what was read: delivering more in the clear can only refuse more | ADR-0047 |
| Operation | A quorum seats; one operator keeps a quorum's grant going and may narrow it, never widen it; a deny needs no lease and no peer | ADR-0050 (provisional) |
| Workflow | The orchestrator only selects among edges already enabled; a guard's value can change only towards disabled; a route that fails the re-check at apply is void | ADR-0054, ADR-0055 (Proposed) |
| Detection, tested | Misses on planted records name a watcher at a threshold, and gate no admit; a second Observer only adds a condition an admit must meet | ADR-0080, ADR-0081 (Proposed) |
| Norm | A row of the table refuses and never permits; a further flag admits nothing; a remedy or a lapse restores as the promoted row says, and a dispensation is a person's act that the row allows | ADR-0085, ADR-0086 (Proposed) |
| Evidence of proof | A second derivation adds evidence and changes no claim: a Lean result is cited beside the TLAPS proof, and the premise table carries it as a derived premise | ADR-0053 |

**At the pattern level it inverts.** Tightening the archetype puts every conformant deployment into declaration
debt. Relaxing it voids published theorems. Both directions cost something.

### 7.9 The trusted base is declared, row by row

Six records owed the trusted base rows and no two shaped a row the same way: ADR-0034 per rung, ADR-0036 per
component at one rung, ADR-0030 a residual with no table, ADR-0037 a fact about where conformance sits, ADR-0042
and ADR-0043 the tool host. ADR-0023 §6b required every degeneracy declaration to say what enters or leaves the
trusted base, and the field pointed at nothing. **ADR-0045 (drafted 2026.09.30, ratified 2026.10.01 in Batch 22, C2
and C4)** writes the table and, first, the
rule for being in it. The rule is §7.8's principle stated once for the trusted base, in ADR-0015's terms: *adds
authority* means an admit the rules in force would refuse, a promotion the tally would stall, or an issuance the
rules floor would reject, and nothing else.

- **Three classes and a refusal.** A **delegated** row's failure can produce only subtractions, and needs no proof, no
  key and no quorum; commodity substrate may fill it. A **trust root**'s failure can add, and the corpus trusts it
  anyway because an issuance or a promotion fixes its identity and its own record admitted it; the verifier is the
  model, and the bundle key and the replicas are rows of this class. An **excluded** row is relied on and trusted
  for nothing, so that every theorem premised on it is computed void rather than silently assumed: a native tool, a
  Run tool's declared channel, the rung-0 host, and the gate runner's evidence until its key is issued. Anything
  whose failure can add and whose identity nothing fixes is **refused**: it is inside the verified object, checked
  and not trusted, or the design changes until it can only subtract.
- **Rows are premise nodes.** Each row's *trusted for* sentence is a premise in the theorem DAG the 09.27 analysis
  described; an undeclared row is false, so a deployment that has not declared a component sits below every theorem
  on it, and type changes are rows, so §6b's field becomes a list of ids. Removing a row is a tightening and adding
  one is a relaxation that needs its own record, which is ADR-0023's non-increasing-TCB rule made checkable.
- **The archetype's table has thirty-seven rows** in five groups, five of them added at Batch 34 and one at Batch 36
  (below): the assumptions under the mechanism constants
  (replicas, the signature primitive, the Cedar engine's faithfulness to its model, the clock, the transport, the
  bundle engines, the archive, the key store, the key-holders, the genesis rules, the corpus and its custodian,
  break-glass approvers); the Build toolchain; **the verified object's evidence**; the confinement axis; tools and
  the cell. The reference's own declaration is a second annex, and it ends with the inventory that leaves the
  reference: every theorem premised on confinement, gate evidence, hermeticity or channel fidelity is void there,
  which is §15's prose made row by row.
- **What applying the rule changed.** Of the eight components the 09.28 prioritization proposed to delegate, two are
  trust roots, two delegated, two excluded, one not a row, and **one refused: the solver** (§3.1), whose row has
  since been rewritten for the proof checker that replaces it (Batch 24). Trusted time for
  R8 is refused too, which the prioritization already said. And the rule caught the record's own first draft:
  §5 had called the admit path, the tally and the log "checked, not trusted", which is true of the specification and
  false of any code that runs it. **What runs is a row**: the implementation as a refinement of the specification,
  the model checker at the constants run, the prover for the invariants it proves (T-0045-31, since Batch 25), and
  the build toolchain are trust roots for every deployment until a
  refinement chain exists, and the gap is a debt ADR-0033 owns, not a residual the archetype keeps (§15).

**Ratified, and already moving.** ADR-0045 was ratified in Batch 22 at its sixth revision, once the theorem-to-premise
binding table existed: `spec/theorem-premise-binding.md`, forty-two rows naming for every checked property the rows,
the degeneracy parameters and the declared gaps it rests on, with a last column that computes what holds at the
reference. Two Annex B rows have changed class since, each by a dependent entry on the owing record's ratification:
the bundle signer from excluded to a trust root under a dev key (Batch 23), and the solver's refused row to a trust
root for the proof checker, pinned by three digests in the gate header (Batch 24). A third dependent entry added a
row: **T-0045-31, the TLA+ Proof System**, a toolchain trust root beside TLC's, pinned by the binary digest every
proof results file prints (Batch 25, ADR-0046); TLC's row now bounds the mutations and witnesses only. The same batch
gave the binding table a proof column and five corrections that writing the proofs found: a theorem's hypothesis is
the set of mutations that break it, derived and checked apart from the table, and where the two disagreed TLC sided
with the proof. The binding table is a draft revised with the records it binds; its versioning, with the table's, is
still the archetype-evolution record's (§8.2). **Five rows were added at Batch 34**, for the new records: the label
computation and delivery, a trust root, since a `clearSet` that is too small lets a forbid not fire; the label and
destination declarations, **excluded**, trusted for nothing, because a signature fixes what was declared and not
whether it is true; handle resolution and the list's rendering; an operator's identity provider; and an operator's
custody of its key. **T-0045-31 gained a certified configuration** (ADR-0046 A1, Batch 28): cvc5 behind a wrapper and
the checker of T-0045-14 in place of Z3, so that an SMT obligation counts only with a proof an independent checker
accepted (§11.3). **Annex B caught up, and then moved again.** The launcher's rows moved with ADR-0033 A7 (Batch 29),
and T-0045-24, a Run tool's channel, is delegated at the archetype since Batch 30. Annex B's paragraphs on the five
new rows were drafted when the reference had no instance of any of them and ratified two days later when it had, so
they were rewritten at ratification, and say so. One line is still behind: Annex B keeps T-0045-24 excluded at the
reference because the target was read from node configuration, and it no longer is. **The binding table has no rows
yet** for twenty-four modules: the four of Batch 34, the two successors, the two liveness extensions, the two workflow
modules, `Correlator`, the overlay's eight, and the five proved since G12. It gained something else at Batch 36:
**derived premises**, so that a theorem with two independent derivations can be carried by either. The same revision
put the table's BASE paragraph, that a proved row rests on the prover in place of the model checker, into its matrix:
the computed inventory had reported thirty-eight of forty-three rows holding for a deployment that excludes the
prover, where three do (ADR-0053 finding 13).

**A thirty-seventh row: the Lean toolchain** (T-0045-37, Batch 36). The kernel, the elaborator and Lake that build the
terms it checks, `leanchecker` that replays them and the compiler where `native_decide` evaluates, together with the
encodings, transcriptions and statements, which are read against what they state. It is a trust root beside
T-0045-31, because an unsound kernel accepts a false theorem, and its identity is fixed by digests every results file
prints and `tools/LEAN-PIN` pins (§7.11).

**Rows proposed, and in no record in force**: T-0045-38, a subject provider, and T-0045-39, a downstream system's
authorization (§2.12); T-0045-40, the archive's governed store (§4.5); the overlay's twelve, T-0068-1 to T-0068-12
(§17.6); ADR-0070's ten, T-0070-1 to T-0070-10 (§7.15); and two for ADR-0080, the suite of planted records and the
canonicalizer with the reading stage's delivery (ADR-0045 A6, pending; §5.6). Several fail the rule above by their own
records' reading, and say so.

**T-0045-31 is known to be unsound in three ways, and the records in force name two** (ADR-0046 A2, ADR-0045 A3, Batch
37; the third is below). Writing `Emergency_live_proof` found the first, and a review of the record the second. **In
the first**, the prover abstracts a term it does not translate, an `ENABLED` or `\cdot` not expanded or a temporal
formula, as a constant that drops any variable bound around it, after moving quantifiers out of temporal bodies. **In
the second**, it names every abstracted term, and every atom it hands the temporal backend, by 20 bits of a hash it
does not check, of a print that does not tell a bound variable from a constant of the same name, so two different
terms can be one. Either way a false statement can prove and certify: a module that extends only `TLAPS` proves
`FALSE` twice, and the checker accepts the proofs, because the query it checks is not the obligation. The row keeps
its class, and its residual names both cases. **What stands between a proof and the cases** is a rule for writing
proofs (`spec/proof-certification.md` §10) and a scan run on every new proof module, which reads every obligation as
the prover forms it and runs the module again with every identifier renamed. The scan and the custodian's reading of
the 67 steps it listed say that no result in the twenty-four proof modules of G11 rests on either case. One scan has
since covered all thirty-nine, and finds no capture and no renamed run that differs. **No check detects the first
case**: one would need the prover's record of what each abstraction stands for, and ADR-0046 A2 owes it.

**A third case was found on 2026.12.15, and it is in no record in force.** In TLA+, a `CASE` with two true guards is a
choice between their arms, and no one may say which. The pinned prover hands SMT the first true arm, as if the arms
had an order, while its Isabelle route keeps the choice. A module that extends only `TLAPS` proves `FALSE` from the
two, and certifies. TLC takes the first true arm as well, so it does not show the difference. **It had reached a
certified proof here**: a lemma of `NormFold_proof`, under a Proposed record (§5.7), proved and certified under the pin
and was refused in CI, which runs the proofs under a newer build. Two builds disagreeing is what found it. The module
was made exact and proved again. The rule is that **no two guards of a `CASE` hold together**, and where an order is
meant it is written as nested `IF`s. The scan now looks for the rest: of 49 `CASE` expressions it cannot show three to
be exclusive, all of them the reason a route is void, in `Workflow`, `Workflow_A1` and `Mesh`, and those three proofs
hold with the choice left open. ADR-0046 A4 and ADR-0045 A7 would put the case on the record and are pending: **the
custodian did not confirm A4's reading and deferred both to an expert review** (G13 item 127). Three is the number of
cases this corpus describes, and not the number the build has. Upstream has fixed other soundness defects since the
pin, which have been read here by title only.

**Upstream has fixed two of the three, and half of the other.** The custodian reported the first two on 2026.10.18 as
`tlapm` #309 and #310 (ADR-0046 A3, ADR-0045 A4, Batch 39); A3 claims that the report is made and nothing more, and is
confirmation-required under C4. #309 closed on 2026.11.10, and #339 fixed the collision half of the second case. #310
is open, and its capture half is not claimed fixed. The third case was already #304, reported by another user and
closed. All of these fixes are in one build, `ff40755`. **The pin has not moved.** `tools/TLAPS-PIN` still names
`7824dab`, now by its binary's full digest, and every proof the corpus cites ran under it. The reproducers are files,
`spec/defects/`, run against `spec/proof-certification.md` §8, and all three reproduce under the pin. A release that
fixes a case is a new instance of T-0045-31, identified by its digest, so moving to it is a change to a trust root and
not an upgrade. The custodian has answered that the prover moves, in ADR-0077, which is Proposed and says what must be
rerun first (§7.12).
### 7.10 The operator is a principal

Every authority in the corpus had a model except one. Agents are principals; voters are principals; the anchor is a
havoc issuer bounded by a floor. **The operator, who issues every lease, was whoever could reach a socket**, and the
reference said so in a comment. The 10.02 critical review found it (CR-34), and ADR-0050 (drafted 2026.10.04,
ratified provisional in Batch 34; C1, C3 and C4) applies the pattern's oldest rule to it: **adding takes a quorum,
and denying is local.**

- **An operator holds a seat of kind `operator`**, declared in the issued rules with a domain. Only a person holds
  one, and a person who operates and also votes is two principals. An operator is `Mediated`: a person cannot be
  confined, so what the record gives is attribution and authorization, not containment. It is treated as havoc like
  every principal; nothing rests on an operator being honest.
- **First leases come from a quorum, and an operator renews what a quorum granted.** A principal's first lease is
  granted by the mechanism when a quorum completes: a promotion of a seating (§7.1), or, for the first operators and
  the rostered seats, an anchor issuance. An operator then makes **successor grants**, the principal's next round
  with every field the last lease's or narrower, and renewals. It can keep a quorum's grant going and can narrow it.
  It cannot widen it; anything else is a first lease and needs a quorum. So the quorum acts once per seating, and
  round by round one operator acts.
- **Six requests, three that add and three that deny.**

  | Request | Kind | Needs |
  |---|---|---|
  | `Regrant`, `Renew`, `AttestGates` | Add | A live lease, and **a live peer** in the domain |
  | `EndRound`, `Revoke` | Deny | A Persona in force, and a live lease **or a fresh sign-on**; in its own domain |
  | `FenceEpoch` | Deny | A Persona in force **and a live lease** |

  They are actions in schema S, and nine floor entries, `C1` to `C9`, state the envelope, with the same gates as
  any other entry.
- **A deny needs no lease.** An operator whose lease was fenced or has expired can still stop things in its own
  domain, and that is the only thing it can do. Without a live lease the deny carries a fresh sign-on, so **a key by
  itself is not a standing lever**: a person removed from sign-on cannot stop anything with a key nobody revoked.
  The widest stop, the fleet fence, is held only by people attested within their last lease.
- **Authentication is delegated, and read only at a lease boundary.** An operator's Persona binds a key, and its
  lineage's root is the identity provider that vouches for the person. The provider signs an assertion naming the
  key and the fence the mechanism asked it to name; **no wall clock is read**, and the assertion is fresh because of
  what it names. The provider's key is issued, like the verifier's (§7.2). Between boundaries a request is signed
  with the Persona's key, which the mechanism checks itself.
- **Operators observe each other.** Every control action is written to the operator's round topic, and every other
  operator in the domain reads it. A finding is a deny. An add needs a live peer, which is the coupling rule's shape
  (§5.4) applied to people: it couples to a peer's presence, and not to anything the peer has read. At the archetype
  there are **at least three operators in a domain**, with independent providers. With two, either can keep the
  other seated and neither can recover the other's lapse; with three, the two that remain can.
- **The task has a record.** A seating and a `Regrant` carry the round's task: its digest and label on the log, its
  bytes in the round's payload, at the reference its opening record. The label is the operator's signed declaration, and the seating bounds it, so
  a quorum can decide that a seat's tasks are always `untrusted` and one operator cannot say otherwise.
- **When no operator in a domain holds a live lease, nothing in it can be regranted.** Leases run out, rounds end,
  and the domain stalls until a quorum seats an operator again. That is the corpus's posture: stall, not proceed.

**What it does not cover.** That an operator is a person. A person outside the mechanism, with the host's root
account. A provider that is compromised, which independence between providers bounds to one operator of a pair and a
single provider does not bound at all. Gate evidence, beyond attributing who asserted it. What a peer must have read
before an add proceeds.

**Checked.** `Operators.tla`: thirteen invariants, two of them over ghost truth, whether the provider still vouches
for the person behind the key; every mutation breaks what the module says, the first draft's deny by key alone among
them; proved for every set of operators. The floor: the nine entries gated. The reference: signed requests decided
by the floor and re-checked by every replica when applied, a successor refused for widening, an add refused with no
peer, a lapsed operator's revocation refused by its key alone and admitted with a fresh sign-on, and its regrant and
its fence refused.

**Provisional, and this is why.** The record's centre is that a first lease comes from a quorum, and **the reference
does not show it.** There, the old unsigned socket is kept as a marked bootstrap path that seats and does nothing
else: it stands in for the quorum, and whoever reaches it can seat. The custodian ratified the record on that basis,
knowingly, with the missing behaviour named as the debt its status carries, and with the second debt beside it: no
reader other than the drafter has read it. Until both are met the record is in force and subject to redesign, and
every amendment that depends on it is too, three of them in the bootstrap set, which the genesis attestation must
name as provisional (§9).

### 7.11 A second method of proof

ADR-0046 declared the formal layer's method: TLC checks mutations and witnesses at small constants, and the TLA+ Proof
System proves the invariants. Its certified configuration left three things unchecked: the temporal step of every
theorem, which goes to a backend no checker confirms; three modules that do not certify; and the prover's own front
end. Outside the proofs, the floor's totality rested on cedar folding a term, and the running code's fidelity to the
specification rested on trace replay. **ADR-0053 (ratified 2026.10.06 in Batch 36; C4 for one route only) adds Lean
4**, a prover with a small kernel whose proofs are terms the kernel checks, in three uses.

| Use | What the Lean states | What is proved in Lean |
|---|---|---|
| **Re-encoding** | A TLA+ module as a transition system, each definition beside the TLA+ it transcribes | The module's theorems, by induction on reachable states: the step TLAPS hands to the temporal backend, here checked by the kernel. Sixteen modules, among them the three that do not certify |
| **Transcription**, or **model** | A function of the reference beside the Rust; or `State::apply` with the checks a module is about kept, and every other check one oracle that can only refuse | The admit decision is a step of `FloorComposition`'s `Decide`; the clock's margin moves expiry earlier, never later; a model of `apply` refines `Seats` at its constants, and a second keeps `Coupling`'s properties (§5.4) |
| **Statement in Cedar's model** | The floor's text and schema in cedar-spec's abstract syntax, generated from the files | The gates, for the genesis floor, the floor in force and the stage the reference links (§3.1) |

- **Each use adds a premise that is read, not checked.** That the Lean transition system is the TLA+ module; that the
  Lean function is the Rust function; that every step the code takes is a step of the model; that the parse is the
  policy. Two of them now have checks beside the reading. Three encodings of the sixteen, `Seats`, `FloorComposition`
  and `Emergency`, are compared against TLC's state graph of their module under every mutation. The models of `apply`
  replay the reference's recorded traces, 82 traces and over a thousand steps, every one matching. The floor's
  statement is regenerated from the files by every run, which keeps it in step and tests neither the parse nor the
  walk of it.
- **A result counts with its replay.** `#print axioms` reports what a theorem rests on, and it was deceived: a
  declaration added with the kernel check switched off reported no axioms. Every results file therefore carries a
  replay, `leanchecker --fresh`, which refuses it. The replay is the same kernel in another process, not an
  independent checker. An independent kernel is owed.
- **It proves again, and changes no claim.** The TLA+ module, its TLAPS proof and the Rust stay canonical. A Lean
  result is cited beside them, the premise table carries the second route as a derived premise, and T-0045-31's
  residual does not move. `refines(Seats)` is the one route that bears on what runs, giving `Seats`' two theorems a way
  around the refinement debt (T-0045-28). For that route alone the record is confirmation-required under C4, and no
  ADR-0033 addendum cites it as a stage until the premise table can say "either proof" (ADR-0053 finding 2).
- **It is kept in step by digest.** Every results file names the digest of what it transcribes and of every Lean
  source, and `tools/lean-sync.sh` compares them with the tree and the pin, as `spec/proof-sync.sh` does for the
  proofs. The re-encodings freeze with their modules, and the transcriptions and the floor statement are pinned, not
  frozen. **At G11, G12 and G13 the code-level package is stale.** The models transcribe the action and seat kinds,
  which gained `Route` and `orchestrator` for the workflow records, and the custodian chose to leave them stale until
  those records are settled, so `lean-sync.sh` fails where Batch 36's condition had it pass.

**What it found.** The theorems are stronger than their statements: `Confinement` needs no bound on its rung count,
and the unread bound holds for every `K`, `R` and round count. A model of `apply` written from a reading of the code
left out the end of a lease after `Submit` and `Vote`, and every proof held. The first replay failed 25 of 58 traces.
A `Grant` that drops a check keeps both of `Seats`' invariants and adds 3,552 edges, which only the graph check saw.
And the code allows two things no record decides, an issuance that changes a seat's kind and several Observers in a
cell (§5.4), and one that the log decides and nothing restates, that `apply` never checks its index is new.

**What it does not do.** It proves nothing about the compiled code or about a path no trace reached. Its proofs of
the code are of a transcription read against the Rust and of models replayed against the tests' traces. It
discharges no stage of the refinement chain (§15).
**Author-ratified**: drafted, built and run in two days, revised eight times, and ratified with the custodian's
three mutations, a control the replay refused, and the custodian's own reading of one transcription against its
source.

### 7.12 The toolchain in an image, and the prover's move (Proposed)

The TLA+ tools have been installed by script on the custodian's machine, and pinned by digest in files the results
cite: `tools/TLAPS-PIN` for the prover, and `tools/TLA-PIN` for the TLC jar, checked on every push. **tla-kit**, a
separate repository, publishes an image of both tools, referenced by digest, with build-provenance and
bill-of-materials attestations. Its `v0.4.0` carries the same jar, the prover at `ff40755`, the upstream build with the
fixes of §7.9, and the certifying solver and checker. **ADR-0077 proposes that TOPAK's TLA+ checks run in that image**,
and declines a trusted-base row for it, since the jar and the prover in it have rows already; a reviewer who counts the
runtime and base image as components may prefer one.

**The checks run there now.** `tools/TLA-KIT-PIN` names the image by its published digest. CI runs TLC in it, and a
`proofs` job reruns **every** proof module in it when a change touches a proof, and fails on any outcome that differs
from the committed one. On 2026.12.16 it ran all thirty-nine and every outcome was the committed one. That corroborates
the results under a second build of the prover. It certifies nothing, and it is not the prover the results cite.

**The custodian has answered the record's three questions, and the prover has not moved.** It will move to `ff40755`;
it waits for an image that carries the certifying checker, which `v0.4.0` does; and the `proofs` job is strict. The
move is its own change, after five things: the defect record rerun under the new build, with every listing read; every
proof module regenerated and its differences listed; a certified rerun; the scan rerun; and the records that cite the
unsound cases read again. None of the five is done. A first certified rerun of G12's modules under the new build
certified the same thirty-one, once the wrapper between the prover and the solver expanded a form the checker does not
read. After a move **the corpus cites two prover builds**: the results files that name `7824dab` stay results of
`7824dab`. The record stays Proposed, and its own text is behind what CI does.
### 7.13 The specification as a graph (Proposed)

The binding table says which premises a theorem rests on, and §7.11 added a second route to some of them. Neither
says how strong a route is. A theorem proved of a module, the module read against a record, and the record followed
by code that nothing checks against it: each link is a different kind of evidence, and the inventory counted them
all alike. **ADR-0057 proposes that the corpus's specifications form one graph**, and ADR-0058 that a deployment
declares its own as an overlay on it. Both are Proposed, and the graph is built.

- **Nodes are artifacts and edges say how one discharges another.** A node is anything that states something
  normative or checks something stated: a record's clause, a module, a proof, a policy, a crate. A layer is a label
  for reading and carries no premise; only edges do. An edge has one of eight types, ordered by what it leaves to a
  person: *executed*, *generated*, *proved*, *proved of a reading*, *replayed*, *tested*, *read*, and *trusted*,
  which has no edge and a trusted-base row where the edge would be. A citation is not an edge, and a *read* edge names
  its reader.
- **An edge is a premise.** Each contributes `edge(t, x → y)`, a premise of kind `check` whose value is the edge's
  freshness: when the pin at either end no longer matches, the edge is **stale** and its premise false. A theorem is
  inherited at a **grade**, the strongest edge type at which it still holds when every weaker edge is set false. So
  the inventory of ADR-0023 becomes an inventory per grade.
- **Pins move from files to clauses**, so that a record's unrelated edit does not stale the reference (ADR-0033 A18,
  pending). ADR-0045 A5 and ADR-0053 A1, also pending, restate the binding's derived premises and Lean's routes as
  edge premises.
- **A deployment's graph is an overlay** (ADR-0058): for each archetype node, keep, replace, add or omit; a replaced
  node re-establishes each of its edges at a declared type, or the edge is absent and its premise false. A claim with
  no grade is read at *trusted*. A supplier publishes a subgraph, and an imported edge is *read*, with the supplier as
  reader, unless the deployment reruns its check.

**What the graph shows.** It was last built on 2026.11.17, with the overlay's modules and the workflow proofs: 529
nodes and 495 edges, and its checker finds it well formed and the four lists that pin the corpus in agreement with it.
**Every theorem the reference's declaration keeps holds at grade *trusted* and at no grade above it**: nineteen of
forty-three, the same nineteen as the inventory. Fifteen edges were stale that day, among them the evidence of
`mechanism/lean`'s three series and the two trace replays into `Mechanism.tla` and `ConfinementRefinement.tla`. **At G13
eighty-three are**, most of them readings of records that have changed since, and that is the graph working: it says how
much reading is owed. Twenty-three of its forty-one modules have no theorem in the binding. Forty-six clauses of eleven
followed records have no edge but the code's own reading. One result was not anticipated: with the Lean package stale,
the two `Seats` theorems are void where T-0045-28 is excluded, while the premise routes show them holding (finding 7,
which the custodian has not read). The graph holds nothing drafted since: no clause of ADR-0078 to ADR-0086, and none
of the five new modules. ADR-0057 asks records drafted after it to give each clause a goal, givens, guarantees and a
discharge; none has. ADR-0058 was not revised after the graph was computed, and its reading of the reference's grades
is higher than the computed one.
### 7.14 The Build-Run pipeline (Proposed)

The records say how an artifact is promoted (§7.1), signed (ADR-0044) and loaded, and nothing joins the steps into
one path. **ADR-0069 proposes the path**, nine stages each taking only the digest the stage before produced: intake,
the round, authoring, submit and seal, gates, the tally, signing, publication, rollout. **Authority runs one way.**
What Run produces returns to Build only as data, through **intake**, the one way into a corpus root: a corpus-root
revision is a Build artifact promoted under ADR-0024 like any other, gated by seven intake gates, and an object
returned from Run carries a provenance computed from the log by an allowlisted tool, never one a principal wrote.
So the pipeline has a return path and no return arrow. A gate is a program named by digest, whose evidence counts
once a **gate-evidence key** in the issued rules signs it, and a class with no gates stated does not promote. Every
promoted class is signed after its tally, which reverses ADR-0016 §1 in effect. A **carrier**, the version control,
CI runners and hosting that move objects, **moves objects and decides nothing**: an approval is not a vote, a merge
is not a promotion, and a CI runner is not a principal.

**Only the carrier is built**, for this repository. Four workflows check a change: `checks`, on every one, which is
strict about the pins, the manifests, the proofs' step with the modules, the tracked bundle and the findings ledger
(§9.1), and **ratcheted** where findings predate CI, so that it fails only on what a change adds; `results`, which
reruns TLC, the proofs (§7.12), the reference's tests, the Lean builds and the floor's gates against the committed
evidence for the suites a change touches, and never writes a results file; the frozen-files guard, which refuses a
change to what the corpus has frozen, among it a checkpoint, a derived document, a results file, a manifest and a
module a record in force cites, unless the custodian lifts the freeze for one pull request; and `diagrams`, which
redraws the diagram family from sources at a pinned commit and fails until a person has read again what a change
moved. Others build and publish that family and test the editor, and `sources` has never run. **CI gates nothing**:
the ruleset that would require its checks is disabled, and during genesis nothing it runs promotes anything. Building
it found that a new Rust compiler failed fourteen of the reference's tests, and the toolchain is now pinned. The
prover's third unsound case is the second thing it found (§7.9). **Not met:** the module, with seven named properties;
gates for mechanism code, profiles and seatings; the gate-evidence key, an amendment to ADR-0025 in the bootstrap set;
any of the eight dependent entries; and four open questions, among them whether GitHub is a trust root and whether a
CI runner is a principal.

### 7.15 Lifecycle security at its boundaries (Proposed)

**ADR-0070 proposes that every boundary declares seven things**: its sides, what crosses, the instant it is checked,
how long its claim may be false, what happens when the check cannot run, its adversary, and its owner. **A boundary
with no instant is not a control; it is a finding.** It keeps the register's fourteen boundaries and adds fifteen numbered ones, B15 to B29, and three temporal ones, among them the replicas, the operator, the build host's internet, the assistant's reach into the corpus,
the custodian's merge, the CI checker's verdict and the drafting session's provider; seven have no instant today. It
gives every production artifact a build-side check, a check at promotion (B1), run checks and a declared end, and asks for a
hermetic build, signed bytes, a bill of materials the gate projects, and code rebuilt by a second builder from the
same pinned toolchain. It names **the tandem developer**, the custodian's term: the human and the assistant, in which
**the assistant is a havoc drafter**, `Mediated` and outside the trusted base, and never votes, and the custodian is
at the gate. CI gates fail closed and run the base's copy of their checker, so a change cannot grade itself. A
promotion advances ring by ring, and silence is not a pass. Revocation on an advisory does not wait for a quorum. Run
reaches Build only as a deny, as evidence, or as labelled ingress that may be removed with the request still
permitted. And a finding closes only when a check that would have caught it exists.

**Its review was adversarial and not independent.** The record was revised once (R1) on a review by a fresh session of
the same model, which it calls independence of context and not of lineage. It records nine findings. One is that the
ratchet passes a checker that crashes, since it ignores the exit status (F6). One is against the reference (F1); **its
disclosure under `SECURITY.md` is the custodian's decision, not yet taken**, so this document does not describe it. It
proposes ten trusted-base rows, T-0070-1 to T-0070-10, of which, by its own count, three fail ADR-0045 §2's rule for
being a row (G12 item 115 said two), and six assumptions of use beside §13's. The custodian decided its scope and none
of its content. Nothing in it is modelled, checked or built, and its dependent entries, among them a criterion for
assisted drafting in ADR-0029, are listed and not drafted.

---

## 8. Deployment variation

### 8.1 Degeneracy, not a ladder

Three demotion proposals arrived within 48 hours on three parameters: Persona provenance, event-log legibility, and
Observer scoping. They were not comparable, and two reversed accepted records. The ladder was only ever true on one
axis. ADR-0023 replaces it:

- **Degeneracy.** D is a degenerate form of archetype A if D is obtained by driving named parameters to limiting
  values. *Degenerate* is the formal register; *reduced* is the operational one.
- **Effect is premise loss, not weakening.** Theorems are present or absent.
- **The archetype is the unique maximum** of the parameter lattice: a reference point, not a shippable
  configuration.
- **Admission test.** A variation is a rung only if it is reachable from A by parameter limit. If it has a capability
  A lacks, **A is incomplete**, and the rejection is a finding about the archetype.
- **Rungs are per-axis.** A deployment is a tuple; unqualified "rung demotion" is barred.
- **Admission also checks type changes.** Reachability by parameter limit is necessary, not sufficient. A variation
  that moves a participant's *type* — anchor key-holders becoming principals under a degenerate custody rung, for
  instance — can void **no theorem at all** while moving what the theorems are about. Premise loss does not see
  that, so the type change is declared and checked at the same gate.
- **Every degeneracy carries a declaration record** with a fixed schema: **kind**, parameter, archetype value,
  deployed value, premises falsified, theorems voided, **type changes**, optional mitigation, and a composition note
  above one parameter.
- **Kind** is one of two. A **mechanism degeneracy** changes a value inside the verified object and reopens the
  proofs that quantify over it, shipping as a mechanism release. A **declaration degeneracy** changes something
  outside it and reopens nothing. That field is what makes "a promotion degeneracy is a mechanism release, an anchor
  degeneracy is a declaration" checkable rather than asserted.
- **Composition is owned here, and the note names the delta.** Two parameter limits may jointly falsify a premise
  neither falsifies alone, so a declaration above one parameter lists every theorem whose premises are jointly
  falsified but individually discharged. An empty delta is a claim, stated as one. A missing note is not an empty
  delta, and the declaration fails at the gate.

**Nobody ships the archetype.** The TLA+ properties are proved and checked of an unshipped configuration. The article
must say so, with ISO 26262's safety element out of context (SEooC) as the precedent.

### 8.2 What the lattice has learned since

- **Axes named so far:** Persona provenance, event-log legibility, Observer scoping (now with its archetype fixed:
  per cell plus correlator, the shared group being D-0038-1), effect-stream role, arguably HITL/HOTL/HOOTL posture,
  approver fault tolerance, anchor recoverability, **floor verification** (ADR-0030), **confinement rung**
  (ADR-0034), **lineage strength** (ADR-0035), **Observer coupling** (ADR-0039), **emission retention**
  (ADR-0037), and now **the trusted base itself** as a coordinate beside theorems held (ADR-0045). The set
  is not enumerated, and finiteness of
  each chain is unproven. The 09.26 accounting found the word *rung* carrying four orderings, two of them numbered
  in opposite directions: provenance rungs ascend with weakness and confinement rungs with strength. Always qualify.
- **Two kinds of degeneracy, and type changes**, are now schema fields rather than observations (§8.1).
- **Composition** is owned by ADR-0023 and discharged through the composition note (§8.1).
- **Three obligations are deferred to a record of their own:** archetype versioning (conformance binds to an
  archetype version and a rung tuple, and published versions freeze), the dominance rule (the archetype moves on a
  paired axis only to Pareto-dominating values), and non-increasing TCB across archetype versions. They govern how
  the archetype *evolves*, which is a different subject from how a deployment varies from it.
- **The gap that leaves.** Clause 4 can force the archetype to grow whenever a variation fails admission, and until
  that record exists **nothing bounds how it grows.** This is named rather than papered over.

Declared records so far: **D-0024-1** (k-of-n grant seats) and **D-0024-2** (single signer) on approver fault
tolerance; **A-0025**, **D-0025-1**, and **D-0025-2** on anchor recoverability; **A-0030** and **D-0030-1** (a Rego
floor, tested rather than proven) on floor verification; **D-0034-1** to **D-0034-4** on confinement (rung 2, rung 1,
a native tool, rung 0); **D-0037-1** and **D-0037-2** (no Observer in a cell; no raw emission retained); **D-0038-1**
and **D-0038-2** (the shared group only; no correlator); **D-0039-1** (Run uncoupled); **D-0042-1** (effects counted
and recorded as reports only, the reference before 09.29); **D-0044-1** (bundle signing off, the reference before
10.01); **D-0045-1** (no trusted-base declaration at all: the bottom of every axis); **D-0030-2** (routing verdicts
unchecked: every gate run before 10.01, and any run without the checker); **D-0034-5** and **D-0034-6** (a native Run
tool, behind a filter or not); **D-0047-1** (no labels: every item delivered clear and unlabelled, the reference
before 10.05); **D-0048-1** (no tool list); **D-0050-1** (the socket: operator requests unsigned, from whoever reaches
it, the reference before 10.05 and still its path for a first seating), **D-0050-2** (peers behind one identity
provider) and **D-0050-3** (two operators in a domain); **D-0052-1** (X1, the reference before 10.05); and, in
Proposed records, **D-0035-1** (a lineage that can only be declared), **D-0036-1** (a profile with a reachable
interpreter), **D-0054-1** (lineage alternation on a workflow's clear edges declared, not enforced, which every
deployment declares while ADR-0035 is Proposed) and **D-0054-2** (coverage at a workflow's edge waived); **D-0051-1**
(no correlation computed, the reference today) and **D-0051-2** (one correlator in a domain); **D-0080-1** to
**D-0080-3** (no plants, no canonicalizer, an Observer that reads the topic itself), of which the reference is the
first and the third; **D-0081-1** to **D-0081-3** (one cell Observer, any one live Observer enough, two lineages),
each of which is the archetype as it stands; and others in ADR-0056 to ADR-0058, the overlay, ADR-0069, the archive
records, ADR-0084 and ADR-0086, which each record lists. None of these is a deployment declaration; they are
record-level entries, and the 09.26 accounting notes that no record yet says how the two differ. **The five Observer
and retention entries void no safety theorem**, because the Observer is deny-only, and state their losses in prose: a
detection claim, an audit, a bound on unread emissions. ADR-0023 §6's schema has no field for that, and a *properties
lost* field is proposed (G5 item 40). D-0024-1 is now reachable: `quorum` takes a threshold, and R9 keeps that
threshold at two or more so the k-of-n rung cannot collapse into the single-signer one. Fixing it was the archetype
extension the admission test demanded, which is the test working as designed.

### 8.3 Reversals in effect

- **ADR-0008's shared Observer scoping** (§5.1). **Superseded by ADR-0038** on 2026.09.29; the colocation rule is
  carried forward.
- **ADR-0017's ordering-primacy clause.** Provenance as *the* deployment axis cannot survive per-axis rungs. The
  admission clause stands. The superseding record is still unwritten.
- **ADR-0018's Reader scope correction**, reversed by ADR-0037 §3 (§2.8): of its three bullets the first is reversed,
  the second has nothing left to apply to, and the third, that the Reader's output only denies, survives. The record is
  not superseded.

All three reversals happened during genesis by the author alone. That is why the superseding records carry C3 and
will need independent confirmation (§9).

---

## 9. Genesis: the corpus governs itself

TOPAK claims its governance is recursive: Build is a system with its own TOPAK. ADR-0029 applies that claim to the
design process.

**The current process is genesis, not a degeneracy.** Before the anchor exists there is no archetype custody to
degenerate from. Genesis custody is declared: Scott, sole custodian, (1, 0). Everything ratified in genesis is
trusted by declaration and becomes part of the genesis TCB.

**Ratification is unilateral, and the risky part is tracked as debt.**
- The custodian may ratify any record with decision text. A record without decision text cannot be ratified.
- A ratified record is marked **confirmation-required** if it carries a proof obligation over privileged paths (C1),
  an exhaustiveness or confinement claim (C2), a reversal in effect of an accepted record (C3), or resolves a debt
  owed by one (C4).
- **The bootstrap set (ADR-0024 to 0027) cannot be confirmation-required.** Confirmation runs under those rules, and
  confirming them under themselves would be circular. The marker is all the circularity forecloses: since A2 the
  set is reviewed at bootstrap with everything else (below), before the rules it defines take effect.
- Until confirmed, a publication citing a confirmation-required guarantee says "author-ratified."
- **A record may be ratified provisional** (ADR-0029 A4, Batch 34): in force, subject to redesign, for a record that
  did not meet its own ratification condition. It says what it lacked, it is confirmation-required whatever its
  content, and it stops being provisional when the debt is built and seen at the reference and a reader who is not
  the drafter has reviewed it. The status exists because the alternative on the day was to leave the reference
  following two records that were not in force, and not following one that was.
- **A provisional record's amendments may land in the bootstrap set**, and three do: ADR-0024 A3, ADR-0025 A3 and
  ADR-0026 A2. They cannot be confirmation-required, for the reason the set cannot. They are covered by the genesis
  attestation, **which must name them as provisional**, so that what a bootstrap reviewer attests to includes the
  fact that part of the rules it runs under is expected to change.

**Where ratification stands (2026.12.16).** Forty-nine records are Accepted (genesis); one, ADR-0008, is superseded;
**thirty-four are Proposed**, and ADR-0022 §6 with them. Twenty-seven were Proposed at G12: ADR-0035 and ADR-0036,
blocked on evidence and on a review; ADR-0051, the correlator's folds; ADR-0054 and ADR-0055, the workflow records;
and ADR-0056 to ADR-0077, which are user scope (§2.12), the specification graph and its declaration (§7.13), the
command-chain overlay (§17), the Build-Run pipeline (§7.14), lifecycle security (§7.15), the archive and user
documentation (§4.5), and the move of the TLA+ checks into the tla-kit image (§7.12). Nine were drafted since:
ADR-0078 and ADR-0079, ratified in Batch 42 (§9.1), and seven that stay Proposed, planted records and two Observers
(§5.6), the editor and the console (§2.13) and the norm records (§5.7). The confirmation-required set is still
**twenty-nine**: ADR-0005 (C4), ADR-0006 and ADR-0009 (C1, C4 via ADR-0013), ADR-0013 (C1, C4), ADR-0015 (C2),
ADR-0021 (C4), ADR-0023 (C3), ADR-0028 (C1), ADR-0030 (C1), ADR-0031 (C1, and C2 for A1 only), ADR-0034 (C2, C4),
ADR-0037 (C3, C4), ADR-0038 (C3, C4), ADR-0039 (C4), ADR-0040 (C3, C4), ADR-0041 (C1, C4), ADR-0042 (C4, and C2 for
§6), ADR-0043 (C4), ADR-0044 (C1), ADR-0045 (C2, C4, with C2 on A3), ADR-0046 (C2, C4, with C2 on A2), ADR-0047 (C4,
and C2 for §3), ADR-0048 (C4, C3), ADR-0049 (C4, and C2 for §5), **ADR-0053 (C4, for `refines(Seats)` only)**, the two
provisional records, ADR-0050 and ADR-0052 (C1, C3, C4), and two records marked for particular amendments only:
ADR-0003 A2 (C1) and ADR-0029 A2 and A4 (C3). ADR-0046 A3 is C4 inside a record already marked. **Four batches since
G12**, none changing a rule of the archetype: two measurements of the reference, with finding 9 of §15 closed by the
custodian (40); two more, and ADR-0037's Reader-facts step recorded as met (41); the findings ledger and how a
disposition is made, with a line in every checkpoint's debt ledger (42); and the reference as G13 measures it (43).
The custodian attached no criterion in any of them. The two drafted entries on the prover's third case were put to the
custodian with Batch 43 and deferred. **Twenty-eight amendments are pending** (§0). One record is ratified in part:
ADR-0022 §1–§5, §7 and §8, with **§6 not**, since ADR-0034 discharges its obligation for Build as a specification and
not as a mechanism. Accepted records carry **debts on their face**, ADR-0030's, ADR-0033's refinement chain,
ADR-0034's, ADR-0045's and the two provisional records', which is ADR-0029 §2 working as written. **One marking has no
criterion:** ADR-0035 R2 is confirmation-required by custodian instruction, because its measurement rule is a novel
construction to be reviewed against practice. **One kind of debt has grown past counting by hand**: nearly everything
ratified since G9 was drafted by the assistant, and everything drafted since G11 (§0). ADR-0029 has no criterion for
that either, and G13 carries it (item 66).

**Bootstrap trigger.** The anchor *may* bootstrap once a drafted TLA+ bootstrap specification exists: five modules
(`Genesis`, `Anchor`, `RulesFloor`, `Promotion`, `BreakGlass`), five invariants, and a mutation for each that must
fail. `RulesFloorNV` is a precursor, not a substitute. **Two of the five are drafted, checked and, since
2026.10.02, proved** — `Anchor` (`FloorPreserved`, for every floor subset and epoch bound) and `BreakGlass`
(`BreakGlassNeverChangesAuthority`, with R7 in force), and both are proved in Lean too, of their re-encodings
(§7.11). `BreakGlass` models X1, and has a successor for the seating,
`BreakGlass_A1`, whose proof does not assume R7: with the `emergency` kind's alphabet as decided R7 refuses nothing,
and it refuses the activation if a later change gives the kind an authority act; `GenesisSatisfiesFloor`'s shape is a lemma in both, proved of
the floor's definition and not of genesis contents, which are unwritten. `Genesis` waits on the genesis rules
contents; `RulesFloor` and `Promotion` wait on modeling decisions about epochs, the vote triple, and veto seats.
`Promotion` also owes a model of deciding before committing, which the reference had to implement (§4.1).

**The trigger has a second condition** (ADR-0029 A2, ratified 2026.09.25): an **independent review of the entire
corpus** — every record including the bootstrap set, the floors and schema, the specification set and its results,
the reference trees, and the derived documents, at one named manifest digest — by at least one reviewer who is not
the author, with every finding dispositioned: applied, declined with reasons, or carried as named debt. The
specification makes bootstrap possible; the review makes it permitted.

**The trigger is permission, not obligation.** Meeting it starts nothing: bootstrap happens when the custodian
declares it **and** the trigger is met. A forcing function was considered and declined by name. Drafting the
remaining modules commits to nothing, and TLC checking is recommended rather than required — the ceremony accepts a
specification digest marked drafted-only.

**Ceremony.** Seat key-holders under a declared custody record, and, since ADR-0029 A3 (provisional), seat the first
operators by issuance, at least three in each domain at the archetype: until an operator is seated nothing can be
regranted, and a promotion needs Build leases. **Establish floor fitness** (A4): the bootstrap reviewer says the
policy floor is fit, in the review attestation, and with that the floor is ratified (§3.1). Assemble the **genesis
bundle**: the corpus manifest,
including the confirmation-required set; the specification digest, marked checked or drafted-only; the review
attestation — reviewers, manifest digest, scope, findings disposition (A2); the genesis rules; and, now that ADR-0045
is in force, the trusted-base declaration beside the custody record, since the five bootstrap modules rest on its
rung-0 rows and the ceremony's reviewers read them as such (§7.9). Every key-holder signs its digest. That is issuance epoch 0. **The genesis bundle is the only artifact never
promoted.**

**After bootstrap,** each confirmation-required record goes through a confirmation promotion under ADR-0024 with author
recusal. Confirmed records lose the marker; rejected ones need a superseding record. Genesis records without the
marker get no confirmation promotion; their review happened at the gate, under A2.

**No forcing function.** Genesis may last indefinitely. In its place, every checkpoint carries a debt ledger (G1 §8).
The debt is visible, not bounded. Since Batch 42 that ledger also counts the findings nobody has decided (ADR-0029 A5;
§9.1).

**Headcount.** ADR-0029 puts an archetype bootstrap at no fewer than five humans, and the derivation is now
recorded: three anchor key-holders (A-0025), two counted grant seats (R2), and disjointness between them (R5). If
the author holds a seat, recusal raises the roster to three and the figure to six. The four-human figure that
appeared in the 09.15 non-vacuity run is a property of that *model*, not a headcount — it declares custody (1, 0)
for the anchor, which is not archetype custody. **A solo bootstrap is not a bootstrap**, and custody today is
(1, 0).

**What the cleanup taught.** The freeze, recovery, fold, normalization, and G1 treated the corpus the way the pattern
treats artifacts: records identified by digest, changes recorded as typed history, and nothing applied that was not
ratified. Every pass found something the previous pass had missed, including this one. That was the practical form of
ADR-0029's weakest point — **the bootstrap set gets no independent review, ever** — until A2 reversed it: the set
is reviewed at bootstrap with the rest of the corpus, and until that gate the author's passes remain the only
reviews it has had.

**What the reference taught.** Building the admit path did to the records what the cleanup did to the corpus: it
found what reading had missed. Eleven findings, three of which only running code could produce, changed five
records inside two days (§15). The lesson is the same one at a different layer: **a record that nothing executes
is checked only by the person who wrote it.**

### 9.1 Findings are kept, and decided one by one

Reviews of this corpus are dated files, and a dated file does not change. By late 2026 some forty of them held
findings, and nothing kept current said which still stood. **ADR-0078 (ratified 2026.12.14, Batch 42) keeps every
finding in one living ledger, and ADR-0079 (the same batch) says how the custodian decides one.** Both are in force.
Both are about this repository's own governance, so a deployment neither adopts nor declares them. A finding here is a
statement about the corpus, and not an Observer's finding about a principal (§5.1).

- **A finding stated in a frozen file gets a row**, under a number that is never reused, and so does one made with no
  document. What a living file says of itself, a record's open obligations for one, is not copied: the ledger holds what
  has been found, not everything that is owed.
- **A row has three parts, each with its own writer.** What was found never changes. How it stands is graded by anyone,
  at a commit the row names, and the grade says nothing about a later commit. **What is done about it is the
  custodian's alone**, in the three ways ADR-0029 A2 gives: **applied**, **declined** with a reason, or **carried** as
  debt that the row names. "Appears addressed" is a grade and not a decision.
- **The ledger changes no record.** A finding against a record is answered by that record's own typed History row.
- **A disposition is made at a presentation.** One program renders the chosen rows from the ledger at a commit, every
  cell in full and in the same bytes each time; the custodian fills a sheet; the program checks each decision, writes
  it, and keeps the whole pass in the tree. The custodian commits and signs the pass. The program decides nothing, and
  cannot tell whose hand filled the sheet.
- **The assistant chooses what is shown, and the record says what that is**: a model deciding what a person sees. Its
  words are kept out of every row, anything it adds stands under its name, and every presentation states what the
  selection left out, with each serious row by number. The choosing is bounded and not removed.
- **Every checkpoint measures the ledger** and states how many rows are carried and how many have no decision.

**At G13 the ledger has 1,047 rows**: 87 applied, 25 declined, 168 carried, and **767 with no decision**. Twenty-five
rows graded High or Medium-High are neither applied nor declined. Most grades were made at a commit from before G12.

**This is not a review.** Every row so far is dispositioned, or left, by the author, so ADR-0078 says that completing
the ledger would not complete the review the bootstrap gate asks for. Both records carry residuals: findings in later
documents that state them only in prose have no rows, nobody has rendered a presentation on another machine to the same
bytes, and no reader but the drafter has read either record.

---

## 10. Boundaries and assumptions

The **boundary register** lists fourteen boundaries, each with its cadence, its instant, its interval of untruth, and
its behavior when unavailable.

- **B8, Persona evolution, is the most critical:** an uncontrolled outer cadence with no instant. Apple Private Cloud
  Compute is a shipped counterexample showing it can be controlled.
- **A break-glass grant ends with its round.** Revision 13 said grants had no TTL expiry, which broke the
  monotonicity claim, and that a TTL was drafted as R8. R8 is withdrawn: it needed trusted time. The grant is now one
  lease of an emergency seating, bounded as every lease is, by the round bound and a `ttl` on the local clock, whose
  failure subtracts (§3.3; provisional).
- **`Contained` has no members**, and will not until ADR-0035 is in force and a guest passes P3–P5 under an
  attested profile (§2.3, §2.6, §2.7).
- **Detection fails open against a colluding Observer**, and against nothing else that ADR-0039 can see (§5.4). Planted
  records and a second Observer (§5.6) would narrow that, are Proposed, and do not claim to close it. The
  residual-risk statement carries it, since its first edition of 2026.10.03; the latest is
  `derived/topak-residual-risk-statement-2026.11.11.md`.

**The clock model is stated** (ADR-0032), and it is small because of its first clause: **clocks buy liveness, never
safety.** Epoch fencing carries safety without reading a clock, so an expired lease its holder still believes in is
not a containment violation. From there:
- **Intervals are trusted by failure direction.** One whose failure subtracts authority — lease expiry, passive
  e-stop, a vote timeout — may use a local monotonic clock with a margin that errs early. One whose failure adds or
  preserves authority — Persona expiry, and a break-glass TTL had there been one — needs trusted time from outside
  the principal.
  **Persona expiry now has a bound and not a clock**: ADR-0031 A2 caps the lease's `ttl` at `T_persona`, which the
  mechanism can refuse at grant; expiry itself still runs on the local clock, so a clock slow beyond the margin
  extends the re-attestation interval past the bound. ADR-0045 finding 2 names it, and the honest reading is that A2
  bounds the declared value and the interval it bounds is `T_persona` plus drift, until a time source is a row.
- **No safety decision reads a clock a principal supplies.** A timestamp in a payload is content, not a fact.
- **The timing property is a budget, `W + L + D < T_irrev`**, declared per effect class. The three terms are of
  three kinds: `W` is guaranteed by the mechanism, `L` is an emergent property of the Observer and is unmeasured, and
  `D` is an organizational commitment. The ordering `W < L < D` that earlier revisions quoted is a description of
  magnitudes, not a safety property. Where no budget fits — an effect irreversible on emission — the answer is not a
  faster clock: **the effect must not be expressible in the alphabet at all.**

**The register's assessment,** in brief. Strong: the unavailability column, cadence as a first-class axis, the CALM
result, and reading the register by its holes. Weak: no per-boundary adversary, no owner column, fail-closed
uniformity presented as costless, SLSA re-derived without citation. Uncomfortable: Knight and Leveson's evidence that
independence is empirically weak, and no timing budget for what is effectively a real-time safety architecture —
which ADR-0032 has since given a form, `W + L + D < T_irrev`, with `L` still unmeasured.

**Highest-leverage fix:** put **assumptions of use at the front**, framed as a safety element out of context. That
converts the largest weaknesses from omissions into declared conformance.

---

## 11. External alignment

### 11.1 Moon & Varshney (arXiv:2605.09045v2)

**Concordant:** havoc semantics; the containment and oracle split; ADR-0007 matching their boundary-enforceable
property class.

**Extended:** ADR-0010's floor plus refinement, since the paper never addresses policy change cadence; ADR-0015's
mechanism claim for effect exclusivity; the rules floor, which carries the same move to authority.

**Exposed:**
1. Their failure result is in §4.6 and Appendix B, not §4.2. Citations are corrected or queued for correction.
2. **Three gates are insufficient by their own published result.** A fourth, floor fitness, is required. It has an
   owner and a time since Batch 34 and no test (§3.1).
3. The sandbox gap, which can be restated in the paper's deployment-stack vocabulary.
4. Theorem versus corollary alignment in the `Contained`/`Mediated` split.
5. Their Figure 1 covers Run only. Build's substrate rests on trusting-trust and supply-chain (SLSA) concerns, so
   either a second diagram or an explicit acknowledgment is needed.
6. **Their defining artifact, a machine-checked refinement from specification to running code, is absent here, and
   is now a named row** (ADR-0045 T-0045-28) and a debt with an owner. The first stage of a chain exists since
   2026.09.30: every behaviour the reference's tests exercise is replayed through an operational model of its state
   machine (§15). It is a mechanized link, not a refinement, and the guarantee delivered is still *Empirical* in the
   paper's own ordering. The proofs of the modules (ADR-0046) do not change this: they are of the specification,
   and they make the refinement's target precise and do nothing else for it. Since 2026.10.06 there is code-level
   evidence beside the trace replay: two functions of the reference transcribed and proved in Lean, and two models of
   `apply` proved in Lean and replayed against the recorded traces (§7.11). It is evidence toward the row and not a
   refinement of the running code either, and it has been stale since G11.
7. **Their trusted list is shorter than ours and names the Dafny verifier**, which discharges every obligation through
   Z3 and emits no certificate. ADR-0045 §2 applied to the corpus's own gate refused cvc5 for exactly that reason, and
   ADR-0030 A1 put a proof checker behind it (§3.1), so a Dafny or Verus chain would not remove T-0045-28 here; it
   would replace it with a trust-root row for the verifier, which the paper accepts and this corpus would have to say.
   The chain shape the corpus has already accepted is ADR-0030 §3's: a Rust engine differentially tested against a
   Lean model whose theorems a small kernel checks. **The corpus now has a verifier in that position too.** The TLA+
   Proof System proves the modules' invariants through Z3, Zenon and a temporal-logic backend. ADR-0046 made it a
   trust-root row, T-0045-31, which is what this item said the paper accepts and the corpus would have to say; the
   corpus has said it. **And the row now has a certified configuration** (ADR-0046 A1): asking the Isabelle backend
   turned out to check Zenon's proofs and nothing an SMT solver discharges (E2), so cvc5 stands in for Z3 behind the
   wrapper the floor's gate already used, and an SMT obligation counts only with a proof the `ethos` checker accepted.
   Thirty-six of thirty-nine proof modules certify that way. The prover's translation of an obligation into a query,
   its own normalization and the temporal backend stay trusted, **and the translation is now known to be unsound in
   three ways** (§7.9): a certified proof is checked against a query that can say something other than the obligation,
   and one certified proof here did rest on that. **The chain shape ADR-0030 §3 accepted now has a first instance**: a
   Lean model whose theorems a small kernel checks, of two functions and of two models of `apply` (ADR-0053; §7.11).
   The kernel is a trust-root row of its own, T-0045-37.

The co-author's name is spelled **Varshney**. Check any draft outside the Project before publishing.

### 11.2 NIST AI Risk Management Framework (AI RMF) Playbook

Two artifacts map TOPAK to the Playbook: the delta inventory, first written 2026.09.12 with a tally that was wrong and
written again 2026.10.03, and the feature list, whose latest edition is of 2026.11.11. Both are derived documents and
predate this revision's checkpoint.

What the records changed against the 09.15 tally:
- **MANAGE 3.2** should move from gap toward met, on the Persona series.
- **GOVERN 3.2** strengthens on ADR-0024 and the evictability test.
- **GOVERN 1.3 and MAP 1.5** convert, since ADR-0023 resolves the axis question.
- **MANAGE 2.4** is resolved by mechanism: legibility, non-erasable stop attribution, and the forensic floor.
- **MANAGE 1.4** has its residual-risk statement since 2026.10.03, headed by anchor capture and carrying collusion.
- **MAP 2.3 is closed** by ADR-0046 (Batch 25): TLC checks the mutations and witnesses, the prover proves the
  invariants, and the corpus says which claim rests on which.
- **Still gaps:** MAP 3.4 (operator proficiency; an operator is now a principal, which says who acted and nothing
  about skill), MEASURE 2.13 (floor fitness: owned, untested), MEASURE 3.2 (`L`, now with a mechanism-enforced count
  beside it), MANAGE 3.1 (monoculture, now a per-cell pair).

### 11.3 TLA+ practice

- **`Voting` is a mandatory abstraction layer** between `Consensus` and `Paxos`.
- **`ENABLED Deny(a)` is a checkable invariant** for consensus-for-grants and local-for-denials.
- **HITL, HOTL, and HOOTL are `ENABLED` predicates.**
- **The timing budget is only partly expressible** in standard TLA+, and ADR-0032 no longer asks it to be: `L` is
  measured, not proven.
- **The floor now has a non-vacuity gate; TLA+ invariants still do not.** Cedar decides "not always-allows" per
  action (§2.2). For TLA+ the gate is still a convention: every property ships with reachability witnesses that
  must be violated, as `RulesFloorNV`, `NonComposition`, `FloorComposition` and `Lease` all now do.
- **A model can be too coarse to see a finding.** `Lease.tla` modeled one global epoch, so it could not tell
  revoking one principal from revoking all — and the cost of that difference is finding 5. The fix was a witness
  that the distinction is reachable, which is the non-vacuity convention applied to the model's own vocabulary.
- **`Voting` sits under a message-level `Paxos` at the reference**, as the first bullet requires; the reference's
  simulation checks `Voting`'s invariants on every durable vote. **The message level is now a module too**, `Paxos.tla`,
  written from the replica's code and replayed against its simulation (§15). `Voting` is not: no refinement between the
  two is claimed, and the layer this section calls mandatory is the one still missing.
- **A model that omits a path cannot check a rule about it.** `Confinement.tla` checked no-silent-downgrade at grant
  and had no renewal step, so the renewal path that lowered the rung was invisible to it for three days. The fix was
  to model the path and add the mutation that uses it (`M_RENEWLOW`).
- **Evidence in a model must be what the record says is measured.** The first `Confinement.tla` read the running
  image as the measurement, which would have let re-attestation catch a guest altered after launch, and no rung's
  measurement does that. Corrected without changing a result, and the correction produced a finding of its own.
- **A property check can refute a record faster than a review.** ADR-0035 §2's monotonicity claim fell to a
  2,000-trial random check in the rehearsal on the day the record was written; the revision that leaned on the claim
  was written before anyone read the check (§16).
- **A bound can be true only in one of its two forms.** `seq − mark ≤ K` reads like the ADR's prose and admits a
  `K+1` backlog; TLC found it, and the record now says `< K` and why (§5.4).
- **TLC does not short-circuit a disjunction.** `round = 0 \/ mark[round] ≥ …` evaluates `mark[0]`; the guard has to
  be an `IF`. And an unbounded set of records as a variable is an unbounded state space; `Seats.tla` ran for ten
  minutes before its `acted` set was reduced to the pairs the properties read.
- **Three tests failing on one line is a rule refusing its own precondition.** R3 as first written forbade every
  uncovered `RunEmit` (the provisional name, since retired for `Report`), the heartbeat included; the entry needed
  the seat kind in its condition.
- **A model's mutation can be the code's current behaviour.** `M_SEAT`, `M_ROUNDS` and now `M_EMITSEQ` are what the
  reference did, what the record's first draft said, and what the reference did again; each check was written so
  that the failing case names the thing it replaced.
- **The per-property modules are not a specification of the mechanism.** The first fourteen modules each check one
  property over its own small abstraction; nothing a refinement could be *to* existed until `Mechanism.tla`, an
  operational model of `State::apply` written as a function from a projected state and an entry to the next state and
  the result. Trace validation then replays what the code did through that function (§15). The discriminators stay as
  what each test restates; the model is what the test's behaviour is checked against.
- **TLC's equality is typed.** It refuses `1 = "none"` rather than answering false, so a sentinel for an absent
  value cannot share a field with a number. Both failures on the way to the first validating run were this, and
  both were fixed by testing absence through domain membership and a boolean.
- **A model written from the code by the same hand agrees with the code.** Twenty-one traces matching on the first
  honest run is what that predicts, and is not evidence the code is right. What the harness buys is drift: a change
  to `apply` the model does not share fails at the exact step.
- **The invariants were provable, and cheap.** No module stated liveness until 2026.10.07, and each property is a
  flag set at the action that would violate it or a set the property quantifies over, so the inductive step is the
  guard a mutation removes. The "Breaks under" column was in effect a list of which guard each proof would rest on.
  One invariant, `ContainedMeansConfined`, had to be invented: six clauses binding a lease to the guest generation it
  was granted against (`spec/proof-method.md`).
- **A proof is a second derivation of what a mutation breaks.** Each theorem takes the absence of the mutations that
  break it as a hypothesis, written apart from the binding table; the two disagreed in five places, and TLC rows
  run afterwards agreed with the proofs every time.
- **The prover sees what no model run reaches.** `NonComposition`'s NC1 needs that only admitted effects are
  recorded as via break-glass; the specification never reaches a state without it, so no TLC run could find the
  missing clause.
- **An unnamed `ASSUME` is a fact to TLC and nothing to the prover.** The non-vacuity facts the modules stated that
  way are now lemmas proved from the definitions, with witness records.
- **Some constants that look like premises are not.** The unread bounds hold for every `K` and `R`; `K < R` is what
  lets the bound refuse at all, which is non-vacuity, and stays TLC's. A counterexample's state count is not
  reproducible with every worker searching; its outcome is.
- **A successor module can move its proof.** `Confinement_A1.tla` changes one definition, `Evidence` at rung 0, and the
  proof of its predecessor failed one obligation of 502 against it: the step that expanded `Evidence` had split on
  rung 1 alone. Moving rung 0 into the case the low-rung invariant covers was the whole repair.
- **Trace validation can check the abstract module too.** `ConfinementRefinement.tla` reads every state the operational
  model replays against `Confinement_A1`'s invariants, with the declared rung per seat. It is still a check on tested
  paths and not a refinement, and it cannot check `ContainedMeansConfined`, which is about the image the host ran.
- **Absence is tested on the printed form.** `Mechanism.tla`'s sentinel test refused an integer once a trace first read
  a promoted candidate's index; `ToString(x) = ToString("none")` works for every value.
- **State the property over what it is about, not over the bookkeeping.** `Labels.tla` carries tainted and secret
  bytes as ghost state and states its floor property over them. Stated over labels alone it held, and the hole was
  invisible: a literal laundered through an inside tool, found only because the ghost bytes moved where the labels
  did not (§2.10).
- **A proof is certified or its results file says why not.** A certified run accounts for every obligation by the
  route that discharged it: the prover's own normalization, an SMT proof a checker accepted, a Zenon proof Isabelle
  checked, or a temporal step no checker confirms. Three modules do not certify, and say so.
- **A proof can need an invariant no property names.** `Labels`' needed that only an item that exists is in the
  guest; `Emergency`'s needed that every lease's holder is a person, not only the emergency seat's.
- **A successor can drop an assumption.** `BreakGlass_proof` assumes R7 is in force; `BreakGlass_A1_proof` does not,
  because under the seating R7 has nothing to refuse, and needs it only as a hypothesis under one mutation.
- **After a trace matches, break the model.** Six edits to `Mechanism.tla`, each removing one thing it models, were
  each caught. The first attempt at one of them matched every trace, which is how a missing test was found: no
  traced test reached the refusal the edit removed.
- **A trace run can find what no proof would.** A lease just granted could be ended as expired, by a race between
  applying a grant and recording when it was seen. The clock is outside every module, so no property spoke to it. It
  was found because a test failed one run in three while traces were being recorded.
- **A prover can prove `FALSE` and certify it.** The checker accepts a proof of the query, and the query is the
  prover's translation of the obligation, which in three known cases says something else (§7.9). A module that does
  nothing but prove a false statement is the test that shows a defect, and each case has one.
- **`#print axioms` can be deceived, and a replay cannot, so far.** A declaration added with the kernel check off
  reported no axioms; `leanchecker --fresh` refused it. Every Lean results file carries the replay for that reason.
- **A model written from a reading of the code can be wrong and still proved.** The model of `apply` left out the end
  of a lease after `Submit` and `Vote`; ending a lease breaks no safety invariant, so every proof held, and the first
  replay against the traces failed 25 of 58. Run a model against what the code did, not only against what it says.
- **An invariant cannot see an encoding that is too lax or too strict, and a state-graph comparison can.** A `Grant`
  that drops a check keeps both of `Seats`' invariants in TLA+ and in Lean, and adds 3,552 edges. A `Seal` that never
  fires makes every invariant easier to prove, and removes 64 steps.
- **A mutation can pass every safety check and every witness.** `M_HBLIVE` does, and only a leads-to property,
  `GrantStallEnds`, catches it (§5.5). Several run scripts also pass `-deadlock`, which turns TLC's deadlock check
  off; an audit lists every one, and it calls each terminal state it finds an end at a bound and none a stray
  deadlock. One of them was a fault all the same (below).
- **A remainder with no bound is checked under a stated cap.** Without write-once attributes a route can be decided,
  voided and decided again for ever, and one run reached depth 665 in thirteen hours. A mutation that frees the
  orchestrator from the budget had reached 282 million states, with 125 million queued, after eight hours. Each is
  checked under a state constraint at the unmutated module's reach, and the constraint's own row shows it binds
  nothing the unmutated module does.
- **What TLC needs a cap for, a proof may not.** `Workflow_proof` and `Mesh_proof` prove every property with no state
  constraint, so the remainders TLC checked only under `CapLog` and `CapOnePast` hold without them. An inductive
  invariant does not care how deep the state graph goes.
- **A fixed prover is a different prover.** Under the build that fixes the first case, the defect modules no longer
  prove their false statements, and every proof module proves with the same obligation count. The first was seen in
  two runs by tla-kit and one made in its image for this corpus, with no results file kept here. The second is now
  repeated by TOPAK's own CI, under a binary the corpus does not pin. A fix is evidence for a move, and the move is a
  change of trust root (§7.12).
- **Run a proof under two builds of its prover.** The two disagreeing on one lemma is what found the third unsound case,
  after the proof had been proved, certified and scanned. Neither build was asked whether the other was wrong.
- **TLC and the prover can share a reading.** Both take the first true arm of a `CASE` whose arms overlap, which the
  language does not promise, so the model check agreed with the proof. Agreement between two tools is worth what their
  independence is worth, as with reviewers.
- **Switch off a check and it stops finding things.** A run script that passes `-deadlock` did not report a workflow
  left running with no step to take (§2.11). The audit that turned the check back on reached the state and counted it
  as an end at a bound. It was seen to be a fault only when that bound was read against ADR-0054 §9.
- **A property can fail with everybody honest.** The mutation that restores "at least one live Observer" was written to
  show a colluder at work, and broke the same three properties with two honest Observers, one of them slow (§5.6).
- **Say what a property needs from people.** `NormFoldNorms` runs every property with and without each declared norm, so
  a guarantee that rests on a watcher doing its duty is told apart from one the mechanism gives alone (§5.7).
- **Ask whether each hypothesis is needed.** For `Planting` and `DualCoupling` every mutation hypothesis was dropped in
  turn, thirty-two in all, and each time the prover failed the lemma.
- **A cached test binary can check another tree.** The drift test fixes the repository's root when it is compiled.
  Run from a second working tree with a shared build cache, it read the first tree's pin file and reported drift that
  was not there. Any test that locates the corpus at compile time has the same exposure (§15).

---

## 12. Where the argument is thin

The open list is G13. In narrative terms, the argument is weakest in twenty-seven places.

1. **The sandbox gap.** Effect exclusivity, ADR-0015's exhaustiveness, and ADR-0022 §6's confinement all rest on a
   mechanism that is now specified (ADR-0034) and built only at rung 1, where the host is trusted by construction,
   and in simulation at rung 3 (ADR-0033 A7). One guest now passes P3, the compiled occupant on a `FROM scratch`
   image, as the rung-1 launcher asserts it and on DEV rules (§2.7); every other guest's profile fails P3 on its
   face, and no host the reference runs on can attest. Until a guest runs under an attested profile that passes P3 to P5, the strongest
   claim TOPAK makes is an assertion. **This is still the single largest gap in the pattern**, and the
   record that closed its design half says so: only a mechanism can close the other.
2. **Correlated review failure.** Unanimity multiplies reviewers without making them independent. Floor fitness is
   the missing gate. It is owned now, by a bootstrap reviewer who does not exist yet, and nobody has written what
   the reviewer does.
3. **Author-only ratification, and assisted drafting as the rule.** Forty-nine records were ratified by one person,
   eleven batches in five days at the fastest. Nearly everything ratified since G9 was drafted by the assistant at the
   custodian's request, built at the reference by the same hand, modelled, proved and trace-checked by it, and settled
   by ratification; since G10 that includes three Lean packages and the review runs that found the prover's defects.
   Since G11 thirty-one records were drafted and two ratified, so the debt grows mostly in the queue; no reader but
   the drafter has read any of them, and the readings that were not the drafter's own session were models' (§0).
   Twenty-nine records carry confirmation markers and will be reviewed after bootstrap; the bootstrap set gets no
   confirmation promotion, by construction, and since ADR-0029 A2 it is instead reviewed at the bootstrap gate with
   the entire corpus. Until a reviewer is engaged, every review any record has received is the author's own, and the
   checkpoint now says so in a line of its own.
4. **Anchor capture.** The residual is real, numeric, and the first line of any residual-risk statement.
5. **The archetype is unshipped.** Every theorem is about a configuration no one deploys, which is honest only if
   the declaration records are actually written. None has been.
6. **The archetype can grow without a bound on how.** Clause 4's admission test forces extension; the record that
   would constrain the direction of that growth is deferred (§8.2).
7. **Checks are evidence, not attestation, and proofs are of the model.** The TLA+ modules, two operational models
   with trace harnesses, the floor gates and a running reference now exist, and every mutation fails as it
   should. Since 2026.10.02 most of the modules are also proved: every invariant they state holds of every
   behaviour of the module, for every constant their assumptions admit, under the hypothesis that the mutations
   which break it are absent (ADR-0046). That retires "TLC at these sizes is a discrimination test, not a proof" for
   the invariants and leaves it standing for the mutations and witnesses. It changes nothing else here: the proofs
   were written, checked and regenerated by the hand that wrote the records, the prover is trusted as written
   (T-0045-31), and **agreement among records, checks, proofs and code written by one hand is not independence**
   (ADR-0033). There are now thirty-nine proof modules and 18,015 obligations, and thirty-six of the modules are
   certified (§11.1); **sixteen of the thirty-nine are of Proposed records, or of a draft no record carries yet**, and
   most of those are of designs with no floor and no code (§5.6, §5.7, §17). Fifteen are proved in Lean too, of
   re-encodings, with the temporal step a kernel-checked induction (§7.11), which is a second derivation by the same
   hand and not a second reader; twenty-four proved modules have no encoding. The
   trace harness makes the link between modules and code mechanized for the first time, and ADR-0045 T-0045-28 says
   what it is not: a refinement.
8. **No floor is ratified.** The machinery that checks a floor is accepted; the entries are named by text in force;
   the text itself is genesis-provisional and passes the gates. Whether it is the *right* floor is floor fitness
   again (item 2). The floor in force is now stated in Lean, which is a claim under Cedar's model and not a finding
   of fitness. And the stages' files open with a comment that has been false since the reference linked them, kept
   because correcting it changes the digests three records cite; the fourth stage carries it too, and is the one the
   reference now links (item 20).
9. **The replicas are trusted.** The mechanism's consensus replicas are crash-recovery, not Byzantine (ADR-0033 §3).
   Agents stay Byzantine at every position, but a compromised replica could propose an admit no floor ever
   evaluated, and the apply-time checks stop stale admits, not forged ones. ADR-0045 makes the replica set a
   trust-root row with the forged admit as its residual and mutual authentication as a delegated mitigation, and
   declines to require BFT; the authentication is still unbuilt.
10. **The independence criterion's arithmetic is the custodian's own.** ADR-0035's bounded share was designed on
    2026.09.28 to repair a claim the rehearsal had refuted, and nobody has compared it with how training-corpus
    overlap is measured in practice. The record marks itself confirmation-required for that reason and makes the
    review a ratification condition. It also declares that a pair whose rounds read more than they train on can
    dilute the bound, and that only the behavioral test can see it.
11. **Rung 1 trusts the operator.** The only cage the corpus has designed puts the person who runs the launcher, the
    launcher script and the container runtime in the trusted base for guest integrity, by ADR-0034's own table. That
    is honest and it is not much, and the reference shows it: a launcher that reports the image it was asked for
    while running another is believed, by test. Rung 3 is the archetype because it is the first rung at which the
    host can only subtract, and nobody has built it on hardware; the reference's rung 3 is two test keys.
12. **Collusion is uncovered.** Coupling separates a present, keeping-up Observer from an absent one and cannot
    separate an honest one from a colluding one; every fact it reads is the Observer's own assertion. Lineage
    independence is the only cover, it is unbuilt in the reference, and the correlated-miss test that would measure it
    has never run (§5.4). Two Proposed records would test a watcher with planted records and judge each round by two of
    them; neither has any code, four of their bounds have no value, and a watcher that stops moving its mark is never
    charged with a miss (§5.6).
13. **The coupling numbers are placeholders.** `T_obs`, `K` and Run's `R` were chosen for order of magnitude so the
    runs had values. A scripted Observer has now been measured against them, on one host in debug builds (§5.4). That is
    evidence toward values and sets none, and a deployment that ships them unexamined is declaring them.
14. **The correlator reads everything and computes nothing yet.** It has a seat kind, a placement rule, a veto seat and
    a stated read set. Its detection function now has a draft, five named folds over facts in ADR-0051, Proposed and
    with a proved module; nothing at the reference computes one. It is the corpus's answer to the strongest
    published impossibility result, and it is still, in what runs, a noun (§5.1).
15. **The checker is trusted as written, and the gate evidence is unsigned.** Every floor change routed before
    2026.10.01 rested on a cvc5 answer nobody checked; since then a `holds` counts only with a proof the pinned
    checker accepted, and the trust has moved to the checker's rule signature, read as cvc5's authors wrote it, and
    to cedar's own folding of the totality gate, which never reaches the solver (§3.1). Every promotion vote still
    binds to a gate-evidence digest an operator asserted; the gate runner's key under ADR-0025 §1 (f) is the repair
    and is unissued (§7.9).
16. **What runs is not what is proved.** The modules' invariants are proved and their mutations checked at small
    constants; the Rust is asserted to follow them, and since 2026.09.30 shown to agree with a model of itself on every
    tested path, and since 2026.10.02 to keep the abstract confinement invariants on those paths, which is a harness
    and not a refinement. A proof of a module makes the refinement's target precise
    and does nothing else for it. Since 2026.10.06 two functions and two models of `apply` are proved in Lean, the
    models replayed against the tests' traces; they are a transcription and models, not the compiled code, and have been
    stale since G11 (§7.11). The implementation, the model checker, the prover and the build toolchain are trust roots
    for every deployment, and the reproducible build that would fix the last one's identity is not declared (§7.9,
    §15).
17. **The operator design does not stand on evidence.** Its centre is that a first lease comes from a quorum, and
    that is the part not built: at the reference whoever reaches the socket can seat. Operators observe each other
    by presence and by nothing a peer has read. An operator's Persona is its seat's key, with no record behind it.
    The record is provisional for these reasons, and break-glass, which rests on it, has no settled form if either
    is redesigned (§3.3, §7.10).
18. **A label is a declaration, and the round's bound is coarse.** A source declared trusted that is not is seen by
    nothing, and the task's label is the word of whoever issues the grant. `clearSet` bounds a round and traces no
    value. The label machinery adds a trust root: a `clearSet` computed too small lets a forbid not fire, and at the
    reference the labels of a call are one replica's computation, which the others take (§2.10, §7.9).
19. **The prover is known to be unsound.** Two cases are recorded against its row, and a rule and a scan keep a proof
    from them. A third was found on 2026.12.15, in a proof of this corpus that had been proved, certified and scanned.
    That proof was rewritten; the two entries that would record the case are drafted, and wait on an expert's review.
    That no result a record cites rests on any of them is a claim over every proof module, made by the scan and by
    reading, and no check detects the first case. The proofs written before 2026.10.07 were written without the rule.
    The first two are reported upstream and partly fixed there, and **the pin has all three**: a fixed build is a new
    trust root, which ADR-0077 proposes and nothing has adopted (§7.9, §7.12).
20. **The reference follows text that is not in force, again.** Since 2026.10.08 it follows two Proposed records and
    links a floor stage that is not the floor in force, at the custodian's direction, as it followed ADR-0047 to
    ADR-0052 for two days before Batch 34. `Mechanism.tla` does not model workflows, so the traces that load one do
    not replay, and the code-level Lean package is stale. The workflow modules are proved, which ratifies neither
    record. The reference has been measured five times since G11, each of those addenda ratified, and still follows
    them; and a fenced workflow the module leaves running for ever has a corrected module that no record cites (§2.11,
    §15).
21. **No stall is shown to end.** The design's answer to failure is to stall, and a stall that never ends is safe.
    Coupling's leads-to properties are checked by TLC at small constants, under fairness the assumptions of use now
    name (A12, A18), and proved by nothing; a proof that the promotion stall ends needs a premise the corpus does not
    have (§5.5).
22. **The design is growing faster than anyone reads it.** Twenty-two records were drafted between 2026.11.06 and
    2026.11.16, each revised by its drafter against its own modules, and nine more by G13. Two of the thirty-one are
    ratified and none has been read by a second reader. ADR-0070 proposes that new drafting wait while too many
    records stand Proposed and unread, which is a bound the corpus would have to adopt against itself (§7.15).
23. **The command-chain overlay gives up what the archetype holds.** No person need be on the plane that orders an
    effect; a mechanism delegates; replicas must be Byzantine-tolerant where exposed; a plane's clock is a quorum's
    count. Each is marked an overlay and reported upstream, its modules prove what they state at small constants, and
    four of its twelve trusted-base rows meet neither of ADR-0045's tests by its own reading (§17).
24. **The toolchain moves under the corpus.** The prover is partly fixed upstream and pinned with every known defect
    (§7.12). The Lean pin, v4.33.1, predates v4.34.0's kernel fixes and v4.35.0's `lake check --paranoid`. The
    reference's release builds wrap on integer overflow, and its signature check uses `verify` and not
    `verify_strict`. These three are still true at G13 and are named by a derived reading, not by a record (G13 item
    118).
25. **What an effect does in the world is outside the argument.** The scenario inventory of 2026.11.12 finds, against
    records in force, that a stop's cost in the world is priced nowhere, that nothing checks an effect happened (an
    `Actuate`'s outcome is the tool's claim), and that the people an effect lands on have no standing in the pattern.
    Its entries are suggested and none is made: all twenty-six are carried as debt (G13 item 122). The pattern's
    guarantees are about authority; these are about consequence, and the corpus has not said where that line is.
26. **Most of what reviews have found is undecided.** The findings ledger has 1,047 rows and 767 of them have no
    decision; twenty-five graded High or Medium-High are neither applied nor declined. The ledger makes that visible and
    does not shorten it, and the one person who may decide a row is the author of what it is about (§9.1).
27. **What a person in a seat is shown is bounded by nothing.** An agent cannot reach the control alphabet, write its
    own record or make work of its own revocation. It can still shape what the person who would correct it reads, and
    no record treats persuasion. ADR-0079 bounds this for this repository's custodian only (§9.1; G13 item 132). An
    emergency seat's person, a promotion voter and an operator all read what agents write.

---

## 13. Assumptions of use

The boundary register's highest-leverage fix was to put assumptions of use at the front, framed as a safety element
out of context. This is that list. **A deployment that does not meet these does not inherit the theorems.**

| # | Assumption | If it does not hold |
|---|---|---|
| **A1** | **Effect exclusivity is enforced by a declared, attested confinement profile** at rung 1 or above (ADR-0034), not asserted: no shell, no network egress, no filesystem outside workspace and corpus root, no path to the artifactory except `Submit` | `Contained` has no members; every containment theorem is void, and the enumeration in §4.1 is falsified rather than weakened. At rung 1 the attested verdict is the launcher's own assertion, and the operator who runs it is trusted (§2.7). At rung 3 the assumption becomes a claim resting on named, audited components |
| **A2** | **Every allowlisted tool is hermetic** — no network, no filesystem outside the workspace, deterministic given its inputs | One tool with a socket collapses the alphabet to a single variant and makes the envelope vacuous |
| **A3** | **The anchor's key-holders are honest at the declared capture threshold** | A coalition at that threshold issues any floor-conformant rules. No safety theorem covers anchor intent |
| **A4** | **Grant seats review independently**, against evidence not derived from the author's artifacts | Unanimous reviewers reading the same vacuous gate output fail together; the quorum multiplies signatures, not judgment |
| **A5** | **A trained, authorized human is present** for an emergency seat, for operation, for quarantine release, and for the detection interval `D` | The HITL and HOTL postures degrade to unattended operation, which the pattern does not model |
| **A6** | **Trusted time exists** for every interval whose failure preserves authority — Persona expiry (ADR-0032 §2). A break-glass grant no longer has such an interval: it ends with its round (§3.3). Re-attestation no longer needs it: it is triggered by renewal, not by an interval (ADR-0034 §3.6). `T_persona` (ADR-0031 A2) bounds the declared `ttl` and does not remove this assumption for the interval itself (§10) | Those intervals can be stretched by a slow clock. Intervals that subtract authority need only local monotonic clocks, and no clock failure costs containment |
| **A7** | **The deployment declares its degeneracies**, with kind, type changes, and a composition note | The deployment's theorem inventory is unknown, and conformance claims are unfounded |
| **A8** | **Confirmation-required records are cited as author-ratified** until a first quorum confirms them | A publication overstates twenty-nine records, including both privileged-path records, the floor language, the lease, the exhaustiveness claim, confinement, labels, the operator and the Lean route around the refinement debt |
| **A11** | **The lineage-independence criterion is in force**, with its thresholds set from measurements at training scale, before any deployment is declared at archetype provenance (ADR-0035) | Archetype provenance is a description, not a declaration; `Contained` has no members, whatever the rung |
| **A9** | **The mechanism's replicas are not compromised** — crash-recovery, authenticated to one another (ADR-0033 §3; ADR-0045 T-0045-1) | A Byzantine replica can propose admits no floor evaluated; the apply-time re-check does not re-run the floor |
| **A10** | **Each effect class declares `T_irrev`**, and `W + L + D < T_irrev` holds for it (ADR-0032 §4) | The HOTL posture has no budget; an effect irreversible on emission must be removed from the alphabet |
| **A12** | **Every Run Thinker's cell Observer keeps up**: heartbeats within `T_obs`, watermark within `K`, coverage to each seal (ADR-0039). In `Coupling_live.tla` it is fairness on the Observer's grant and on its keeping up | Nothing is lost to safety. The Thinker's admits and its next round stall, and a deployment that will not accept the stall declares D-0039-1 and detection fails open |
| **A13** | **The cell Observer is not colluding with its Thinker**, which lineage independence is the only structural cover for (ADR-0039 §5) | Every liveness fact is the Observer's own assertion; detection fails open against the one case coupling cannot see, and the residual-risk statement must say so. ADR-0080 and ADR-0081, Proposed, would narrow what this assumption has to carry (§5.6) |
| **A14** | **The deployment declares its trusted base** under ADR-0045's schema, instantiating the archetype's rows and adding none that are not degeneracies, and every component it relies on is a row of some class | An undeclared row is false: the deployment sits at the bottom of every axis whose theorems rest on it (D-0045-1). Four of the assumptions above, A2, A3, A6 and A9, are rows read as a checklist |
| **A15** | **Sources are declared as what they are**: an allowlist entry's and the Run root's labels, an entry's destination inputs, the targets listed as inside the deployment, and each task's label (ADR-0047 §9) | The label forbids read a declaration, not the world. A source declared trusted that carries an attacker's text is seen by nothing here; the Observer is what remains |
| **A16** | **Operators are people, each holding their own key, and peers are vouched for by independent providers** (ADR-0050 §1, §6; provisional) | Whatever an operator may do is done by another; with one provider behind two operators, the peer rule holds in letter and one compromise produces both (D-0050-2) |
| **A17** | **A provisional record is cited as provisional**, and nothing is built on it that could not be rebuilt (ADR-0029 A4) | A publication, or a deployment, rests on a design its own corpus says is subject to redesign |
| **A18** | **A refused Thinker asks again, and grants are made**: a Thinker refused for its backlog retries its admit, and the operators or the tally grant a ready round (`Coupling_live.tla`'s `ThinkerAsks` and `GrantsMade`, beside A12) | Nothing is lost to safety. The coupling stall may never end, and the leads-to properties that say it ends are void |

## 14. The step-6 findings, and where they went

Revision 5 carried eighteen findings from writing the narrative against G1. All are dispositioned as of 2026.09.23.

| Finding | Subject | Outcome |
|---|---|---|
| S6-1 | G1 cut but not uploaded | Uploaded; canonical bytes restored |
| S6-2 | k-of-n unreachable from the mechanism | **Mechanism extended.** `quorum` takes a threshold; R9 added to keep it above one |
| S6-3 | Recusal hard-coded, R3 vacuous | **R3 withdrawn.** Recusal is a mechanism constant in the `Vote` envelope |
| S6-4 | Genesis rules "checked at promotion" | Discharged by `GenesisSatisfiesFloor` at bootstrap |
| S6-5 | Non-erasable votes on erasable topics | Authoritative vote is the consensus-log admit decision; the topic carries a pointer |
| S6-6 | "The floor" ambiguous; rules-floor changes unlisted | Qualified to the policy floor; rules-floor changes added as a fifth rules item |
| S6-7 | "The anchor is at the gate" unqualified | Qualified to archetype custody; "(HITL)" kept |
| S6-8 | ADR-0024 depended on a separately queued record | Promotion made self-contained; ADR-0021 stays in its own queue |
| S6-9 | `Resign` undefined | Defined per custody rung in the ADR-0025 annex |
| S6-10 | Headcount four versus five | Five, with the derivation recorded; four is a property of the model |
| S6-11 | Crypto-shredding misstatement | Corrected in ADR-0021; erratum ratified on ADR-0020 |
| S6-12 | Break-glass missing from the authority set | Classified as an admit decision against its exception entry |
| S6-13 | "Every grant is a roster quorum" overreach | Scoped to privileged grants |
| S6-14 | Forensic horizon ends at re-genesis | Carried into the re-genesis migration obligation; open before confirmation |
| S6-15 | Veto seats cite reversed scoping | Carried into the ADR-0008 supersession's scope |
| S6-16 | Stale consequences in ADR-0010 and ADR-0012 | No amendment: the decision text stays true |
| S6-17 | Which rules are resident | Issued rules persist with genesis residency |
| S6-18 | Checkpoint file-name collision | Dated revision suffix; carried as convention in G2 |

Two findings changed mechanism text and forced the non-vacuity rerun (§7.3). One — S6-16 — was closed by deciding
that nothing needed to change, which is the amendment test doing its job.

---

## 15. The reference implementation

Until 2026.09.24 the corpus argued about a mechanism that did not exist. The TLA+ artifacts checked envelopes, the
floor was gated, and nothing composed them. ADR-0033 records what building one showed.

**What it is.** `mechanism/` implements the admit path end to end: epoch fence → lease → syntactic lift → floor →
bundle → consensus-ordered admit → effect, for Build's six actions and Run's three (§2.9), and since 2026.10.08
`Route` for the workflow records, which are Proposed (§2.11). Each letter is filled by
one instrument, by role:

| Letter | Instrument at the reference |
|---|---|
| **T** | TLA+ unchanged; its properties restated as Rust tests with the same mutations, since 2026.09.30 every tested behaviour replayed through `Mechanism.tla`, since 2026.11.14 the consensus log's simulation replayed through `Paxos.tla`, and since 2026.10.06 two functions transcribed and two models of `apply` proved in Lean and replayed against the same traces |
| **O** | Cedar, linked, with the gated floor compiled in by path and refused at startup unless its bytes match the gated digests: since 2026.10.05 a stage of the proposed floor and not the genesis draft, and since 2026.10.08 the `workflow` stage, which is not in force; OPA sidecar with an in-process WASM fallback bound to the lease's revision, loading only a signed bundle whose allowlist is well-formed |
| **P** | Sans-IO Multi-Paxos, `Voting`'s invariants checked under a message-level `Paxos`, driven by a deterministic simulation. `Paxos.tla` models the replica; `Voting` is not yet written as a module |
| **A** | The alphabet as MCP tools, and nothing else |
| **K** | Kafka, one topic per principal per round, emissions after commit, denials unordered |

**What it is not.** It is **evidence, not the verified object** (ADR-0033 §1) — the same kind of evidence as a TLA+
check, cited by a manifest digest and a commit, with the claim scoped to what its tests check. It has never been
promoted, no promotion pipeline exists to promote it, and nothing in it is in any TCB. It is not a deployment: a lease
it issues is rung 0, or rung 1 under its own assertion, on profiles of which all but one declare P3 failing, or rung 3
under test keys, so every principal it serves in earnest is `Mediated`, and it fails assumption of use A1. **A running
program invites being mistaken for the mechanism**, and this paragraph exists because saying so once is not enough.

**It has moved many times since revision 7**, and each move has its own addendum to ADR-0033. Batch 10 made the
reference refuse a renewal that changes the confinement rung (ADR-0031 A1), and a second addendum cited it. On
2026.09.29 it followed three records at once: seat kinds and one seat per principal at the grant (ADR-0037), cells and
a correlator on the veto roster (ADR-0038), and heartbeats, marks, seals, `live(o)` at decide and apply, the
cross-round grant and coverage at the tally (ADR-0039), with the values file compiled in beside the floor (ADR-0033
A2, Batch 16). The same evening it took Run's alphabet while the records were still Proposed: three Run tools on the
front door, a second pinned set for `Consult`, the effect counter, the `Actuate` record with its `unknown` outcome
ahead of the seal, and a refused abstain, twenty-four files, fifty-five tests, and the first addendum whose records
were all Proposed (ADR-0033 A3, Batch 17; the records followed on 09.30 and the addendum needed no revision). Then the
values pin for `T_persona` with no behaviour change (A4, Batch 19), and the trace recorder (A5, Batch 21, below). On
2026.10.01 it built Batch 17's three debts (A6, Batch 23): the `ttl` bound refused at grant and at every renewal, the
two key fields in the issued rules, and a bundle loaded only under a signature that verifies against those keys, with
a renamed tarball under a forged manifest refused by test; eighteen files, 381 lines, sixty-one tests. **On 2026.10.02
it took the launcher in the node** (A7, Batch 29): profiles registered from promoted artifacts, the nonce from the
log, the appraisal in the grant entry and re-checked at apply, Contested ending in a revoked principal, renewal that
re-attests the same guest, the session proof at rungs 2 and 3, `Contained` as a lookup, and a host-process, container
and simulated rung-3 backend; 96 tests. **The same day it held Run's tools to their channel** (A8, Batch 31): a Run
tool runs as a Wasm module whose one network capability is its declared target, and a Run profile's P4 is refused at
apply for any other tool; 103 tests.

**On 2026.10.05 it was rebuilt in five stages**, in four commits with an addendum each, to follow five records that were
then Proposed, and **it was switched outright from the genesis floor to the proposed one**, at the custodian's
direction. (1) The allowlist entry in ADR-0049's form, a bundle refused at load unless its allowlist is well-formed,
and a Wasm tool's target read from the entry of the lease's revision and no longer from node configuration (A9,
Batch 32; the one row that was evidence for text already in force, accepted alone, on the genesis floor). (2) The
tool list, rendered at grant, written as the round's opening record before the session exists, and handed to the
principal. (3) Labels: the labels of each call computed by the deciding replica, lifted to the floor, carried by the
admit and folded on every replica; clear and handle delivery; a handle resolved by the tool host; and the floor's
three forbids (A10). (4) Operators: six signed requests decided by nine floor entries and re-checked at apply,
sign-on at an operator's lease boundary, the task on a successor grant, and the unsigned socket kept as a path that
seats and does nothing else (A11). (5) The emergency seating: activation by the roster's quorum, the person's signed
actions, no successor, and X1's approval refused (A12). 133 tests. For two days the reference followed records that
were not in force and did not follow one that was, ADR-0013's X1; Batch 34 ended that by ratifying the records, two
of them provisional.

**On 2026.10.08 it was built to two Proposed records** (A16, pending), and linked their floor stage at the
custodian's direction, so it follows a floor that is not the floor in force. A workflow is loaded only from a
promoted artifact and only if it is well formed; the mechanism grants every slot, a node's activation or an
orchestrator's decision event, in log order, and rebuilds the request at apply; a route is checked at decide and again
at apply and is void otherwise; attributes are lifted once when a round ends on its outcome; a clear input joins the
receiver's `clearSet`; an edge waits for its source's coverage; and one engine runs a DAG and a mesh, with
activations, causal histories and a budget that charges the orchestrator. 155 tests. A four-node workflow runs end
to end across three replicas, promoted by a Build round and completed by its sink, with scripted cells; every other
behaviour is seen at the replicated state. **The next day it dropped `denials`** (A17, pending), as ADR-0054 R6
decided. The register then stood at forty-seven assumptions and eighteen gaps; it is at
forty-nine and eighteen now.

**On 2026.11.16 it was measured again, for G12** (A19, Batch 40, which by the custodian's decision stands alone and
does not wait for the workflow records). **No source file changed since G11.** What moved: a dependency update that
takes the Run tool host and the bundle's in-process WASM fallback to `wasmtime` 48.0.8 (T-0045-25, T-0045-6); a race
in the end-to-end workflow test, fixed in the test; and the pins of ADR-0054 and ADR-0055, re-read after their proofs,
whose revisions changed no decision text. 155 tests across fifteen binaries, none failing. The Rego tests and trace
validation were not rerun. **The run found one thing about the harness**: the drift test fixes the repository's root
when it is compiled, and a cached test binary built in another working tree read that tree's pin file and reported
drift that was not this one's. A clean build passed. A19 measures the workflow build and does not bring it into
force, which takes force with its records. The four measurements below do not either.

**The same day the consensus log gained its model** (A20, Batch 40). `Paxos.tla` has one operator for each function of
the replica and one step for each call it takes, with the host's hand-in of an entry, first or repeated, as an action.
`PaxosTrace.tla` replays the simulation's recorded runs through the same operators: eight traces, 3,302 events, every
unmutated run a match. It is checked at three replicas and one round and is not proved, and it claims no refinement of
`Voting`. Written as a mutation, the reference's own first implementation, which queued its entries again on losing the
lead, breaks `NoAmplification` and no safety property. That is finding 9, closed by the custodian's decision. 159
tests.

**On 2026.12.08 it gained a reader** (A21, Batch 41). An Observer seat can now read the topics of the rounds it
watches, and no others, and a scripted cell Observer does so: its watermark is the prefix it has actually read, it
heartbeats when that moves, and it judges by fixed rules. Its finding is a deny vote in Build, and in Run a report
that keeps a workflow's edge from firing. Each of ADR-0039 §8's four refusals is now caused by what a running Observer
does, and the first measured numbers came from it (§5.4). The same addendum measured two things that had landed
unmeasured: a read of a workflow's run that needs no session, which the Proposed console would use and nothing uses
yet (§2.13), and a comparison of OPA's evaluator with the linked engine on the thirty-six distinct cases in the
bundle's tests, where twenty-six agree, ten are errors, which the reference refuses, and none differ. 177 tests.

**The next day it carried the Reader's facts** (A22, Batch 41). A Persona may declare that its decoding can be observed,
and is then granted only at rung 1 or above. Its Reader's verdict and distance travel as a typed fact, refused at admit
when malformed, from the wrong seat or undeclared, and the cell Observer compares the distance with a threshold of its
own. No floor entry can read the verdict. 185 tests.

**On 2026.12.16 it was measured for G13** (A23, Batch 43). The Run tool host now bounds a call's memory, tables,
instances, connections and receives, and checks a deadline as each network operation begins; memory and connections
are tested, and the deadline, the table and instance limits and the receive limit are not. Three replicas also run in
containers, with a script that kills the leader and then cuts it off from the others. Those runs are reported in
commit messages, with no results file, and one machine says nothing about a slow disk, clock skew or a Byzantine
replica. 189 tests. `SHA256SUMS-REF-2026.12.16` is the measure of the reference at G13.

**What it showed.** The records compose, subject to what it does not show (below): every link of §4.1's audit chain
has running code. Making them run took the assumptions and gaps above, each tagged in the code, which turns "the
mechanism will handle it" into a list. And it produced eleven findings about the records themselves, and on
2026.09.29 three more: the reference had enforced one live lease per *seat* where the records meant per *principal*;
a coupling rule written for every Run emission refused the heartbeat it depended on; and `T_obs` cannot be
re-checked at apply, because it is a per-replica clock, so only the deterministic half of liveness is. On 2026.10.02,
four more: the core's canonical JSON was not canonical in any build that links the floor, because a dependency turned
on `serde_json`'s insertion order, and only a separately built signer showed it; a launch measurement cannot cover the
profile digest that names it, against ADR-0034 §2; the operational model could not test an absent number; and a Build
profile could confine a Run seat, found by a question in review and closed before the commit. On 2026.10.05, six: a
load check in ADR-0049 that could not be failed in the entry's own form; a lease that cannot be narrowed to a tool,
against ADR-0048; an operator's seating that feeds the emergency envelope, since it names a bundle revision though
it calls no tool; a person on an emergency seat given handles and no bytes unless the bundle's table has a row for
the kind; **a lease just granted that could be ended as expired**, by a race between applying a grant and recording
when it was seen, latent since the sweeper was built and shown when six operators were seated in a burst; and a test
of the backlog bound that failed for staleness once its file ran nine clusters. On 2026.10.08, three: a round that
ends on its own admit sealed its topic before the record that ended it was written, so the outcome was ordered and its
record refused, which ADR-0042 §5 does not say how to order; a workflow attribute counting denials had no replicated
source, since a denial is never ordered, and the record dropped it; and a clear input needs a read path the reference
did not have, so a replica delivers only the reports it wrote itself. An Observer has had one since December, and a
node's clear input still has none.

| # | Finding | Where it went |
|---|---|---|
| 1 | A gate case did not test what it named | The generator, fixed |
| 2 | "Narrow the bundle" named an order between bundles that does not exist | ADR-0031: renewal keeps the bundle (§2.5) |
| 3 | Subtractions that change replicated state must be ordered though not authorized | ADR-0033 §4; ADR-0015 points to it (§4.1) |
| 4 | Re-genesis reused round-topic names — shown live against Kafka | ADR-0003 A1 (§4.3) |
| 5 | With one global epoch, one revocation ended every live round | ADR-0031: two revocation tools (§2.5) |
| 6 | A round-coterminous lease needed the round, which was not a field — nor was the role the floor keys on | ADR-0031: both are lease fields (§2.5) |
| 7 | Local expiry cannot free the one-live-lease slot without being ordered | ADR-0031 E1 (§2.5) |
| 8 | Decision and commit are separated in time, so the mechanism checks run twice | ADR-0033 §4 (§4.1); the `Promotion` module still owes a model |
| 9 | A retrying Paxos host that also re-queues on step-down doubles its backlog per term | Closed in Batch 40: `Paxos.tla` models the hand-in, and the re-queue is its mutation `M_REQUEUE` |
| 10 | Most floor denials carried no reason | ADR-0030: *no permit matched* (§3.1) |
| 11 | Denials never reached the round topic | ADR-0020 implemented; ADR-0003 A2 for after the seal (§4.1, §4.3) |

**Three needed code to find.** Finding 1 surfaced because the linked engine reported a reason the command-line gate
never compared; finding 4 because a live topic received two chains' records; finding 9 because a simulation ran
out of memory. Finding 11 is the other kind: it was found in review, and it was the clause ADR-0020 had predicted an
implementer would drop.

**What it does not show.** Confinement — the launcher makes the alphabet the whole channel for a guest it starts
(§2.7), and of the guests it has started only one passes P3, the compiled occupant, as the launcher asserts it and on
DEV rules; no host it runs on attests, and an agent outside a launcher still has a shell. Tool hermeticity: a Build
tool is pinned by binary and schema digest and runs in a cleared environment, and its behaviour is unchecked. In Run,
a tool hosted as a Wasm module reaches only its declared target, and a native one is checked by nobody (G19); the
module interface is narrower than the component ADR-0034 A2 names. The Observer as a detector: the one that runs reads
its cell and applies fixed rules, which shows the path a finding takes and nothing about whether a model would make
one; there is no correlator and no quarantine gate. `W(p)` at the transport: the mechanism refuses a seat a topic
outside its reach, and nothing stops a process that reaches Kafka itself, and operators reading each other's topics is
declared and not enforced. **A first lease from a quorum**: seatings are made by the unsigned path, so the operator
record's centre is unshown (§7.10). **That a label is true**: the labels of a call are one replica's computation, a
failed call's error text reaches the principal unlabelled, and only a scalar can be passed by handle. A person's
signed action has no socket path, so an emergency seat is exercised in-process. **Workflows as ADR-0036's occupant
would run them**: the cells are the tests', handed their sessions by a stand-in, a finding has a form the reference
chose, lineage is a declared tag, a clear input reaches a node only from the replica that served its predecessor, a
handle input cannot be resolved, a seating above rung 0 does not load, a mesh with an `all` join does not load, and
the time and step bounds are not built. Bundle custody: bundles verify under a dev key with custody (1, 0), and
signing at promotion is not a pipeline step (item 67). The archive, erasure, masking, Persona attestation and
bootstrap: none is built. Scale and long-running behaviour: there are no snapshots, and every admit waits for a
consensus round. And that the floor is the right floor.

**What it is checked against, since 2026.09.30.** `spec/Mechanism.tla` is an operational model of the core's state
machine, one operator per log entry kind, written as a function from a projected state and an entry to the next state
and the result. When asked, the core records every `apply` as a step, and a driver replays each recorded trace through
the model in TLC, failing at the first step whose projected state or result differs. The first run replayed every
behaviour the mutation and e2e suites exercise, **21 traces and 163 applied entries, each step matching**, over
grants, renewals, revocations, fences, issuances, break-glass approvals, heartbeats, promotion with coverage and Run
sealing; the second, after Batch 17's debts changed the model, 22 traces and 168 entries, and on the way it caught a
test that lowered a floor constant between two entries, which the model cannot see without an entry: the harness
working as intended, on the test and not the code. Three facts the model takes from the trace rather than computing:
whether an issuance passed `validate_issuance`, whether a break-glass approval's signature verified, and whether an
admit's parameter digest matched. What it is: the first mechanized link between `spec/` and `mechanism/`, and a
harness that catches drift at the exact step. What it is not: a refinement, or independent evidence, since the model
was written from the code by the same hand on the same day; agreement was expected. Since 2026.10.02 the model also
takes an appraisal's signature, a session proof and a profile's parse from the trace, and every replayed state is read
against `Confinement_A1`'s invariants: 62 traces, 709 steps, every one matching. **Since 2026.10.05 the model also
covers the rebuilt reference**: the label fold and the refusal of an admit decided against a `clearSet` since grown, a
seating and the gate on unsigned requests, an operator's request with its facts recomputed and the envelope restated,
an activation, and X1's approval rejected; **82 traces, 1,007 steps, every one matching**. It takes more from the
trace than before: whether a request's signature is its seat's, whether a sign-on verifies, which roster keys approved
an activation. And the floor's decision on an operator's request is not in it: the trace compares two restatements of
the envelope, in Rust and in TLA+, and neither with the Cedar text. ADR-0045 T-0045-28 stays a trust-root row, and
ADR-0033 owns the chain's next two stages, a Lean model with differential testing and then its compilation. **The
replay was run twice more in December**, for A21 and A22. The second matched 96 of 100 traces over 1,433 steps. Three
of the four load a workflow, which `Mechanism.tla` does not model; the fourth is a Persona's declaration, refused by
the reference at rung 0, which the model does not have and so grants (G13 items 56 and 130). Beside it since
2026.10.06, the two Lean models of `apply` replay the same 82 traces, 1,014 and 1,015 steps, every one matching
(§7.11). Both are behind the tree since the workflow build, the Lean models by the custodian's decision. **The self
review of 2026.11.11 had rerun the replay** and matched 82 of 83 traces, the one miss being the end-to-end workflow
run.

**How it stays honest.** The reference pins the digest of every record and TLA+ module it follows, sixty-five pins
now, and a test fails when one changes or when the code cites one that is not pinned (G3 §5). Every change to a pinned
record in this revision's window was followed by a re-pin. Not every one was read against the code: A21 says that the
records whose pins moved between A20 and it were not re-read, and the custodian ratified it with that sentence
standing. That is the discipline in miniature: the reference is not trusted to track the corpus; it is checked for it.
The trace harness extends the same discipline from the records to the behaviour.

---

## 16. The lineage rehearsal

ADR-0035 says the criterion must be rehearsed before it is ratified, and `slm/` is the rehearsal: small models
pre-trained from scratch on an M4, public corpora with their admission declarations, a projector that reads the
reference's log, and a gate suite over synthetic records. Its results files are the record, since its run
directories are not tracked, and G4 measures the tree by manifest.

**What it found, in order.**
- **The gate suite passes**: every clause E1–E5 fires alone at least once, the relation is irreflexive, symmetric and
  not transitive, E3 fails closed without a measurement or with an unpinned tool, and strength is weakest-link.
- **The overlap tool separates the cases by orders of magnitude, as shares.** FineWeb-Edu inside a FineWeb slice
  twelve times its size: 1.0000, the overlapping-corpora case ADR-0017 named, reproduced on real data. Two dumps of
  the same filtered crawl: 0.002. Filtered web against public-domain books: 0. Equal-size slices of the crawl and its
  filtered subset share about the filter's keep rate. The measurements are at 20 MB and are too small to set θ from;
  the thresholds come from slices at training size.
- **A lineage was projected from the reference's log** and matched its authored manifest, and three tampered
  manifests — an omitted object, a changed seed, an injected draft — were each *Contested* with the divergence
  attributed to a seat, lease and log slot. Rerun on 09.28 after the record gained its `consumed` set, with the same
  verdicts.
- **The record's soundness claim was false.** §2 said the projection could over-approximate what a round read and
  every rule would only get stricter. E3 and the distillation rule were shares *of* what was read, so charging a
  trainer with more corpus diluted them: 13 of 2,000 random E3 fails and 241 of 2,000 distillation fails turned into
  passes by adding ingress. The revision that leaned on that claim to bound projection by the cage was written the
  same day, without reading the check.
- **The repair is a bound, not a byte count.** Every share the gate computes is now an upper bound: numerators over
  what a round could have read, the denominator the smaller set of what it did read. The check holds over 2,000
  trials. An absolute-bytes rule would also have held, and would have been immune to a pair that reads more than it
  trains on; it was not taken, because the cases separate as shares and a byte threshold set at one corpus size says
  nothing at another. The padding case is declared as a residual, with its frequency measured: 24 of 2,000 for E3,
  250 of 2,000 for distillation.

**What it does not show.** That θ is right, that the near-duplicate tool is the right tool, that two lineages the
rule calls independent fail independently (only §6's test can), and that the bound is how anyone else measures
overlap. The last is why ADR-0035 R2 is marked for review before ratification (§12, item 10).

---

## 17. A command chain (Proposed)

Everything above describes one control plane. On 2026.11.10 the custodian asked what follows if TOPAK is the top tier
of a command chain, with control planes below it that only narrow. **A command chain hands authority down, and the
corpus excluded that**: §2.11 says no principal grants another, so there is no chain of delegation to attenuate.
**Ten records, ADR-0059 to ADR-0068, propose an answer**, and each is marked **an overlay, not the archetype**: under
ADR-0023 §4, a variation with a capability the archetype lacks is not a rung, so eight of the records list what they report upstream and what the archetype's records would owe if they took them, and ADR-0068 lists what would be owed. The custodian settled twenty-two things from a
design proposal in nine prompts and answered its twenty questions the same day, nineteen of them by taking the
drafter's recommendation. **All ten are Proposed. Eight modules are checked, proved and certified; no floor stage is
written and no reference is built.**

**What the overlay qualifies.** Several sentences in this document are true of the archetype and would not be true
of a deployment that took the overlay. No principal grants another (§2.11): here a mechanism grants, the delegation
only attenuates, and it is budgeted, so the sentence is answered in substance and reversed in letter. The replicas
are crash-recovery and BFT is not required (§12, item 9; A9): here an exposed plane runs Byzantine agreement. An
effect with no time budget must not be in the alphabet (§10, A10): here a person may hold it. Event-driven means the
mechanism is the bus (§2.11): here stacks report to one another on promoted topics. An interval is read on a replica's local clock (§2.5, §10): here it is a count of ticks a quorum signs, each replica still reading only its own clock. Each is reported upstream and none is in
force.

### 17.1 A tree of planes

**A deployment may be a tree of planes** (ADR-0059). A **plane** is one replica set with one log, one epoch and one
set of rules in force, seated by a promotion at its parent, which votes a **charter**: a closed schema, so a
capability that is not a field is not carried, with every field the parent's or narrower, compared before the vote,
at apply and by every verifier. A child's budget is debited from its parent's. One floor governs the whole tree, and
policy narrows by composition. A plane is a havoc issuer bounded by its charter, as the anchor is bounded by the rules
floor (§7.2, §7.3). Every charter and lease carries a **commit certificate**, a quorum's signatures over its digest and log
index, and a verifier walks the **chain** from the anchor key down before it permits. Any plane that moves its epoch
fences everything below it, a **plane fence**: a subtraction, ordered, needing no quorum. **The module found the
first unanticipated result**: the root's tally does not bound the whole tree once a plane is captured, since a
captured plane can sign more leases than its budget, one to each vehicle, and no verifier sees more than its own. So
the budget is conserved for a subtree with no captured plane, and the chain bounds what each lease may carry, not how
many a captured plane signs.

### 17.2 The intent boundary, and a plane with no authority path

**Every effect is admitted at the intent boundary** (ADR-0060), the last **commanded plane**, one with people seated
at it, above a group of vehicles. A reversible effect is admitted as an **intent**, a charter for one round with a
task, an envelope, a budget of activations and an expiry, the first from the quorum that promoted the mission, later
ones from one operator, each within the promoted seating. An irreversible one is admitted singly, by a person
(§17.5). Below the boundary an **autonomous plane** has no path that changes authority: no person holds a seat there,
it makes one kind of grant, a vehicle's lease under a live intent, and its log holds no promotion, seating, issuance
or bundle change. It is a declared degeneracy with additions, not a second pattern. The module found that an intent's
predecessor is ordered before the effect but need not be live at it. R2 sets out three ways to treat ADR-0032 §4's
budget while a plane is out of reach, since a reversible effect cannot meet it unattended, and leaves the choice to
the custodian, with the drafter recommending the third.

**The autonomous plane is seven replicas under Byzantine agreement** (ADR-0061), tolerating two captured, which
shrinks along a voted schedule to a **capture floor** as replicas are lost, each step ordered by the membership it
replaces. **The module found a membership could have two successors**: a replica that has heard neither of two others
could sign both drops. R1 adds that an honest replica signs at most one step of a membership; read as one vote with no second ballot, a split vote then stalls the schedule for good, which is safe and not live; whether a split vote may be retried is open. The module is checked and proved at five replicas, not
seven, and PBFT's statements in the record are recalled and not re-read.

### 17.3 The vehicle: a governor, a stack, and alone

**A vehicle is a trusted governor and a Byzantine stack** (ADR-0062). The **governor** is mechanism, not a principal:
it verifies the chain, hosts the replica, evaluates the floor in Cedar and the bundles in Wasm, permits and counts
each entry, lifts its own facts and holds the radio. The **stack** is the autonomy software, the Thinker, and is
Byzantine. **The lease pre-authorizes**: one plane round per lease and none per entry, so an entry marked `local` is
permitted by the governor with no round, and only one marked `ordered` waits for the plane; the archetype marks none
`ordered`. Each entry declares an **extent**, how far it runs, and the governor holds when it ends. **A vehicle that
stops hearing its plane is alone and loses its lease at once**, keeping its terminal behaviour, its listening and a
beacon; nothing a governor permitted is void, and a failed check at the seal is a finding. **The beacon is an effect**
(R1), so the proposal's sentence that the only effects after expiry are hold and the terminal behaviour is true of
actuation and nothing else. Coupling moves to the grant, and that is stated and not modelled (R2).

**A plane's clock is its ticks** (ADR-0064). Each replica keeps one reading of its own monotonic clock, taken when it applies the charter, and measures elapsed time from it; and a **tick** is a numbered entry saying that many periods have passed; every interval below the boundary
is a number of ticks from a named tick. A replica never signs a tick ahead of its own clock, and never signs a lease
while by its own clock the next tick is due. Under the premise that captured and slow replicas together are fewer
than a certificate, no grant is made more than one tick past an intent's expiry, and the record calls that **a
declared bound and not a safety theorem**, because it has a premise about time. The module found that the first of
the two vote rules carries no property; it is availability, ADR-0032's side. A governor's own clock decides only
that the next tick is overdue, which ends the lease. The module is in discrete time.

### 17.4 Revocation, bounded in effects and not in time

**ADR-0063 keeps ADR-0032's first clause** where the proposal's first draft reversed it: clocks buy liveness, never
safety, below the boundary too. The boundary is the plane's Observer. It reads the plane's log as it is made and
answers with a **watermark**, ordered by its mechanism and carrying the fences of every plane above, so a fence is
pulled as well as pushed. A plane may have fewer than **`K_up`** effects outstanding: a lease's whole count is charged
when it is granted, an `ordered` entry when it is admitted, and a charge is released when a watermark covers it.
**Effects after a revocation are bounded by a count, with no premise about time**: below `K_up` for an honest plane,
and per honest governor under a captured one. A cut link fails closed, since the charge only grows. **The module
found that the governor rule, read literally, let a captured plane admit `ordered` entries free of charge**; R1
charges them, and `K_up` is at least two and must exceed a lease's count. No variable or guard in the module is a
time.

### 17.5 Peers, and an irreversible effect is a person's

**Stacks report to each other on topics promoted with the mesh** (ADR-0065), sent as a `Report` the governor
permits, not ordered and not charged, and received as a sixth ingress item labelled `untrusted` with the topic's
declared name. A stack names a topic and no recipient. Talk settles nothing; agreement is an ordered entry. The
property is that every permit holds with every item a peer originates removed. **The module found it false as first
written**, since a relayed certified lease does enable a permit; the property now ranges over what a peer
originates, and a certified fact a peer relays is the plane's act.

**An irreversible effect is a person's** (ADR-0066). An entry declares itself `reversible` or `irreversible`, with its
`T_irrev`, and an irreversible one is reachable from no agent seat's alphabet, is never `local`, and is reachable
only from a new seat kind, **`release`**, held by a person, at a commanded plane whose charter allows it, activated by
a roster's quorum as an emergency seating is (§3.3). Each **release act** names the entry, its inputs, the vehicle,
the fences and a tick; it is ordered at the commanded plane while it is in contact, delivered with its certificate,
and checked by the governor's **interlock**: the person's key, the certificate, the envelope, that the act names
this vehicle, that it is unused, and that it is fresh. **The module found that without the vehicle check one act
fires once per vehicle**, and that a cut link stops the order but not an act already across it. Freshness is a count
of the plane's ticks, which a captured plane can stop. Its `ENABLED` invariant says that while the seat is live and
the plane in contact a release can be admitted whatever any agent or Observer does, in the shape of §3.3's emergency
call.

### 17.6 Rules of engagement, and what the overlay trusts

**Rules of engagement live in three places** (ADR-0067): standing rules in the one Cedar floor; a mission's rules that
can be lifted mechanically in a promoted bundle compiled to Wasm, the only engine at an autonomous plane and on a
governor; and rules that need a judgment about the world nowhere in the admit path. Identification, intent, necessity
and proportion are judgments, and nothing in these records enforces them. The record drafts a `federation` floor stage of fourteen forbids, and a fifteenth (FD15) that depends on the custodian's choice in ADR-0060 §5, relaxes two existing entries for the release seat and a plane's
admits, and writes no Cedar.

**ADR-0068 is the overlay's own declaration** of what it trusts and assumes, as ADR-0045's Annex B is the reference's:
fourteen adversaries, each with what bounds it and what is left; twelve trusted-base rows; and ten assumptions of use
beside §13's, the first of which is that the governor is separate and the sole path to the actuators and radio, A1 for
a vehicle. **Models stay out of the trusted base, and the base grows on every vehicle.** It finds against itself that
four of its rows meet neither of ADR-0045's tests, and that adding twelve rows is outside ADR-0045 §4's sentence on what a deployment may add, as ADR-0058 quotes it. Two adversaries, navigation deception and a colluding Observer, are bounded by nothing in the design.
And it lists what the overlay gives up, ending: **it is no longer true that a person is always on the plane that
orders an effect.** Its condition still says that no module is written; eight are.

### 17.7 What is checked, and what is not

The eight modules, `Federation`, `Intent`, `Membership`, `Alone`, `Outstanding`, `PlaneClock`, `Peer` and `Release`,
are each checked by TLC with every row as expected, and proved by TLAPS with every proof certified but for its LS4
steps: 5,600 obligations among them. Writing and running them found eight of the thirteen results G12 lists as
unanticipated, one for each module, and each is now in its record's R1 or R2. Three of the `ENABLED` invariants the
corpus proves are here, two in `Alone`, that a `local` entry never waits on a primary, a peer or an Observer and that
the terminal behaviour never waits on the stack, and one in `Release` (§5.5). A deadlock audit finds no stray terminal
state in any of the eight. The scan finds no capture.

**What none of it shows.** The modules are of records that are Proposed, at small constants, of a design with no
floor and no code. Every value is a placeholder: `T_tick`, `K_up`, a lease's count, the membership's size. Seven
findings of the two readings of the proposal, both in `derived/` and dated 2026.11.10, are not answered by any of the
ten records:
a captured vehicle discloses the rules (F3); an envelope has no field for the world (F4); sibling planes cannot
deconflict (N1); a second anchor, for a coalition, is outside the design (N2); a finding revokes a lease and leaves the
replica voting (Z2); a false finding where nobody can respond (Z3); and most of Z4, that an Observer can accuse as
well as vanish. The modules have no binding rows and no Lean encodings. An illustrative deployment declaration,
`derived/recon-fleet-7-2026.11.10/`, configures a fleet of seven under the overlay, and says it is not a record and
cannot run.

---

## Appendix M. Changes from revision 16

- **State of record repointed** from G12 to G13 (§0, §9, §12). Batches 40 to 43 recorded; twenty-eight amendments
  pending, twenty-six on Proposed records and two on an expert review; thirty-four records Proposed.
- **The header** says what changed between G12 and G13.
- **§0:** the counts; assisted drafting since G11, with the four readings that were not the drafter's own session.
- **§2.4:** what durability costs: a crashed round ends and its work is lost.
- **§2.7, §2.8:** a second run at rung 1, with a Reader; its verdict and distance as a typed fact.
- **§2.10:** a label in ADR-0047 and a label in ADR-0086 are different things; the label forbids bind only where the
  channel does.
- **§2.11:** three kinds of edge; `Workflow_A1`, which no record carries.
- **§2.13, new:** the workflow editor and the lease console, Proposed (ADR-0082, ADR-0083).
- **§3.1, §3.3, §4.3:** the linked engine's errors and an entrypoint that failed open; the `workflow` stage's entries;
  the erasure predicate; ADR-0003 A2's marking.
- **§5.1 to §5.4:** an Observer that reads its cell, checked against `W(p)`; the four refusals caused by it; the first
  measured numbers, which set no value.
- **§5.6, new:** planted records, and two Observers of three lineages, Proposed (ADR-0080, ADR-0081).
- **§5.7, new:** norms a floor cannot state, Proposed (ADR-0084 to ADR-0086).
- **§7.2, §7.8, §7.9:** the independence criterion among the rules; two layers; the modules with no binding rows, the
  prover's third case and the rows proposed for it, and what has changed upstream.
- **§7.11 to §7.15:** the Lean evidence stale at G13 too; the prover's move decided and not made; the graph's figures,
  with more edges stale; CI as it now runs.
- **§8.1 to §8.3:** proved and checked, of an unshipped configuration; the degeneracies drafted since; the Reader.
- **§9:** where ratification stands at G13. **§9.1, new:** the findings ledger, and how a finding is decided (ADR-0078,
  ADR-0079), both in force.
- **§10:** what the two Proposed records would do about a colluding Observer.
- **§11.1 to §11.3:** thirty-six of thirty-nine certified; the Playbook artifacts' dates; `Paxos` a module and `Voting`
  not; six lessons.
- **§12:** items 3, 7, 12, 13, 16, 19, 20, 22, 24 and 25 brought to G13; items 26 and 27 added.
- **§13:** what "attested" is worth at rung 1 (A1); which Proposed records would narrow A13.
- **§15:** the reference measured four more times (A20 to A23); finding 9 closed; the replay rerun; what the Observer
  that runs does and does not show.
- **Errors of revision 16, corrected.** The findings ledger already held these: the cost of durability (FL-0106,
  FL-0159); an erasure predicate said to be checked, which no module states (FL-0354); ADR-0003 A2's marking called the
  only one of its kind (FL-0378, FL-0758); "checked" where the theorems are proved (FL-0379); three bullets of
  ADR-0018 said to be reversed, where two are struck (FL-0380); the `workflow` stage said to add two forbids (FL-0612);
  the residual-risk statement and Playbook artifacts said to be unwritten (FL-0755); the label forbids given without
  the confinement they need (FL-0756); the count of records ratified in part (FL-0759); the independence criterion left
  out of the rules (FL-0761); three checks beside the reading, where there are two (FL-0765); assumption A1's "attested"
  (FL-0766); entries left out of the list of degeneracies (FL-0767); a count of modules (FL-0768); five stages said to
  be five commits (FL-0769); and modules left out of the list with no binding rows (FL-0770). **Their rows are
  unchanged**: what is done about a finding is the custodian's to say (§9.1).
- **Not changed, and behind:** beyond A11, for ADR-0035, §13 has no assumption for a Proposed record, since each is
  owed as a dependent entry on ratification; §7.9's row count stays thirty-seven, since no row proposed since is in a
  record in force. The findings on this document's positioning and scope (FL-0110, FL-0111, FL-0113, FL-1045) are not
  answered here.
- **Appendices A to L retained.**

---

## Appendix L. Changes from revision 15

- **State of record repointed** from G11 to G12 (§0, §9, §12). Batches 38 and 39 recorded; sixteen amendments
  pending, fifteen on Proposed records and A19 alone; twenty-seven records Proposed (§0, §9).
- **The header** says what changed between G11 and G12.
- **§0:** assisted drafting since G11, including two reviews by fresh sessions of the same model; a paragraph on how
  this revision describes Proposed records.
- **§2.7:** the rung-1 run of the compiled occupant on a `FROM scratch` image, what it shows and what it found.
- **§2.11:** `Workflow` and `Mesh` proved, with no state constraint.
- **§2.12, new:** user scope, Proposed (ADR-0056).
- **§4.4:** a pointer from the re-genesis seam to ADR-0075's closed chains.
- **§4.5, new:** the archive of record and user documentation, Proposed (ADR-0071 to ADR-0076).
- **§5.5:** the overlay's three `ENABLED` invariants beside the emergency call's two.
- **§7.9:** the two cases reported upstream and partly fixed there, the pin unmoved, the reproducers as files, and a
  fixed release as a new instance of the row. Revision 15's "not reported upstream" is retired. The rows proposed
  since G11, listed and not counted.
- **§7.11:** the code-level package stale at G12 too.
- **§7.12 to §7.15, new:** the tla-kit image and the prover's move (ADR-0077); the specification graph and a
  deployment's overlay of it (ADR-0057, ADR-0058); the Build-Run pipeline and the CI built for this repository
  (ADR-0069); lifecycle security at its boundaries (ADR-0070), with F1 named and not described, its disclosure being
  the custodian's decision.
- **§9:** where ratification stands at G12.
- **§10:** the residual-risk statement exists, and has since 2026.10.03; revision 15 still called it unwritten.
- **§11.1:** thirty-one of thirty-four certified; the Lean evidence stale at G12.
- **§11.3:** three lessons: what TLC needs a cap for a proof may not; a fixed prover is a different prover; a cached
  test binary can check another tree.
- **§12:** items 1, 3, 7, 16, 19 and 20 brought to G12; items 22 to 25 added.
- **§15:** the reference measured for G12 (A19), the drift test's finding, and the self review's rerun of the trace
  replay.
- **§17, new:** the command-chain overlay, Proposed (ADR-0059 to ADR-0068), with what it qualifies in the archetype.
  "Autonomous", dropped from §1's descriptor after revision 15's tag, returns here only as the name of a plane with no
  path that changes authority, which is ADR-0060's term.
- **Not changed, and behind:** §13 has no assumption for ADR-0056, ADR-0068 or ADR-0070, since each is owed as a
  dependent entry on ratification; §7.9's row count stays thirty-seven, since the proposed rows T-0045-38 to T-0045-40,
  T-0068-n and T-0070-n are in no record in force.
- **Appendices A to K retained.**

---

## Appendix K. Changes from revision 14

- **State of record repointed** from G10 to G11 (§0, §9, §12). Two batches recorded, 36 and 37; twelve amendments
  pending, all on Proposed records (§0, §9).
- **The header** says what changed between G10 and G11.
- **§0:** the counts, ADR-0053's marking for one route, assisted drafting since G10, and *proved* kept apart from
  *proved in Lean*.
- **§1:** the T role names Lean beside TLA+.
- **§2.5, §2.8, §2.9, §2.10:** what ADR-0054's pending amendments would add (a third grant path, the `orchestrator`
  kind, `input`, `Route`, two ends of a round, labels across cells), each marked not in force.
- **§2.11, new:** workflows and meshes, Proposed: a promoted graph of cells, computed and chosen edges, settled guards,
  the re-check at apply, labels and lineages along edges, the budget, the activation, the mechanism as the bus.
- **§3.1:** the floor stated in Lean; the `emergency` stage named as the floor in force; the fourth stage, and the
  reference linking a floor that is not in force.
- **§3.3:** the emergency call as two invariants over `ENABLED`.
- **§4.1:** `Route` classed as an emission, and the record's own doubt about it.
- **§5.4:** coupling proved in Lean of a model of `apply`; several Observers in a cell.
- **§5.5, new:** stalls that end: the two liveness extensions, what TLC checks and nothing proves, `M_HBLIVE`, and
  what is not stated.
- **§7.1:** a workflow's promotion seats every cell.
- **§7.8:** two rows, workflow and evidence of proof.
- **§7.9:** thirty-seven rows; T-0045-37; derived premises and the inventory's prover; the prover's two unsound cases,
  the rule and the scan.
- **§7.11, new:** a second method of proof: the three uses, their premises, the replay, and what it found and does
  not do.
- **§8.2:** D-0054-1 and D-0054-2.
- **§9:** where ratification stands; Anchor and BreakGlass proved in Lean too.
- **§11.1:** items 6 and 7: code-level evidence in Lean, twenty-one of twenty-four certified, the translation's two
  cases, and the chain shape's first instance.
- **§11.3:** the invariants bullet dated; six lessons added.
- **§12:** items 3, 7, 8 and 16 brought to G11; items 19 to 21 added.
- **§13:** A8 counts twenty-nine; A12 as fairness; A18 added.
- **§15:** the T and O rows; the workflow build and the `denials` drop; three findings; what workflows do not show;
  trace validation not rerun, and the Lean replays; sixty-one pins.
- **Appendices A to J retained.**

**Edit after the `ToO-rev15` tag (2026.10.12).** §1's descriptor is now "a safe-by-design architecture pattern for
agentic AI collaboration", replacing "an architecture pattern for autonomous multi-agent collaboration that is safe
by design". "Autonomous" is dropped: no principal seats, delegates to or addresses another, and the only cell that
chooses what runs next may only narrow (§2.8, §2.11). "Safe by design" keeps its meaning (glossary §1): containment
checked about the mechanism, never safe outputs. The same sentence changed in the README, the glossary and the
architecture description; the archived revisions and the dated derived files keep the old wording. Nothing else
in this revision changed.

---

## Appendix J. Changes from revision 13

- **State of record repointed** from G9 to G10 (§0, §12, §15). Nine batches recorded, 27 to 35; no amendment pending
  (§0, §9).
- **The header** says what changed between G9 and G10.
- **§0:** the counts; **provisional** as a status this document says wherever it applies; assisted drafting as the
  rule.
- **§2.3, §2.6, §2.7:** the launcher's addendum and the Run profile ratified; what a launch is under ADR-0050.
- **§2.4:** the entry's one form; the `operator` and `emergency` seat kinds.
- **§2.5:** who grants and who denies; revocation without X1's approvals.
- **§2.8:** the Listener labels and delivers the tool list; a person's seats.
- **§2.9:** Run's ingress is four items; ADR-0042 §6 in force; the target read from the entry.
- **§2.10, new:** labels, handles, `clearSet`, the three forbids, the tool list and the entry's schema.
- **§3.1:** the floor in force is the proposed floor's last stage, and is genesis-provisional; floor fitness owned
  and untested.
- **§3.3, rewritten:** one exception; break-glass as an emergency seating; non-composition restated.
- **§4.1, §4.2, §4.4:** break-glass as a lease and its activation as a grant; ADR-0005 ratified; F5.
- **§5.1, §5.4:** the correlator's folds drafted (ADR-0051); the emergency seat not coupled.
- **§7.1 to §7.3, §7.5, §7.8, §7.9:** a promotion seats; the provider's key and the two issued lists; R6, R7 and R8;
  operators as principals; two rows of monotonicity; thirty-six rows and the certified configuration.
- **§7.10, new:** the operator is a principal, and why the record is provisional.
- **§8.2:** eight declared entries added.
- **§9:** where ratification stands; the provisional status and the bootstrap set; the ceremony's two new steps;
  `BreakGlass_A1`.
- **§10, §13:** a break-glass grant ends with its round; A5, A6 and A8 corrected; A15 to A17 added.
- **§11:** floor fitness; the certified configuration; six lessons added to §11.3.
- **§12:** items 1, 2, 3, 7, 8 and 14 brought to G10; items 17 and 18 added.
- **§15:** the floor the reference links; the five stages of 2026.10.05 and six findings; what it does not show;
  trace validation at 82 traces; fifty-seven pins.
- **Appendices A to I retained.**

---

## Appendix I. Changes from revision 12

- **State of record repointed** from G8 to G9 (§0, §12). Batch 26, ADR-0046 E1, recorded; four amendments pending,
  three of them the assistant's and drafted 2026.10.02 (§0, §9, §12 item 3).
- **The header** says what changed between G8 and G9.
- **§2.3:** the reference's lookup, and the only leases for which it answers yes, simulated ones.
- **§2.4:** the mechanism half of the sandbox gap narrowed, not closed.
- **§2.6:** the Run profile drafted; finding 6's successor module carries the correction and is proved.
- **§2.7:** the launcher in the node built, pending; rung-1 leases issued in tests; the ratification run still unrun.
- **§2.9:** ADR-0042 §6's conditions drafted and built, pending: ADR-0034 A2, `RunConfinement.tla`, ADR-0033 A8.
- **§7.9:** Annex B behind the code; the binding table's pending changes.
- **§11.3:** three bullets: a successor's proof, the refinement check, absence on the printed form.
- **§12:** items 1, 3, 7, 11 and 16 brought to G9.
- **§15:** what the reference is and is not; the 2026.10.02 moves and four findings; what it does not show; the
  trace harness's second check; forty-nine pins.
- **Appendices A to H retained.**

**Corrections after the cut, 2026.10.03** (in place; the revision number does not move, as a glossary revision does
not): §7.1's citation of Moon & Varshney §4.6 for the human half of correlated review failure is corrected, since
§4.6 and Appendix B carry the silent-abstention result and say nothing about human reviewers (the 10.02 critical
review's §1); §7.5's "promotion enters `Build(Contain)` enforcement coverage" is replaced with ADR-0024's own
consequence, attribution and authorization and not safety (CR-8, open since 09.16).

---

## Appendix H. Changes from revision 11

- **State of record repointed** from G7 to G8. Counts updated: forty records accepted, two in part, one superseded,
  three Proposed, twenty-two confirmation-required (§0, §9). Four assistant-drafted texts, all ratified, and
  ADR-0046's condition run by the drafter (§0, §9, §12).
- **§1:** the T role names proof beside model checking.
- **§7.9:** thirty-one rows; the prover beside the model checker among what runs; T-0045-31 as Batch 25's dependent
  entry, TLC's row bounding the mutations and witnesses only, and the binding table's proof column and five
  corrections.
- **§9:** ratification at 2026.10.02 and Batch 25; ADR-0046 in the confirmation-required list; the bootstrap
  trigger's two modules proved, with `GenesisSatisfiesFloor`'s shape as a lemma.
- **§11.1:** item 6, the proofs are of the specification; item 7, the corpus's own verifier and its row.
  **§11.2:** MAP 2.3 closed. **§11.3:** five bullets from the proofs.
- **§12:** the open list is G8; item 3 counts four assisted texts; item 7 says what the proofs retire and what they
  leave; item 16 says what runs is not what is proved.
- **§15:** a sentence revision 11 left standing, that bundle signing and Batch 17's two fields were unbuilt, is
  corrected: ADR-0033 A6 built them before G7, and what is not shown is the bundle key's custody.
- **Appendices A to G retained.**

---

## Appendix G. Changes from revision 10

- **State of record repointed** from G6 to G7. Counts updated: thirty-nine records accepted, two in part, one
  superseded, three Proposed, twenty-one confirmation-required (§0, §9). The three assistant-drafted texts are all
  ratified (§0, §9).
- **§2.6:** ADR-0045 cited as ratified.
- **§3.1:** the floor gated six times, the last with proofs; bundle signing implemented at the reference under a dev
  key (ADR-0033 A6); the trusted step at the gate
  is now checked: ADR-0030 A1 in force, the wrapper, the checker and its signature, what the checker does not reach,
  D-0030-2 as the position of a run without the checker. **§3.2:** what a wrong solver could do, past tense.
- **§7.8:** the trusted-base row's record no longer Proposed. **§7.9:** ADR-0045 ratified in Batch 22; the solver's
  row rewritten for the checker; "Not yet ratified" replaced by the binding table and the two rows that changed
  class since.
- **§8.2:** the trusted base no longer Proposed; D-0044-1, D-0045-1 and D-0030-2 moved out of the Proposed-or-pending
  clause and dated.
- **§9:** ratification at 2026.10.01; Batches 22 to 24; three debts struck from the face list; the trusted-base
  declaration in the genesis bundle now that ADR-0045 is in force.
- **§11.1:** item 7 names the checker. **§12:** item 15 rewritten, the checker trusted as written and the gate
  evidence still unsigned.
- **§15:** four moves since revision 9; the A6 addendum; the register at thirty-four and eighteen; the second trace
  run and what it caught; forty-four pins.
- **Appendices A to F retained.**

---

## Appendix F. Changes from revision 9

- **State of record repointed** from G5 to G6. Counts updated: thirty-eight records accepted, two in part, one
  superseded, four Proposed, twenty confirmation-required (§0, §9). The assistant-drafted records named in §0, §9
  and §12. A14 added (§13).
- **§2.4:** each domain's alphabet is its own; `Actuate` replaces `RunInvoke` in the seat-kind bound; Run's profile
  shaped by ADR-0042 §6.
- **§2.5:** the per-round TCB as the derived slice of ADR-0045's table; the `ttl` bound (ADR-0031 A2).
- **§2.6:** the per-rung table flattened to rows; the rung-0 run (ADR-0034 A1) and its finding.
- **New §2.9, Run's alphabet**, from ADR-0040 to ADR-0043: three variants, the carrier shared and no name, no
  terminal variant, the obligations by owner, confinement left Proposed, the checks, and the markings.
- **§3.1:** bundles signed under an issued key (ADR-0044); the solver as the one trusted step and ADR-0030 A1's
  repair; the floor at seventeen policies, gated five times, with `T_persona`. **§3.2:** what a wrong solver can do.
- **§4.1:** Run's effect variants. **§4.3:** ADR-0003 A3 scopes the storage clause.
- **§5.2:** ADR-0021 ratified (Batch 18). **§5.4:** the sequence counts effects; `Consult` exempt; `RunCoupling.tla`.
- **§7.2:** rules carry the keys that vouch (ADR-0025 A1). **§7.8** grows to fourteen layers: bundle and trusted base.
- **New §7.9, the trusted base declared**, from ADR-0045: the rule in ADR-0015's terms, three classes and a refusal,
  rows as premise nodes, the thirty rows, what applying the rule changed, the record's own correction.
- **§8.2:** the trusted base as an axis; five declarations added.
- **§9:** ratification at 2026.09.30; Batches 17 to 21; two records in part; the new kind of debt; the trusted-base
  declaration in the genesis bundle.
- **§10:** `T_persona` and the clock (ADR-0045 finding 2).
- **§11.1:** two items added, the refinement chain and the Dafny verifier. **§11.3:** four lessons from the trace
  harness; the retired name annotated.
- **§12** from fourteen weak places to sixteen: the solver and gate evidence; what runs is not what is checked.
  Items 3, 7 and 9 restated.
- **§15:** Run's three actions; three addenda since revision 9; the register at thirty-three and nineteen; what the
  reference is checked against; what it does not show, extended; forty-two pins.
- **Appendices A to E retained.**

---

## Appendix E. Changes from revision 8

- **State of record repointed** from G4 to G5. Counts updated: thirty-two records accepted, one superseded, fourteen
  confirmation-required, three of them for one amendment (§0, §9). A12 and A13 added (§13).
- **§1:** a principal holds exactly one seat.
- **§2.4:** alphabets bounded by seat kind (B10, B6); the Reader cannot hold `Draft`.
- **§2.5:** `principal` and `seat` determine each other; the reference's per-seat rule and `M_SEAT`.
- **§2.7:** a rung-0 grant may name a profile (ADR-0036 R1); the ladder; the host-run profile.
- **New §2.8, principals, seats and cells**, from ADR-0037: seats and stages, who forms the emission, retention at
  the archetype, the Reader's facts and the rung for conformance, one pair per cell, humans hold one seat.
- **§3.1:** the floor at sixteen policies and three files, gated three times.
- **§5.1 rewritten for ADR-0038**: scoping decided, ADR-0008 superseded; `W(p)`; what the correlator reads;
  placement on fault-domain grounds; any-of and no quorum; the veto roster. **§5.2:** coverage at the gate. **§5.3:**
  the Reader stage.
- **New §5.4, coupling**, from ADR-0039: heartbeat and watermark, `live(o)` in the strict form, R3 scoped to Thinkers,
  coverage across rounds at the grant, the correlator never coupled, collusion uncovered, break-glass coupled, the
  placeholders.
- **§6:** seat-binding values; ADR-0018 reversed in part.
- **§7.1:** veto seats re-homed; A2.2 and A2.3 as tally constants; A2 ratified in genesis.
- **§7.8** grows to twelve layers: seat and detection.
- **§8.2:** two axes added; the five Observer and retention degeneracies; the missing *properties lost* field.
  **§8.3:** ADR-0008 superseded; ADR-0018 added.
- **§10:** collusion on the residual-risk statement. **§11.2:** three gaps annotated.
- **§11.3:** five lessons from the 09.29 checks.
- **§12** from eleven weak places to fourteen: collusion, the placeholders, and the correlator as a noun. Item 3
  restated.
- **§15:** the reference's 09.29 change and third addendum; three findings that needed code; what it does not show,
  restated.
- **Appendices A to D retained.**

---

## Appendix D. Changes from revision 7

- **State of record repointed** from G3 to G4. Counts updated: thirty records accepted, eleven confirmation-required,
  three of them for one amendment (§0, §9). A11 added (§13); A1, A6 and A8 restated.
- **§2.3 rewritten for ADR-0034 §4:** `Contained` has four conjuncts, the fourth is the criterion, and it is
  unreachable for a different reason. Weakest-link provenance numbered by ADR-0035.
- **§2.4:** the hermeticity obligation owned for Wasm tools; the sandbox gap split into a closed design half and an
  open mechanism half.
- **§2.5:** renewal keeps the rung (ADR-0031 A1), with the silent-downgrade case that the records never met in a
  check; the C2 marking for A1.
- **New §2.6, confinement**, from ADR-0034: the failure-direction test, the rungs, the seven clauses, appraisal at
  grant, three verdicts, no silent downgrade at grant and renewal, the session key, the trusted base per rung, and
  what re-attestation does not detect.
- **New §2.7, the launcher**, from ADR-0036 (Proposed): the token outside the guest as the rung-1 binding, a profile
  that declares what it fails, the first profile failing P3, the node-side launcher as the second step.
- **§4.1:** the two positions still identical in strength, with the design half now existing.
- **§6:** lineage as a projection (ADR-0035, Proposed), the exclusion rule, the bound, and where it is enforced.
- **§7.8** grows to ten layers: confinement and lineage.
- **§8.2:** two axes added; the four-orderings warning; the D-0034, D-0035 and D-0036 entries.
- **§10:** `Contained` has no members, with the conditions for a first member.
- **§11.3:** three lessons: an omitted path, evidence that must match the measurement, and a check that refuted a
  record faster than a review.
- **§12** from nine weak places to eleven: the criterion's arithmetic, and rung 1 trusting the operator. Items 1 and
  3 restated.
- **§15:** the reference's one change since revision 7 and the second addendum; assumption count.
- **New §16, the lineage rehearsal.**
- **Appendices A, B and C retained.**

---

## Appendix C. Changes from revision 6

- **State of record repointed** from G2 to G3. Counts updated: twenty-nine records accepted, nine confirmation-
  required (§0, §9).
- **The letters name roles** (§1): the O is a verified floor evaluator plus a bundle engine, Cedar and OPA at the
  reference.
- **§3.1 rewritten for ADR-0030.** Refinement by composition replaces refinement decided at promotion; the floor on a
  verified evaluator, linked; schema S enforced per request; no transpiler; D-0030-1; the bundle revision binding;
  deny reasons; the genesis floor as a gated draft. §3.2 gains the computed classification and the incomparable row.
  **§2.4's SMT sentence retired.**
- **Recusal's authority path corrected** (§2.4): a policy-floor relaxation, per ADR-0022 A1, not a mechanism release.
- **New §2.5, the lease**, from ADR-0031: twelve fields, one live lease, the fence, monotone renewal with bundle, round
  and role fixed, two revocation tools, expiry ordered.
- **§4.1 extended**: decide, order, re-check (ADR-0033 §4); ordering is not authorization; denials recorded but not
  ordered (ADR-0020). §4.3 gains ADR-0003 A1 and A2. §4.2 records ADR-0005's debt from the reference.
- **The clock model** (§10) from ADR-0032: liveness not safety, intervals by failure direction, the `T_irrev` budget;
  `W < L < D` demoted from property to description (§5.2, §11.3).
- **§7.8** grows from five layers to eight: evidence, credential and time added.
- **§11.3** records that the floor now has a non-vacuity gate and TLA+ does not, and the too-coarse-model lesson.
- **§12** from seven weak places to nine: no ratified floor, and trusted replicas. **§13** rewrites A6 and adds A9
  (replicas) and A10 (the timing budget).
- **New §15**, the reference implementation and its eleven findings.
- **Appendices A and B retained.**
- **Erratum (2026.09.25, after the G3 cut).** Four register corrections — "proven"/"proved" to "checked"/"must
  hold" in §3.1, §3.3, §7.2 and §8.1 — per G3 §8 ("No theorem is proved") and the 09.25 critical review
  (CR-25). No decision content changed. Rev 7 is cited by digest in no manifest or accepted record; this
  erratum changes the file's digest.
- **Scrub pass (2026.09.25).** §4.1's "strictly stronger than Moon & Varshney" conditioned on ADR-0022 §6's
  discharge, tracking ADR-0015 E2; until confinement is enforced the two positions are identical in strength
  (09.16 review, CR-1). Revisions 5 and 6 keep the old sentence as frozen cuts.
- **Amendment pass (2026.09.25, ADR-0029 A2 ratified).** §9's exception, trigger, ceremony and cleanup passages,
  §7.1's author-ratified note on ADR-0024, and §12 item 3 rewritten: the entire corpus is independently reviewed
  as a precondition of bootstrap, and the genesis bundle carries the review attestation. The marker exclusion for
  the bootstrap set stands; the no-review consequence is reversed.

---

## Appendix B. Changes from revision 5

- **State of record repointed** from G1 to G2.
- **Findings markers cleared.** Every ⟨S6-n⟩ marker revision 5 carried is resolved; §14 is the ledger.
- **Mechanism corrections** from the 2026.09.23 ratifications: threshold `quorum` and the withdrawal of `"any"`
  (§7.1, §7.3); recusal as a mechanism constant and R3's withdrawal (§2.4, §7.1, §7.3); R9 added as a conditional
  entry; R6 effective; the vote record placed in the consensus log (§4.4); promotion made independent of the Build
  effect-stream scheme (§7.1).
- **New narrative:** the R9 independence result and the too-small-model finding (§7.3); demand type 5 declined
  (§3.3); resignation per custody rung (§2.4); the declaration schema's `kind` and type-change fields, and the
  composition note (§8.1).
- **New sections:** §13 assumptions of use, framed as a safety element out of context; §14 the step-6 findings
  ledger.
- **§12 rewritten** from six weak places to seven, adding author-only ratification of the bootstrap set, the
  unbounded direction of archetype growth, and the limits of the checks themselves.
- **Appendix A retained** as the record of what changed at revision 5.

---

## Appendix A. Changes from revision 4

- **State of record removed.** Ledger, ADR log, open list, genesis plan, and next steps are in G1.
- **Revision 4 §1 (numbering) removed.** It is history, and G1 carries the resulting records.
- **Revision 4 §5.6 and §5.7** (drafted changes; ADR-0025 decomposition) folded into §7 and §8 as design, with the
  queue in G1 §7.
- **New narrative:** §2.3 `Contained`/`Mediated`, §3.2 floor-change table, §3.3 exceptions, §4 the record end to end,
  §7.6 how the regress ends, §9 genesis.
- **Findings markers** ⟨S6-2⟩ to ⟨S6-17⟩ added where records disagree.
- **Recount table and movement table** from revision 4 §7.2 dropped; they are regenerated in step 7.
