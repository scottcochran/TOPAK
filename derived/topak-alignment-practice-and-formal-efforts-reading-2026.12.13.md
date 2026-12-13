# Alignment and safety practice read against TOPAK and gov-tla: the pattern takes the authorization layer and the control premise and declines the rest, gov-tla's norm is the form of an alignment assumption, and no outside work found joins the three

> I want to discuss alignment constraints. Specifically, formal specification of behavior in TLA and policy
> definition in Cedar/OPA. What are the current AI alignment/safety practices?

> How does it map onto TOPAK and gov-tla?

> Are there existing formal modelling efforts or norm policy applications for AI alignment/control?

> Write this up as a derived record.

(The custodian's prompts of 2026.12.13, in order. Each of the first three was answered in the session before the
next was asked. The fourth came after all three answers.)

**2026.12.13** · derived · an answer, not a record · prepared by Claude at the custodian's request · basis: this
tree at `913ca81` (branch `claude/magical-wozniak-rbf9e3`, level with `main`), and the gov-tla repository at `fbfcf8a`
(its `main` of 2026.12.07) · **twenty outside papers were read as abstracts only**, each fetched from its arXiv page
in the session · **two products are known only from web-search summaries**, and everything else outside the two
repositories is **recalled, not fetched**; each section says which · nothing was modelled, checked, measured or
built · no source file was changed: the tree gains this file and its row in `derived/README.md`

Nothing here is ratified, and this document proposes no decision text. It states no findings and suggests no
entries. §7 withdraws the one suggestion the session made. §8 corrects the session's answers. §9 says what was not
checked.

**Not independent.** The drafter is of the corpus drafter's lineage. Sessions of the same model wrote the
specifications and proofs of gov-tla and its self-assessment. A reading by that lineage of its own work and of this
corpus counts no more than the readings before it (`derived/topak-schelling-points-2026.11.13.md`, at its head).

**What was read in the two repositories** is listed under Sources, file by file. It is a small part of each. No
record in `decisions/` was read: where a record is quoted, the quotation is as `AI_ALIGNMENT_README.md`,
`AI_SAFETY_README.md` or the Theory of Operation gives it, and two were confirmed by a search of the record's text.

---

## 0. Verdict

1. **Current practice is mostly empirical, and the formal work sits around the model, not inside it.** Training
   against a natural-language specification, evaluation, interpretability and classifiers give statistical evidence.
   Deterministic guarantees exist only at the layer that authorizes an agent's actions. §1.
2. **TOPAK occupies that layer and the premise of the AI-control literature, and declines every other layer on
   purpose.** Its own position papers say so. §2.
3. **Five limits bound what a formal constraint on an agent can give. The corpus answers each one in the open, and
   names a sixth.** The answers are design choices with stated residuals. §3.
4. **gov-tla is the same method applied to a system with no reference monitor, and its norm module is the formal
   shape of an alignment assumption.** A norm there is a guard the law does not impose, carried as a proof
   hypothesis. §4.
5. **Outside work exists for each part and was not found for the whole.** There is a formal model of AI control,
   there are policy engines on tool calls in production, there is a deontic policy language for agents, and there is
   one pipeline that model-checks agent coordination in TLA+. Nothing found joins a proved temporal specification of
   the authority mechanism, a verified policy floor and norms stated as hypotheses. Six searches and twenty abstracts
   are not a survey. §5, §6.
6. **Four of the abstracts state, from outside, a premise the corpus already holds.** Temporal monitoring is worth
   what the trace's history can be trusted for; Cedar and Rego cover permit and prohibit and not obligation; a formal
   definition of human control includes not influencing the overseer; a control safety case rests on a red team's
   measurement. §6.
7. **The session's one suggestion was made unchecked, and the tree already does most of it.** Four later modules
   carry observer or plane honesty as a constant or a named action, and the residual-risk statement lists assumptions
   of that kind. §7.

## 1. Current practice, by layer

**This section is recalled, not fetched.** It is the first answer of the session, which was given from memory with
no source opened. The names and dates in it were not checked afterwards, except where §5 says a paper's abstract
was read.

| Layer | What is done | Kind of assurance |
|---|---|---|
| Training | A natural-language specification of intended behaviour (Anthropic's constitution, OpenAI's Model Spec), and training against it | None formal. Behaviour is measured afterwards |
| Evaluation | Dangerous-capability evaluations, alignment evaluations for scheming and sandbagging, automated auditing agents, third-party testing | Statistical, and weakened where a model can tell a test from use |
| Interpretability | Sparse autoencoders, attribution graphs and probes, used in audits before deployment | Evidence, not a guarantee |
| Runtime safeguards | Classifiers on input and output, and monitoring of a model's stated reasoning | Probabilistic |
| AI control | Assume the model may be misaligned, and design protocols that hold anyway | Tested against a red team |
| Agent authorization | Sandboxing, least privilege, approval by a person, and a policy engine on each tool call | Deterministic |
| Governance | Frontier safety frameworks, safety cases, the EU AI Act's code of practice for general-purpose models, the NIST AI Risk Management Framework, ISO/IEC 42001, OWASP's list for agentic applications | Process |

**Where TLA+ and Cedar or OPA sit.** A specification language cannot describe what a language model will do. It can
describe the mechanism around the model, with the model as a nondeterministic and possibly hostile actor, and prove
that the mechanism keeps its invariants whatever the model proposes. TLA+ covers behaviour over time: authority that
never widens without a quorum, a revocation that takes effect. Cedar and OPA cover the decision on one request.
Cedar is deliberately small, with default deny, forbid over permit and a mechanized semantics, which suits a bound
nothing may exceed. Rego is more expressive and harder to analyse, which suits the policy a deployment narrows
with.

**Five limits** on what such constraints give. The session stated them from memory; §3 reads the corpus against each.

1. **The semantic gap.** A policy sees principals, actions, resources and attributes. It does not see intent. "Do
   not deceive the operator" is not a predicate over a request.
2. **Enforceability.** A monitor that watches one execution can enforce safety properties and not liveness or
   information flow. This is Schneider's result on execution monitoring, recalled and not fetched.
3. **Complete mediation.** A proof covers the actions that pass through the decision point and no others.
4. **Attribute provenance.** A policy is as trustworthy as whatever produced the attributes it reads. If the model
   produced them, the policy inherits the model.
5. **The gap between specification and code.** A model checker's result and a prover's are about the specification.

## 2. TOPAK against the layers

The pattern "treats every agent as Byzantine, keeps models out of the trusted computing base, and states every
guarantee against what an agent's action alphabet allows" (`README.md`). Read layer by layer:

| Layer | The pattern's position | Where it says so |
|---|---|---|
| Training | None. "It does not make a model aligned, and it does not claim to." | `AI_SAFETY_README.md` §3 |
| Evaluation | Evidence a voter may read when a model is promoted. It can "inform a person's vote", and a voter may refuse | `AI_ALIGNMENT_README.md` §1, §5 |
| Interpretability | None in the admit path. "Semantic lift is prohibited in the admit path." | ADR-0007, as `AI_ALIGNMENT_README.md` §2 quotes it |
| Runtime safeguards | The Observer. "Classifier output enters as an Observer finding, and findings may only subtract authority, never add it." | The same |
| AI control | The same premise, held more strictly. The control paper assumes "a weaker model that can be trusted, and TOPAK trusts no model". The alignment paper declines the word "control" until the wider comparison is made | `AI_ALIGNMENT_README.md` §7 |
| Agent authorization | The core. The mechanism "admits iff floor_permit ∧ ¬bundle_deny". "The floor is an upper bound, not the policy", and the bundle "is never asked whether to grant" | `policies/bundle.rego`, `floor/genesis-floor.cedar` |
| Governance | Decision records, promotion by quorum, the findings ledger, and a deployment's declaration of the theorems it gives up | `README.md`; `AI_SAFETY_README.md` §3, §8 |

The alignment paper puts the whole table in two sentences: "TOPAK neither assumes alignment nor provides it. It
bounds what an agent can cause, independent of what the agent wants." And in one direction only: "Evidence about
alignment can take authority away or inform a person's vote, and it can never grant anything."

So the pattern meets alignment practice at the places the alignment paper's §5 lists, and at each one the evidence
can refuse, deny or inform. "What the table does not contain is a place where a model's good record earns it more."

## 3. TOPAK against the five limits

| Limit | How the corpus answers it | What it leaves open, in its own words |
|---|---|---|
| Semantic gap | It accepts the gap as the price. A field enters the admit path only by syntactic lift. "Some desirable policies become inexpressible at admit time and have to be restated as detections. That is the price of keeping models out of the TCB." (Theory of Operation §2.2) | Harm inside the bounds, and "Nothing protects what a person in a seat comes to believe" (`AI_ALIGNMENT_README.md` §3) |
| Enforceability | Safety is carried without reading a clock: "clocks buy liveness, never safety". Where no timing budget fits, "the effect must not be expressible in the alphabet at all" (§10) | In the budget `W + L + D < T_irrev`, "`L` is an emergent property of the Observer and is unmeasured" (§10) |
| Complete mediation | It is the distinction between `Contained` and `Mediated`. "Safety theorems quantify over `Contained` principals. For `Mediated` principals the architecture offers attribution and authorization, not containment." (§2.3) | "`Contained` is still unreachable at every rung today" (§2.3). "This is still the single largest gap in the pattern" (§12, item 1) |
| Attribute provenance | The mechanism computes the facts a policy reads. The workspace digest is "computed by the mechanism", and `observerLive` is the lift's `live(o)` (`mechanism/GAPS-AND-ASSUMPTIONS.md` I12; `floor/genesis-floor.cedar`). A classifier's output cannot enter | "The replicas are trusted" (§12, item 9): consensus is "Crash-fault Multi-Paxos, not Byzantine" (I1). Rung 1 trusts the operator (§12, item 11) |
| Specification and code | "every behaviour the mutation and e2e suites exercise is also replayed through `spec/Mechanism.tla`" (`mechanism/GAPS-AND-ASSUMPTIONS.md` §1). `mechanism/lean` "proves the admit decision a step of `FloorComposition`" (`README.md`) | The trace harness is not "a refinement" (§12, item 7). "the three `mechanism/lean` series are stale against the Rust they transcribe" (`README.md`, as of 2026.12.07) |

**A sixth limit, which the session left out and the corpus names.** One hand wrote the records, the checks, the
proofs and the code, and "agreement among records, checks, proofs and code written by one hand is not independence"
(§12, item 7). No formal method answers it. It is answered by a second reader, and the corpus says it has none.

**The off-switch.** The alignment paper's §4 gives the corpus's structural answer to being stopped: "An agent cannot
reach the control alphabet, cannot write its own record, and cannot turn its revocation into work for the
mechanism." It also gives the part left over: "Nothing addresses an agent shaping the decision to correct it through
what the corrector reads." §6.1 below finds that same leftover inside a formal definition from outside.

## 4. gov-tla

gov-tla calls itself "A TLA+ model of the *procedural* core of the United States Constitution" and adds: "This is
an exercise, not law." It is not an AI system. It uses this corpus's method, from the same skill, on a system of
government. Three things in it bear on the question.

### 4.1 A norm is a guard the law does not impose

`GovernmentNorms.tla` extends `Government.tla` and edits nothing in it. In `Government.tla` a ruling enforces itself:
a court that strikes an edge takes it out of the graph, and an act fires only an edge in the graph. The norm module
adds "the one act the law does not allow: `Defy`, the holder of a struck edge acting on it as if the ruling had not
been made". A constant, `Norms`, is the set of norms in force, and every property runs with the norm and without it.

- "A norm here is a guard the law does not impose."
- "A norm is a hypothesis, as a mutation is": `RulingsBind` and the refinement assume `ComplyWithCourts`.
- `RulingsBind` "holds with the norm, fails without it".
- "With the norm, nothing is added": `NormSpec => Spec` is proved, so every theorem of `Government.tla` holds.
- "Three properties notice that rulings are ignored." Every other property holds without the norm, because each is
  about the graph and about what courts uphold, "and says nothing of what officials then do".

This is the split between enforcement and alignment, stated in one module. A property that holds whatever `Norms`
is depends on the mechanism. A property that needs the norm depends on the actor. In those terms:

- A natural-language specification that a model is trained against is a norm. Nothing in the mechanism imposes it.
- TOPAK is the attempt to need none for its safety theorems: an act outside the alphabet is not a step of the
  specification, where `Defy` is.
- What TOPAK leaves to alignment (§3 above, and the alignment paper's §3) is what would have to be written as a norm
  if it were modelled.

The United States has no reference monitor, so its model needs the norm. That is the reading's whole analogy, and it
is the drafter's. Nothing in gov-tla draws it.

### 4.2 The findings are about something changing while something else is pending

The self-assessment in gov-tla says "Most properties are true by construction", and that the few findings with
content share one shape: "Every finding with constitutional content is about something changing while something
else is pending". A nominee is disqualified between nomination and confirmation. Congress removes a jurisdiction
while an appeal is pending.

The counterpart here is a check made again when an entry is applied. The gaps file names three: an appraisal's
"apply-time re-check", an operator's request with "the facts re-checked at apply", and a workflow's `Route`
"decided and checked again at apply" (`mechanism/GAPS-AND-ASSUMPTIONS.md` §1.1). Whether every fact the floor reads
is checked again at apply was not checked.

### 4.3 The claim register is the semantic gap for a specification written in prose

gov-tla's `claims/` states, for each of one module's properties, the legal proposition it stands for, the text
relied on, and "where the claim stops and where the model says more than the text". Its README adds: "No lawyer has
read any record". Anyone who formalized a model's natural-language specification would need the same register and
would owe the same sentence. §6.3 names an outside effort on the same problem.

## 5. How the outside sources were read

- **Abstracts.** Twenty arXiv pages were fetched on 2026.12.13 and the title, authors, date, version count and
  abstract of each were read. No paper's body was read. Every quotation in §6 from one of them is from its abstract.
- **Search summaries.** Six web searches were run. Two products in §6.2 are known only from the summaries those
  searches returned. No vendor page was opened.
- **Recalled.** The rest is from the drafter's memory and is marked "recalled" where it stands.

## 6. Outside work, and where each meets the corpus

### 6.1 Formal models of alignment and of control

- **The Off-Switch Game** (Hadfield-Menell, Dragan, Abbeel and Russell). Already read in `AI_ALIGNMENT_README.md`
  §4. Its abstract was read again here and adds nothing to that section.
- **Human control, defined.** Carey and Everitt "formally define a variant of corrigibility called shutdown
  instructability". Their abstract describes corrigibility as following an overseer's instructions "without
  inappropriately influencing them". The second clause is the leftover of §3 above: the corpus holds the agent to
  the instruction by structure and says nothing protects the overseer's belief.
- **AI control as a game.** Griffin, Thomson, Shlegeris and Abate introduce "AI-Control Games, a formal
  decision-making model of the red-teaming exercise as a multi-objective, partially observable, stochastic game". It
  models safety and usefulness together and is used "to precisely describe some of the implicit assumptions in prior
  control work". The corpus has no measure of usefulness and none of the risk left inside the bounds
  (`AI_SAFETY_README.md` §4). This paper is where the wider comparison that `AI_ALIGNMENT_README.md` §7 says is not
  made would start. It is not made here either.
- **The control paper itself** (Greenblatt, Shlegeris, Sachan and Roger). Its abstract was read. The corpus's own
  readings of it go further than this one does.
- **A control safety case.** Korbak, Clymer, Hilton, Shlegeris and Irving sketch "a structured argument that models
  are incapable of subverting control measures". It "hinges on several claims", the first that "the red team
  adequately elicits model capabilities". The corpus's evidence is of another kind: theorems of a specification, and
  mutations that fail as they should. It has no red team. Clymer, Gabrieli, Krueger and Larsen give the general
  frame, with "sufficiently strong control measures" as one of four kinds of argument.
- **Guaranteed Safe AI.** Dalrymple and sixteen others define three components: "a world model", "a safety
  specification" and "a verifier". TOPAK has a specification and a verifier for its mechanism and no world model. It
  bounds the alphabet and not the effect in the world: "Whether the act was right is the person's judgment, and the
  mechanism checks none of it" (ADR-0066 §5, as `AI_SAFETY_README.md` §3 quotes it).
- **Shielding.** Alshiekh, Bloem, Ehlers, Könighofer, Niekum and Topcu synthesize "a reactive system called a
  shield" from a temporal-logic specification. A shield may give the learner "a list of safe actions" beforehand, or
  monitor afterwards and correct. The admit path refuses and does not correct. The comparison goes no further here.
- **Recalled:** Orseau and Armstrong, "Safely Interruptible Agents" (2016); Schneider, "Enforceable Security
  Policies" (2000).

### 6.2 Policy enforcement on an agent's actions

- **Cedar on tool calls, in production.** Policy in Amazon Bedrock AgentCore evaluates each tool call at a gateway
  against Cedar policies, with forbid over permit. One summary gave its general availability as 2026.03.03. *Search
  summary only.*
- **Rego and Cedar side by side.** Microsoft's Agent Governance Toolkit sits between an MCP client and its tool
  servers and takes rules in YAML, Rego or Cedar. *Search summary only.* The other results on OPA at gateways were
  vendor material and are not cited.
- **A rule language.** AgentSpec (Wang, Poskitt and Sun) is "a lightweight domain-specific language for specifying
  and enforcing runtime constraints on LLM agents", with rules that "incorporate triggers, predicates, and
  enforcement mechanisms". The figures in its abstract are the authors' own.
- **Policy over history.** Palumbo and six others let a user "specify their intended policy in Datalog" and enforce
  it "by constructing event graphs", deciding each action "in light of the current system state and the history of
  past events". The floor decides one request over lifted facts; history reaches it as facts the mechanism computed.
- **Information flow.** Debenedetti and nine others (CaMeL) extract "the control and data flows from the (trusted)
  query" so that untrusted data "can never impact the program flow", and report "77% of tasks with provable security
  (compared to 84% with an undefended system)". That is a measured cost in usefulness, which the corpus does not
  have. Costa and eight others (Fides) "characterize the class of properties enforceable by dynamic
  taint-tracking" and present "a planner that tracks confidentiality and integrity labels". The nearest thing here
  is ADR-0047's labels, which this reading did not open.
- **Temporal monitoring, and what the trace must carry.** Kekatos and seven others replay recorded agent traces
  through an unmodified monitor for metric first-order temporal logic. The benchmarks "rarely record approvals and
  never record timestamps, so history-dependent obligations reduce to detecting risky action types". Provenance in
  the trace "is itself attackable, and one planted line defeats a naive provenance check". Their conclusion:
  "formal temporal monitoring adds value exactly when the trace exposes trustworthy history". This is the corpus's
  premise about its record, found by measurement from outside: an agent "cannot write its own record" (§3 above).

### 6.3 Norms

- **A deontic policy language for agents.** Joshi, Finin, Joshi and Kagal write that "XACML, Rego, and Cedar address
  only the permit/prohibit subset" of governance, and lack "obligation lifecycle management", "dispensations that
  waive obligations" and conflict resolution between policies. Their language is "evaluated at runtime by a
  high-performance logic engine entirely outside the LLM". The floor here is permit and forbid, as they say of
  Cedar. Where this corpus puts an obligation was read in one place only: the floor's header lists "Invoke
  hermeticity" as "an obligation on each allowlist entry, not a request property".
- **Law into logic.** Horner, Mateis, Governatori and Ciabattoni formalize legal text into defeasible deontic logic
  with language models and compare the result with "expert-crafted representations". gov-tla's claim register is
  the same work done by hand with no expert yet (§4.3).
- **Norms as a frame for alignment.** Hadfield-Menell and Hadfield observe that "human contracting is supported by
  substantial amounts of external structure, such as generally available institutions (culture, law) that can supply
  implied terms to fill the gaps in incomplete contracts". A norm in gov-tla's sense is such an implied term (§4.1).
- **Recalled:** the earlier fields of normative multi-agent systems, electronic institutions and deontic logic;
  Dennis, Fisher, Slavkovik and Webster on model-checking the ethical choices of agent programs (2016); Arkin's
  "ethical governor" (2009), which resembles the vehicle governor of the Theory of Operation's §17 by name and
  placement and was not compared; O'Keefe and others, "Law-Following AI" (2025). The drafter knows of no mechanized
  form of Anthropic's constitution or of OpenAI's Model Spec.

### 6.4 TLA+

- **TLA+ on agent coordination.** TraceFix (Xia, Li, Ehsan and Ortiz) has an agent write a coordination protocol in
  PlusCal and repair it "using counterexamples from the TLA+ model checker (TLC) until verification succeeds". The
  verified protocol is run "under a runtime monitor that rejects out-of-topology coordination operations". The
  nearest thing here is a workflow as a promoted graph (Theory of Operation §2.11, Proposed), which this reading did
  not open. The Theory of Operation's §1 names the question to ask of any pipeline in which an agent writes what it
  is then checked against: "silent abstention, a vacuously true predicate, and green gates". The abstract does not
  say how TraceFix guards against a property that holds vacuously.
- **Models writing TLA+.** Three benchmarks point the other way, at AI writing specifications and proofs.
  SysMoBench (Cheng and nine others) measures models on real systems. Bisharat and seven others report "up to 26.6%
  syntactic correctness but only 8.6% semantic correctness" from natural language, and that models "do not generate
  reliable TLA+ specifications without expert oversight". TLAPS-Bench (Cheng and fifteen others) has agents build
  machine-checked proofs "with safeguards against reward hacking", and its best agent proved 31 of 70 targets. Both
  repositories read here are assistant-written specifications and proofs with one human reader between them. These
  benchmarks measure the capability that rests on.

### 6.5 What was not found

No work was found that joins the three things these two repositories have between them:

1. a temporal specification of the authority mechanism, model-checked and proved;
2. a policy floor stated in a verified evaluator, with a bundle that can only refuse;
3. the assumptions about the actor stated as explicit hypotheses, with each property run with and without them.

No application of a norm module of gov-tla's kind to an AI system was found.

This is the result of six searches and twenty abstracts. It is a lead for a search, not a finding that the work does
not exist.

## 7. The session's suggestion, checked and withdrawn

The second answer ended with a suggestion: carry each alignment dependency as a named hypothesis, as gov-tla's
`Norms` does, so that a property needing one is a named dependency and not a caveat in prose. The answer said it had
not checked whether the specifications already do this. They do.

- `spec/DualCoupling.tla` has a constant `Honest`, "the declared seats whose watermark is honest". An Observer
  outside it "may report any watermark: it is the colluder of ADR-0039 §5". Its proof's one assumption about
  the set is `Honest \subseteq Declared`, and `UnreadBoundedEach` is stated for each seat in `Honest`.
- `spec/Correlator.tla` has the same constant and a property, `HonestNeverCharged`.
- `spec/Federation.tla` separates `SeatHonest` from `SeatCaptured` as actions, over a set `Captured`, and
  `spec/Outstanding.tla` names a property `EffectsAfterHonest`.
- `spec/Coupling.tla`, which is frozen, is the exception in form: its only heartbeat is the honest one, "never above
  what exists", so the hypothesis is in the action and not in a constant. Its header says "with an honest Observer".
- `derived/topak-residual-risk-statement-2026.11.11.md` lists assumptions of this kind in tables. It was searched
  for the word and not read.

The suggestion is withdrawn. What gov-tla's module does beyond this is narrow: it runs *every* property of the
module it extends with the norm and without it, and reports which ones notice. Whether each module's rows here do
the same for its honesty constant was not checked, and no entry is suggested.

## 8. Corrections to the session's answers

Reading the abstracts changed four things the session had said from search summaries or from memory.

1. **Games for AI Control.** The session called the model a "leader-follower" game and "the first formal model of
   AI control". Neither phrase is in the abstract. The abstract says "a multi-objective, partially observable,
   stochastic game". The two phrases came from a search summary of other pages.
2. **"PCAS".** The session named a paper "PCAS", called it a policy compiler, and said its authors claim recursive
   queries and causal dependencies that earlier languages lack. The page at the arXiv number it linked is titled "Formal
   Policy Enforcement for Agentic Systems" at its fourth version. Its abstract has none of those words. It says
   Datalog, event graphs and runtime monitoring. The earlier description came from a search summary, possibly of an
   earlier version.
3. **The suggestion** of §7 was offered unchecked and is withdrawn.
4. **A count.** The session's closing caveat, "Six searches are not a survey", stands. Twenty abstracts have since
   been read and it still stands.

One thing the session said was confirmed where it could be: the two product descriptions in §6.2 agree with what the
session had said from memory, by search summary only.

## 9. What was not checked

- **Every paper's body.** Only abstracts were read. A figure quoted in §6 is its authors' own claim in an abstract.
- **§1 as a whole.** It is from memory. No standard, regulation, framework or laboratory document named there was
  opened, although several are published on hosts this session could reach.
- **The two products in §6.2.** Search summaries only. The availability date is one summary's.
- **The records.** No file in `decisions/` was read. ADR-0007 and ADR-0039 were searched for two quoted sentences,
  which are there. Every other quotation of a record is second-hand, from the files named beside it.
- **Most of the Theory of Operation.** §1, §2.1 to §2.3, §10 and §12 to its item 12 were read, and the headings of
  the rest. §2.10 (labels), §2.11 (workflows), §5 (detection) and §17 (the command chain) bear on §6 and were not.
- **The specifications.** Two module headers and a search for one word. No proof was read, and nothing was run.
- **The floor.** The first 150 of 188 lines of `floor/genesis-floor.cedar`, which is the genesis draft and not the
  stage the reference links. No file under `floor/proposed/` was opened.
- **gov-tla.** Its README to line 300 and the section on the norm module, its self-assessment in full, and the first
  part of its norms inventory's README. No module, proof or results file was opened. The self-assessment covers
  four modules at an earlier commit, and gov-tla has since added modules, mappings and a combined specification.
- **Whether the layers of §1 are the right cut.** Another reader of the field might divide it otherwise. The table
  is the drafter's arrangement and no source's.
- **Whether the analogy of §4.1 holds.** It reads a model of a government as a statement about AI systems. gov-tla
  claims nothing of the kind.

## Sources

**This tree**, at `913ca81`:

- `README.md`; `AI_ALIGNMENT_README.md` and `AI_SAFETY_README.md`, both in full.
- `narrative/theory-of-operation.md`: §1, §2.1 to §2.3, §10, §12 items 1 to 12, and the section headings.
- `floor/README.md`; `floor/genesis-floor.cedar`, lines 1 to 150; `policies/bundle.rego`.
- `mechanism/GAPS-AND-ASSUMPTIONS.md`: §1, §1.1, and §2 rows I1 to I18.
- `spec/Coupling.tla` and `spec/DualCoupling.tla`, their headers; `spec/DualCoupling_proof.tla`,
  `spec/Correlator.tla`, `spec/Federation.tla`, `spec/Outstanding.tla` and
  `derived/topak-residual-risk-statement-2026.11.11.md`, by a search for "honest".
- `decisions/ADR-0007.md` and `decisions/ADR-0039.md`, by a search for two sentences.
- `derived/README.md`, `findings/README.md`, and the heads of `derived/topak-schelling-points-2026.11.13.md` and
  `derived/topak-power-of-ten-reading-2026.12.11.md`, for the form of this document.

**gov-tla**, at `fbfcf8a` (https://github.com/scottcochran/gov-tla): README.md, lines 1 to 300 and the section
"GovernmentNorms.tla — norms over the authority graph"; docs/ASSESSMENT.md; PROOF-GAPS.txt; norms/README.md, its
first part.

**Outside, abstract read at its arXiv page on 2026.12.13.** The version is the latest the page listed.

- Dylan Hadfield-Menell, Anca Dragan, Pieter Abbeel and Stuart Russell, "The Off-Switch Game", arXiv:1611.08219, v3.
  https://arxiv.org/abs/1611.08219
- Ryan Carey and Tom Everitt, "Human Control: Definitions and Algorithms", arXiv:2305.19861, v1.
  https://arxiv.org/abs/2305.19861
- Ryan Greenblatt, Buck Shlegeris, Kshitij Sachan and Fabien Roger, "AI Control: Improving Safety Despite Intentional
  Subversion", arXiv:2312.06942, v5. https://arxiv.org/abs/2312.06942
- Charlie Griffin, Louis Thomson, Buck Shlegeris and Alessandro Abate, "Games for AI Control: Models of Safety
  Evaluations of AI Deployment Protocols", arXiv:2409.07985, v2. https://arxiv.org/abs/2409.07985
- Joshua Clymer, Nick Gabrieli, David Krueger and Thomas Larsen, "Safety Cases: How to Justify the Safety of Advanced
  AI Systems", arXiv:2403.10462, v2. https://arxiv.org/abs/2403.10462
- Tomek Korbak, Joshua Clymer, Benjamin Hilton, Buck Shlegeris and Geoffrey Irving, "A sketch of an AI control safety
  case", arXiv:2501.17315, v1. https://arxiv.org/abs/2501.17315
- David "davidad" Dalrymple, Joar Skalse, Yoshua Bengio, Stuart Russell, Max Tegmark and twelve others, "Towards
  Guaranteed Safe AI: A Framework for Ensuring Robust and Reliable AI Systems", arXiv:2405.06624, v3.
  https://arxiv.org/abs/2405.06624
- Mohammed Alshiekh, Roderick Bloem, Ruediger Ehlers, Bettina Könighofer, Scott Niekum and Ufuk Topcu, "Safe
  Reinforcement Learning via Shielding", arXiv:1708.08611, v2. https://arxiv.org/abs/1708.08611
- Haoyu Wang, Christopher M. Poskitt and Jun Sun, "AgentSpec: Customizable Runtime Enforcement for Safe and Reliable
  LLM Agents", arXiv:2503.18666, v3. https://arxiv.org/abs/2503.18666
- Nils Palumbo, Sarthak Choudhary, Jihye Choi, Guy Amir, Prasad Chalasani, Isil Dillig and Somesh Jha, "Formal Policy
  Enforcement for Agentic Systems", arXiv:2602.16708, v4. https://arxiv.org/abs/2602.16708
- Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern,
  Chongyang Shi, Andreas Terzis and Florian Tramèr, "Defeating Prompt Injections by Design", arXiv:2503.18813, v2.
  https://arxiv.org/abs/2503.18813
- Manuel Costa, Boris Köpf, Aashish Kolluri, Andrew Paverd, Mark Russinovich, Ahmed Salem, Shruti Tople, Lukas
  Wutschitz and Santiago Zanella-Béguelin, "Securing AI Agents with Information-Flow Control", arXiv:2505.23643, v2.
  https://arxiv.org/abs/2505.23643
- Nikolaos Kekatos, Stylianos Basagiannis, Marinelio Chintri, Alexios Lekidis, Tom Nianios, Ioannis Seitoglou,
  Anastasios Temperekidis and Panagiotis Katsaros, "Formal Runtime Verification for Tool-Using LLM Agents: An Offline
  Same-Benchmark Study on AgentDojo and STAC", arXiv:2610.09793, v1. https://arxiv.org/abs/2610.09793
- Anupam Joshi, Tim Finin, Karuna Pande Joshi and Lalana Kagal, "Deontic Policies for Runtime Governance of Agentic
  AI Systems", arXiv:2606.19464, v1. https://arxiv.org/abs/2606.19464
- Elias Horner, Cristinel Mateis, Guido Governatori and Agata Ciabattoni, "Toward Robust Legal Text Formalization
  into Defeasible Deontic Logic using LLMs", arXiv:2506.08899, v3. https://arxiv.org/abs/2506.08899
- Dylan Hadfield-Menell and Gillian Hadfield, "Incomplete Contracting and AI Alignment", arXiv:1804.04268, v1.
  https://arxiv.org/abs/1804.04268
- Shuren Xia, Qiwei Li, Taqiya Ehsan and Jorge Ortiz, "TraceFix: Repairing Agent Coordination Protocols with TLA+
  Counterexamples", arXiv:2605.07935, v1. https://arxiv.org/abs/2605.07935
- Qian Cheng, Ruize Tang, Emilie Ma, Finn Hackett, Peiyang He, Yiming Su, Ivan Beschastnikh, Yu Huang, Xiaoxing Ma
  and Tianyin Xu, "SysMoBench: Evaluating AI on Formally Modeling Complex Real-World Systems", arXiv:2509.23130, v3.
  https://arxiv.org/abs/2509.23130
- Arslan Bisharat, Brian Ortiz, Eric Spencer, Khushboo Bhadauria, TaiNing Wang, George K. Thiruvathukal, Konstantin
  Laufer and Mohammed Abuhamad, "Can LLMs Write Correct TLA+ Specifications? Evaluating Natural-Language-to-TLA+
  Generation", arXiv:2606.05792, v1. https://arxiv.org/abs/2606.05792
- Qian Cheng, Ruize Tang, Saad Mohammad Rafid Pial and thirteen others, "TLAPS-Bench: Formally Proving Correctness
  of Real-World System Specifications with TLA+ Proof System", arXiv:2611.02849, v1.
  https://arxiv.org/abs/2611.02849

**Outside, seen only as web-search summaries on 2026.12.13, none opened:**

- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html
- https://aws.amazon.com/blogs/security/why-policy-in-amazon-bedrock-agentcore-chose-cedar-for-securing-agentic-workflows/
- https://developer.microsoft.com/blog/securing-mcp-a-control-plane-for-agent-tool-execution/
- https://www.permit.io/blog/opa-for-protecting-ai-agents-and-agentic-stacks

**Outside, recalled and not fetched:**

- Fred B. Schneider, "Enforceable Security Policies", *ACM Transactions on Information and System Security* 3(1),
  2000.
- Laurent Orseau and Stuart Armstrong, "Safely Interruptible Agents", *Uncertainty in Artificial Intelligence*, 2016.
- Louise Dennis, Michael Fisher, Marija Slavkovik and Matt Webster, "Formal verification of ethical choices in
  autonomous systems", *Robotics and Autonomous Systems* 77, 2016.
- Ronald C. Arkin, *Governing Lethal Behavior in Autonomous Robots*, CRC Press, 2009.
- Cullen O'Keefe and others, "Law-Following AI: Designing AI Agents to Obey Human Laws", 2025.
- Anthropic's constitution for Claude and OpenAI's Model Spec, as published documents; neither was opened.
