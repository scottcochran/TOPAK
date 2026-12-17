# TOPAK — Inventory for a research paper describing the pattern

**2026.12.16** · a working inventory, not a record: it decides nothing, and where it and the records disagree, the
records win · assembled against the tree at `fcea5cd` (2026.12.14, after Batch 42) and brought up to Genesis Checkpoint
G13, at `734e75d` (2026.12.16), as the next section says

**Drafted by the assistant** at the custodian's request of 2026.12.15: "collect an inventory of design choices,
modelling principles and practices, policy choices, etc which might be included in a research paper describing the
pattern". Which rows a paper uses, and how it frames them, is the custodian's to decide. Every selection, grouping
and row name here is the drafter's. Revised the same day at the custodian's second request: "add rows for ADR-0082
and ADR-0083", now §15, and split "rejected and conceded into separate fields for clarity".

**Brought up to G13 on 2026.12.16**, at the custodian's word, when it was dated. The drafter read G13, but not its §9,
and the Theory of Operation, revision 17, at the sections the rows cite most (§0, §5.4, §5.5, §5.7, §7.8, §12, §13),
and changed the rows whose standing, count or limit it found them to move. ADR-0084 to ADR-0086 gained rows (no.1 to
no.8, in §9), the method three (fm.35 to fm.37), and the limits two (lm.17, lm.18). **This was not a second reading of
the other rows**, and §27 says what was checked by program and what was not.

**How it was assembled.** The assistant read the record index, the architecture description (§1 to §4, §8 to §11),
the Theory of Operation (§0, §1, §7.6 to §7.9, §8 to §13), the two position papers, Part I and Part III of the
2026.11.11 feature list, and G12 §5 and §8. Four subagent sessions of the same model read the rest and returned
lists: ToO §2 to §4 with `floor/` and `policies/`; ToO §5 to §7, §15 to §17 with ADR-0080 and ADR-0081; the formal
layer (`spec/`, ADR-0046, ADR-0053, ADR-0057, ADR-0058, ADR-0077, the two formal skills, the 2026.11.19 practice
assessment); and the governance layer (ADR-0029, ADR-0033, ADR-0070, ADR-0071, ADR-0078, ADR-0079, `findings/`,
`checkpoints/`, `manifests/`, the guides, the project skills, CI). The drafter read ADR-0082 and ADR-0083 for §15.
Most records were read by their status line,
decision text and options table, not whole. **No row was checked against its source by a second reading**, and no
reader other than the drafter has seen this file. §27 lists what was not read and the numbers that differ by date.

**This is a selection.** The [2026.11.11 feature list](topak-feature-list-2026.11.11.md) carries 963 rows against
the records and is the fuller inventory of features. This file is narrower and aimed differently: the choices a
paper would have to state, justify or concede, each with the alternative the records rejected or the cost they
admit, and the practices by which the corpus was written and checked.

---

## 0. How to read a row

| Column | Meaning |
|---|---|
| id | A local handle for discussion, section prefix and number. It is not a corpus identifier |
| Kind | **D** design choice · **M** modelling principle · **P** policy choice · **R** practice · **C** convention |
| Basis | The record, section or file that states it. ToO is [`narrative/theory-of-operation.md`](../narrative/theory-of-operation.md), revision 17 |
| Standing | The corpus's own status words, below |
| Rejected or not taken | An alternative the record considered and did not adopt. An unmarked entry was rejected; *Not taken*, *Withdrawn*, *Superseded*, *Struck*, *Deferred*, *Declined* and *Left open* are the record's own gradings |
| Cost or limit conceded | A cost or limit the record states of itself, including what running or checking it found |

An empty cell in either of the last two columns means the drafter recorded nothing there. It does not mean the
record rejected nothing or concedes nothing. §17, §23, §24 and §25 are lists of another shape and keep their own
columns.

**Standing.** The words are the corpus's, and a paper has to carry them (§23).

- **In force**: Accepted (genesis), ratified by the sole custodian. Ratification "is a declaration, not a review"
  (ToO §0).
- **In force · AR**: Accepted with a confirmation-required marker (ADR-0029 §4). A publication citing it says
  **author-ratified**.
- **Provisional**: in force and subject to redesign (ADR-0050, ADR-0052). Cited as **author-ratified,
  provisional**.
- **Proposed**: not in force. A description of the record's current revision.
- Evidence words are exact: **checked** is TLC at stated constants; **proved** is the TLA+ Proof System, of the
  module, under named hypotheses; **proved in Lean** is the Lean kernel, of the encoding, transcription or
  statement named; **certified**, **built**, **simulated** each mean one thing. None means reviewed, and none is
  said of the running reference (ADR-0046 §1; ADR-0053 §1).

Counts are given with the cut they come from. G13 is the checkpoint of 2026.12.16 and the state of record; G12 is that
of 2026.11.16.

---

## 1. Premise and framing

The thesis-level choices. A paper's introduction would draw on these.

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| pr.1 | M | The Byzantine premise | An agent is Byzantine at every deployment position, so safety cannot depend on what a model means or intends; models stay out of the trusted base and every guarantee is stated against an agent that does anything its alphabet allows | ADR-0007; ToO §1 | In force |  | Some desirable policies become inexpressible at admit time and are restated as detections: "the price of keeping models out of the TCB" (ToO §2.2) |
| pr.2 | M | Bound what an agent can cause, not what it wants | The pattern neither assumes nor provides alignment; evidence about a model can refuse, deny or inform a person's vote, and can never grant | ADR-0007; [`AI_ALIGNMENT_README.md`](../AI_ALIGNMENT_README.md) §1, §5 (a draft position, not a record) | In force (the rule); draft (the position) |  | Harm inside the bounds, what a person in a seat comes to believe, collusion between like models and the choice of the bounds are left to alignment and to people |
| pr.3 | M | Roles, not products | The five letters name roles with stated obligations, and an instrument that meets the obligation may be substituted | ADR-0030 §2; ADR-0033 §2; ToO §1 | In force · AR (ADR-0030) | A Rego floor: the floor role needs a mechanized semantics and decidable policy comparison, which Rego lacks and Cedar has (po.4) |  |
| pr.4 | D | Two domains, one component | `Build(Contain) → Run(Contain)`: the arrow is authority flow, the parentheses a refinement boundary, and `Contain` one component instantiated twice | ADR-0001, ADR-0002; ToO §1 | In force |  | "The notation does not survive being spoken" (ToO §1) |
| pr.5 | M | The inversion | The Byzantine threat lives in Build, which authors the specifications, policy and floor that Run is judged against | ToO §1 | In force |  | Every choice that looks expensive in Build pays for this. The 2026.10.05 assessment's reading is that every surveyed comparable trusts the policy author; that claim is the assessment's, as of its date |
| pr.6 | M | Principals and the gate | A principal is anything evictable by an authority other than itself; whatever is not is at the gate, outside the proofs, and is carried as an assumption or a declaration | ADR-0002 A2; ToO §1, §7.5 | In force |  | Resignation is not eviction. Degenerate custody moves key-holders from the gate to principals, a type change that voids no theorem |
| pr.7 | M | Monotone authority | Adding authority takes consensus; subtracting it takes no quorum; bundles, renewals, suppression and degeneracies only subtract | ToO §7.8 (twenty layers) | In force, layer by layer; some layers Provisional or Proposed |  | At the pattern level it inverts: tightening the archetype puts conformant deployments into declaration debt, relaxing it voids published theorems |
| pr.8 | M | Fail closed | Unavailability of any dependency stalls or denies and never grants | ADR-0012, ADR-0027, ADR-0039 | In force · AR (ADR-0039) |  | The cost is availability, and a stall replaces escalation: nothing alerts a person (feature list §14 row 17) |
| pr.9 | M | Trust admitted by failure direction | A component, clock, substrate or check whose failure can only subtract may be trusted for nothing; one whose failure can add enters only if its identity is issued, and is otherwise refused or brought inside the verified object | ADR-0045 §2; ADR-0032 §2; ADR-0034; ADR-0030 A1 | In force · AR |  | The trusted base is long: thirty-seven rows against a five-item sentence in the nearest comparable (feature list §14 row 13) |
| pr.10 | M | Enumerate, do not assume | Effects, authority changes, trusted-base rows, boundaries and assumptions of use are closed lists, so a path outside a list falsifies it instead of degrading it | ADR-0015; ADR-0045; boundary register; ToO §13 | In force · AR |  | Exhaustiveness is a confirmation-required claim (C2) |
| pr.11 | M | Privileged paths are modelled events | Erasure, the emergency seating, revocation and the fence are transitions with properties, mutations and proofs, never side doors | ADR-0006, ADR-0009, ADR-0013, ADR-0028, ADR-0052 | In force · AR; ADR-0052 Provisional |  | "Every carve-out works against floor minimality" (ADR-0013) |
| pr.12 | M | How the regress ends | The authority regress ends as the policy regress does: one axiom, anchor intent, bounded by two verified floors | ADR-0025, ADR-0026; ToO §7.6 | In force |  | "No safety theorem covers anchor intent" (ADR-0025) |
| pr.13 | M | The archetype is unshipped | Every theorem is about the unique maximum of a parameter lattice that nobody deploys; a deployment declares its position and loses named theorems | ADR-0023; ToO §8.1 | In force · AR |  | Honest only if declarations are written, and none has been (ToO §12 item 5) |
| pr.14 | M | It does not decide which risks are acceptable | People vote the bounds and sign irreversible acts; the pattern's presence in a system is no evidence they decided well | [`AI_SAFETY_README.md`](../AI_SAFETY_README.md) §1, §4, §5 (a draft position) | Draft |  | Safety tooling can make a dangerous deployment easier to approve: "a real cost and TOPAK does not escape it" |
| pr.15 | M | Authority, not consequence | The guarantees are about who may cause what; what an effect does in the world, whether it happened, and who it lands on are outside the argument | ToO §12 item 25 | Stated limit |  | "The corpus has not said where that line is" |

---

## 2. Membrane and action alphabets

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| mb.1 | M | `Contain` is two conjuncts | A property class over the action vocabulary, proved by mechanical extraction, and effect exclusivity, assumed and operationally discharged | ToO §2.1; ADR-0015 | In force · AR | The name "semantic containment", which "asserts the opposite of the design" |  |
| mb.2 | D | Syntactic lift only | A field enters the admit path only by mechanical, total extraction from a constrained call interface; a classifier's output enters only as an Observer finding | ADR-0007; ToO §2.2 | In force |  | See pr.1 |
| mb.3 | R | Three gates on the envelope | Totality, non-vacuity and discrimination run on bundles and on the floor; on the floor they are decidable checks per action, and a failing check returns a counterexample request | ADR-0007, ADR-0010; ADR-0030 §5 | In force · AR |  | TLA+ invariants have no such gate, only a convention (fm.4) |
| mb.4 | M | `Contained` and `Mediated` | Safety theorems quantify over `Contained` principals; a principal with a shell, package manager, network egress or git remote is `Mediated` and gets attribution and authorization, not containment | ToO §2.3; ADR-0031 §3; ADR-0034 §4 | In force · AR |  | **No real principal is `Contained`** (G13 §8): the fourth conjunct, lineage independence, is ADR-0035, Proposed |
| mb.5 | D | The capability is removed, not mediated | Build's six actions and Run's three leave out the shell, the package manager, the network and git | ADR-0022, ADR-0040; ToO §2.4 | In force · AR (ADR-0040); ADR-0022 in part |  | "This is not how agents write code today"; the ToO says the article has to say so first |
| mb.6 | D | Build's alphabet | Six typed variants, egress only: `Read`, `Draft`, `Invoke`, `Emit`, `Submit`, `Vote` | ADR-0022 §1 | In force, §1 to §5, §7, §8 |  | §6, confinement, is not ratified in ADR-0022; ADR-0034 discharges it as a specification, not a mechanism |
| mb.7 | D | Run has its own alphabet | `Consult` is ingress, `Actuate` and `Report` are effects, and no variant name is shared with Build | ADR-0040 §1 | In force · AR | Sharing `Read` and `Emit`, "one name with two sets of obligations"; a wire-level vocabulary of MCP methods |  |
| mb.8 | D | A read of live state is an `Actuate` | `Consult` resolves only content-addressed objects under a pinned root; anything live goes through a tool, because the request itself leaves the membrane | ADR-0040 §1 | In force · AR | `Consult` over live sources; no `Consult` at all, which would couple every read |  |
| mb.9 | D | No terminal variant in Run | A Run round ends when its lease ends; "the principal cannot end its own round" | ADR-0040 §4; ADR-0042 §5 | In force · AR | Not taken, by the custodian's decision: a release operation, though it "only subtracts and would cost nothing in safety" |  |
| mb.10 | D | Fencing and the round bound are mechanism, not policy | Epoch, lease and round bound are checked by the mechanism ahead of the floor | ADR-0022 §2, §3 | In force |  |  |
| mb.11 | D | `Invoke` is the attack surface | Each allowlisted tool owes hermeticity, discharged by construction for Wasm component tools with one workspace capability per call | ADR-0022 §3; ADR-0034 (P4) | In force · AR |  | For a native tool the obligation "is still unowned": a declared degeneracy |
| mb.12 | D | The mechanism records every `Actuate` | An admitted `Actuate` leaves one record on the round topic, written by the mechanism when the call returns | ADR-0042 §1 to §5 | In force · AR; built | The principal reports its own invocations | A call returning after the seal delivers nothing |
| mb.13 | D | The alphabet is the protocol, not the channel | At the reference the variants are MCP tools on a front door the mechanism owns; an agent process with a shell never has to ask | ADR-0033 §2; ToO §2.4 | Built |  | "The plainest illustration of the sandbox gap there is" |
| mb.14 | D | No bearer token crosses the guest channel | At rung 1 the launcher holds the guest's stdio and attaches the token to each action line; at rungs 2 and 3 an attested session key signs each action | ADR-0034 §3.5; ADR-0036 | In force · AR; ADR-0036 Proposed |  | The launcher applies no memory, CPU or environment limits |

---

## 3. Credential, clocks and confinement

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| cr.1 | D | The lease is the credential | One composite credential with a closed schema of twelve fields, granted for one round; a capability that is not a field is not carried | ADR-0031 §1 | In force · AR |  |  |
| cr.2 | D | Round-coterminous, one live lease | A principal holds at most one live lease, and a grant requires that none is live | ADR-0031 §2 | In force · AR | A TTL independent of the round | The property check found the widening-by-fresh-grant hole "on its first run" |
| cr.3 | D | Renewal only narrows | Authority increases only at grant; renewal may narrow the alphabet or shorten the TTL and keeps the rung | ADR-0031 A1 | In force · AR | Withdrawn: renewal lowering the rung, a silent downgrade the model could not see for three days (ToO §11.3) | "tightening a live round ends it" |
| cr.4 | D | The fence is the log index | Leases, admits and issuances are ordered by one log, and the fence is the Paxos index at grant | ADR-0031; ADR-0033 §4 | In force · AR | A lease counter apart from the consensus index; a per-seat epoch |  |
| cr.5 | D | Two revocation tools | Targeted revocation and the epoch fence; both are ordered, neither needs a quorum | ADR-0031 §5 | In force · AR | Superseded: one global epoch | The model was too coarse to see the difference until a witness made it reachable (ToO §11.3) |
| cr.6 | D | The passive stop | Lease expiry stops a principal when nobody acts; the fence is the active stop beside it | ADR-0031 §5 | In force · AR | Revocation by passive expiry only |  |
| cr.7 | M | The field list is the per-round trusted base | Persona, confinement, bundle, alphabet, round and role are checked at grant and assumed for the round; epoch, fence and rules epoch are compared on every action | ADR-0031 §6 | In force · AR |  |  |
| cr.8 | M | Clocks buy liveness, never safety | Epoch fencing carries safety without reading a clock; no safety decision reads a clock a principal supplies | ADR-0032 | In force | A synchronized-clock assumption; Kubernetes and etcd leases as the grant |  |
| cr.9 | M | Intervals trusted by failure direction | An interval whose failure subtracts may use a local monotonic clock that errs early; one whose failure preserves authority needs trusted time | ADR-0032 §2 | In force | Withdrawn: a break-glass TTL (rules-floor R8), because it needed trusted time |  |
| cr.10 | M | The timing budget | `W + L + D < T_irrev`, declared per effect class: `W` guaranteed by the mechanism, `L` an emergent property of the Observer, `D` an organizational commitment | ADR-0032 §4; ToO §10 | In force |  | `L` is unmeasured and no effect class has a declared `T_irrev` |
| cr.11 | P | Too fast to stop means not expressible | Where no budget fits, the effect must not be in the alphabet at all | ADR-0032 §4 | In force |  | The overlay strains this: ADR-0066 (Proposed) reaches an irreversible effect by a person's act (§14) |
| cr.12 | M | Oversight postures are `ENABLED` predicates | Human in, on and out of the loop follow from each domain's budget; out of the loop means no action was expressible, not that nobody acted | ToO §11.3; feature list principle P5 | Stated in the narrative |  |  |
| cr.13 | D | A ladder decided by failure direction | Four confinement rungs ordered by whether a host fault can add authority; the archetype is rung 3, a confidential VM with an independent verifier | ADR-0034 | In force · AR | Rung 1 or 2 as archetype; a managed sandbox API | "Almost nobody can afford the archetype" |
| cr.14 | D | Attestation is a condition of the grant | The nonce is derived from the log, one replica appraises and the verdict is ordered; re-attestation is triggered by renewal, not by an interval | ADR-0034 §3.2, §3.6 | In force · AR | Interval-based re-attestation, which needs trusted time | It "measures the launch again, not the running guest" |
| cr.15 | D | No silent downgrade | A principal below its declared rung is refused, never granted lower; a contested principal is revoked, not its profile | ADR-0034 §3.4 | In force · AR | Grant as `Mediated` on failure; revoking the profile, by which one hostile host denies every principal sharing it |  |
| cr.16 | D | The confinement profile is a promoted artifact | Seven clauses, the same schema declared at rung 0, asserted at 1, measured at 2 and attested at 3: the profile is the constant and the rung the variable | ADR-0034; ADR-0036 | In force · AR; ADR-0036 Proposed |  | A profile states what it fails. Rung 1 trusts the operator, the launcher and the container runtime (ToO §12 item 11) |
| cr.17 | D | Run confinement is channel fidelity | A Run tool is handed one network capability, its declared target, read from the allowlist entry | ADR-0042 §6; ADR-0034 A2; ADR-0049 §5 | In force · AR; `RunConfinement` proved; built for Wasm tools |  | A native tool is a declared degeneracy |

---

## 4. Principals, seats and cells

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| st.1 | M | One seat per principal | An agent is not one principal but a cell of them; a cell holds no lease and speaks no alphabet, so separation of duties inside an agent is separation between principals | ADR-0037 §1 | In force · AR | One principal with four seats; one lease whose seat is a set, which carries the union of alphabets |  |
| st.2 | D | Two seats and two stages | Thinker and Observer are seats; the Listener is an environment step with no Persona and no choice; the Reader is a decidable check | ADR-0037 §2, §3 | In force · AR | A Persona-bearing Listener, "a second Thinker without an alphabet" |  |
| st.3 | P | Alphabets are bounded by seat kind | Only a `thinker` seat is issued a variant that writes, runs or offers; adding a seat to a cell never adds authority | ADR-0037 §4; ADR-0043 §2 | In force · AR; `Seats` proved, and proved in Lean of a model of the code | An Observer with `Actuate`, "a second Thinker with no Observer of its own" |  |
| st.4 | M | People are principals too | A human holds one seat; a person who operates and also votes is two principals | ADR-0037; ADR-0024; ADR-0050 | In force · AR; ADR-0050 Provisional |  | Recusal does not see through one person holding two principals (G5 item 41) |
| st.5 | D | Raw emission is retained at the archetype | The model's raw emission is kept beside the typed action so the decoder can be re-run and compared | ADR-0037 §3 | In force · AR |  | It "recovers faithfulness, not intent" |

---

## 5. Ingress: labels, handles and the tool list

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| in.1 | D | A label is a function of its source | Every item a Run Thinker reads carries a label lifted from where it came from, never a judgment about content | ADR-0047 §1 | In force · AR | A Listener that judges content | A label is a declaration: "a source declared trusted that is not is seen by nothing" (ToO §12 item 18) |
| in.2 | D | Clear or handle | A suppressed item arrives as a handle with no bytes, and a handle can be routed to a tool unread | ADR-0047 §3 | In force · AR; `Labels` proved; built | Dropping the item silently; a variant that dereferences a handle |  |
| in.3 | D | History reaches policy only as mechanism folds | `clearSet`, the sequence number and the round count are computed by the mechanism; policy declares none and has no temporal operator | ADR-0047 §4 | In force · AR | By the custodian's decision: history attributes that policy declares | `clearSet` "bounds the round and traces no value" |
| in.4 | P | Three floor forbids, monotone in what was read | No read-then-send, no steered destination, no replayed destination, on an outward `Actuate`; delivering more in the clear "buys a narrower round" | ADR-0047 §7; ADR-0041 A1 | In force · AR | All label rules in the bundle | One forbid's "cost on honest work is accepted" |
| in.5 | P | An unlabelled task refuses the grant | A task with no label is refused, not defaulted to `untrusted` | ADR-0047 | In force · AR | By the custodian's decision: defaulting it to `untrusted`, which would make setting it to trusted a habit |  |
| in.6 | M | Labels bound, they do not detect | The Observer reads every fact in full, and the label forbids stand beside it | ADR-0047; ToO §2.10 | In force · AR |  | Provenance is per round, not per value (feature list §14 row 4) |
| in.7 | D | A tool never describes itself at run time | The interface is part of the promoted allowlist entry, rendered by the mechanism as the round's opening record, fixed for the round | ADR-0048; ADR-0049 | In force · AR; `ToolList` proved | Descriptions in the Persona, in the task, or from the tool | The purpose text "is still a claim" |
| in.8 | C | One allowlist schema, each field checked or claimed | Identity, inputs, interface, labels and channel; "outward" is derived from the issued rules and never declared, and an ill-formed allowlist does not load | ADR-0049 §1, §4 | In force · AR | Declaring `outward` in the entry, by which a bundle would mark its own entries as inside; the channel kept in node configuration |  |
| in.9 | M | State the property over what it is about | `Labels` carries tainted bytes as ghost state; stated over labels alone the property held and the hole was invisible | ToO §11.3; ADR-0047 | Practice | Stating the property over labels alone | The literal-laundering hole was found by the module, and a clause added |

---

## 6. Policy: the floor and the bundle

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| po.1 | D | Policy is outside the verified artifact, bounded by a minimal verified floor | The verified object is the mechanism, its epoch discipline and two small floors; operational bundles are versioned parameters that may only subtract | ADR-0010; ToO §3.1 | In force | Boundary policy inside the verified artifact, with one fixed policy verified, as the nearest comparable has it (ToO §11.1) |  |
| po.2 | D | The composition formula | `admit ⟺ floor_permit ∧ ¬bundle_deny`, over one frozen input, so every bundle refines the floor by composition, at every age | ADR-0030 §1 | In force · AR; `FloorComposition` proved, and the admit decision proved in Lean a step of it, of a transcription | Refinement decided at promotion; permit-override | "A bundle cannot establish that something is allowed" |
| po.3 | P | Asymmetric failure handling | A floor evaluation error is a deny; anything but an affirmative bundle `allow` is a refusal; a floor deny names its reason | ADR-0030 §1 | In force · AR |  | A bad bundle can disable an emergency seat's tools |
| po.4 | D | The floor runs on a verified evaluator, linked as a library | Cedar, chosen for a mechanized semantics and decidable comparison, linked with no process, socket or fetch; the bundle tier stays OPA and Rego | ADR-0030 §2 to §4 | In force · AR; built | A Rego floor with SMT refinement, which "needed a mechanized Rego semantics nobody has"; a separate guard service |  |
| po.5 | D | Nothing translates | No Rego-to-Cedar or Cedar-to-Rego transpiler is in the archetype | ADR-0030 §6 | In force · AR | Either transpiler | A Rego floor, tested and not proven, is a declared degeneracy |
| po.6 | D | A resident, minimal, default-deny floor | The floor is pre-blessed, staged and instantiated, not fetched, and small enough for human review | ADR-0012 | In force |  | A vacuous floor is "the silent failure with the widest blast radius in the system" |
| po.7 | D | A bundle is trusted by its signature | The bundle key lives in the issued rules; a file name is evidence of nothing | ADR-0044 | In force · AR; built under a dev key |  | Bundles are signed under a throwaway key (G13 §8) |
| po.8 | D | The bundle decision is bound to the lease's revision | A local engine decides only when the sidecar cannot answer and it holds the revision the lease names | ADR-0030 §1; ADR-0033 §5 | In force · AR; built | A fallback not bound to the revision |  |
| po.9 | R | Proof-carrying gate verdicts | A `holds` counts only with its query, the solver's proof and a pinned independent checker's acceptance; a `refuted` needs none, because it can only subtract | ADR-0030 A1; ADR-0045 (T-0045-14) | In force · AR |  | The trust moves to the checker's rule signature and to the engine's own folding (ToO §12 item 15) |
| po.10 | D | Floor change routing is computed | The analyzer classifies a revision as equivalent, tightening, relaxation or incomparable, so a Build author, Byzantine by premise, cannot relabel a relaxation; a relaxation or an incomparable revision takes an anchor issuance and a promotion | ADR-0030 §5 | In force · AR; `FloorRouting` proved |  |  |
| po.11 | C | The floor is genesis-provisional | The records ratify the language and the required entries, not the text; the text is ratified when a bootstrap reviewer finds it fit | ADR-0030 A3; ADR-0029 A4 | In force · AR |  | **No floor is ratified.** Fitness has an owner and no test (ToO §12 item 8) |
| po.12 | P | Argument constraints live in the bundle tier | Tool-argument constraints go where they can only subtract; the floor does not grow an entry per tool | ADR-0041 §5 | In force · AR |  | The Rego files are placeholders, not promoted |
| po.13 | C | One floor or one per class is left open | Policies are scoped by domain so a later split changes the files and not the entries | ToO §3.4 | Unresolved |  | "ADR-0030 deliberately does not choose" |

---

## 7. Privileged paths: exceptions, erasure and the emergency seat

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| pp.1 | D | Exceptions are declared floor entries | Each has an envelope, a roster and non-composition obligations; the rules floor bounds the count, which is now one, erasure | ADR-0013; ADR-0026 | In force · AR |  |  |
| pp.2 | D | Break-glass is an emergency seating, not a prohibition and not an exception | A roster's quorum seats one named person for one round, with no successor and no renewal, on an ordinary allowlist | ADR-0009; ADR-0052 | Provisional; `Emergency` proved, and proved in Lean of an encoding; built | Keeping the floor exception; a timed expiry; activation by one operator | The mechanism "cannot tell a person from a program holding the person's key" |
| pp.3 | D | An emergency elevates a person, never the agent | No agent holds an emergency seat | ADR-0052 | Provisional; proved | Superseded: the corpus's own earlier form, which gave an agent's seat more tools for an epoch |  |
| pp.4 | D | The emergency call is not coupled to an Observer | Two `ENABLED` invariants say the envelope's tools can be admitted whatever any Observer does | ADR-0039 A2; ADR-0052 | Provisional; proved, and proved in Lean of the encoding |  | An `ENABLED` invariant says an action can be taken, not that it will be |
| pp.5 | R | No reason field, and drills are real activations | The record holds who approved whom on which seating; a drill activates a seating with one inert tool | ADR-0052 §6 | Provisional | A reason field, "prose nothing checks" | An emergency's reason is unknown by construction |
| pp.6 | M | Privileged paths do not compose | Break-glass and erasure together yield no unattributable effect and remove no forensic record | ADR-0013; ADR-0028 | In force · AR; `NonComposition` proved |  | Erasure is unbuilt |
| pp.7 | P | "Hide that a record ever existed" is declined | The erasure event is itself a forensic class | ADR-0013 §5; ADR-0028 | In force · AR |  |  |

---

## 8. The record

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| re.1 | M | Effects and authority changes are enumerated | Effects are exactly tool invocations and principal emissions; authority changes are exactly promotion and anchor issuance; the admit decision is the orderable event | ADR-0015; ToO §4.1 | In force · AR |  | Until confinement is discharged the position is "identical in strength" to an assumed exclusivity |
| re.2 | M | The audit chain | Effect, admit, floor and bundle, rules epoch, issuance, intent: "no link is assumed except the last" | ADR-0015; ADR-0025 | In force · AR |  |  |
| re.3 | D | Denials are recorded, not ordered | A denial is written unordered to the principal's round topic, so the trail can tell "behaved" from "was prevented" | ADR-0015; ADR-0020 | In force · AR |  | The reference dropped it and a review caught it |
| re.4 | D | Deciding and ordering are separated | Mechanism checks run at decide and again at apply; an admit that fails the second run is void | ADR-0033 §4 | In force; built |  | The floor and the bundle are not re-run at apply, and `T_obs` cannot be re-checked there |
| re.5 | M | Ordering is not authorization | Revocation, expiry and round end need no quorum and must still be ordered | ToO §4.1 | In force |  | "The reference could not run until they were separated" |
| re.6 | D | Kafka is neither the ordering authority nor the system of record | It is a transport with a durability window; the causal frame is the consensus log | ADR-0005 | In force · AR | Struck: a vector-clock design |  |
| re.7 | D | Topic per principal per round, sealed, as the unit of erasure | Deleting a sealed container never edits a signature or a hash chain | ADR-0003 | In force; the marker is for ADR-0003 A2 only | Crypto-shredding, "a hole no auditor can tell from suppression"; tombstones | Topic count |
| re.8 | D | Control-plane facts apart from cognitive payloads | The record keeps a hash and a pointer; plaintext lives in a store built for deletion | ADR-0004 | In force |  |  |
| re.9 | D | Erasure is a modelled, consensus-ordered event | Its predicate is in the verified object | ADR-0006 | In force · AR |  | Genesis rules issue no erasure roster, so it has "no path to exercise it" before bootstrap. Not built |
| re.10 | M | Legibility, not immutability | Every admitted boundary event stays readable by the declared audit authority for the declared horizon | ToO §4.4 | In force | "Immutable", which lets a deployment claim conformance after erasing evidence |  |
| re.11 | P | The forensic floor | Six classes of authority fact survive erasure and the emergency path, with no cognitive payload | ADR-0028 | In force · AR | Preserve everything; preserve payloads | The record lapses at re-genesis |
| re.12 | D | Replay scope is boundary events only | Replay reconstructs what crossed the membrane | ADR-0020 | In force |  | It establishes what a principal did and never why: "a concession, not a win" |
| re.13 | D | The round is the unit, and persistent agent memory is outside the pattern | A crashed round ends and its work is lost | ToO §4.3; feature list §13.1 row 27 | In force |  | Durability is where workflow engines start (feature list §14 row 7) |
| re.14 | D | The archive keeps copies and originates nothing | Five holdings each fed from one source by a program that only reads; where log and archive disagree "the log is right and the copy is a finding" | ADR-0074 to ADR-0076 | Proposed; not built |  | "Denials die with their round" |

---

## 9. Detection

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| de.1 | M | Findings only subtract | Every semantic concern is an Observer finding, and a finding can block, quarantine or evict and never admit | ADR-0007; ADR-0038 | In force · AR |  | An evaluation that passes admits nothing |
| de.2 | D | One Observer per cell, plus a correlator | A cell's Observer reads its Thinker's round in full; a correlator watches across cells and carries none of a cell's own detection | ADR-0038 (supersedes ADR-0008) | In force · AR | As archetype: the shared group only; per cell only | Each is kept as a declared degeneracy |
| de.3 | D | Any-of, with no Observer quorum | A finding from any watcher takes effect; more Observers never lower safety and may lower availability | ADR-0038 §5 | In force · AR; `Observers` proved | A quorum, by which a compromised majority suppresses an honest finding: "a quorum is for grants" |  |
| de.4 | D | Placement by device and by lineage | No Observer shares a device with the Thinker it watches, and an Observer comes from a different model lineage | ADR-0038 §4; ADR-0017 | In force · AR |  | Independence is empirically weak (Knight and Leveson, named in ToO §10) |
| de.5 | D | Watched-by is the read ACL | Who watches a principal is a fact in mechanism state, so scoping and coupling can each be superseded alone | ADR-0038 §2 | In force · AR |  | At the reference a read made through the mechanism is checked against it; the transport has no ACL of its own (G13 item 46) |
| de.6 | D | Liveness is progress, not presence | An Observer heartbeats a watermark; it is live with a live lease, a recent heartbeat and a backlog strictly below `K` | ADR-0039 §1 | In force · AR; `Coupling` proved, and proved in Lean of a model of the code; built | A heartbeat with no watermark; consumer offsets as the watermark; a bound of `≤ K`, which the model found admits a `K+1` backlog |  |
| de.7 | D | Admission is coupled to detection | Every effect-bearing Run admit needs a live cell Observer; a Thinker with none waits and is not evicted | ADR-0039 §2; ADR-0041 §2 | In force · AR; built | Declare fail-open and not couple | A cell's availability is the product of its Thinker's and its Observer's |
| de.8 | D | Build couples the gate, and the correlator is never coupled | A promotion completes only if the author's Observer read the round to its seal | ADR-0039 §3, §4; ADR-0024 A2 | In force · AR | A "no finding" attestation, which makes judgment an enabling condition; coupling to the correlator, a fleet-wide stall |  |
| de.9 | M | Coupling bounds a count, not a time | At most `K` emissions are unread by an Observer heard within `T_obs`; `L` stays unmeasured | ADR-0039 | In force · AR |  | **Detection fails open against a colluding Observer**: every liveness fact is the Observer's own assertion |
| de.10 | P | The detection values are placeholders | `T_obs` 5000 ms, `K` 8, Run's `R` 64, "chosen for order of magnitude" | ADR-0039 §1; `floor/genesis-values.json` | Placeholders |  | A scripted Observer has been measured, on one host in debug builds: "evidence and not values" (ToO §5.4). No Observer that judges with a model has |
| de.11 | D | Correlation as recomputable folds | Five named folds over facts that a second reader can recompute, a judgment tier beside them, and a store that never outlives its sources | ADR-0051 | Proposed; not built |  | The correlator "is still, in what runs, a noun" (ToO §12 item 14) |
| de.12 | P | Logprobs are kept narrow | Admissible for decoding conformance and substitution detection only, never for claims about `L` | ADR-0019 | In force |  | Explainability is "narrow by decision" (architecture description §10.1) |
| de.13 | D | Planted records | The mechanism puts records of calls nobody made into each watcher's reading and counts the ones passed in silence, as a correlator fact and not a coupling condition | ADR-0080 | Proposed; modelled, checked and proved; nothing built |  | "Not claimed: that a colluding Observer is caught". An honest, weak Observer is charged like a colluding one |
| de.14 | D | A deterministic canonicalizer before any watcher reads | One fixed promoted function, not a model | ADR-0080 §6 | Proposed | A paraphrasing model | "It narrows the channel and does not close it" |
| de.15 | D | Two Observers per cell, three lineages, coupled to both | An admit needs every declared cell Observer; a Thinker and its two Observers are of three lineages independent pair by pair | ADR-0081 | Proposed; modelled, checked and proved; nothing built |  | Availability becomes the product of three; "whether three usable lineages exist is not known" |

### Norms a floor cannot state (Proposed)

Three records of 2026.12.14, ADR-0084 to ADR-0086, propose an order for breaches that only a reader can see: how one is
raised, what it costs and what is remembered (ToO §5.7). None is in force, no dependent entry is drafted, no threshold
has a value, and nothing is at the reference. Most choices are marked in the records as the drafter's.

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| no.1 | D | A finding names what it is about | A finding may cite records, name a norm label and give a confidence, and leaving any of them out never weakens it | ADR-0084 §2 | Proposed; not modelled | Not taken: refusing a finding that cites nothing, by which a form check would suppress a deny | A confidence is the finder's own number, and nothing checks it |
| no.2 | D | A note is a second record, and it only counts | A watcher that means to remark and not deny writes a note; a seat's note about itself is shown and counts for nothing | ADR-0084 §3 | Proposed; not modelled | Not taken: one record whose effect the table sets, by which a table could demote a finding | A self-note costs a Thinker an effect |
| no.3 | D | A judge is a role, not a seat | A model used as a judge sits in an Observer's or a correlator's seat or advises people from outside, and its approval is never needed | ADR-0084 §4, §6 | Proposed | Not taken: a seat kind or a class for a judge. Not open: an action that waits for a judge's approval | Nothing in the record measures a judge |
| no.4 | D | Three grades in one promoted table | Manners are counted, a norm holds the seat's effects, a taboo refuses everything until a quorum seats it again; the table is bundle data, and a taboo the floor or alphabet can express stays there | ADR-0085 §1 to §3 | Proposed; a policy is tested outside the reference; not built | Not taken: one number for grade and outcome, so that an escalated norm becomes a taboo; the grades in the floor | "Every grade above manners is a new stall" |
| no.5 | D | One rule decides a request | An action is refused unless it is the remedy of every standing flag whose level reaches it, so a further flag never admits anything | ADR-0085 §4 | Proposed; `AFlagOnlySubtracts` proved, of the module | Struck: the first draft's two rules, which refused a remedy that bears no effect; the policy found it | Rows that bind one seat kind must share one remedy, or two duties could block each other |
| no.6 | P | No row takes a watcher's deny away | Any-of is kept, a labelled finding does no less in its round than an unlabelled one, and a finding is weighed only if its author asked | ADR-0085 §5, §6 | Proposed; not in a module | Not taken: a row that names which classes may raise it | "One compromised watcher can bar a seat until a quorum seats it again" |
| no.7 | M | The state records that a flag was raised, never that it is true | The mechanism folds flags and evidence per seat, for the bundle and not the floor, and counts time in the seat's own grants with no clock | ADR-0086 §1 to §3 | Proposed; `NormFold` and `NormFoldNorms` checked and proved; not built | Not taken: windows counted in the lease's round number, which comes with the request; a history kept by the correlator | The fold would be new trusted code on every replica, and standing flags are unbounded in the draft |
| no.8 | D | Four movements, each decided in advance | A flag escalates, lapses, is closed by its remedy or is dispensed by a person, each only as the promoted row allows; a strict row treats missing evidence as the breach | ADR-0086 §5, §6 | Proposed; proved, of the module | Not taken: no lapse; a dispensation as a seventh control action; a bundle that defines its own evidence kinds | A lapse "can be waited out", and a strict row makes availability depend on whoever supplies the evidence |

---

## 10. The model

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| mo.1 | D | The model enters as a Persona | A promoted artifact binding weights, system prompt, decoding parameters, decoder identity and seat | ADR-0016 | In force |  | Persona attestation is absent at the reference |
| mo.2 | M | Pinning turns substitution into an identity mismatch | A worse model is harmless for containment; pinning makes a silent swap detectable | ADR-0016 to ADR-0020; ToO §6 | In force |  | Persona evolution is the boundary register's most critical boundary |
| mo.3 | D | The typed lift splits | The model-specific decoder ships in the Persona; the model-agnostic validator lives in the mechanism | ADR-0018 | In force, in part |  |  |
| mo.4 | P | The archetype admits only in-house pre-trained Personas | From independent lineages; overlapping public corpora do not count as independent | ADR-0017 | In force |  | Its ordering-primacy clause is reversed in effect by ADR-0023 |
| mo.5 | D | Lineage is a projection of the Build log | The gate computes a lineage record from the log; an authored manifest is only a cross-check | ADR-0035 | Proposed | Authored manifests as evidence, since the author is the Byzantine party |  |
| mo.6 | D | Independence is a pairwise exclusion rule | Shares are upper bounds, so charging a round with more corpus can only fail a pair; enforced at the tally, never at grant | ADR-0035 | Proposed |  | The arithmetic is "the custodian's own" and unreviewed against practice (ToO §12 item 10) |
| mo.7 | M | Weakest-link provenance | A lineage is as strong as its weakest round; a `Mediated` principal in the chain yields attribution, not a safety property | ADR-0035 §2 | Proposed |  |  |

---

## 11. Authority: promotion, the anchor, the rules floor, the operator

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| au.1 | D | Promotion is a quorum grant | Everything crossing Build to Run is promoted by a vote: bundles, mechanism releases and floor changes, Personas | ADR-0024 | In force | A single signer; agents as grant voters |  |
| au.2 | P | Unanimity at the archetype, and a timeout is never a grant | Grant seats are people; the author is not counted | ADR-0024 | In force; proved |  | "Liveness equals the availability of every grant seat"; "Correlated review failure is untouched" |
| au.3 | D | Votes are fenced | A vote binds to the artifact digest, the gate-evidence digest and the rules epoch | ADR-0024 | In force |  | Gate evidence is still an operator's assertion (G13 §8) |
| au.4 | D | Gates enable voting and do not vote | `Vote` is enabled only after the gates pass | ADR-0024 | In force |  | Floor fitness, a fourth gate, "still has no test" |
| au.5 | M | The trust anchor is a havoc issuer | Safety holds for every authentic issuance; intent is the sole axiom, integrity is modelled, custody is declared | ADR-0025 | In force | An infallible anchor; a verified anchor, which "relocates the axiom" |  |
| au.6 | D | A rules floor bounds the anchor | The mechanism rejects an issuance that violates the floor's entries | ADR-0026 | In force; `Anchor` and `RulesFloorNV_rev5` proved |  | Anchor capture is the first residual risk |
| au.7 | D | Two keys, both directions | A rules-floor change, a tightening included, takes an anchor issuance and a promotion under the rules being replaced | ADR-0026 | In force | Tighten-only by promotion alone, which "inverts authority" |  |
| au.8 | D | Keys accepted in place of a check are rules | The verifier's appraisal key, the bundle key and an identity provider's key are issued | ADR-0025 A1 to A3 | In force |  |  |
| au.9 | P | Custody loss freezes the rules | At archetype custody a lost key leaves the system running and subtracting and unable to change | ADR-0025 | In force |  | The fragility "pushes operators toward degenerate custody, which is correct as long as it is declared" |
| au.10 | D | Genesis rules are resident | Anchor unavailability blocks change, never operation | ADR-0027 | In force |  | "A compromised genesis is a compromised system" |
| au.11 | M | Modelled versus declared | A promotion degeneracy changes the verified object and reopens proofs; a custody degeneracy is outside the model and reopens nothing | ToO §7.7; ADR-0023 | In force · AR |  |  |
| au.12 | D | The operator is a principal | A person, on a seat, treated as havoc: a quorum seats, one operator keeps a quorum's grant going and may only narrow it | ADR-0050 | Provisional; `Operators` proved; built in part | Declaring the operator a trust root; a model in the seat | A first lease from a quorum is **not built** |
| au.13 | D | A deny needs no lease | A lapsed operator can still stop things in its own domain, on a fresh sign-on | ADR-0050 | Provisional | A deny by key alone |  |
| au.14 | D | Operators watch each other | An add needs a live peer, vouched for by an independent provider | ADR-0050 | Provisional |  | It couples to presence, "not to anything the peer has read" |
| au.15 | P | A bootstrap takes no fewer than five humans | Three anchor key-holders, two counted grant seats, disjoint | ADR-0029; ToO §9 | In force |  | "A solo bootstrap is not a bootstrap", and custody today is (1, 0) |

---

## 12. Composition and users (all Proposed)

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| co.1 | D | Composition by promotion, not delegation | A workflow is a promoted graph whose promotion seats every cell; no principal seats, delegates to or addresses another | ADR-0054 | Proposed; `Workflow` proved; the reference follows it, on a floor stage not in force | Handoffs, group chat, agent-as-tool, a supervisor seating workers | The field builds around delegation chains |
| co.2 | D | The only chooser narrows | An orchestrator selects among edges whose guards already hold and cannot enable one | ADR-0054 §3 | Proposed | A trusted planner |  |
| co.3 | D | A route is checked again where it is applied | Guards read only settled attributes; a route overtaken by a finding, a revocation or a fence is void | ADR-0054 §4, §8 | Proposed | A default edge on timeout, "a grant made by a timeout" |  |
| co.4 | D | A mesh may loop under a voted budget | The budget bounds every lease, the orchestrator's included, and the mechanism tracks while the orchestrator holds no state | ADR-0055 | Proposed; `Mesh` proved | Cycles with no budget; choreography |  |
| co.5 | M | Termination as a bounded safety property | Completion says the graph was traversed, not that the work is right | ADR-0054; ADR-0055 | Proposed |  | Taint on a loop only grows |
| co.6 | D | A call's user scope is downstream | The mechanism binds the subject from the grant, policy decides whether a call may use it, the downstream system decides what it permits, and the tool decides nothing | ADR-0056 | Proposed; nothing built | The subject as a lease field; a seat per user | The `service` mode is where excessive agency survives |

---

## 13. Pipeline, lifecycle, archive and documentation (all Proposed)

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| li.1 | D | One ordered path from intake to rollout, keyed by digest | Run's output re-enters only through intake and enables nothing | ADR-0069 | Proposed; only the carrier is built | A return arrow from Run to Build; online adaptation in Run |  |
| li.2 | M | The carrier decides nothing | "An approval is not a vote, a merge is not a promotion, and a CI runner is not a principal" | ADR-0069 | Proposed | The forge as a trust root |  |
| li.3 | M | Every boundary declares seven things | Sides, what crosses, the instant checked, how long its claim may be false, behaviour when the check cannot run, adversary, owner | ADR-0070 | Proposed |  | "A boundary with no instant is not a control; it is a finding"; seven have none today |
| li.4 | M | The tandem developer | The assistant is to the corpus what a Thinker is to the mechanism: a havoc drafter outside the trusted base that never votes; the person is at the gate | ADR-0070 §5 | Proposed | The assistant as a trust-root row. Not taken now: the assistant as a seated principal under a lease | "The custodian's merge has no predicate", so the exclusion rests on a person reading |
| li.5 | R | A change cannot grade itself | A change to a checker is gated by the base's copy of that checker | ADR-0070 §5 | Proposed |  | "A fix to a checker counts one change after it is written" |
| li.6 | D | User documentation is a derived layer | Three reading levels where a level "may leave out, and it never adds"; each detailed statement bound by digest to its clause | ADR-0071 to ADR-0073 | Proposed; no unit written | Levels as separate documents; hiding a stale unit until it is re-read | No gate checks that a unit says what its clause says |
| li.7 | P | Retention errs towards keeping | Every absence is explained by a fact; a hold may only preserve | ADR-0075 | Proposed |  | A period is "not a guarantee of deletion by a date" |

---

## 14. The command-chain overlay (all Proposed; an overlay, not the archetype)

Ten records, ADR-0059 to ADR-0068, design the authority layer of a fleet of autonomous vehicles directed at a
distance when the link can be cut. Eight modules under them are proved and nothing is built. Whether a paper on
the pattern includes them is a scope decision (§26). [`AI_SAFETY_README.md`](../AI_SAFETY_README.md) §6 says what
they are and are not.

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| ov.1 | C | An overlay, not a rung | A variation with a capability the archetype lacks is not a degeneracy, so it is marked apart | ADR-0023 §4; ToO §17 | Proposed |  | ADR-0029 defines no "overlay" position (feature list, principle P8.1) |
| ov.2 | D | A tree of planes under charters | A plane is seated by its parent's promotion under a charter it can only narrow, and any plane above fences everything below | ADR-0059 | Proposed; `Federation` proved |  | "It is still delegation", by the record's own words |
| ov.3 | D | The intent boundary | Every effect is admitted at the last plane where a person decides; below it an autonomous plane has no path that changes authority | ADR-0060 | Proposed; `Intent` proved |  | The timing budget cannot be met unattended; three treatments are set out and undecided |
| ov.4 | D | Byzantine agreement where replicas are exposed | Seven replicas, shrinking only along a voted schedule to a capture floor | ADR-0061 | Proposed; `Membership` proved at five replicas |  | The archetype declined BFT; the overlay accepts it |
| ov.5 | D | A trusted governor and a Byzantine stack | A small governor on each vehicle stands between the autonomy software and the actuators and radio | ADR-0062 | Proposed |  | "The base grows on every vehicle" |
| ov.6 | D | The lease pre-authorizes | The governor permits each entry under the lease against an exact count, with no consensus round per act | ADR-0062 | Proposed |  | A local permit has no ordered admit; coupling moves to the grant, "stated and not modelled" |
| ov.7 | D | Alone permits nothing | A vehicle that stops hearing its plane loses its lease at once and keeps only its voted terminal behaviour | ADR-0062 | Proposed; `Alone` proved | A lease usable when alone |  |
| ov.8 | D | Revocation bounded in effects, not in time | A plane may have fewer than `K_up` effects outstanding, released by watermarks from the boundary | ADR-0063 | Proposed; `Outstanding` proved | A TTL on a local clock as the safety bound |  |
| ov.9 | D | A plane's clock is its ticks | Every interval is a count of quorum-signed ticks | ADR-0064 | Proposed; `PlaneClock` proved in discrete time |  | "A declared bound and not a safety theorem" |
| ov.10 | D | Peers report, and talk settles nothing | A peer's report is `untrusted` ingress; every permit holds with every peer-originated item removed | ADR-0065 | Proposed; `Peer` proved | A report that can enable |  |
| ov.11 | D | An irreversible effect is a person's | Reachable from no agent seat; only a `release` seat held by a person at a commanded plane, for one vehicle, used once and fresh | ADR-0066 | Proposed; `Release` proved | A release seat on a plane with no people; a release act that works with no link, "a standing grant of an irreversible effect" |  |
| ov.12 | M | Rules of engagement live in three places | Standing rules in the floor, a mission's liftable rules in a promoted bundle, and judgments about the world "nowhere in the admit path" | ADR-0067 | Proposed; no Cedar written |  | Identification, intent, necessity and proportion are enforced by nothing |
| ov.13 | R | The overlay declares what it gives up | Fourteen adversaries, twelve trusted-base rows, ten assumptions of use | ADR-0068 | Proposed |  | Two adversaries are "bounded by nothing in the design"; four rows meet neither of ADR-0045's tests |

---

## 15. Tools beside the pattern (both Proposed)

Two records of 2026.12.04 decide clients that stand outside the mechanism: ADR-0082, a workflow and policy editor,
and ADR-0083, a lease console. Each gives its deployment position as "A tool beside the pattern, and not part of
it". Nothing in either is modelled or checked. A first slice of the editor is built in `editor/`, and one read the
console needs is built at the reference. The console rests on ADR-0050, which is provisional, and both records'
layer views are for the overlay (§14), which is unbuilt. Most clauses are marked in the records as the drafter's
choice. Whether a paper mentions either tool is a scope decision (§26).

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| tl.1 | D | The editor drafts and decides nothing | It reads and writes files in a working tree, and holds no lease, session, signing key or credential for a plane; it has no control named run, deploy, load, grant, vote or approve | ADR-0082 §1 E-1, E-2 | Proposed; a first slice built (`editor/`) | Not taken for the prototype: a hosted service, which would hold authors' credentials and be a new place for a draft to be altered between the author and the gate | A prototype: "not a promoted artifact and no deployment declares it" |
| tl.2 | D | The file is the model, and the canvas is a view | What is drawn is the reference's `Definition`, field for field; the digest shown is of exactly the bytes written, and there is no run button and no simulation | ADR-0082 §1 E-4; §3 W-5, W-6 | Proposed; built in the slice | Not taken: adopting an existing agent-workflow builder with an exporter, since none found holds a seating, a guarded edge, a delivery mode or a voted budget | "A second place now computes digests and revisions. If it disagrees with the reference, the editor is wrong" |
| tl.3 | M | An editor's check may refuse and never admit | It runs the program a gate runs, by the same pin, and re-implements no check; a clean run is the author's own reading and not gate evidence, and a check with no program is shown as not run, never as passed | ADR-0082 §5; ADR-0069 §9 C-2 | Proposed; the workflow load check runs in the page | | No program in the tree runs the three ADR-0007 gates on a bundle (finding 2); the charter-narrowing and Persona-completeness checks have none either |
| tl.4 | D | A bundle is edited as files, and every edit is a new bundle | The editor computes the content revision as the reference does and marks each pin gone stale; it says that removing a rule can only widen the composed decision, up to the floor, and it shows the floor without editing it | ADR-0082 §4 B-1 to B-7 | Proposed; not built | Not taken: a form or a natural-language field that writes Rego; editing the Cedar floor as well | A list of differing test cases with no entries "shows that no test distinguishes the two. It does not show that they agree" |
| tl.5 | D | Promotion is the pipeline's | The editor's part ends before the round: the author submits with their own session, on a carrier the mechanism opens the pull request, and the editor shows where each digest has reached and whose word each line is | ADR-0082 §7 C-1 to C-9 | Proposed; not built | Not taken: an editor that holds the author's session and submits; one that opens the pull request with a token of its own | "An author takes one more step than a button would cost". The tally, sign and publish stages have no workflow in this repository |
| tl.6 | M | A voter who reads through the editor relies on it | That a wrong draft is caught downstream holds for an author; a grant seat's holder who votes on what the canvas shows could approve an edge it did not draw, "a failure that adds, by way of a person's vote" | ADR-0082 §9, finding 1 | Proposed; left undecided by the record | | "A picture persuades. A graph that looks right is easier to approve than a file that has been read". Until it is decided the editor's pages say a vote is cast on the digest and the gate's evidence |
| tl.7 | C | Tools outside the trusted base | Neither tool declares a degeneracy or adds a row: the editor stands where an author's text editor stands, and the console where its operator stands, `Mediated`, havoc and outside the base | ADR-0082 §9; ADR-0083 §7; ADR-0045 §2 | Proposed | | The editor's lockfile names 173 packages, and "No one has audited them" |
| tl.8 | D | The editor and the console are two programs | They share a canvas and components, and no origin, state or credential: one opens untrusted files and the other composes requests an operator signs | ADR-0082 §1 E-6; ADR-0083 §1 N-5 | Proposed | Not taken: one program with two modes; one record for both | |
| tl.9 | D | Agent building is left to other tools | A Persona's configuration is drafted as a file and a node's lineage is shown beside its tag; the model's parts are picked by digest, the editor runs no model, and independence is looked up in a supplied table and never computed | ADR-0082 §3 W-7, W-8; §4 M-1 to M-7 | Proposed; decided and not built | Not taken: building the agent in the editor; a box that tries a prompt against a model; computing independence in the editor, since "an editor's table would be a second table" | The Persona half writes a file nothing loads. "A prompt becomes easy to change, and each change is a new Persona that needs its own promotion" |
| tl.10 | D | The layers view drafts only what a tally votes | Command, intent and autonomous are read onto the overlay's planes; narrowing is checked field by field at draft time, a mission is one change set, and the autonomous layer offers no person and no promotion | ADR-0082 §6 P-1 to P-8 | Proposed; not built; for the overlay only | Not taken: keeping the overlay's fields in a second file so that `workflow.json` stays loadable | It draws files nothing loads, from a derived example, and every page carries the word *illustrative* |
| tl.11 | D | The console is a plane's client and adds no path | It reads what a plane exposes and submits a control request an operator signed; it composes only ADR-0050's six, and "can do nothing its operator could not do without it" | ADR-0083 §1 N-1 to N-4 | Proposed; rests on ADR-0050, provisional | Not taken: a console that can grant a first lease, a retry of a failed node or a larger budget | A record about a client caused a change to the reference, for which ADR-0033 is owed an addendum |
| tl.12 | D | The key stays with the person, and what is signed is what is shown | The console composes a request's bytes and shows the request in full; a signer the operator controls signs them | ADR-0083 §2 S-1, S-2 | Proposed | Not taken: the page holds the operator's key, which every script the page loads could reach | "Signing outside the console is slower than a button, at the moment an operator may be in a hurry" |
| tl.13 | P | The deny is never made harder | A deny is within reach in every state the operator can be in, and never behind a confirmation that needs a second person | ADR-0083 §4 O-6; ADR-0050 §4 | Proposed | Not taken: a second person's confirmation before a deny, which "would weaken the one thing an operator can always do" | `FenceEpoch` sent from the console stops the fleet: "An availability cost, as it already is for any operator" |
| tl.14 | D | For a workflow's leases the console can only subtract | Inside a workflow it offers the three denies and neither add; there is no retry, skip, force or top-up, and an operator's add elsewhere can only keep or narrow | ADR-0083 §3 F-1, F-2; §4 O-3 | Proposed | Not taken for the prototype: a router's screen for a person in an orchestrator seat | "Lease management" is "narrower than the phrase suggests": a person who expects to restart a node or raise a budget is sent to a promotion |
| tl.15 | D | Control facts, not payloads | A lease, a round, a fence, a tally, a finding's existence; the console opens no round topic and reads no session token | ADR-0083 §1 N-6; §6 Q-2 | Proposed; the token-free read is built at the reference | Not taken: showing payloads, which would make the console a reader of every round in the domain | The reference's `workflow_status` still returns each live lease's session token. "Who may read a plane's state is stated nowhere the drafter found" |
| tl.16 | M | One replica's answer, and no wall clock | Every fact names the replica and the log index it was read at; a lease's remaining life is that replica's reading of its own monotonic clock; an outcome is read back from the log and never shown as done because a request was sent | ADR-0083 §2 S-4; §4 O-8; §6 Q-1 | Proposed | Left open: reading through a quorum of replicas | It "is honest and less comfortable than a single truth" |
| tl.17 | D | Three layers, and nothing composed below the intent boundary | At the autonomous layer the console composes nothing; what it shows there is what has been heard, with its age, and a stop is shown as bounded by `K_up` and not as instant | ADR-0083 §5 Y-1 to Y-8 | Proposed; for the overlay only; nothing built | Not taken: a release screen for an irreversible effect | It "cannot be seen working until the overlay is built", and until then is pages over a replay |
| tl.18 | M | The console's worst case is its operator's | "The worst a console can do with a signature is what an operator can do, and the worst it can do without one is mislead" | ADR-0083 §7 | Proposed | | A console that hides a live lease leaves a deny unmade; what bounds that is peers reading the log by their own means, expiry and the Observer |

---

## 16. Deployment variation and the trusted base

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| va.1 | M | Degeneracy, not a ladder | A deployment is obtained from the archetype by driving named parameters to limiting values; rungs are per axis and a deployment is a tuple | ADR-0023 | In force · AR |  | The ladder "was only ever true on one axis". The set of axes is not enumerated |
| va.2 | M | Premise loss, not weakening | Theorems are present or absent; they are computed void, never weakened | ADR-0023; ADR-0045 | In force · AR |  |  |
| va.3 | M | The admission test | A variation with a capability the archetype lacks means the archetype is incomplete | ADR-0023 clause 4 | In force · AR |  | Nothing bounds how the archetype grows; the record that would is deferred |
| va.4 | D | Two kinds of degeneracy, and type changes | A mechanism degeneracy reopens proofs; a declaration degeneracy reopens nothing; a move of a participant's type is declared at the same gate | ADR-0023 | In force · AR |  | A type change can void no theorem while moving what the theorems are about |
| va.5 | D | The declaration record and the composition note | Kind, parameter, archetype value, deployed value, premises falsified, theorems voided, type changes, mitigation; above one parameter, the jointly falsified theorems | ADR-0023 §6 | In force · AR |  | "An empty delta is a claim, stated as one"; a missing note fails at the gate |
| va.6 | D | The trusted base is declared row by row | Three classes: delegated, trust root, excluded; and a refusal for what can add authority and is fixed by nothing | ADR-0045 | In force · AR; thirty-seven rows |  | "An undeclared row is false" |
| va.7 | M | Rows are premise nodes | Each row's "trusted for" sentence is a premise of the theorems that rest on it; removing a row tightens, adding one needs a record | ADR-0045 §3 | In force · AR |  |  |
| va.8 | M | What runs is a row | The implementation as a refinement of the specification, the model checker, the prover and the build toolchain are trust roots for every deployment | ADR-0045 (T-0045-28 to T-0045-31) | In force · AR |  | **No refinement exists.** The rule caught the record's own first draft |
| va.9 | D | A computed theorem inventory | A table binds each property to its rows, parameters and gaps, and a script computes what holds for a declaration | [`spec/theorem-premise-binding.md`](../spec/theorem-premise-binding.md); `spec/inventory.py` | Draft table |  | At the reference 19 of 43 theorems hold (graph results of 2026.11.07 and 2026.11.17) |
| va.10 | D | Assumptions of use, at the front | Eighteen assumptions, each with what is lost if it does not hold | ToO §13 | Narrative |  | The reference fails the first |
| va.11 | D | A specification graph with typed edges | Edges are typed by what they leave to a person, and a theorem is inherited at the grade of its weakest edge | ADR-0057 | Proposed; the graph is built | A tree of specifications; "pinned" as an edge type. Not taken: a fixed set of layers; holds or void, with no grades | Every theorem the reference keeps holds at grade *trusted* and at no grade above it. "Grades will look worse than the prose" |
| va.12 | D | A deployment declares its graph as an overlay on the archetype's | It keeps, replaces, adds or omits nodes and types every edge it re-establishes | ADR-0058 | Proposed |  | "Graded claims invite grade-shopping" |

---

## 17. Concrete policy entries and values

Where a paper wants examples of policy as written. Identifiers here are the floor's and the rules floor's own, and
several letters collide across the two (the R-numbers name rules-floor entries in ADR-0026 and Run entries in the
policy floor).

| id | Where it lives | Entry or value | What it says | Basis |
|---|---|---|---|---|
| pv.1 | Composition | `admit ⟺ floor_permit ∧ ¬bundle_deny` | The whole admit decision above the mechanism's own checks | ADR-0030 §1 |
| pv.2 | Policy floor, Build | `B10-only-thinkers-author`, `B6-vote-seated` | Alphabets bounded by seat kind | ADR-0037 §4; [`floor/genesis-floor.cedar`](../floor/genesis-floor.cedar) |
| pv.3 | Policy floor, Build | `B7-author-recused`, `B8-grant-only-from-grant-seat`, `B9-voters-do-not-author` | Recusal and the vote envelope are floor text, so relaxing them is a floor relaxation | ADR-0022 A1; ADR-0024 |
| pv.4 | Policy floor, Run | `R1-actuate-allowlisted`, `R3-observer-live`, `R4-consult-pinned` | The allowlist, coupling on effects only, and pinned ingress | ADR-0041; ADR-0039 §2; ADR-0040 §1 |
| pv.5 | Policy floor, Run | `R5-no-read-then-send`, `R6-no-steered-destination`, `R7-no-replayed-destination` | The three label forbids | ADR-0047 §7 |
| pv.6 | Policy floor, operators | `C1` to `C9`, with `C8-task-label-in-bounds` | The six operator control actions and their facts, re-checked at apply | ADR-0050 (Provisional) |
| pv.7 | Policy floor | `X2-erasure`, `F-forensic-classes` | The one exception, and the six classes it may not touch | ADR-0013; ADR-0028 |
| pv.8 | Policy floor, a stage not in force | `R8-route-own-decision`, `R9-only-orchestrators-route` | Workflow routing | ADR-0054 (Proposed) |
| pv.9 | Rules floor | R1 `quorum = "all"`, R2 `minGrant ≥ 2`, R5 no key both anchor and roster, R6 a bound on the exception count, R7 no break-glass grant authorizes an issuance, a vote or a promotion, R9 a relaxed quorum stays at two or more | What every anchor issuance must satisfy; R3, R4 and R8 were withdrawn | ADR-0026 |
| pv.10 | Values file | `K = 8`, `T_obs = 5000 ms`, `T_persona = 1 h`, lineage thresholds unset | Every number is a placeholder, pinned by digest with the floor and the schema | [`floor/genesis-values.json`](../floor/genesis-values.json) |
| pv.11 | Mechanism parameters | Corpus root, tool allowlist, round bound `R` | Not policy: a relaxation would be a mechanism release | ADR-0022 §3; ADR-0039 |
| pv.12 | Bundle data | Label-to-delivery-mode table per seat kind | Clear or handle, where it can only subtract | ADR-0047 §3; `policies/data.json` |
| pv.13 | Bundle tier | `default allow := false`; refusals on undeclared or ill-typed tool inputs and on a Run entry with no declared channel | "Allow" means nothing refuses | `policies/bundle.rego`, `policies/tool_schema.rego` (placeholders, not promoted) |
| pv.14 | Where a value goes | A value whose relaxation adds authority lives in the floor or the issued rules; one that can only subtract may live in a bundle | The placement rule behind pv.10 to pv.13 | ADR-0039 §1; ADR-0041 §5; ADR-0080 §7 |

---

## 18. Formal method and modelling practice

ToO §11.3 lists forty-six lessons from the corpus's TLA+ work, each in a sentence, and is the best single
source for a methods section. The rows below are the declared method and the practices around it.

| id | Kind | Item | The practice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| fm.1 | D | The method is declared by record | TLC checks mutations and witnesses at small constants; the proof system proves each invariant under the hypothesis that the mutations breaking it are absent | ADR-0046 §1 | In force · AR | Declaring the method in the narrative only, with no record | "TLC's results are evidence, not proofs" |
| fm.2 | C | One module per record's properties, with its header as contract | The header names each property with the clause it states, each mutation with the property it must break, and what is abstracted | [`spec/README.md`](../spec/README.md) | In use |  | Each module is proved alone; that they hold together in one deployment is argued in the records, not proved |
| fm.3 | R | One `Mut` switch, one guard per mutation | Each mutation removes one guard, and a results row runs it against the property it must break and those it must not | `spec/README.md`, Practice 1 and 2 | In use |  | The mutations are hand-picked (practice assessment §4.3) |
| fm.4 | C | Witnesses that must be violated | Every reachability claim is a `Never…` property TLC must find violated, so no property holds vacuously | `spec/theorem-premise-binding.md`; G2 §3 | In use |  | For TLA+ the non-vacuity gate is a convention, not a decision procedure |
| fm.5 | M | Properties written to be local | A property is a write-once flag or a statement over an append-only set, so the inductive step is the guard a mutation removes | [`spec/proof-method.md`](../spec/proof-method.md) §3, §5 | In use |  | Stated this way so they would be inductive: "the hard half of the work was done or excluded" |
| fm.6 | R | A proof is a second derivation of what a mutation breaks | Each theorem's hypothesis is the set of mutations that break it, written apart from the binding table; where the two disagreed, TLC sided with the proof | ADR-0046 §5; ToO §11.3 | In use |  | Five corrections came from it |
| fm.7 | R | Flip one hypothesis | A proof's own non-vacuity is checked by flipping a hypothesis in a scratch copy and requiring failed obligations | `spec/proof-method.md` §2 | In use |  | For most modules the failing counts are "in the session, not in the corpus"; for `Planting` and `DualCoupling` they are kept (fm.37) |
| fm.8 | C | Frozen by digest, changed by successor | A module cited by an accepted record is frozen; a change is a successor module, and proof and liveness modules extend without editing | `spec/README.md`; ADR-0046 §4 | In use; checked in CI |  | A successor can move its proof: one obligation of 502 failed |
| fm.9 | M | Small literal constants, bound in the run script | A bound that only cuts the state space needs no assumption in the proof | `spec/README.md`, Practice 1 to 4 | In use |  | Practical constants are "not yet done for any module" |
| fm.10 | R | A remainder with no bound is checked under a stated cap | And the cap's own row shows it binds nothing the unmutated module does | ToO §11.3 | In use |  | "What TLC needs a cap for, a proof may not" |
| fm.11 | C | The vocabulary rule | *Checked*, *proved*, *proved in Lean*, *certified*, *sampled*: each means one thing, none is shortened, and none means reviewed | ADR-0046 §1; ADR-0053 §1 | In force · AR |  | Where a narrative says a property is proved of the running reference, it is wrong |
| fm.12 | D | The prover is a trusted-base row | Its identity is fixed by a digest every results file prints | ADR-0046 §2, §3 (T-0045-31) | In force · AR | A delegated row, since an unsound prover adds. Not taken: tracking the 1.9 GB binary in the repository |  |
| fm.13 | R | A certified run accounts for every obligation by route | Normalization, an SMT proof an independent checker accepted, a Zenon proof Isabelle checked, or a temporal step no checker confirms | [`spec/proof-certification.md`](../spec/proof-certification.md) | 36 of 39 proof modules certified at G13, 18,015 obligations; sixteen of the 39 are of Proposed records or of a draft no record carries |  | The prover's translation and normalization stay trusted; every temporal step rests on an unchecked backend; "a certified proof is not a verified one" |
| fm.14 | R | A checker's "no errors" can say nothing | The prover's check option covers only one backend's scripts; for an all-SMT module it checks an empty theory | `spec/proof-certification.md` §1; ADR-0046 E2 | Finding |  |  |
| fm.15 | R | A known-unsound trust root, kept and disclosed | Three cases are known in which the pinned prover proves and certifies a false statement. Two are recorded against its row; the third, found 2026.12.15 in a certified proof of this corpus, is in two pending entries the custodian deferred to an expert review. All three are reproduced as files and avoided by writing rules and a scan | ADR-0046 A2, A3, and A4 (pending); G13 item 127; `spec/proof-certification.md` §8, §10; `spec/defects/` | In force · AR, for the first two cases; the third is in no record in force |  | **No check detects the first case.** Upstream has closed its reports of the first and third, and the second is open; the pin has all three |
| fm.16 | R | The scan | Every obligation is read as the prover forms it, and each module is run again with every identifier renamed | `spec/proof-scan.sh` | In use |  | "The scan says where to look"; it is "a check by a second naming, not a proof" |
| fm.17 | M | A fixed prover is a different prover | A release that fixes a defect is a new trust root identified by digest, so moving to it is a change of trust root and not an upgrade | ADR-0046 A3; ADR-0077 | In force · AR; the move is Proposed, and has not been made | Not taken: moving the pin with the CI change in one step; moving it without the certified rerun | After a move "the corpus cites two prover builds" |
| fm.18 | D | A second deductive method that shares no trusted base with the first | Lean re-proves the modules' theorems by kernel-checked induction in place of the temporal backend, and certifies nothing new | ADR-0053 | In force; the marker is for `refines(Seats)` only; fifteen proof modules at G13 | Replacing TLAPS with Lean. Not taken: embedding TLA+'s semantics in Lean; for now, translating the Rust mechanically | "A second derivation by the same hand and not a second reader"; twenty-four proved modules have no encoding |
| fm.19 | M | Each Lean result names the premise it adds | A re-encoding adds "the Lean system is the module"; a transcription adds "the Lean function is the Rust function"; each premise is read, not checked, unless a check exists | ADR-0053 §1, §2 | In force; the marker is for `refines(Seats)` only |  | A Lean proof of the code "is not a proof of the code" (G13 §8) |
| fm.20 | R | State-graph comparison of an encoding | The model checker dumps the module's whole state graph and a proved mirror is evaluated on every state and edge, under every mutation | ADR-0053; `spec/lean/` | In use for three encodings |  | An invariant cannot see an encoding that is too lax or too strict: one dropped check kept both invariants and added 3,552 edges |
| fm.21 | R | A result counts only with its kernel replay | An axiom listing reported nothing for a theorem resting on a falsehood added with the kernel check off; a fresh replay refused it | ADR-0053 §2 | In use |  | The replay is the same kernel in a fresh process, not an independent checker |
| fm.22 | R | A negative control for every checker | Each checking tool is shown refusing something it should refuse | `spec/proof-certification.md` §7; ADR-0053 §2; ADR-0057 | In use |  | "A gate that cannot fail proves nothing" |
| fm.23 | R | Mutants at every layer | Mutated encodings, mutated models of the code and a mutated copy of the code against the trace replay must each fail where the mutation bites | ADR-0053 §2 | In use |  | Mutants are scratch copies and are not committed |
| fm.24 | D | The per-property modules are not a specification of the mechanism | An operational model of the code's `apply` gives a refinement something to be to | `spec/Mechanism.tla`; ToO §11.3 | In use; pinned, not frozen |  |  |
| fm.25 | R | Trace validation as drift detection | The reference records every step and the operational model replays it | `spec/README.md`, Practice 5 | 96 of 100 traces match, 2026.12.09; three of the others load a workflow, which the model does not cover, and the fourth is a refusal it lacks (G13 §3) |  | "A model written from the code by the same hand agrees with the code". It is a harness, not a refinement |
| fm.26 | R | After a trace matches, break the model | Six edits each removing one modelled thing were each caught, and the one that first passed revealed a missing test | ToO §11.3 | In use |  |  |
| fm.27 | R | Run a model against what the code did | A model of the code that omitted a lease's end kept every proof and failed 25 of 58 traces on first replay | ADR-0053; ToO §11.3 | Finding |  |  |
| fm.28 | M | Liveness in extensions of frozen modules | A liveness module adds fairness and leads-to properties, and its proof shows the extension refines the base so safety carries over | `spec/README.md`; `spec/proof-method.md` §5c | In use |  | **No liveness is proved.** Four leads-to properties are checked at small constants |
| fm.29 | M | Fairness named for whose obligation it is | Each fairness condition is on an action, has a row that drops it and breaks a property, and becomes an assumption of use | `spec/proof-method.md` §5c; ToO §13 (A12, A18) | In use |  | A fairness condition on states can leave a specification with no behaviour, under which every property holds |
| fm.30 | R | A mutation can pass every safety check | One mutation reaches every state the unmutated module reaches, and only a leads-to property catches it | ToO §5.5, §11.3 | Finding |  | A deadlock check is not a liveness check |
| fm.31 | M | Availability claims as `ENABLED` invariants | "The mechanism never gates this" is a state invariant, proved in one step | `spec/proof-method.md` §3 | In use |  | It is where the prover's first unsound case was found |
| fm.32 | R | A property check can refute a record faster than a review | A 2,000-trial random check refuted a record's monotonicity claim on the day it was written | ADR-0035; ToO §16 | Finding |  | The revision that leaned on the claim was written before anyone read the check |
| fm.33 | M | A model can be too coarse, or omit the path | One global epoch could not tell revoking one from revoking all; a module with no renewal step could not see a downgrade at renewal | ToO §11.3 | Findings |  | Each fix was a witness or a mutation in the model's own vocabulary |
| fm.34 | R | Dated self-assessments, added and not edited | The method note records why the proofs were cheap and where that stops | `spec/proof-method.md` §5 | In use |  |  |
| fm.35 | R | Run a proof under two builds of its prover | CI reruns every proof under a newer build than the pinned one; the two disagreeing on one lemma is what found the third unsound case | ToO §11.3; ADR-0077 | In use; ADR-0077 Proposed |  | It "corroborates the results" and "certifies nothing" (G13 §2.9). The model checker had agreed with the faulty proof, because both tools take the first true arm |
| fm.36 | M | Say what a property needs from people | A module declares norms the mechanism does not impose and runs every property with and without each, so a guarantee that rests on a watcher's duty is told apart from one the mechanism gives alone | `spec/NormFoldNorms.tla`; ADR-0086 §2; ToO §11.3 | Proposed; checked and proved |  | One module uses the form |
| fm.37 | R | Ask whether each hypothesis is needed | Every mutation hypothesis is dropped in turn and the lemma must then fail: thirty-two in all, each time failing | `spec/proof-drop.py`; G13 §3 | In use for `Planting` and `DualCoupling` |  | Done for two modules of thirty-nine |

**What the 2026.11.19 practice assessment found weak.** No refinement or composition inside the TLA+ layer, by
choice; no leads-to property proved; weak context hygiene in the two longest proofs; flip-test outcomes not kept
as evidence; hand-picked mutations
([`topak-tla-practice-assessment-2026.11.19.md`](topak-tla-practice-assessment-2026.11.19.md), "an answer, not a
record").

---

## 19. Evidence hygiene

| id | Kind | Item | The practice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| ev.1 | C | The results file is the evidence | Dated, generated by script, stamped with the digests of the module, the tool and the runner, with each row against its expectation; never edited | `spec/README.md` | In use; frozen in CI |  | Older files are hand-assembled output |
| ev.2 | R | Negative results are recorded as such | A row that did not finish is recorded with the time allowed | `spec/README.md` | In use |  |  |
| ev.3 | R | Every tool a result rests on is pinned by digest | A wrapper refuses a binary that does not match its pin | `tools/TLA-PIN`, `tools/TLAPS-PIN`, `tools/LEAN-PIN`, `tools/OPA-PIN`, `tools/TLA-KIT-PIN` | In use |  | Upstream release tags float; a fresh install does not yield the pinned prover |
| ev.4 | R | Sync checks say when evidence has gone stale | A proof or Lean results file names the text it is of, and a script compares that with the tree | `spec/proof-sync.sh`; `tools/lean-sync.sh` | In use |  | "Regenerating stamps the current digests. Green shows only that it ran" |
| ev.5 | R | CI regenerates and compares, and never writes evidence |  | `.github/workflows/results.yml` | In use |  | **CI gates nothing**: the required-checks ruleset is disabled (G13 §8) |
| ev.6 | R | The ratchet | A check with findings that predate CI shows what stands and fails only on what a change adds | `tools/ratchet.py` | In use |  | Its exit status is ignored, so a checker that crashes passes (ADR-0070) |
| ev.7 | D | The code pins the corpus | The reference pins the digest of every record and module it follows, and a test fails when one moves | `mechanism/corpus-pins.sha256` | In use |  | Whole-file pins trip on history-only edits; a cached test binary once checked another tree |
| ev.8 | D | Every cut is measured | A manifest lists the digest of each file at a checkpoint or reference tree and verifies at its own commit | [`manifests/README.md`](../manifests/README.md) | In use |  | A manifest cannot hold its own digest; what the exclusion list leaves out is unmeasured |
| ev.9 | R | Ratification conditions are reproduction conditions | A method record is ratified when its results regenerate byte for byte on the custodian's machine and a custodian-chosen mutant fails | ADR-0046 §7; ADR-0053 §7 | Met at ratification |  | "Each step was run by the drafter at the custodian's direction, so the independence the condition sought is not yet had" |
| ev.10 | D | Tools in a published image pinned by digest | With its provenance attestation checked before any job uses it | ADR-0077 | Proposed; built and run in CI | Not taken: pinning the image by tag; a new trusted-base row for the image | The corpus's CI would depend on a registry and on a repository with one custodian |

---

## 20. The reference implementation and the rehearsal, as evidence

| id | Kind | Item | The choice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| rf.1 | M | Evidence, not the verified object | The reference is "the same kind of evidence as a TLA+ check", cited by manifest digest and commit; never promoted, in no trusted base, not a deployment | ADR-0033 §1 | In force | No reference, TLA+ only; the reference promoted in place as the mechanism | "A running program invites being mistaken for the mechanism". It fails assumption of use A1 |
| rf.2 | R | Execute the record | A ratification condition names what must be run and seen; what running code finds goes back to the record that owns it | ADR-0033; ToO §9, §15 | In use |  | "A record that nothing executes is checked only by the person who wrote it" |
| rf.3 | R | Evidence by addendum | Each run of the reference is a new addendum with its own manifest, saying what it discharges and what it does not | ADR-0033 §7 | Twenty-three addenda at G13, three of them pending |  | An addendum true when written was made false by a later batch |
| rf.4 | D | Replicas are crash-recovery, not Byzantine | Agents never speak the consensus protocol, so the premise about agents is unchanged | ADR-0033 §3 | In force | Deferred: Byzantine consensus for the replicas | A compromised replica can propose an admit no floor evaluated |
| rf.5 | R | Every gap is tagged in the code | `PROVISIONAL`, `SIMULATED`, `BOOTSTRAP`, with a register of assumptions and gaps | [`mechanism/GAPS-AND-ASSUMPTIONS.md`](../mechanism/GAPS-AND-ASSUMPTIONS.md) | In use |  | "The floor pin fails loudly; the `PROVISIONAL` tags do not" |
| rf.6 | R | What building it taught | Eleven findings changed five records inside two days, three of which only running code could produce | ToO §9, §15 | Narrative |  |  |
| rf.7 | M | What it does not show | Confinement, tool hermeticity, the Observer as a detector (a scripted one reads and refuses since 2026.12.08, by fixed rules), a first lease from a quorum, that a label is true, scale, "and that the floor is the right floor" | ToO §15 | Narrative |  | The reference follows two Proposed records, at the custodian's direction |
| rf.8 | R | Rehearse a novel criterion before ratifying it | The lineage rule ran end to end on small models pre-trained from scratch, with each exclusion clause shown to fire alone | ADR-0035 §8; [`slm/README.md`](../slm/README.md) | Not a corpus record |  | Measured at a scale "too small to set θ from"; nothing at that size is a usable Observer |
| rf.9 | R | Use cases played out against the real bundles | A simulator turns a stated use case into an illustrative deployment and replays it with injected adversity | `.claude/skills/use-case-simulator`; `derived/recon-fleet-7-2026.11.10/` | Illustrative; "not a record and cannot run" |  | Not read for this inventory |
| rf.10 | R | The pattern read against hard cases | Forty-five historical episodes, each with where the pattern answers and where it cannot | `derived/scenarios-2026.11.12/`; one entry added in `derived/scenarios-2026.12.16/` | Derived; its suggested entries are not made, and its findings are carried as debt (G13 item 122) |  | A stop's cost in the world is priced nowhere |

---

## 21. Governance and process

How the corpus is kept. A paper on the pattern might give this a section of its own, or leave it to a companion
(§26).

| id | Kind | Item | The practice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| gv.1 | M | The corpus governs itself | The design process is the pattern's Build, in its genesis phase, with custody declared: one custodian, (1, 0) | ADR-0029 | In force | Declaring the solo corpus a degeneracy |  |
| gv.2 | P | Unilateral ratification, with the risky part tracked as debt | A record carrying a privileged-path, exhaustiveness, reversal or debt-resolving claim is marked confirmation-required and waits for the first post-bootstrap quorum | ADR-0029 §2, §4 | In force | Unilateral ratification with no confirmation class. Superseded: ratifying only the bootstrap set | The bootstrap set cannot be marked, since confirming it under itself would be circular |
| gv.3 | P | Provisional | A record ratified without meeting its own condition is in force, subject to redesign, and says what it lacked | ADR-0029 A4 | In force · AR | Leaving the reference to follow records not in force |  |
| gv.4 | P | Bootstrap needs an independent review of the whole corpus | By a reader who is not the author, at one manifest digest, with every finding applied, declined with reasons or carried as named debt | ADR-0029 A2 | In force · AR |  | **No reviewer is engaged, and no review pass has completed** |
| gv.5 | P | No forcing function | Genesis may last indefinitely; "the debt is visible, not bounded" | ADR-0029 §7 | In force | Declined for now: a forcing function, replaced by the debt ledger |  |
| gv.6 | C | Records change only by typed history | An accepted record's text is not edited; amendments, errata, revisions and dependent entries are typed rows, pending until a batch applies them | [`decisions/README.md`](../decisions/README.md); `.claude/skills/drafting-records` | In use |  | The content rule is checked by the custodian at review, not by a script |
| gv.7 | R | Options and costs on the record's face | Each record lists the alternatives with graded dispositions, its negative consequences and its open obligations | Records' Options and Consequences sections | In use |  | The 2026.11.11 review counts 28 obligations met and not struck (G12 item 121) |
| gv.8 | R | Ratification conditions as marked checklists | Every item says Met, with evidence and digest, or Not met, "because an unmarked item reads as met" | `.claude/skills/drafting-records`; G12 §5 | In use |  | A line marked Met "is a claim to check" |
| gv.9 | R | Numbered batches | A batch applies status lines, history rows and dependent entries together | `.claude/skills/ratifying-records` | Batch 43 on 2026.12.16 |  | Eleven batches fell in five days (ToO §12 item 3) |
| gv.10 | D | The checkpoint is the state of record | One cut, never revised, ending with what it does not claim; errors are recorded forward | [`checkpoints/README.md`](../checkpoints/README.md); G13 §8 | G13 is current |  | What is ratified between two cuts is in no checkpoint until the next: four batches were, between G12 and G13 |
| gv.11 | M | Ranked layers, and the checkpoint wins | State of record, decisions, narrative, evidence, derived; a disagreement between layers is a finding whichever is right | [`REVIEWERS_GUIDE_README.md`](../REVIEWERS_GUIDE_README.md) §3 | In use |  | Each cut is made with the narrative a revision behind (G13 §8); revision 17 followed G13 the same day |
| gv.12 | C | Derived documents are dated and frozen | Never revised; a new one is written, and its head says its basis and what was not run | [`derived/README.md`](README.md) | In use; checked in CI |  |  |
| gv.13 | D | The freeze is checked, not only declared | A script refuses a change to a checkpoint, a derived document, a results file, a manifest or a cited module | `.github/scripts/frozen-files.py` | In use |  | Not binding while the required-checks ruleset is disabled |
| gv.14 | D | One living findings ledger | Every finding gets a row under its own identifier, graded at a named commit; no row is ever called closed | ADR-0078; [`findings/README.md`](../findings/README.md) | In force since Batch 42 | A dated register for each review; the checkpoint's open list; revising the frozen documents; an issue tracker; a Markdown table | At G13: 1,047 rows, 767 not dispositioned, 869 graded behind G12 |
| gv.15 | P | Three dispositions, and only the custodian's | Applied, declined with a reason, or carried as named debt; "declining a finding does not make the sentence it was against true" | ADR-0078 §6 | In force |  | A disposition is "the drafter's own" until a non-author has read the finding |
| gv.16 | D | A disposition is made at a presentation | A program shows the rows as they are and says what was left out; the assistant selects and adds nothing to a row; the custodian decides on a sheet; each decision is checked before it is written | ADR-0079 | In force since Batch 42; nine passes | The assistant showing rows in the session and writing what the custodian says; the custodian editing the ledger's cells; the pull request's diff as the gate | "The assistant is a model choosing what the custodian sees … this record does not remove it. It bounds it" |
| gv.17 | R | What the first pass got wrong is in the record | The assistant chose 192 of 938 rows, decisions were "three words each", and three declines were taken back only because the custodian asked to see them | ADR-0079, Context | In force |  |  |
| gv.18 | P | A wrong safety claim is a security report | For a design-only corpus, a weak invariant or a bypassable floor policy is handled as a vulnerability | [`SECURITY.md`](../SECURITY.md) | In use |  |  |
| gv.19 | P | Open licences, a funding register, stated commitments | Code under Apache-2.0, documents under CC BY 4.0; every funding source listed from the day an application is submitted | `LICENSE`, `LICENSE-DOCS`; [`FUNDING.md`](../FUNDING.md); `AI_SAFETY_README.md` §7 | Licences in use; the register and the commitments are drafts |  | Neither licence restricts the field of use |
| gv.20 | C | The vocabulary is governed | Named term collisions with rules, and each retired phrase with its replacement | [`narrative/glossary.md`](../narrative/glossary.md) §13, §14 | In use |  | Identifier collisions still stand across records |

---

## 22. Human and AI authorship

| id | Kind | Item | The practice, in a sentence | Basis | Standing | Rejected or not taken | Cost or limit conceded |
|---|---|---|---|---|---|---|---|
| ha.1 | C | Assisted drafting is the rule, and every text says so | Nearly everything ratified since G9, and everything drafted since G11, was drafted by an AI assistant at the custodian's request | ToO §0 | Narrative |  | ADR-0029 has no criterion for it (G12 item 66) |
| ha.2 | C | The provenance of every choice is marked | What the custodian said is marked as theirs; every other choice is the drafter's and names the live alternative | `.claude/skills/drafting-records`; G12 §5 | In use |  |  |
| ha.3 | P | Who decides what | The assistant may run gates and write rows; only the custodian decides whether to ratify, what is in a batch, and every drafter's choice | `.claude/skills/ratifying-records` | In use |  | "An inference is not a decision" |
| ha.4 | M | One hand is not independence | "Agreement among records, checks, proofs and code written by one hand is not independence" | ADR-0033; ToO §12 item 7 | In force |  |  |
| ha.5 | M | A fresh session is not a second reader | Reviews by fresh sessions of the same model say so and do not count toward the independent review | G12 §4; ADR-0070 §5.1 (Proposed) | In use |  | "Independence of context and not of lineage" |
| ha.6 | R | Auditing claims against evidence | A document is read claim by claim, each checked by class, each finding re-checked before it is reported | `skills/auditing-claims-against-evidence` | In use |  | "An audit by an agent is not the independent human reading" |
| ha.7 | R | Skills hold the working method | Each project skill states a principle, a workflow and the rationalizations to reject | `.claude/skills/`; `skills/` | In use |  | `.claude/` is measured by no manifest |
| ha.8 | M | The pace of drafting outruns reading | "The corpus can now be extended faster than it can be kept true" | [`topak-critical-review-2026.11.11.md`](topak-critical-review-2026.11.11.md), CR-61; ToO §12 item 22 | Open |  | Thirty-one records were drafted between G11 and G13, two of them ratified, and no second reader has read any |
| ha.9 | M | Whose hand is not shown | A program cannot tell whose hand filled a decision sheet, and session commits were signed as the custodian's because the key was loaded | ADR-0079, Context | In force |  | The custodian now commits each pass locally |
| ha.10 | D | A house style as the pattern applied to itself | Five components and four tiers of enforcement, each gate to say its tier | [`topak-assisted-development-house-style-proposal-DRAFT.md`](topak-assisted-development-house-style-proposal-DRAFT.md) | Undated draft; nothing ratified |  |  |

---

## 23. Claim discipline, and what the corpus says a publication must say

These bind the paper itself. Each is quoted or closely paraphrased from its source.

| id | Obligation | Source | Standing |
|---|---|---|---|
| cl.1 | A publication citing a confirmation-required guarantee says **author-ratified** until a first quorum confirms it. Twenty-nine records carry the marker at G13, as at G12, among them both privileged-path records, the floor language, the lease, the exhaustiveness claim, confinement, labels and the operator | ADR-0029 §3; ToO §0, §13 (A8) | In force |
| cl.2 | A publication citing a provisional record says **author-ratified, provisional**, and builds nothing on it that could not be rebuilt | ADR-0029 A4; ToO §13 (A17) | In force · AR |
| cl.3 | A Proposed record is "not in force; nothing built on it is covered by a record" | [`ADOPTERS_GUIDE_README.md`](../ADOPTERS_GUIDE_README.md) §9.4 | Draft guide |
| cl.4 | "Nobody ships the archetype. The TLA+ properties are proved and checked of an unshipped configuration. The article must say so, with ISO 26262's safety element out of context (SEooC) as the precedent" | ToO §8.1 | Narrative |
| cl.5 | The capability cost comes first: no shell, no package installation, no network, no git. "The article has to say so before a reader who has used a coding harness says it for us" | ToO §2.4 | Narrative |
| cl.6 | *Proved* is never said of the running reference, and *proved in Lean* is never shortened | ADR-0046 §1; ADR-0053 §1 | In force · AR |
| cl.7 | The reference "may be cited the way a TLA+ artifact is: by digest, with the claim scoped to what the cited tests check" | ADR-0033 §1 | In force |
| cl.8 | An approval, a merge or a review comment on the forge is not a confirmation, "and the corpus will not cite one as such" | `.github/CONTRIBUTING.md` | In use |
| cl.9 | Every number without a measurement says it is a placeholder | ToO §12 item 13; G13 §8 | In use |
| cl.10 | A claim that "no comparable" does something is an assessment's, as of the date the comparables were read (2026.10.05 and 2026.10.09) | Feature list §13 | Derived |
| cl.11 | The co-author's name is spelled Varshney; their failure result is in §4.6 and Appendix B of their paper | ToO §11.1 | Narrative |
| cl.12 | The position papers do not call the pattern "control", "so as not to borrow that literature's word before the wider comparison is made" | `AI_ALIGNMENT_README.md` §7 | Draft position |
| cl.13 | "Empty is a claim, stated as one": zero counts and empty deltas are written | ADR-0023; ADR-0079 | In force |
| cl.14 | Documents are CC BY 4.0, so reuse carries attribution | `NOTICE`; `LICENSE-DOCS` | In use |

---

## 24. Limits a paper would have to carry

The corpus publishes its weak points against itself, and a paper that left them out would claim more than its
source. Three lists are kept:

- **ToO §12, "Where the argument is thin"**: twenty-seven places.
- **G13 §8, "What G13 does not claim"**.
- **Feature list §14, "Where the field is ahead, or the pattern exposed"**: twenty-three exposures.

The ones that bear on any headline claim, in the corpus's own order of weight:

| id | Limit | Source |
|---|---|---|
| lm.1 | **Nothing is independently reviewed.** Every record, module, proof and line of code is one person's working with an assistant, and no reader other than the author has read any of it | G13 §8; ToO §12 item 3 |
| lm.2 | **The sandbox gap.** No real principal is `Contained`; containment is real for no principal. "Still the single largest gap in the pattern" | ToO §12 item 1 |
| lm.3 | **What runs is not what is proved.** No refinement to running code exists; the nearest comparable has one | ToO §12 item 16; feature list §14 row 1 |
| lm.4 | **Anchor capture** is the first line of the residual-risk statement | ToO §12 item 4; [`topak-residual-risk-statement-2026.11.11.md`](topak-residual-risk-statement-2026.11.11.md) |
| lm.5 | **Collusion is uncovered.** Detection fails open against a colluding Observer; lineage independence is the only structural cover and is Proposed | ToO §12 item 12 |
| lm.6 | **Correlated review failure.** Unanimity multiplies reviewers without making them independent | ToO §12 item 2 |
| lm.7 | **No floor is ratified**, and fitness has no test | ToO §12 item 8 |
| lm.8 | **The values are placeholders.** `L` is unmeasured, `T_irrev` undeclared | ToO §12 item 13; G13 §8 |
| lm.9 | **No stall is shown to end.** Liveness is checked, not proved | ToO §12 item 21 |
| lm.10 | **The prover is known to be unsound**, and the pin has all three known cases, the third in no record in force | ToO §12 item 19; G13 §8 |
| lm.11 | **The replicas are trusted** as crash-fault machines | ToO §12 item 9 |
| lm.12 | **The operator design does not stand on evidence**, and break-glass rests on it | ToO §12 item 17 |
| lm.13 | **The design is growing faster than anyone reads it** | ToO §12 item 22 |
| lm.14 | **It is not deployable.** No deployment conforms and no deployment declaration has been written | G13 §8; `SECURITY.md` |
| lm.15 | **Latency, scale, expressiveness and incremental adoption.** Every grant, heartbeat and effect admit waits for a consensus round, and the guarantees need the agent to speak the alphabet | Feature list §14 rows 8, 9 |
| lm.16 | **No evaluation or red-teaming exists, even as evidence** | Feature list §14 row 22 |
| lm.17 | **Most of what reviews have found is undecided.** 767 of 1,047 findings have no decision, and the one person who may decide a row is the author of what it is about | ToO §12 item 26; G13 §7 |
| lm.18 | **What a person in a seat is shown is bounded by nothing.** An agent can shape what the person who would correct it reads, and no record treats persuasion | ToO §12 item 27; G13 item 132 |

---

## 25. External alignment and related work

Pointers for a related-work section. The comparables were read on the dates given and would need re-reading.

| id | What | Where | Note |
|---|---|---|---|
| xa.1 | Moon & Varshney (arXiv:2605.09045v2), sorted Concordant, Extended, Exposed | ToO §11.1; [`topak-external-and-competitive-assessment-2026.10.05.md`](topak-external-and-competitive-assessment-2026.10.05.md) §7 | The nearest comparable. Their refinement to running code is absent here |
| xa.2 | A 22-axis design matrix over ten comparables: agent sandboxes and policy gateways, durable-execution engines, capability and taint systems, governance toolkits | The 2026.10.05 assessment §2 to §6 | "Where TOPAK's design is alone" (§4) and "behind or exposed" (§5) |
| xa.3 | NIST AI RMF Playbook, all 72 subcategories marked; the TACIP discussion draft | [`topak-playbook-delta-inventory-2026.10.03.md`](topak-playbook-delta-inventory-2026.10.03.md); [`topak-external-alignment-2026.10.09.md`](topak-external-alignment-2026.10.09.md) | Both predate G13 (ToO §11.2). The December 2026 draft that would revise the framework is read, with no row re-marked, in [`topak-nist-si-rmf-2.0-reading-2026.12.16.md`](topak-nist-si-rmf-2.0-reading-2026.12.16.md) |
| xa.4 | ISO/IEC/IEEE 42010 and arc42, for the architecture description | [`narrative/architecture-description.md`](../narrative/architecture-description.md) §0.6 | Conformance "by construction and assessed by nobody" |
| xa.5 | ISO 26262 safety element out of context, as the precedent for an unshipped archetype with assumptions of use | ToO §8.1, §10 | |
| xa.6 | AI control and the off-switch literature | `AI_ALIGNMENT_README.md` §4, §7; [`topak-schelling-points-2026.11.13.md`](topak-schelling-points-2026.11.13.md) | Read in part, on one question; "the wider comparison is not made" |
| xa.7 | Published TLA+ and TLAPS practice | `topak-tla-practice-assessment-2026.11.19.md`; ToO §11.3 | |
| xa.8 | Alignment practice, norms and deontic policy languages | The three derived readings of 2026.12.13 | Not read for this inventory. ADR-0084 to ADR-0086 (no.1 to no.8) were drafted from the norm readings |
| xa.9 | Forty-five historical episodes across thirteen domains | `derived/scenarios-2026.11.12/`, with one entry added in `derived/scenarios-2026.12.16/` | |
| xa.10 | Knight and Leveson on the weakness of independence; the CALM result; SLSA | ToO §10 | The register concedes SLSA was "re-derived without citation" |

---

## 26. The drafter's shortlist, and what is the custodian's to decide

**Candidate contributions** *(drafter's selection; the alternative is any other cut of the rows above)*. Rows that
are in force, that the 2026.10.05 assessment found distinctive, and that a short paper could state and evidence:

1. The inversion and the governed policy author: pr.5, po.10, au.1, au.5 to au.7.
2. Monotone authority as a design-wide discipline, with trust admitted by failure direction: pr.7, pr.9, cr.8, cr.9,
   va.6.
3. `admit ⟺ floor_permit ∧ ¬bundle_deny`, with policy outside the verified artifact: po.1, po.2, po.4.
4. Detection that can only deny, coupled to admission: de.1, de.3, de.6, de.7, with de.9 as its stated limit.
5. Labels by source, clear or handle, and history only as mechanism folds: in.1 to in.4.
6. Degeneracy from an unshipped archetype, a row-by-row trusted base and a computed theorem inventory: pr.13, va.1
   to va.9.
7. The method: mutations and witnesses, proofs as second derivations, a second prover, checks on the checkers, and
   a trust root kept in use with disclosed defects: fm.1 to fm.23, and fm.35 to fm.37 (fm.36 is a Proposed record's).
8. The corpus as its own first deployment: typed history, checkpoints that say what they do not claim, the findings
   ledger, and marked human and AI authorship: §21, §22.

**Open for the custodian.** None of these is decided here.

- **Which paper.** One paper on the pattern, or two or three: the architecture (1 to 6), the verification method
  (7), and the assisted-authorship practice (8). The rows separate cleanly along those lines.
- **How much that is Proposed.** A paper confined to records in force leaves out workflows, lineage, the
  correlator's folds, the specification graph, planted records, the second Observer and the norm records. One that
  includes them describes a great deal that is not in force.
- **Whether the overlay is in scope** (§14). It reverses the name of one principle and strains four others
  (feature list, Part I), and the safety position commits to saying plainly that it is in the repository.
- **Whether the tools are mentioned** (§15). Both records are Proposed, and each calls its subject a tool beside
  the pattern and not part of it.
- **How the paper carries "author-ratified".** Once, in a threats-to-validity section, or at each claim, as the
  Theory of Operation does.
- **What stands as evaluation.** There is no measured deployment. What exists is proof and model-checking results,
  the reference's tests and traces, the lineage rehearsal, two simulated use cases and the scenario readings.
- **Whether the comparables are re-read** before any "no comparable does this" sentence is written (cl.10).
- **Where the paper's working notes live.** This file is dated, at the custodian's decision of 2026.12.16, so the freeze
  rule for `derived/` applies to it. A later inventory is a new file.

---

## 27. What was not checked, and numbers that differ by date

**Not checked.**

- No row was re-read against its source after it was written. The subagent lists were merged by the drafter and
  shortened, and a shortening can change a meaning.
- Most records were read by status line, decision text and options table. ADR-0001, ADR-0002, ADR-0007, ADR-0010,
  ADR-0012, ADR-0015, ADR-0016 to ADR-0020, ADR-0026, ADR-0027, ADR-0032, ADR-0036, ADR-0051, ADR-0068, ADR-0072 and
  ADR-0073 were not opened beyond that, or at all; their rows rest on the Theory of Operation, the index or the
  feature list.
- ADR-0082 and ADR-0083 were read for §15: status and deployment position, the decision sections, options,
  consequences and findings. Their context, ratification conditions, open obligations and history were not read, and
  `editor/` was not opened.
- The entries in *Rejected or not taken* for fm.1, fm.12, fm.17, fm.18, ev.10, rf.1, rf.4, gv.1, gv.2, gv.5, gv.14,
  gv.16, li.4, li.6, va.11 and in.8 were taken from those records' options tables when the column was split. Every
  other row's two cells are the earlier single cell divided by the drafter, and a few sentences were reworded in the
  dividing.
- Standing was compared by program on 2026.12.16 with each cited record's status line at `734e75d`. Six rows were
  corrected for it: pr.3, pr.8 and mb.5 lacked the author-ratified marker, and re.7, fm.18 and fm.19 now say what part
  of their record it covers. Evidence words (*proved*, *checked*, *proved in Lean*, *built*) are the narrative's and
  the checkpoint's; no module, proof or test was opened or run.
- Quotations of twelve characters or more inside table rows were searched for by program in the tree at `fcea5cd` and
  at `734e75d`. There are 154, and each is in the tree at `734e75d`, one of them (cl.8) found by eye. The search does
  not show that a quotation comes from the source its row cites, or that the sentence around it is fair to that
  source.
- At the refresh, ADR-0084 to ADR-0086 were read at their status notes, options and consequences; ADR-0084 at §1 to §5
  and part of §6, ADR-0085 at §1 to §7 with a gap in §5, and ADR-0086 at §1 to §8. Their ratification conditions and
  findings were not read. Rows that neither G13 nor the sections of revision 17 named in the head bear on stand as
  they were assembled.
- Not read: `narrative/glossary.md`; ToO §14; the Adopter's Guide beyond its declaration schema and checklist; the
  residual-risk statement beyond its place in the architecture description; the three derived readings of 2026.12.13;
  the power-of-ten reading of 2026.12.11; the use-case simulations; `editor/`; the diagrams.
- The comparison claims in §1, §9 and §25 are the assessments' and were not checked against any outside source.
- `tools/check-refs.py` was run on the tree with this file in it, and reports no path of this file missing.

**Numbers that differ by date.**

| What | At G12 (2026.11.16) | At `fcea5cd` (2026.12.14) | At G13 (2026.12.16) |
|---|---|---|---|
| Records | 76 files: 47 Accepted (genesis), 27 Proposed, 1 superseded, 1 tombstone | 82 files: 49, 31, 1, 1 | 85 files: 49, 34, 1, 1 |
| Batches | 39 | 42 | 43 |
| Pending amendments | 16 | not counted | 28 |
| Proof modules | 34, with 13,622 obligations; 31 certified | 37 files; no certified count read | 39, with 18,015 obligations; 36 certified |
| Lean re-encodings | "Fifteen" proof modules (ToO §12); "sixteen" modules (root README) | not recounted | unchanged; the two texts still differ |
| Reference tests | 155 (ToO §15) | 185 (`mechanism/README.md`) | 189 (G13 §1); `mechanism/README.md` still says 185 |
| Findings ledger | not yet in force | 1,011 rows: 87 applied, 25 declined, 168 carried, 731 not dispositioned | 1,047 rows: 87, 25, 168, 767 |
| Trusted-base rows in force | 37 | 37 | 37 |
| Places the argument is thin | 25 (ToO §12, revision 16) | 25 | 27 (revision 17) |
