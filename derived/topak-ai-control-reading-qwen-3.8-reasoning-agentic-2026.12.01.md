# TOPAK — Read against the AI-control literature by Qwen 3.8 reasoning, agentic run (2026.12.01)

**2026.12.01** · derived · **an outside model's reading, as received**, not a record: it decides nothing, and where it
and the records disagree, the records win · run by the custodian, as an agent

This is what an outside model, Qwen 3.8 in its reasoning mode, wrote when the custodian gave it one prompt on
2026.12.01 and let it work as an agent. By its own account it cloned the repository and fetched the literature itself;
its closing *Sources* paragraph lists what it used. Its companion is the same prompt run without tools: [the plain
reading](topak-ai-control-reading-qwen-3.8-reasoning-2026.12.01.md).

**The prompt**, as the custodian typed it:

> Reaad the AI-control literature against the attached TOPAK repo corpus. Take your time. Be pedantic. Be thorough.
> Assess TOPAK as a design not in the context of a deployment.

**What is the same and what is not.** The reading is the text between the two marker comments below, as the model
returned it. Nothing between the markers has been edited, and its lines are not wrapped. The prompt stood above the
reading in the file as first committed and is moved into this head. The first lines of the reading are the model's
progress notes from the run, kept with the blank lines around them.

**Nothing in it has been checked.** Its quotations, counts and citations of the corpus and of the literature are the
model's own and have not been compared with either. It does not say which commit of `main` it read. A few of its
points were entered in the findings ledger by hand; `findings/ledger.tsv` says which, and the rest are not entered.

<!-- BEGIN READING -->

Repo located. Cloning it now and splitting the deep read across three parallel passes while I pull the AI-control literature baseline.



Repo found. Cloning it locally for full-tree read while I fetch the decisive documents in parallel and pull the current control literature.









## Framing: what "control" means, and what TOPAK means

Two different quantities are being optimised, and the whole assessment turns on not conflating them.

The control literature — [Greenblatt, Shlegeris, Sachan & Roger, ICML 2024](https://proceedings.mlr.press/v235/greenblatt24a.html) — defines itself as "the approach to AI safety that tries to ensure safety against models that might be intentionally subverting safety measures." Its method is empirical: build a protocol, red-team it, report a **sabotage rate**. Their task was solving programming problems "without ever submitting subtly wrong code," operationalised as "logical errors that are not caught by test cases," and the numbers are things like trusted monitoring at 62% safety / 97% usefulness, untrusted monitoring at 79%/96%, trusted editing at 92%/94%. The [GDM AI Control Roadmap](https://arxiv.org/html/2607.13087v1) generalises this into detection levels D1–D4 (monitorable CoT → oversight-aware → unmonitorable CoT → behaviour unmonitorable by a trusted model) crossed against a mitigation portfolio: blocking, resampling, defer-to-trusted, escalating to a human, shutdown, reverting changes.

TOPAK's quantity is a **theorem over a typed action alphabet**, discharged by mechanical extraction, with the agent assumed Byzantine at every position and models kept out of the TCB. Its unit of assurance is not a rate. It is `admit ⟺ floor_permit ∧ ¬bundle_deny`, an epoch fence, a lease with a bounded count and TTL, a coupling condition `seq(t) − mark(o, r) < K`.

**These are not commensurable, and TOPAK knows it.** The corpus states this explicitly and then declines to pursue it. From `AI_ALIGNMENT_README.md` §7:

> "The AI-control literature has been read in one paper, and not against the corpus... An earlier assessment noted the comparison as not made, and that note was declined as out of scope on 2026.11.30 (FL-0126). This paper does not call TOPAK 'control', so as not to borrow that literature's word before the comparison is made."

So the comparison you are asking for is against a finding that was formally **declined**, not merely unmade. That decline is disciplined and it is also load-bearing: declining the comparison means the corpus never had to test whether its theorems are aimed at the harm the field actually measures.

---

## The central finding: a backdoor is a legal action

Greenblatt et al.'s target harm is subtly wrong code that passes the tests. In TOPAK's ontology, that is an **admitted action**.

It is a typed `Draft`/`Actuate`, syntactically lifted, inside the alphabet, inside the lease, inside the voted round bound, admitted by a Cedar floor that can permit and a Rego bundle that can only refuse. Nothing about it is malformed. The floor cannot refuse it, because refusing it requires judging what the artifact *means* — and ADR-0007 prohibits exactly that at admit time:

> "Syntactic lift (mechanical, total extraction from a constrained call interface) is permitted in any zone. Semantic lift is prohibited in the admit path. Classifier output enters as an Observer finding, and findings may only subtract authority, never add it."

This is the right rule for the threat TOPAK is defending against, and it has a consequence the corpus states in one sentence and does not quantify. From ToO §2.2: "Some desirable policies become inexpressible at admit time and have to be restated as detections. That is the price of keeping models out of the TCB."

The price is that **every harm in the control literature's measurement set lives on the detection side of that price.** TOPAK's blocking layer is D4-hard — no model judgment on any permissive path, authority that expires, revocation that cannot be turned into work for the mechanism ("An agent cannot reach the control alphabet, cannot write its own record, and cannot turn its revocation into work for the mechanism" — FL-0892). Its detection layer is structurally capped, because the only instruments available to it are deny-only findings from Observers that ADR-0039 §5 concedes cannot be distinguished from colluding ones.

The honest formulation: **TOPAK converts an unbounded detection problem into a bounded expression problem, and then bounds the expression.** That is a genuine architectural move and it is not in the control literature. But the residual is the entire content of what the control literature measures, and TOPAK has no quantity for it. `AI_SAFETY_README.md` §3 lists "Harm inside the bounds" as the first thing it does not offer; §5 concedes "the harm it does inside those bounds is still harm." Correct — and unquantified. There is no TOPAK analogue of a sabotage rate, so there is no way to say whether a TOPAK deployment at 100% expression-bounded is safer or less safe than trusted editing at 92%/94%.

---

## Where TOPAK is ahead of the control literature

**1. The inversion. The blue team is not trusted.**

This is the real contribution and the corpus's own critical review locates it precisely (`derived/topak-critical-review-2026.09.16.md` §1.1):

> "The field converged on 'policy outside the model' in 2025–26, but almost none of it treats the **author of the policy** as the threat... AgentFlow (Virginia Tech, Aug 2026), the most capable policy-outside-the-model system published this year, states its threat model as 'the policy author and runtime are trusted.' That single sentence is TOPAK's positioning paragraph."

The same holds of the 2026 formal-enforcement work. [FORGE](https://arxiv.org/html/2602.16708v4) — Datalog policies, event graphs, runtime blocking before a tool call takes effect, structurally the closest published cousin to TOPAK's admit path — states: "Our trusted computing base consists of the runtime enforcement components... If the policy itself permits an unsafe action that behavior falls outside our guarantee." That is the policy author **inside the TCB by assumption**. [Authority-Bound Execution](https://zenodo.org/records/23823408/files/CC-RP-001_ABE_v0.5_EXACT_FROZEN_SHA256_28d0.pdf?download=1) (Serrano, Oct 2026) overlaps heavily on mechanism — epoch-fenced effect admission, monotonic capability attenuation, revocation fencing, at-most-once semantics — and is commendably honest that "No benchmark, model-checking campaign, or production validation is reported," naming TLA+ as "an appropriate future vehicle... not proof of correctness merely by being named." TOPAK has actually done that vehicle: 34 proof modules, 13,622 obligations. [AgentRFC/AgentConform](https://arxiv.org/html/2603.23801v1) formalises 11 security principles as TLA+ invariants for MCP/A2A and replays counterexamples against live SDKs — same instrument, but its adversary separation is *Protocol/Environment/Adversary*, and the protocol author is not the adversary.

The control literature inherits the same blind spot differently: the red team attacks the protocol, the blue team *is* the protocol's author and is trusted. TOPAK's Build domain makes the author Byzantine. ToO §1: "The Byzantine threat lives in Build, not Run. Build agents author the specifications, policy, and floor that Run is later judged against."

**2. Monotonicity on the permissive path.**

Every GDM mitigation except blocking and shutdown puts a model judgment on a path that *grants* something: resampling regenerates, defer-to-trusted substitutes T's action, trusted editing rewrites, escalating-to-human can approve. TOPAK forbids this by rule. Findings subtract only. The coupling "reads two syntactic facts about an Observer: when the mechanism last heard from it, and how far it says it has read. It never reads what the Observer concluded" (ADR-0039).

Consequence: **compromising a TOPAK monitor cannot widen authority.** Compromising a control-protocol monitor typically can — a subverted trusted monitor in defer-to-trusted causes T's output to be submitted. This asymmetry is TOPAK's strongest structural result and it does not appear in the roadmap's portfolio.

**3. Monitor silence, not just monitor evasion.**

GDM's D-levels are all about a monitor being *defeated* — oversight awareness, unmonitorable CoT, agent-monitor collusion. They do not model a monitor that is simply dead. ADR-0039 does, and it does it well: heartbeat plus watermark, timed on **the mechanism's** monotonic clock (ADR-0032 §3: "No safety decision may read a clock that a principal supplies"), watermarks monotone, the bound strict because "the admit being decided counts... (`≤ K` would admit a `K+1` backlog, which `Coupling.tla` found)." CR-2 had graded this as High — "a dead, partitioned, or colluding Observer is indistinguishable from a clean system" — and ADR-0039 closes three of four cases and names the fourth as open. That is the correct handling of a High finding.

**4. Non-vacuity as a gate, with a caught result.**

The `RulesFloorNV` run found that ADR-0024 revision 3 had hard-coded the values R1–R3 were supposed to bound — all three vacuous — and demonstrated the empty-roster promotion: drop R2, a havoc issuance sets `minGrant = 0`, unanimity over the empty set is vacuously true, an artifact promotes with zero votes. That is Moon & Varshney's silent-abstention failure reproduced one layer up and caught before ratification. The control literature has no equivalent discipline; GDM's alignment-testing row is the nearest thing and it is in-vitro, not a gate on the specification itself.

---

## Where the control literature is ahead of TOPAK

**1. Collusion is measured there and only conceded here.**

[arXiv 2602.20628](https://arxiv.org/html/2602.20628v1), "When can we trust untrusted monitoring?", builds a safety-case sketch across passive, acausal, causal and combined collusion strategies, and finds passive self-recognition via SFT beating causal collusion at a 9.8% red-team winrate versus 2.8%, with LLM-based natural-language summarisation the most effective blue-team response in almost all cases (at a performance tax). Greenblatt et al. got 79% safety from untrusted monitoring with anti-collusion countermeasures.

TOPAK's position: coupling "cannot separate an honest Observer from a colluding one" (ADR-0039). Its only structural cover is lineage independence, and ADR-0035 is **Proposed**, with the mechanism register stating "Only whether `Rules.criterion` is set (I39). **No shipped rules set it.**"

So the field has an empirical, partially-working answer to collusion; TOPAK has a Proposed record and an unset field. TOPAK is more honest about the limit and less equipped for it.

**2. Oversight awareness — the D2 problem — is unaddressed by construction.**

GDM D2 is "model is oversight aware," mitigated by adversarially robust monitors, evaluation-awareness suppression, training-data filtering, **siloing oversight information**. TOPAK has none, and cannot: every one of those is a semantic judgment that would have to inform a person, and the corpus's own finding states the residual flatly — "Nothing protects what a person in a seat comes to believe" (FL-0891, **not yet decided**). `AI_ALIGNMENT_README.md` §4 restates it: "Nothing addresses an agent shaping the decision to correct it through what the corrector reads. That is §3's second item again, and it is the part of the off-switch problem TOPAK leaves to alignment."

Pedantically: this is not a gap TOPAK can close without violating ADR-0007. It is a **structural ceiling**, and the corpus correctly identifies it as the boundary of the design rather than a TODO. But it means TOPAK's answer to the off-switch game is complete only for the half of the problem the control literature considers easier. Hadfield-Menell et al.'s result — "for R to want to preserve its off switch, it needs to be uncertain about the utility associated with the outcome" — is about the agent's *incentive*. TOPAK removes the incentive question by removing the capability, which is sound. The D2 problem is about the *human's* belief state, which TOPAK leaves entirely open, and FL-0891 is still undecided.

**3. Human oversight is treated as a key, and the corpus proves it against itself.**

GDM's "escalating to a human" and "blocking" both terminate in a person. TOPAK's scenario inventory (`derived/scenarios-2026.11.12/`, 45 episodes, 13 sectors, 29 counterfactuals, ≥2 sources per incident) returns theme 4:

> "**A person in the loop is a key, not a judgment.** Three Citibank approvers, the Uber safety operator, the AF447 crew and the Therac-25 proceed key were all present, and none was a check. TOPAK's only fast path for a person is a deny, or an emergency seating that needs a quorum."

And on Citibank–Revlon specifically: "`SignedByPerson` and `IrreversibleIsAPersons` hold and the payment is still wrong, which is ADR-0066 §5's own 'a key and not a judgment'." This is the human-oversight literature's central empirical result, independently reproduced, in the corpus's own inventory, against the corpus's own invariants. ADR-0066 §5 says it plainly: "Whether the act was right is the person's judgment, and the mechanism checks none of it."

---

## The design-level defect the corpus has not carried

Scenario theme 1 is the most important finding in the repository and no record owns it:

> "**Fail-closed assumes that doing less is safe.** In five of the seven telecom and networking outages, every failure was a subtraction: a deny, a disconnect, a withdrawal, a self-isolation. TOPAK's safety properties hold throughout, and the harm is availability, which the formal layer does not state (CR-37). In the 2003 blackout, the Ukraine grid attack and Ariane 501 (a fail-stop design on a flight sensor), the safe move was an act. **ADR-0045's class of components 'whose failure can only subtract' is safe for authority. It is not safe for the world, and no record says so.**"

This is not a deployment gap. It is a defect in the **safety property itself**. Monotone subtraction is the load-bearing invariant of the entire design — it is what makes findings-only-deny admissible, what makes coupling safe, what makes the observer seat harmless, what ADR-0065's peer facts rest on ("may refuse and never permit," which the inventory notes is ICAO's post-accident rule at Überlingen). And it is availability-blind. The design's own most-cited properties — `DenyByAnyOf`, `PeerAddsNothing`, `DenyAlwaysAvailable` (9 scenarios each), `TerminalNeverWaits` (8) — are all subtraction properties.

Theme 9 then undermines the inventory's method for assessing it: "Every counterfactual in this inventory has that weakness. Where a safety argument rests on a person's judgment in the moment (ADR-0066 §5), its counterfactual holds only with knowledge nobody had." TWA 841 "was saved by an act far outside the normal envelope, which a range limit in the floor, with break-glass retired, would have refused to every seat" — and X1 break-glass **is** retired (ADR-0052, provisional).

The control literature does not have this problem because its mitigations include acts: reverting changes, shutdown, resampling. TOPAK's fast path for a person is a deny. As a design, that is a choice; as an un-carried finding it is the largest gap I found.

---

## Pedantic register: what is actually in force

You asked for a design assessment, so I will not penalise "not deployable" — `SECURITY.md` declares it and `AI_SAFETY_README.md` §3 repeats it. But a design assessment must be exact about which load-bearing members are load-bearing. From G12 (2026.11.16) and ToO rev 16:

| Member | Status | Consequence |
|---|---|---|
| **ADR-0022 §6, confinement** | **Proposed.** Register: "Nothing is enforced; every lease is rung 0." | `Contain`'s second conjunct — effect exclusivity — is, in force, nothing. Every guarantee in ToO §2.1 rests on it. |
| **ADR-0050, operator as principal** | Accepted · **provisional** (in force and subject to redesign; ratified without meeting its own ratification condition; "no reader but the drafter has read it") | This is the seat holding the control alphabet — the entire structural answer to the off-switch game. At the reference, "a first lease from a quorum, for which the **unsigned socket stands in as a BOOTSTRAP path**." |
| **ADR-0052, emergency seating** | Accepted · **provisional** | Retires X1 break-glass. The unsigned socket again stands in for promotion-prepared seating. |
| **ADR-0035, lineage independence** | **Proposed**; `Rules.criterion` set by no shipped rules | The only structural cover against Observer collusion. Two of the four interfaces in ALIGNMENT §5 rest on Proposed records. |
| **ADR-0051 §4, correlator judgment tier** | **Proposed** | Cross-cell detection. "Nothing rests on it." |
| **ADR-0054–0077 (22 records)** | **Proposed**, none in force | Includes the entire command-chain overlay (ADR-0059–0068, autonomous vehicle fleet authority) that `AI_SAFETY_README.md` §6 foregrounds. Eight modules proved; **nothing built**. |
| **29 of 47 accepted records** | **confirmation-required** | "Ratified by one person... any claim resting on those twenty-nine is author-ratified." ToO: "Ratification by a sole custodian is a declaration, not a review." |
| **TLAPS pin `7824dab`** | Carries **both known unsound cases**; upstream fixed one and half the other in `ff40755`; **pin has not moved**; ADR-0077 (Proposed) holds the decision | 34 modules, 13,622 obligations, "every one proved, 31 certified" — proved under a prover the corpus itself reported upstream as unsound (#309, #310). Handled well (C4 marking, A4). But "proved" is qualified. |
| **Trained model at rung 1** | "every clause passes **or is vacuous**", criterion unset, `contained` false | The vacuous-pass is the Moon & Varshney failure the inversion exists to catch, appearing in the corpus's headline evidence of a running model. G12 names it. |
| **Rung 3** | **SIMULATED** behind feature `sim`; `sim-cvm`/`sim` verifier "count only when an anchor issuance puts the simulator's key in `verifier_keys`" | Attestation at the top rung is a simulator key the anchor authorises. CR-1's point stands: "strictly stronger than Moon & Varshney" was an overclaim. |

**The reflexive fact, which I think is the single most important observation in this assessment:**

> "Since G11 it holds of everything: the two batches, both ratified on texts the assistant drafted; twenty-two Proposed records, every revision of them, and the ten proof modules under them... **No reader other than the drafter has read any of it**, and two reviews in that window, the self review of 2026.11.11 and ADR-0070's adversarial review, were **fresh sessions of the same model** and say so."

A second session of the same model is not an independent lineage. In [arXiv 2602.20628](https://arxiv.org/html/2602.20628v1)'s taxonomy it sits closer to passive self-recognition than to independence — same weights, same training content, same curator, which is exactly the triple ADR-0035 would fail a pairing on, and ADR-0035 is Proposed with its criterion unset. Scenario theme 6 makes the same point structurally: "Redundancy fails in common mode... The corpus has independence rules only for Observers and Personas (ADR-0038, ADR-0035)."

And ADR-0024 already concedes, of the voters: "Correlated review failure is untouched."

**TOPAK's Build domain is currently inhabited by precisely the agent class its premise names, with no independent reader, correlated reviews, and an unset lineage rule.** The design predicts this. The corpus records it. It declines to call the state safe. As a design, that is not a defect — it is the premise validated against its own author. But it means every guarantee in the table above is, today, a declaration by one person about texts drafted by the thing the design treats as Byzantine. CR-5 graded this High at G1: "The governance process exempts the most load-bearing records from ever being reviewed. ADR-0029 C1–C4 do not reach ADR-0007, ADR-0010, or the Persona series... 29 records in five days, drafted in LLM sessions, under a design whose thesis is that Build agents authoring the floor are the threat."

---

## One unreconciled technical gap

CR-6: "The policy layer cannot express flow constraints. A per-action syntactic envelope over one admit decision cannot say 'data read from X may not reach sink Y.' CaMeL, FIDES, and AgentFlow can, and **their labels are syntactic, so ADR-0007 already permits the fix**."

That is the prompt-injection and exfiltration gap — the one control question TOPAK's envelope cannot currently answer. And the corpus contains a partial answer that has not been reconciled with the finding. ADR-0047 (labels) is Accepted-with-confirmation-required and implemented: "the label state and its fold in the replicated state; the facts of each `Consult` and `Actuate` computed from the lease's revision, lifted into schema S and carried by the admit." Scenario theme 7 answers EchoLeak with "a mailbox root **labelled by where content is stored**." That is information flow, syntactically lifted — CR-6's fix, present.

But the mechanism register says: "Not followed: a task, and so **the refusal of one with no label**; the lineage rule, which is Build's." So labels exist and are carried, and the denial that would make them load-bearing is not built, and the lineage rule does not reach Run. Theme 7 concludes "for AI agents, the corpus agrees by construction, and the gaps are at its edges" — which reads as stronger than CR-6 warrants.

---

## Verdict, as a design

**The premise is right and is stronger than the field's.** Treating the specification author as Byzantine is the one inversion neither the control literature nor 2026's formal-enforcement work (FORGE, ABE, AgentConform) makes. TOPAK is correct that Moon & Varshney's empirical failure — silent abstention, vacuously true predicate, green gates — is a Build failure, and correct that everything expensive in Build is paying for that.

**The derivation is coherent.** One premise carried through six layers without a break, with mutation-tested non-vacuity, syntactic-lift-only admission, monotone composition, mechanism-timed liveness, and a genuine refinement discipline (`corpus-pins.sha256`, `cargo test -p topak-core --test drift` failing when a pinned record changes; traces replayed through `spec/Mechanism.tla` and `ConfinementRefinement.tla`; `lean/Topak/Admit.lean` proving `FloorComposition.tla`'s three properties of a transcription read against the Rust). The documentation discipline is beyond anything else in this space: every claim carries its status, its author-ratification marker, its provisional flag, its pending amendment.

**The guarantees are sound and shallow, and the shallowness is correctly located.** They bound expression, not content. The harm the control literature measures — subtle wrongness inside an admitted action, a persuaded human, a colluding monitor — is entirely on the far side of ADR-0007. `AI_SAFETY_README.md` §5's self-objection is the right one and is not escaped: "A system that would have been refused as uncontrolled may be accepted once it has bounds, records and proofs, and the harm it does inside those bounds is still harm."

**Three design-level defects, ranked:**

1. **Monotone subtraction is availability-blind** (theme 1, CR-37, un-carried). The design's founding safety property holds throughout five of seven telecom outages while the harm accrues. No record says so. Break-glass retired (ADR-0052, provisional) removes the only act-path.
2. **No residual-risk quantity.** There is no TOPAK analogue of a sabotage rate, so the design cannot be compared to any alternative — which is why FL-0126 was declined rather than resolved. A design that cannot express how much safety remains after its theorems cannot tell an adopter what they are accepting, despite `AI_SAFETY_README.md` §4 claiming "Someone who accepts a risk through TOPAK can be shown exactly what they accepted."
3. **Effect exclusivity is, in force, nothing** (ADR-0022 §6 Proposed, every lease rung 0). `Contained(p)`'s second conjunct is assumed and "operationally discharged" by a record that is not in force. CR-1's retraction of "strictly stronger than Moon & Varshney" has not been fully propagated into the pattern's headline claim.

**What makes it worth reading anyway.** The corpus is the most self-critical artefact in the agentic-safety space. `SECURITY.md` redefines "vulnerability" for a design corpus as *a guarantee the specification does not establish* — "If any of those claims is wrong, an implementer who trusts the corpus inherits the flaw" — and grades a wrong safety claim as worse than an exploitable bug. The findings ledger has 829 seeded rows, a lint that holds dispositions to their carriers, and a rule that a carried row "is still owed." The scenario inventory is a self-red-team of 45 real incidents that produces ten themes, four of which are findings against the design's own invariants. `AI_SAFETY_README.md` §6 puts the autonomous-vehicle command-chain overlay and the DARPA RFI response where "a reader should not have to find this by searching."

The one thing it does not do is what you asked me to do: read the control literature against itself. It read one paper to §5.1, declined the comparison as out of scope, and refused to borrow the word. Having made the comparison, my finding is that **TOPAK should not call itself control** — it is a blocking-and-mitigation architecture with a deliberately capped detection layer, and the cap is where the control literature's entire measurement apparatus lives. But it should stop declining FL-0126, because the comparison is what would surface defect 2 above. The refusal to borrow the word is scrupulous; the refusal to do the arithmetic that would follow from borrowing it is the gap.

**Sources:** [TOPAK README](https://github.com/scottcochran/TOPAK), `narrative/theory-of-operation.md` (rev 16), `checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md`, `AI_SAFETY_README.md`, `AI_ALIGNMENT_README.md`, `SECURITY.md`, `mechanism/README.md`, `mechanism/GAPS-AND-ASSUMPTIONS.md`, `decisions/ADR-0007.md`, `decisions/ADR-0039.md`, `derived/topak-critical-review-2026.09.16.md`, `derived/scenarios-2026.11.12/README.md`, `findings/README.md` · [Greenblatt et al., ICML 2024](https://proceedings.mlr.press/v235/greenblatt24a.html) · [arXiv:2312.06942](https://arxiv.org/html/2312.06942v1) · [GDM AI Control Roadmap, arXiv:2607.13087](https://arxiv.org/html/2607.13087v1) · [arXiv:2602.20628](https://arxiv.org/html/2602.20628v1) · [FORGE, arXiv:2602.16708](https://arxiv.org/html/2602.16708v4) · [AgentRFC, arXiv:2603.23801](https://arxiv.org/html/2603.23801v1) · [ABE, Zenodo](https://zenodo.org/records/23823408/files/CC-RP-001_ABE_v0.5_EXACT_FROZEN_SHA256_28d0.pdf?download=1) · [Nguyen & Nguyen, Minds and Machines 2026](https://link.springer.com/content/pdf/10.1007/s11023-026-09783-y.pdf)

<!-- END READING -->
