# TOPAK compared with other systems

**2026.12.16** · derived · assessment, not a record · design level: what each design commits to, not how well it works
or who uses it · TOPAK basis: Genesis Checkpoint G13 and Theory of Operation revision 17, at `5acae4f` · replaces, as
the current comparison, Part I and §11 of `derived/topak-external-and-competitive-assessment-2026.10.05.md` ("the
October assessment"), whose §7 and §8 on Moon & Varshney's text and on standards are not redone here · prepared by
Claude at the custodian's request of 2026.12.16: "refresh the comparison with other systems"

Nothing here is ratified and nothing here changes a record. The assistant is an Anthropic model, and three of the
subjects (Claude Code, its sandbox and Claude Approvals) are Anthropic products.

---

## 0. What changed

**Most of the October assessment's "alone" claims cannot be repeated as written.** It listed eleven design commitments
that no comparable made. Read again against primary text, four are refuted as worded, six need narrower wording, and
one stands but is weak. Some fell to work published since October. Others were wrong on the day, because a paper was
missed or was cited without being read.

Five sentences to stop using now:

1. *"TOPAK alone treats the author of the policy as Byzantine."* "Subjects, Not Authors" (September 2026) assumes the
   model that drafts policy is fully adversarial. AgentCity (April 2026) has adversarial agents legislating.
2. *"None treats the approver as an object to be governed."* AgentCity sets a quorum floor, rotation and recusal for
   its approvers. Claude Approvals (November 2026) protects the file that says who may approve.
3. *"Nothing published in 2026 does what it does"*, of Moon & Varshney's verified code. Agenra, Tether and L3M now run
   verified decision cores, and LeanGuard's abstract claims one. TOPAK has no refinement to code.
4. *"None models what survives erasure."* An IETF individual draft of September 2026 specifies it.
5. *"No comparable couples admission to a detector's heartbeat."* Metere's runtime (October 2026) grants a lease only
   against a fresh, signed, clean heartbeat.

**What was not found anywhere** is narrower, and it is mostly about how the parts are joined:

- a *proved* floor under the authority that appoints approvers, with that authority modelled as able to issue anything;
- a check of *what a policy change permits*, whose result sends a loosening to a *quorum with recusal*, decided on the
  same ordered log;
- classes of authority fact that erasure may not reach;
- a *behavioural* monitor, placed by a stated rule and able only to deny, whose progress every effect waits on;
- confinement levels ordered by whether a host fault can add authority;
- the sampler and the emission decoder pinned with the model.

"Not found" means these searches did not find it (§10). One list of six is safer in a paper than eleven claims of being
alone, and §2 gives wording for each.

**The field has moved toward TOPAK's subject.** In October, three designs computed something about a policy change. Now
an open OpenShell design approves automatically only inside operator-written ceilings, individual IETF drafts cover
appointing evaluators and checking a replacement policy, and a paper shows that answering a permission prompt can amount
to administering the policy. That is good evidence that the question matters and poor evidence that only TOPAK asks it.

---

## 1. How this was read

Five readers, each a separate Claude agent, took products (two), the papers already in the comparison, a search for
counterexamples, and the AI-control literature. They were told to work from primary text and to say where October was
wrong. The assistant then fetched the sources again and looked up the quotations behind each changed verdict. Every
quotation below was checked that way unless it is marked †, which means only the reader checked it.
Statements without quotation marks were checked less evenly, and those about precedents outside the field (TUF, SLSA,
Kubernetes) rest on the reader alone.

Second checking changed four things. A sentence attributed to "Subjects, Not Authors" is in its first version only, and
the second version's wording is used here. A table on collusion had left out the rows that favour TOPAK's choice (§5).
AgentCity's emergency override was missed by one reader. A statement about who may raise Vault's ceiling rests on a
setup prerequisite, and is given here as an inference.

**Almost every long paper was read in part.** A cell marked ○ for a new design means the opposite was stated or the
thing was plainly absent in what was read; where it was neither, the axis is left out.

**Three lessons from October's errors.** A paper cited but unread (AgentCity) held two counterexamples. "The only one"
was written of an IETF draft when an earlier draft did the same thing. "Escalate rather than deny" was written of a
literature the document said it had not read.

---

## 2. The eleven claims, restated

| # | October's claim, in short | Verdict | Nearest counterexample |
|---|---|---|---|
| 1 | The policy author is hostile | **Refuted** as "alone" | Subjects, Not Authors; AgentCity |
| 2 | A floor bounds the authority that appoints approvers | **Refuted** as "no comparable"; the proved form not found elsewhere | AgentCity; Agent Identity Fabric; TUF, outside the field |
| 3 | A loosening is routed to a governed approver | **Narrow** | Subjects, Not Authors; constitutional-agent |
| 4 | One order over authority, with re-check at apply | **Refuted** | Metere; Commit-Time Authorization; etcd, outside the field |
| 5 | Denials recorded, erasure modelled, a forensic floor | **Refuted** in its middle part; the never-erasable classes not found elsewhere | Agent Audit Trail draft |
| 6 | Separation of duties as seats, people included | **Narrow** | AgentCity; EP-QUORUM; ContextNest |
| 7 | Deny-only detection, placed by rule, coupled by liveness | **Narrow**; one sentence refuted | Metere; synchronous monitoring |
| 8 | Confinement as a ladder by failure direction | **Narrow** | Kubernetes agent-sandbox; Airlock |
| 9 | The model pinned, decoder included | **Narrow** | FlashProve-Next; Agent Manifest |
| 10 | Monotonicity as a design-wide discipline | Stands, and is **weak** | None counts layers; the count is the author's own |
| 11 | Labels by declared source, handles, no second model | **Narrow**, close to refuted | Agenra |

### 2.1 The policy author is hostile

*Subjects, Not Authors* (arXiv:2609.30614v2) calls the model in every agent "Assumed fully adversarial: injected,
misaligned or both", and its rule is that "an agent is a subject of the governance plane, never an author of it". In
AgentCity (arXiv:2604.07007) agents write the operating rules, and the threats include agents who "collude to manipulate
legislative votes".

They stop short in different places. The first trusts the human approver, who is "Honest, but attention is finite". The
second tolerates compromised adjudicators up to a bound, but says it "does not address the meta-governance question: who
governs the adjudicators?"

> **Wording a paper can use.** "TOPAK assumes that the agents which write its specifications, policy and floors are
> hostile, and that the voters who approve them may be too. Others assume a hostile author. We found none that also
> places the appointing authority in the model and bounds it by a proved floor."

### 2.2 A floor under the appointing authority

AgentCity's quorum floor "is enforced at the contract level", so that an attempt to set the quorum below it is reverted,
and its default is five. It also has a hole: when too few unconflicted adjudicators are active, "a single
senior adjudicator" may "exercise unilateral emergency authority". Agent Identity Fabric (arXiv:2612.25435) bounds a
stolen provisioning identity: "that identity cannot commit an edge that widens its parent's scope or raises its ceiling,
remove a revocation record, or undo an agent revocation". Outside the field, The Update Framework has long required a
threshold of the old root keys to approve the new ones.

> **Wording.** "The authority that appoints approvers is modelled as able to issue anything, and a small floor with a
> mechanized semantics bounds what its issuances can do. Others bound their approvers by contract or by key threshold.
> We found no other proved bound."

### 2.3 A loosening goes to a governed approver

October said that elsewhere "the approver is a configuration value". Subjects, Not Authors has "A deterministic
classifier over the diff", and "Flagged diffs go to elevated review by two approvers". The classifier covers changes to
itself. The constitutional-agent library requires a ratifier who is a different principal from the proposer and derives
the required level from the configuration paths touched. Agent Control as Code (arXiv:2612.03493) computes
"authority-contraction/expansion witnesses" before approval.

> **Wording.** "The change is compared with the floor in force by what it permits, not by which text or path it touches,
> and a loosening needs a quorum from which its author is recused. The vote is ordered on the same log as the grants it
> affects. We found each part elsewhere and not the combination."

### 2.4 One order over authority

This was the clearest loss. Metere's runtime (arXiv:2610.33318) keeps the roster, the evictions, the policy version and
the leases on one Tendermint chain. A policy change moves the epoch, and "Each increase clears every lease". A lease
"never outlives the membership and policy it was granted under", and "an approval given under one policy cannot be
replayed under another". **Its chain tolerates Byzantine coordinators. TOPAK's log tolerates crashes only** (ADR-0045),
and at G13 is modelled and checked, not proved.

Commit-Time Authorization (arXiv:2607.10487) "validates authority atomically with the effect", with Lean proofs. ACCA
(arXiv:2611.05632) says outright that "fresh evidence, current authority, and commit-time checks are not unique to
ACCA". etcd has long rejected a request whose auth revision is older than the one in force when it is applied.

October also misread Zhu & Wang (arXiv:2610.00347). Its ledger is "the linearization authority for every population
change", so its order covers a population and not only a lineage.

> **Wording.** "TOPAK puts promotion votes, anchor issuances, erasures and emergency seats in the same order as leases."
> Claim the list, not the ordering or the re-check, and cite Metere for a Byzantine-tolerant chain.

### 2.5 Denials, erasure and the forensic floor

The Agent Audit Trail draft (draft-sharif-agent-audit-trail-06, 2026.09.29) says an erased record "MUST be replaced with
a tombstone record that preserves chain integrity", lists the fields it keeps, and says that "an agent key SHOULD NOT be
authorised to tombstone records about its own actions". That separates legibility from immutability and says what
survives. A lifecycle framework of December 2026 (arXiv:2612.22059) tabulates what remains visible for each artefact,
marked "designed; not measured". Neither exempts any class of fact from erasure, in what was read.

> **Wording.** "Six classes of authority fact survive erasure by rule, and erasure is itself a decision in the order."

### 2.6 Separation of duties among people

EP-QUORUM (draft-schrock-ep-quorum-04) requires that "One human MUST NOT fill two slots" and that no one approves what
they initiated. In ContextNest (arXiv:2607.02116), "even a Reviewer-level steward cannot approve a version they
themselves authored". AgentCity's rules "bar adjudicators whose principal address is associated with a participating
agent". SLSA's source requirements say much the same for code.

> **Wording.** "A seat's kind fixes which actions its holder can express." Do not claim separation among people as new.
> The operator design is provisional, and its first lease by quorum is unbuilt.

### 2.7 Detection

Metere grants a lease "only against a fresh heartbeat signed by the node's hardware key with status clean", and "A dirty
heartbeat is itself the eviction evidence". The detector watches the device, not the agent's behaviour. AI Containment
(arXiv:2612.10171) checks the "availability of monitoring and integrity checking" before an agent runs, and "any missing
or failed check withholds authorization". The AI-control literature is in §5.

> **Wording.** "No effect is admitted until a monitor of behaviour, which can only deny, has shown progress to within a
> fixed bound." Say that holding every action for the monitor is older and stricter, and that nothing about how well
> TOPAK's monitor detects has been measured.

### 2.8 The confinement ladder

October said "Containment runtimes ship one rung". Kubernetes agent-sandbox delegates isolation to gVisor or Kata
Containers, so a deployment can choose. Airlock (arXiv:2611.31010) lets a third party verify that a request "comes from
an agent confined by an attested Airlock cVM under a known policy". Airlock is built on a development board. TOPAK's
attested rung is simulated.

> **Wording.** "Levels are ordered by whether a fault in the host can add authority, and an agent below its declared
> level is refused and never granted a lower one." The ordering is the contribution, not having levels.

### 2.9 The pinned model

FlashProve-Next (arXiv:2611.33741) commits to weights, hidden system prompt and delimiters under one identity and proves
each reply against it, which is stronger than attesting at grant. It says: "We do not check that a reply token was
selected by any sampling rule". Agent Manifest binds prompt, policy, tools and model hash, and a search of its
specification found no mention of sampling.

> **Wording.** "The sampler and the emission decoder are part of the model's pinned identity." Lineage computed from the
> log is Proposed (ADR-0035), and should be marked so.

### 2.10 Monotonicity

Nothing found states the rule at as many layers (twenty at revision 17, four of them from Proposed records). But the list
is the author's, and nobody outside can count a rival's. Metere has a design-wide form of its own: "Every path that
loses certainty ends in refusal". Present it as a discipline that organises the design, not as a distinction.

### 2.11 Labels and handles

Agenra's second version (arXiv:2608.22868v2) has "Labels come from registered sources and transfer rules". Its agent
works with handles, and "the adapter recovers their values and tracks their sources". The rules run in "a compiled Lean
core whose functions carry proofs". It traces each value, which is finer than TOPAK's one set per round.

> **Wording.** "The bytes of a withheld item never enter the guest, and two labels are reserved by the floor so that no
> bundle can loosen them." Whether Agenra also withholds the bytes was not stated in what was read.

---

## 3. The matrix, updated

Legend as in October: **●** a structural commitment · **◐** partial, optional or out of path · **○** absent · **—** out
of scope by intent. A letter marks a changed or re-noted cell. Every other cell, and its note, stands as in the October
assessment's §2.

| Axis | TOPAK | Moon & Varshney | OpenShell, Sentry | Temporal | AgentCore, Dogwood | CaMeL, CaMeLoT | FIDES | MS AGT | Progent | OBPE | EBL-Core |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **A1** Model out of the trusted base | ● | ● | ◐ | — | ● | ◐ | ◐ | ○ | ● | ● | ● |
| **A2** Closed, typed action alphabet | ● | ● | ◐ | ○ | ◐ | ● | ○ | ○ | ◐ | ◐ | ◐ |
| **A3** Semantic judgment can only subtract | ● | ● | ○ | **—→○** f | ◐ | ● | ● | **○→◐** k | ◐ | ● | ● |
| **A4** Policy tier with mechanized semantics | ● | ● | ◐ c | ○ | ● | ◐ | ○ | ◐ | ◐ | ◐ | ◐ |
| **A5** Composition is monotone (later layers only narrow) | ● | — | ○ d | — | ◐ | ● | ● | **○→◐** l | ◐ | ● | ● |
| **A6** Policy *change* governed and classified | ● | ○ | ◐ e | ○ | **○→◐** g | ○ | ○ | ◐ | ● n | ○ | ◐ |
| **A7** Authority over the rule-makers (anchor, rules floor) | ● | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| **A8** Separation of duties among agents | ● | ○ | ○ | ○ | ○ | ◐ | ◐ | ◐ | ○ | ○ | ○ |
| **A9** Total order over authority-changing decisions | ● | ○ | ○ | ◐ | ○ | ○ | ○ | ○ | ○ | ○ | ◐ |
| **A10** Denials in the record | ● | ○ | ● | **○→◐** f | **●→◐** h | ◐ | ◐ | ● | ○ | ● | ◐ |
| **A11** Erasure and legibility modeled | ● | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| **A12** OS / guest confinement | ● | ◐ | ● | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| **A13** Attested confinement | ● | ○ | ◐ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| **A14** Provenance / data flow on arguments | ● | ○ | ○ | ○ | ○ | ● | ● | ○ | ○ | ◐ | ○ |
| **A15** History-dependent policy | ◐ | ◐ | ○ | — | ● | ● | ○ | ◐ | ○ | ◐ | ○ |
| **A16** Detection placed by rule, deny-only, cross-family | ● a | ○ | ◐ | ○ | ○ | — | — | ○ | ○ | ○ | ○ |
| **A17** Model identity pinned | ● | ○ | ○ | ○ | ○ | ○ | ○ | ◐ | ○ | ○ | ○ |
| **A18** Verification object is the mechanism | ● | ● | ○ | ○ | **○→◐** i | ◐ | ○ | ○ | ◐ | ◐ | ○ |
| **A19** Refinement to running code | ○ | ● o | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| **A20** Durable, replayable execution | ◐ | ○ | ○ | ● | ○ | ○ | ○ | ◐ | ○ | ◐ | ○ |
| **A21** Trusted base declared row by row | ● | ● | ◐ | ○ | ○ | ◐ | ◐ | ○ | ○ | ◐ | ○ |
| **A22** Delegation chains modeled or refused in a record | **○→◐** b | — | ◐ | ○ | **○→◐** j | ○ | ○ | **◐→●** m | ○ | ○ | ○ |

a. Built in part: since 2026.12.08 the reference has a scripted Observer that reads what it watches and refuses by fixed
   rules (ADR-0033 A21). No correlator and no model Observer exists. Placement by lineage is Proposed.
b. A position now exists, Proposed: "No principal grants another" (ADR-0054 §2), and sub-agents are cells of a promoted
   workflow. The command-chain overlay (ADR-0059 to ADR-0068, Proposed) would permit delegation, outside the archetype.
c. Cedar is a second policy language in development builds, with a symbolic analyzer merged on 2026.12.16: "Nothing
   calls the analyzer yet besides a startup log of its availability."
d. ○ as built: a global policy replaces a sandbox's own. RFC 0020 (open) would add operator ceilings.
e. October said "no authority routing". Wrong when written: an opt-in mode "approves a proposal when OpenShell's risk
   checks find nothing to flag" and leaves the rest to a person.
f. The Temporal Agent Kit only, which "puts a model in the seat, via one fast typed judgment" when switched on. Its
   denials are in workflow history; a rejected Update still leaves none.
g. A judgement call. Creating or updating a policy checks the whole resulting engine by default and fails on findings.
   Nothing compares the result with the policy it replaces, and an update is an "in-place replacement".
h. "Gateway application logs don't include policy decisions". They are in metrics, and in traces when enabled.
i. Dogwood, the language: a Lean specification with proofs, against which the engine is tested and not proved.
j. The caller and session are carried across hops and not narrowed.
k. Corrections to October, true then too. The toolkit's specification says a policy must treat model annotations as data
   and "MUST NOT let them widen authority". Nothing found enforces that on the policy's author.
l. Manifests merge additively, and "A conflicting duplicate definition MUST fail closed."
m. "Every delegated capability MUST exist in the parent's capability set".
n. The rule stands. Its check had two faults, fixed on 2026.11.16 and 2026.11.18, through which some changes that did
   not narrow were accepted as narrowing.
o. Still the only ●, but three designs are now partway or claim to be; see the next table and §4.

### 3.1 Designs to add

Placed from the parts read. Axes not listed were not stated there.

| Design | ● | ◐ | ○ |
|---|---|---|---|
| **Metere's runtime**, 2026.10 | A1, A9, A10 | A2, A6 (approval bound to the epoch, unclassified), A7 (a floor on roster size only), A13 (device integrity), A15, A16 (a device detector), A18 (TLC, one block height), A21 | A4, A8, A12, A19 |
| **Subjects, Not Authors**, 2026.09 | A6 | A8 (two approvers), A22 (designed, not evaluated) | — |
| **AgentCity**, 2026.04 | — | A1, A6, A7 (emergency override; nothing proved), A8, A9 (on chain), A16, A21, A22 | A12, A13, A19 |
| **Agent Identity Fabric**, 2026.12 | A1, A5, A10, A22 | A2, A6, A7, A8, A9 (reads are cached) | A18, A19 |
| **Agenra v2**, 2026.10 | A1, A4, A5, A14, A15, A18, A21 | A2, A6, A19 (the Lean core is deployed; the Python bridge is trusted) | A7, A12 |
| **Tether**, 2026.11 | A1, A4, A5, A14, A15, A18, A21 | A2, A12, A19 ("a single definition serves as both the runtime monitor and the formal specification"; action inference is trusted) | A6, A7 |
| **Airlock**, 2026.11 | A1, A10, A12, A13 | A4, A16 (placement), A21 | A7, A19 |
| **Commit-Time Authorization**, 2026.07 | A1, A18 | A4, A9 (re-check, no order) | A7, A11, A12, A19 |
| **Agent Audit Trail draft**, 2026.09 | A10 | A11 | — |

**Reading the matrix.** October's "Across rows A7 and A11, TOPAK is still alone" no longer holds: A7 has three
partial answers and A11 one. On A9 Metere is level, and stronger against Byzantine replicas. TOPAK is the only design in either
table with ● on A7 or A11. On A19 it has ○ beside a group that does not.

---

## 4. What moved, system by system

**OpenShell and Sentry.** RFC 0020 (PR #4564, open) is the nearest published design to TOPAK's Build path. A grant "that
falls inside every ceiling that applies to the sandbox is approved automatically". "A removal that counts as widening,
and the removal of a denial, always need an operator." A grant "commits only if those ceiling versions and both revisions
are still current". Its own status table marks these parts "Planned". Who governs the operator is not asked. Of the three
pull requests October watched, #4171 merged on 2026.10.06, and #4217 and #4219 are still open. NVIDIA published Sentry's
design on 2026.10.21: it "sits on the node's only path to the model" and its telemetry is attested. The post does not say
what happens when Sentry fails, nor that it can only deny.

**AgentCore and Dogwood.** The two pages October had not read hold no version, approval or change classification. AWS
now advises putting a model's score on the permit: "a single permit that holds only while the score stays low both grants
the action and gates it". Dogwood's Lean specification weakens October's reason for preferring folds fixed by release,
since a declared condition is now checked against a proved semantics. Dogwood itself lists as not covered "How a control
plane checks a change before it deploys it".

**Microsoft.** Beyond the corrections in §3, the toolkit re-checks an approved action just before it runs. Entra lists
permissions that even an administrator cannot consent to give an agent. Microsoft sets that list, and it is the closest
thing to a floor over the approver in a product.

**Claude Approvals** (beta, 2026.11.23, pull requests only). A policy file says who may approve a path, whether authors
count and whether a model may. While a change to that file is open, Approvals "applies none of its rules. The rules on
the default branch decide for that pull request." That is governance of the approver, in a product. Not found: a test of
whether a change loosens, exclusion of the author by default, a bound on the owner who can switch it off, or an ordered
log of the decisions. A protected file normally needs a person with write access, and "That person can be the pull
request's author".

**Claude Code.** Auto mode has "a classifier model reviews actions instead of you". An organization's hard deny holds:
"Neither the classifier nor user intent can override it". Its softer tier can be overridden by a developer, and October's
"lower scopes may only narrow" is wrong for several keys. "When Answering Is Administering" (arXiv:2611.32195) found that
Claude Code checks only updates that add or replace allow rules, so an answer that deletes a deny passes: "the right to
answer a prompt has become the right to administer the policy".

**Models as approvers.** October counted two products. It is now common, and in Codex's desktop app "Approve for me is
the default for Codex". Google went the other way: its model-judged policies are "strictly an additive DENY-only
defense-in-depth layer", which is TOPAK's rule in a product, and October did not credit it.

**Verified code.** Agenra: "a compiled Lean core checks every call before Python invokes the tool", and "none verifies
the complete integration". L3M (arXiv:2610.19591) proves that a child's grant never exceeds its parent's, and says
"There is no session-wide safety theorem". Each states what it leaves unproved. LeanGuard (arXiv:2611.02332) was read in
abstract only.

**Other papers.** FORGE is at a fourth version, with provenance across agents, and enforces "the deployed Datalog policy
by construction". Mandate is now LeastPilot, with its whole loop built and its ceiling still ungoverned†. SAGA-BFT
(arXiv:2605.12364) puts policy changes and revocations through consensus. No new version of Moon & Varshney, OBPE,
EBL-Core or CaMeLoT was found.

**Protocols.** October said of pinned tool descriptions that "the protocol declined it". The MCP proposals were closed on
procedure, one so that it could go through a working group, and a new pinning draft is looking for a sponsor. No
released specification read pins them. On delegation, October called one IETF draft "the only one" that only narrows
downstream. draft-asor-wimse-agent-delegation-chain-00 (2026.08.27) already did. Individual drafts of December 2026 say
"An evaluator cannot appoint itself" and "A replacement policy SHOULD be checked for refinement of the policy it
replaces". They are one person's, patent-pending, and have no working group's backing.

**Vault.** October called its ceiling the most an agent can ever hold. It is "used to limit permissions only in
on-behalf-of requests". That an administrator may raise it is inferred from the setup guide.

---

## 5. The AI-control literature

October set this work aside because its monitors "escalate rather than deny". **That was wrong.** Blocking is an
ordinary response in it: a 2026 roadmap from Google DeepMind (arXiv:2607.13087) lists blocking as "Prevent the flagged
action from being executed or submitted", and a 2025 protocol audits "if either monitor surpasses its respective
threshold" (arXiv:2504.10374). What was not found is TOPAK's rule that no finding, and no judge, may ever permit.

| TOPAK's idea | Where the literature stands |
|---|---|
| An effect waits on a live monitor | Older and stricter: "Each agent action is blocked until the monitor has processed that action" (arXiv:2512.22154), at a latency it calls prohibitive. TOPAK allows up to `K` unread. Its construction (heartbeat, watermark, bound, coverage to the seal) was not found |
| A dead or cut-off monitor | TOPAK is ahead of the protocols read: it models the case and refuses |
| Planted records (ADR-0080) | Published first. Shlegeris (Redwood, 2024.09) describes building "synthetic attacks by taking real contexts and modifying them minimally" and repeating it through deployment. A 2025 safety case plants for human auditors too (arXiv:2501.17315) |
| A fixed canonicalizer (ADR-0080) | Tested, with mixed results; below |
| Monitors of different lineage (ADR-0081) | Suggested as a guard against collusion: it "could reduce collusion" (arXiv:2607.13087). The evidence that it improves detection conflicts; below |
| How well a monitor detects | The literature's main subject: safety against usefulness, false positives, audit budgets, adaptive red teams. TOPAK has no figure for any Observer |

**The canonicalizer.** One study (arXiv:2602.20628, Table 2) compares a deterministic minifier with a model's summary,
where the agent and its monitor are the same model. Safety with the untrusted monitor alone, in percent:

| Collusion strategy | Tasks | Nothing | Minifier | Summary |
|---|---|---|---|---|
| Recognising its own style, fine-tuned | APPS | 26.4 | 26.1 | 68.8 |
| | BigCodeBench | 11.1 | 68.6 | 73.0 |
| An agreed signal | APPS | 50.9 | 76.3 | 82.0 |
| | BigCodeBench | 6.7 | 13.3 | 91.7 |
| Coordinating with no agreed signal | APPS | 71.4 | **96.0** | 91.7 |
| | BigCodeBench | 73.2 | **95.0** | 87.8 |

The authors conclude that minifiers "have been found to be relatively ineffective on their own. Therefore T needs to be
used for paraphrasing", where T is a trusted model. ADR-0080 refuses a model there. The last two rows favour ADR-0080's
choice. Two strategies are left out of the table: self-recognition without fine-tuning, where every treatment left safety
above 84%, and a combination of the first two, which follows the first. No row tests ADR-0080's own case, where agent and
monitor differ in lineage, and the records there are code.

**Lineage.** Against a detection benefit: "cross-lineage panels detect no better (permutation p = 0.13)"
(arXiv:2608.16190), and "an off-lineage monitor catches 19% of attack attempts where an in-lineage monitor catches 41% at
the same audit cost" (arXiv:2607.06596). For it: "four-monitor cross-vendor ensembling lowers evasion to 3.5% without
eliminating correlated misses" (arXiv:2602.05066). The first two are single-author studies, and neither tests collusion,
which is the better reason for the rule.

---

## 6. Where TOPAK is behind or exposed

Revised from October's §5. Items that are only "not built" are in G13 §8.

1. **No refinement to code.** The gap is wider because the comparison group is larger. At G13, 96 of 100 traces replay
   through the operational model. That is evidence against drift, and not a refinement.
2. **No measured detection.** New here. A reader from the AI-control field will ask this first, and the answer is that
   no detection rate, false-positive rate, budget or red-team result exists.
3. **Replicas tolerate crashes, not lies.** Metere and SAGA-BFT have designs that tolerate Byzantine members.
4. **Delegation is refused in Proposed records only**, while products and IETF drafts build attenuating chains.
   October's "no record states whether that is the position" is overtaken.
5. **Provenance is per round.** Agenra, FORGE, CaMeL and FIDES are finer.
6. **History reaches policy as fixed folds.** October's reason, that a declared fold is checked by nothing, no longer
   holds against Dogwood. What remains: its running engine is not proved to match, and the condition is still written by
   the author TOPAK distrusts.
7. **Attested confinement is simulated**, and Airlock's is built.
8. **No liveness is proved.** October's "No liveness property anywhere" is overtaken: one leads-to property is checked.
9. **The trusted base is long**, at thirty-seven rows.
10. **Everything is one author's, unreviewed, and undeployed.** Several comparables are products.

---

## 7. The feature list's other rows

Rows 1 to 11 of §13.1 in `derived/topak-feature-list-2026.11.11.md` repeat the claims of §2. The other sixteen:

| Row | Verdict | Reason |
|---|---|---|
| 12 Judgment can deny, never admit | **Refuted** | October's own matrix gives axis A3 a ● to five other designs. Google's deny-only layer is another |
| 13 Enumerated trust | Narrow | Tether lists its trusted base. One admission rule for every row was not found |
| 14 Computed theorem inventory | Not refuted | One search |
| 15 Passive e-stop | **Refuted** | HBHC (arXiv:2605.20704): "When heartbeat generation ceases, all descendant credentials become unusable" within a bounded window |
| 16 HOOTL as a distinct state | Not refuted | One search |
| 17 A tool never describes itself | Narrow | Pinning descriptions is recommended practice. TOPAK's mechanism renders them |
| 18 History only as mechanism folds | Narrow | The refusal is the distinct part |
| 19 Capability removed, not mediated | Not new | CaMeL's plan language does it |
| 20 An emergency elevates a person | Not new; its proof stands | Break-glass practice; AgentCity |
| 21 Policy outside, bounded by a verified floor | **Refuted** | Tether proves that a required policy's denial holds "regardless of local rules" and of granted policies |
| 22 The solver trusted for nothing | Narrow | Agenra: "so the proposal need not be trusted" |
| 23 Clocks buy liveness, never safety | Not new | Fencing. It does separate TOPAK from Metere and HBHC, which rely on clocks |
| 24 No bearer token on the guest channel | **Refuted** | Agent Identity Fabric binds its token to a client certificate and a proof of possession |
| 25 Collaboration, not autonomy (Proposed) | Not refuted as a whole | Refusing delegation with a proved budget bound was not found |
| 26 Detection as recomputable folds (Proposed) | Narrow | AgentCity computes collusion measures over recorded rankings† |
| 27 The round as unit, no persistent memory | Not refuted | One search |

**For the paper inventory's shortlist** (§26 of `derived/topak-research-paper-inventory-2026.12.16.md`): contributions 1
(the governed author), 4 (detection) and 5 (labels) need the narrower wording of §2. Contribution 3 needs Tether cited
beside it. Contribution 2 is a discipline and not a distinction. Contributions 6 (degeneracy and the theorem inventory)
and 7 and 8 (method and practice) met no counterexample, but 7 and 8 were not searched for here.

---

## 8. Findings against TOPAK's own records

None is applied. Each is the custodian's to decide, and each has a row in the findings ledger.

| ID | Finding | Where |
|---|---|---|
| FC-1 | "Fails open against collusion, and only against collusion" is too strong. An Observer that is honest and misses something, or is deceived by what it reads, also fails open with a fresh heartbeat and a full watermark. Truer: fails open against any Observer that reports progress and finds nothing | ADR-0039, Consequences |
| FC-2 | "More Observers never lower safety" is true of authority, since a finding only subtracts. It is not a result about detection, and the sentence does not say which it means | ADR-0038 §5; ToO §5.1 and §7.8 |
| FC-3 | The detection benefit of a different lineage is stated and unmeasured ("can raise detection if its lineage is independent"; "Sharing a family is a shared blind spot"), and outside evidence conflicts (§5). Guarding against collusion is the better-supported reason | ADR-0038 §5; ToO §5.1; ADR-0081 |
| FC-4 | Planting and jamming work "only as a pair" is not what the source shows. Planting without jamming already gave 57.5% safety against 78.6% with it, for one strategy (arXiv:2312.06942, Table 6) | ADR-0080, Context |
| FC-5 | The choice of a fixed canonicalizer over a model has published measurements for and against (§5), and the record cites none. It should state the price it accepts | ADR-0080 §6 |
| FC-6 | "No paper was read." The evidence of §5 bears on the record's central rule and should be weighed before ratification | ADR-0081, Provenance note |
| FC-7 | Planting through deployment, fitting plants to real records, and a non-model normalizer were all published before the record, which credits them through one reading of one paper | ADR-0080, Context |

Outside evidence also supports a limit that a record already states. ADR-0047 §8 says a promotion can loosen the label of
some sources without the floor noticing. Subjects, Not Authors measured the same hazard: six edits that only reclassified
a field all changed what was authorized, and a classifier reading the policy text passed all six.

---

## 9. Corrections to the October assessment

That file is frozen and stays as it is. Where the two disagree, this one is current.

| October | Correction |
|---|---|
| §0: no comparable governs the approver | Wrong then (AgentCity) |
| §3.1: nothing published in 2026 does what Moon & Varshney does | Overtaken |
| §3.2 and §1: Sentry undescribed; footnote 13: no routing in OpenShell | Overtaken; wrong then |
| §3.6: the toolkit is "the plainest opposite of TOPAK on A3" | Overstated |
| Footnote 3: its trust score can include a semantic classifier | Not confirmed† |
| §3.7: the MCP protocol declined description pinning; SEP-2793 and SEP-2809 open | Wrong; since closed |
| §3.8: lower scopes may only narrow | Wrong for several keys |
| §3.9: one draft is the only narrow-only delegation; Vault's ceiling is an absolute maximum; FORGE at v3; Mandate's later phases not started | Wrong then; wrong; overtaken; overtaken |
| §4 item 4: Zhu & Wang fence per lineage | Wrong: one order per population |
| §4 item 7 and §12: AI-control monitors escalate rather than deny | Wrong |
| §11: AgentCore records decisions in gateway logs | Wrong: metrics and traces |

---

## 10. What could not be checked

- Claims marked † were checked by the reader that reported them and not a second time.
- "Not found" is bounded by the searches: about thirty-five web queries and some twenty-five arXiv queries since
  2026.10.05, most with one wording. One arXiv query, on attestation, failed and was not repeated. Product documentation
  was sampled.
- Papers that cite CaMeL and Progent were screened by title only. IETF drafts were chosen by title from a long list.
- Not read beyond an abstract: LeanGuard, TrustBound, EBDP, VEPA. Not read beyond a version check: CaMeL, OBPE. Seen and
  not assessed: TAP (arXiv:2612.19882), DelegateGuard (arXiv:2610.16005), LinEra (arXiv:2611.18133).
- Not re-read: Temporal Worker Versioning, Restate's and DBOS's older pages, Cloudflare Dynamic Workers, Model Armor.
- Precedents outside the field (TUF, SLSA, etcd, break-glass practice) were looked for only where a claim needed one.

---

## Sources

All read 2026.12.16, in part unless marked. arXiv papers are at `https://arxiv.org/abs/<number>`.

**Papers.** 2312.06942v5 · 2501.17315v1 · 2504.10374v1 · 2504.11703v3 (version) · 2512.22154v1 · 2602.05066v3 ·
2602.16708v4 · 2602.20628v2 · 2604.07007v1 · 2605.09045v2 (version) · 2605.12364v1 · 2605.20704v1 · 2607.02116v2 ·
2607.06596v3 · 2607.10487v2 · 2607.13087v1 · 2608.16190v1 · 2608.22868v2 · 2609.11596v1 · 2609.18674v1 · 2609.21284v1 ·
2609.30614v1 and v2 · 2610.00347v1 · 2610.00349v1 · 2610.19591v1 · 2610.33318v1 · 2611.02332v1 (abstract) ·
2611.05632v1 · 2611.25599v1 · 2611.31010v1 · 2611.32195v1 · 2611.33741 · 2612.03493v2 · 2612.10171v1 · 2612.22059v1 ·
2612.25435v1 · Shlegeris, "How to prevent collusion when using untrusted models to monitor each other", Redwood
Research, 2024.09.25, https://redwoodresearch.substack.com/p/how-to-prevent-collusion-when-using

**Internet-Drafts.** draft-sharif-agent-audit-trail-06 · draft-schrock-ep-quorum-04 ·
draft-asor-wimse-agent-delegation-chain-00 · draft-niyikiza-oauth-attenuating-agent-tokens-02 · draft-ietf-wimse-aims-01 ·
draft-das-evaluator-appointment-authority-00 · draft-das-agent-policy-activation-audit-00, each at
`https://www.ietf.org/archive/id/<name>.txt`

**Repositories.** github.com/ai-openshell/openshell at 507c41f, with pull requests 4171, 4217, 4219, 4564 (head 6ada869)
and 6283 · github.com/dogwood-policy/dogwood at eea59a0 · github.com/microsoft/agent-governance-toolkit at f6b9a92, and
at aa52fe1 for its text before October's assessment · github.com/temporal-community/temporal-agent-kit at f382c15 ·
github.com/hashicorp/web-unified-docs at 7f12152 · github.com/sunblaze-ucb/progent commits 0d7ea074 and 3e797539 ·
github.com/modelcontextprotocol/modelcontextprotocol proposals 1766, 1913, 2643, 2793, 2809, 2848, 3140, 3452 ·
github.com/etcd-io/etcd at 83327da · github.com/kubernetes-sigs/agent-sandbox at 6176a8f ·
github.com/agentrust-io/agent-manifest at d3bfd0d · pypi.org/project/constitutional-agent 0.8.1

**Product pages.** developer.nvidia.com/blog/inside-nvidia-sentry-secure-ai-agents-at-runtime ·
docs.aws.amazon.com/bedrock-agentcore/latest/devguide (policy pages) · code.claude.com/docs (approvals, permission modes,
auto mode, sandbox administration) · learn.chatgpt.com/docs (auto-review, managed configuration) ·
docs.cloud.google.com/gemini/platform/govern/policies/semantic-governance-overview · learn.microsoft.com/entra/agent-id

**This repository**, at `5acae4f`: the October assessment; `checkpoints/topak-genesis-checkpoint-G13-2026.12.16.md`;
`narrative/theory-of-operation.md`; ADR-0033, ADR-0038, ADR-0039, ADR-0045, ADR-0047, ADR-0054, ADR-0080 and ADR-0081, each
in the sections cited.
