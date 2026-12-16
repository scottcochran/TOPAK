# TOPAK — A reading against the NIST SI RMF 2.0 initial public draft: what the draft changes from the AI RMF 1.0 the corpus was marked against, and what TOPAK has decided since

> @"…/NIST.SP.2400-101.ipd.pdf" Read TOPAK against the NIST SI RMF 2.0. Reference the previous assessments against
> the NIST AI RMF playbook but focus here on the changes and additions in Si 2.0. Also focus in new TOPAK design
> choices made since the last playbook assessment.
>
> Just a derived doc reading for now. Dont do a conplete assessment.

(The custodian's prompt of 2026.12.16, with the draft as a 44-page PDF.)

**2026.12.16** · derived · a reading, not a record and not an assessment · prepared by the assistant at the
custodian's request · basis: the tree at `56c8ce2` (branch `claude/inspiring-brahmagupta-4v5hrf`), with Genesis
Checkpoint G12 (2026.11.16) as the state of record and Batches 40 to 42 after it · read against *Super Intelligence
Risk Management Framework (SI RMF 2.0), Initial Public Draft*, NIST SP 2400-101.IPD, dated December 2026, comment
period open to 2027.02.08 · continues Part I of `topak-external-alignment-2026.10.09.md` (all 72 Playbook
subcategories marked at G11), which **stands as the marks**, and §2 of `topak-critical-review-2026.11.11.md`, which
said what had moved under those marks and re-made none

Nothing here is ratified, and this document proposes no decision text. **No row is re-marked.** Where a row could
move, §2 and §5 say in which direction and on what, and leave the mark to a full assessment. §7 says what was not
read.

**Sources, by digest.** The draft: the PDF the custodian supplied (`021f6c17e6752c52…`, 44 pages, the last blank),
**read in full**. It is not in the tree, which excludes PDFs. Whether it is the document at the DOI it prints was
not checked. AI RMF 1.0's Core: the Playbook's JSON export, fetched in this session from NIST's resource centre
(`aecbee3d3c882081…`, 72 entries), which is byte for byte the export the 10.09 alignment read. Only its 72
`description` fields were used. AI RMF 1.0's Part 1 (NIST AI 100-1) was **not** re-read, and §3 marks each
comparison with it as recalled.

**Method.** One reader, the drafter. The draft's 72 subcategories were compared one by one with the 1.0
descriptions. On the corpus side: the 10.09 alignment's Part I, §2 of the 11.11 review, G12's head and §2.6, the
verdict of `topak-sici-assessment-2026.11.16.md`, and `decisions/README.md`. **ADR-0056 to ADR-0086 were read by
title and section heading**, which in this corpus state the decision. Read as text: ADR-0066 §1 to §7, ADR-0075 §6,
ADR-0078 §2, and the History rows of the amendments Batches 40 to 42 ratified. Every quotation of the draft, of
the Playbook and of the corpus was checked mechanically against its file, with two exceptions: the note quoted
from the draft's Table 1, which is an image and was transcribed by eye, and the 1.0 phrases marked recalled in §1's
table. Nothing was run.

**Not independent.** This is the drafter's reading of the drafter's corpus. It does not count under ADR-0029 A2.

---

## 0. Verdict

1. **The draft keeps all 72 subcategory numbers, and the 10.09 table carries over row for row.** GOVERN has 19,
   MAP 18, MEASURE 22 and MANAGE 13, as in 1.0. The draft says its updates "are intended to be backwards compatible
   with mappings". A re-mark is the same table with new text in the outcome column. §1.
2. **"Super intelligence" is a rename, not a new subject.** A box on the title page says an Executive Order of
   2026.09.29 "directed executive agencies to update use of “artificial intelligence” to “super
   intelligence.”" The draft's definition of an SI system is the 2020 Act's definition of an AI system. No row
   asks anything about a system more capable than its overseers. TOPAK's premise, that a principal is havoc, is not
   something the draft tests or contradicts. §1.
3. **There is no Playbook for 2.0.** The 10.09 marks were made against Playbook entries with suggested actions.
   The draft has Core text only. The `!` mark, a conflict with a named suggested action, has nothing to be read
   against until one is published. §1.
4. **Thirty rows changed in a way that bears on a mark.** Seven ask less than they did, and four of those drop the
   half a mark was held on. Thirteen ask more. Ten changed their subject, and five of those are rows the corpus had
   scoped out (X) on a subject the row no longer has. A sixth X row, MEASURE 3.3, gained a sentence that is in
   scope. §2.
5. **One mark is at risk.** MAP 1.6 was M on proved obligations as requirements. The row is now about user
   requirements and end-user protections. §2.3.
6. **The draft's one sentence on agents names the layer TOPAK is.** §3.3 says agentic systems "may be designed with
   clear scope constraints, traceable logging, and comprehensive permission controls". It is an example in Part 1
   and no subcategory carries it. §3.
7. **Almost nothing TOPAK decided since 10.09 is in force.** Thirty-one records were drafted, ADR-0056 to ADR-0086.
   Two are Accepted, ADR-0078 and ADR-0079, the findings ledger and its presentation. On the 10.09 basis for
   "matched", a Proposed record does not count. So what would move a mark today is the draft's wording and five
   batches, not the new design. §4.
8. **Three of the draft's additions meet a Proposed record directly:** irreversible harm (ADR-0066), overrides
   tracked and measured (ADR-0086, with ADR-0051), and a registry of controls for components (ADR-0045, in force,
   with rows proposed in four other records). §3, §4.2.

---

## 1. What the draft is

**Its own account.** It "updates the AI RMF version 1.0", is "voluntary and flexible", and "directly responds to
the 2025 White House AI Action Plan". Part 1 frames risk, the lifecycle and eight characteristics of trustworthy
SI. Part 2 is the Core: four functions, their categories and subcategories. Five appendices follow. A note says it
"was created with the assistance of Google Gemini".

**What kept its shape.** The four functions, the 19 categories and the 72 subcategory numbers. Each subcategory
gained a short title before its text.

**What did not.**

| Part of 1.0 | In the draft |
|---|---|
| Seven characteristics, the last "Fair – with Harmful Bias Managed" *(recalled)* | Eight. "Fair" stands alone, and "Accurate with Systematic Error Managed" is new (§3.8) |
| A lifecycle of six stages around "People & Planet" *(recalled)* | Five stages around "Impacts" (Fig. 1). TEVV stays a ring through every stage |
| Profiles as a numbered section *(recalled)* | Appendix E, with the same three kinds |
| A Playbook of suggested actions for each subcategory | None |
| Rows on diversity, affected communities, society, the planet and the environment | Reworded to expertise, stakeholders, impacts and resource use (GOVERN 3.1, MAP 1.1, MAP 1.2, MEASURE 2.11, MEASURE 2.12) |

**What "SI" means in it.** "The term *SI system* refers to a machine-based system that can, for a given set of
defined objectives, make predictions, recommendations, or decisions influencing real or virtual environments",
"adapted from the National AI Initiative Act of 2020". The word was substituted throughout, including in the
history: "Framework 1.0 established the definitive foundation for enterprise SI governance." A reader should not
take a row to be about superintelligence because it says SI.

**A clash of letters.** ADR-0071 reads each documentation unit "at three levels, MI, SI and DI". That SI is not the
draft's.

---

## 2. What changed in the Core, where it bears on a mark

"G11" is the mark in the 10.09 alignment. "1.0" is the Playbook's description. The last column is a direction for
a re-mark to test, and is not a mark.

### 2.1 Seven rows that ask less

| Row | G11 | 1.0 → the draft | What that does to the 10.09 note |
|---|---|---|---|
| GOVERN 4.2 | P | "document the risks and potential impacts … and communicate about the impacts more broadly" → "Methods are in place to track the risks and potential impacts of SI technology" | The half held against the row was "communication outside the repository". It is no longer asked. The half now asked, a method of tracking, is in force since Batch 42: one ledger of 1,012 rows that every checkpoint measures (ADR-0078, ADR-0029 A5). **Up.** It tracks findings about the corpus, and no deployment's impacts |
| MAP 3.4 | G | "Processes for operator and practitioner proficiency … are defined, assessed and documented" → "Relevant technical standards and certifications are identified to support operator and practitioner proficiency" | Still nothing. The ask is now a list a deployment declaration could carry. The ground under it grew: a person at a `release` seat (ADR-0066), a person routing at a commanded plane (ADR-0060 §5), an operator at the lease console (ADR-0083), all Proposed and all presuming skill. **Stays G, cheaper to close** |
| MAP 3.5 | P | "defined, assessed, and documented" → "tailored to the application scope of the SI system are established" | "Assessed" is gone, and the row was held on `L` unmeasured and no Observer built. A scripted cell Observer now runs in the reference with its measurements taken and no value set (ADR-0033 A21, Batch 41). **Up** |
| MEASURE 1.3 | G | Independent assessors "involved in regular assessments and updates" → "Regular validation of measurement approaches is conducted by internal experts (not involved in the development) and/or independent assessors" | Narrower, and still unmet: no reader other than the drafter. Table 1's new note cites SR 11-7 for the same separation (§3). **Stays G, larger**: thirty-one more records are one hand's |
| MANAGE 2.1 | C | "along with viable non-AI alternative systems, approaches, or methods" is dropped | One of the two things the row lacked was a non-AI-alternatives paragraph. Filing the cost model is what is left |
| MANAGE 2.3 | M | "respond to and recover from a previously unknown risk" → "responds to emerging risks in accordance with the severity of the risk" | Recovery is no longer asked. The precedent grew: a third unsound case in the prover, found and met with a scan (ADR-0046 A4, pending). **Stays M** |
| MANAGE 3.2 | P | "Pre-trained models … are monitored" → "Changes to pre-trained models that are used for SI system development are monitored" | The row was held on behaviour "not monitored, by design". It now asks about change, and ADR-0016 has "Every parameter change is a new Persona and a new promotion". **Up**, for the archetype, which admits only in-house Personas (ADR-0017). A provider that changes a model behind an interface is a degeneracy to declare |

### 2.2 Thirteen rows that ask more

| Row | G11 | What the draft adds | How TOPAK stands on the addition |
|---|---|---|---|
| GOVERN 1.7 | P | "retire or take SI systems offline without exceeding organizational risk tolerance" | Taking offline is the fence and revocation, in force for a principal. For a system, ADR-0075 §6 now says what an archive does with a closed chain, and names what is still missing: "an erasure duty does not lapse because an anchor was lost". Proposed |
| GOVERN 4.3 | P | "identify and classify impacts, and report SI system performance to relevant parties" | Reporting to a third party was done once (Batch 39). Classifying is ADR-0084 and ADR-0085, norm labels at three grades, Proposed |
| MAP 1.5 | P | "Formal determination … as they relate to the SI system" | Still the deployment declaration, and none is written for a deployment. Two illustrative ones exist under `derived/` (§4.3) |
| MAP 2.2 | P | "the specific protocols for human-in-the-loop oversight and decision-making are specified" | The corpus defines the postures "by enabling condition": "Build affords HITL", and Run "leaves HOTL". ADR-0066 would add a HITL path in Run, for irreversible effects. The row now asks for what the corpus specifies. **Up** |
| MAP 4.2 | M | "A registry is established for internal risk controls" | ADR-0045 is that registry: thirty-seven rows in force. Rows are also proposed in ADR-0056, ADR-0068, ADR-0070 and ADR-0076, and are not in it. **Stays M**; the registry is one record and four waiting lists |
| MEASURE 2.7 | P | "withstand attacks and maintain function under stressful or adversarial conditions" | The pattern refuses under attack and does not promise function. ADR-0081 §3 would make that stricter: "An admit in Run needs every cell Observer live". "No liveness is proved" (G12). The new clause reads against the design's direction, and a re-mark should say so in the note (§6) |
| MEASURE 2.13 | P | "compared to emerging or alternative measurement approaches" | ADR-0053's second method is such a comparison, in force. The third prover case is another finding of the same kind. Floor fitness still has "no test" (G12) |
| MEASURE 3.2 | G | "considered" → "Qualitative assessment approaches are applied for risks that lack mature quantitative metrics" | The gap was undeclared numbers. The row now asks for qualitative assessment, which the trusted-base rows and the residual-risk statement are. The placeholders do not go away. They belong under MEASURE 1.1 and 2.6. **The G changes nature** (SR-4) |
| MEASURE 3.3 | X | "Override of SI system outputs is tracked and measured" | New sentence, in scope. §3 |
| MANAGE 1.1 | P | "authorization or re-authorization … ready for deployment or re-deployment" | Promotion is an authorization, and a changed Persona needs a new one. ADR-0069 would make it one ordered path "keyed by digest". The half held against the row is unchanged: promotion is "a containment gate, not a purpose gate" |
| MANAGE 1.3 | P | Responses "developed, planned, and documented" → "implemented" | The row was P on responses to design forks. Implemented is a higher bar on the same half |
| MANAGE 1.4 | P | "documented" → "tracked and communicated in accordance with organizational policies and applicable regulation" | A statement exists, of 2026.11.11 against G11. Tracking has a means (the ledger). Communicating to an acquirer has two drafts, the adopter's guide and the safety position. The statement is behind the tree by G12 and three batches |
| MANAGE 2.4 | M | "that exceed organizational risk tolerance or" | **Stays M.** The overlay would bound revocation in effects and not in time (ADR-0063), as the 11.11 review said |

### 2.3 Ten rows whose subject changed

| Row | G11 | 1.0 subject → the draft's | What a re-mark must decide |
|---|---|---|---|
| GOVERN 2.3 | P | Leadership "takes responsibility" → "Procedures enable executive leadership to provide oversight and accountability for high-level decisions" | A procedure, not a person. ADR-0079, in force, is one: the custodian decides each finding "on a sheet". It covers the design process and no deployment |
| GOVERN 3.1 | X | "a diverse team" → "a team possessing an end-to-end SI lifecycle view, applicable skills, and technical expertise" | Still one person and one assistant. ADR-0070 writes the lifecycle view down as a boundary inventory. A document is not a team. X holds |
| GOVERN 6.1 | X | Third-party IP rights → "bridge transparency gaps in third-party components, perform TEVV on external products, and safeguard proprietary data" | **The X no longer fits.** The corpus has tested an external product, found it unsound three times, reported two cases and kept it under a rule and a scan. ADR-0077 would rerun every proof module in CI. Nothing addresses proprietary data |
| MAP 1.2 | X | "demographic diversity" → "necessary expertise (e.g., technical and domain knowledge)" | X holds, for GOVERN 3.1's reason |
| MAP 1.6 | **M** | Requirements "elicited from and understood by relevant AI actors" → "System requirements are defined that incorporate (as applicable) human behavior, organizational dynamics, and end user protections" | **At risk.** The M rested on proof modules as requirements. The row is now titled "Defining and communicating user requirements". ADR-0056, user scope, and ADR-0071, documentation for every role, are the nearest texts, and both are Proposed. "(as applicable)" may save the mark (SR-1) |
| MAP 4.1 | X | "technology and legal risks" → "understanding the risks of SI system components (e.g., models, data, benchmarks, tools)" | **The X no longer fits.** ADR-0045's admission rule is an approach, and it is followed. The IP clause stays unaddressed |
| MEASURE 2.9 | X | "The AI model is explained" → "necessary SI actors can sufficiently understand how the SI system works within its context of use" | The X was "Declared out by havoc", which is about the model. The row is now about the system. How the mechanism reaches a decision is what the corpus documents. Why a model produced an output stays out. **Split it** (SR-2) |
| MEASURE 2.11 | X | "Fairness and bias" → "fairness … and accuracy, including systematic error" | X holds for the model. ADR-0080 would measure a systematic error of the pattern's own: an Observer's misses, counted against planted records |
| MEASURE 2.12 | X | Environmental impact → "resource use and efficiency (e.g., energy, compute, resource consumption) … to inform subsequent cost-benefit analysis" | No longer out by subject. What the corpus counts is authority: effects, activations, grants. The launcher applies no resource limits (G12 item 119, by the SICI assessment). Nearer MAP 3.2's cost row than before (SR-3) |
| MANAGE 2.2 | X | "sustain the value" → "controls and mechanisms are deployed and monitored throughout the SI system lifecycle" | **The X no longer fits.** A control that is itself watched is ADR-0039's coupling, in force, and ADR-0080's plants, Proposed |

### 2.4 The other forty-two

They are reworded or unchanged in outcome. Two patterns recur. Where 1.0 named "affected communities", the draft
names stakeholders or drops the phrase (MEASURE 1.2, 1.3, 4.3, MANAGE 4.3). A closing "documented" was often
dropped (MEASURE 4.1, 4.2). Neither moves a 10.09 note. MEASURE 2.6 is nearly word for word.

---

## 3. What Part 1 and the appendices add

Comparisons with 1.0's Part 1 are recalled.

**The agent sentence (§3.3).** "For example, to better manage risks, agentic SI systems may be designed with clear
scope constraints, traceable logging, and comprehensive permission controls (e.g., identity management,
least-privilege design) to prevent unauthorized decision-making and enhance resistance to adversarial use." Each
noun has a part of the pattern in force: a typed alphabet and an envelope, the effect stream and the forensic
floor, default deny with bundles that cannot add authority, principals with keys. It is the first sentence in the
framework that describes an authorization layer for agents, and Appendix B lists "generative and agentic SI"
among things that need further guidelines. The sentence stops at "designed with". It does not say who grants,
whether the limit is outside the agent, or what happens when the limit's own keeper fails.

**Irreversibility (§1.3, §3.2).** The draft defines a critical risk as one with "a low probability of occurring but
an unacceptably high probability of causing irreversible harm", and §3.2 singles out impacts "that are difficult
or impossible to reverse". No subcategory carries either. ADR-0066, Proposed, makes it a declaration and a rule:
"An entry declares its effect class", and an irreversible entry "is not reachable from any agent seat's
alphabet". The record says its limit: "An irreversible effect declared reversible is seen by nothing here."

**The safety list (§3.2).** Eight activities. Six of them, read against the tree:

| Activity | Where the corpus has it | Status |
|---|---|---|
| Intended use and operating limits | The alphabets; assumptions of use A1 to A18 | In force |
| "checking design against prior use, including any failures" | `derived/scenarios-2026.11.12/`: 45 scenarios, 35 of them incidents, read against the modules | Derived, not a record |
| "applying safeguards to constrain behavior that may exceed pre-set risk tolerances" | The mechanism | In force; the tolerances undeclared |
| "ensuring redundancy for critical components" | Two Observers a cell, two correlators a domain, three lineages (ADR-0081); seven replicas (ADR-0061) | Proposed |
| "maintaining the ability for rapid intervention" | An operator "able to deny without" a lease (ADR-0050) | In force, provisional |
| Incident response and contingency plans | For the corpus, the ledger and the errata table. For a deployment, nothing | Partial |

The other two, changing a design to add safety features and testing realistic usage before release, were not
read against anything.

**Point-in-time accreditation (§1.5).** The draft says "point-in-time system accreditation" may not give assurance
for systems that change. A lease is the corpus's answer in mechanism: authority is granted for a round and ends.
The draft keeps the accreditation vocabulary all the same, in MANAGE 1.1.

**Overrides (MEASURE 3.3, Appendix C).** The new sentence asks that override "is tracked and measured". Appendix C
adds that "the frequency and rationale with which humans overrule SI system output" may be worth collecting.

- **Tracked: by construction.** A watcher's deny, an operator's deny, an emergency seating and a release act are
  each an ordered fact.
- **Measured: Proposed.** ADR-0086 would fold a seat's history into attributes "the mechanism folds and counts in
  the seat's grants". ADR-0051's named folds are still Proposed.
- **Rationale: declined.** ADR-0066 §5 quotes ADR-0052: "the reason is unknown to the mechanism, by construction".
- **Appeal: absent.** The word does not occur in the Theory of Operation or in ADR-0050 to ADR-0086.

The row was X at G11 as "End-user feedback and appeal". Its new sentence is in scope, so the row can no longer be
scoped out whole.

**Independence of validators (Table 1's note).** "SI actors validating systems can be managed independently from
actors building systems", citing SR 11-7. The corpus applies that rule to its watchers, by lineage (ADR-0035,
ADR-0081, both Proposed), and to a model used as a judge, "a role that never approves" (ADR-0084). It has not met
it for itself. That is MEASURE 1.3, and the draft's note is one more outside text that says so.

**The eighth characteristic (§3.8).** `narrative/architecture-description.md` §10.1 places TOPAK's goals under
thirteen characteristics from another table, and GOVERN 1.2 was P on that draft mapping. The draft's eight are
1.0's seven with accuracy moved out to stand alone. A mapping to the draft's list would need one new line, and the
honest content of it is that the pattern declines to claim accuracy for any model.

**Profiles (Appendix E).** A use-case profile holds "a system description, its scope and context of use,
trustworthiness goals", impacts and response plans. A temporal profile compares a current state with a target.
Two things in the corpus have that shape and were not written as profiles:

- **A deployment declaration against the archetype** (ADR-0023; ADR-0058, Proposed) is a current profile against a
  target. The target is fixed, and the distance is typed: a deployment "keeps, replaces, adds or omits nodes".
- **The simulator's deployments** (§4.3) are worked use cases with a declaration each.

**The lifecycle (Fig. 1, §4).** Five stages. ADR-0070, Proposed, has six phases from standing up Build to
improvement, each boundary with "its instant, its adversary and its owner". The two do not line up one to one. The
draft's stage for collecting and processing data has no phase in ADR-0070, and ADR-0070's return path from Run to
Build has no stage in the draft.

---

## 4. What TOPAK has decided since the 10.09 alignment

The alignment read G11. G12 (2026.11.16) and five batches follow it.

### 4.1 In force

| Batch | What | Rows it bears on |
|---|---|---|
| 38 | ADR-0024 E1, a citation corrected | None |
| 39 | ADR-0046 A3, ADR-0045 A4: the prover's two unsound cases reported upstream | GOVERN 4.3, MEASURE 2.7, MANAGE 3.1, MANAGE 4.3, as the 11.11 review said; under the draft also GOVERN 6.1 |
| 40 | ADR-0033 A19, A20: the reference measured for G12; the consensus log modelled and its traces validated | MEASURE 2.1, MEASURE 2.3 |
| 41 | ADR-0033 A21, A22; ADR-0037 A7: a read path through the mechanism, a scripted cell Observer, the Reader's facts | MAP 3.5, MEASURE 2.4. The 10.09 phrase "no Observer is built" no longer holds of the reference. The Observer is scripted and acts on deterministic rules |
| 42 | ADR-0078, ADR-0079, ADR-0029 A5: findings in one living ledger, dispositioned by the custodian at a presentation, measured at every checkpoint | GOVERN 4.2, GOVERN 2.3, MEASURE 3.1, MANAGE 4.3. Of 1,012 rows, 738 have no disposition |

Batch 42 is the only one that adds a practice, and it is the practice the draft's GOVERN 4.2 now asks for by name.

### 4.2 Proposed

None of these counts toward a mark. The right column is what each would be read against.

| Records | The choice, from the titles | The draft's text it meets |
|---|---|---|
| ADR-0056 | A call's user scope is downstream: the mechanism binds the subject from the grant | §3.3 "identity management"; MEASURE 2.10; MAP 1.6 |
| ADR-0057, ADR-0058 | The specifications form a graph; a deployment declares its graph against the archetype's and "publishes its inventory at every grade" | GOVERN 1.6; MAP 1.5; Appendix E |
| ADR-0059 to ADR-0068 | A command-chain overlay: a tree of planes, the intent boundary, an autonomous plane, revocation bounded in effects, a `release` seat, rules of engagement, declared adversaries | §1.3 and §3.2 on irreversible harm; MAP 2.2; MAP 3.5; MANAGE 2.4; Appendix C's "fully autonomous to fully manual" |
| ADR-0069, ADR-0070 | One ordered pipeline "from intake to rollout"; the lifecycle secured at its boundaries | MANAGE 1.1; Fig. 1; GOVERN 3.1's lifecycle view |
| ADR-0071 to ADR-0073 | User documentation as a derived layer for every role; a reader whose accessibility conformance "is a dated audit a person signs" | GOVERN 1.4; §3.4 and §3.5; GOVERN 3's "accessibility requirements" |
| ADR-0074 to ADR-0076 | An archive of record; one retention schedule in which "every absence is explained by a fact" | §3.6's "limiting the retention of stored data"; MEASURE 2.10; GOVERN 1.7 |
| ADR-0077 | The TLA+ checks run in a pinned image, and CI "refuses a count that differs" | GOVERN 6.1; MEASURE 2.13 |
| ADR-0080, ADR-0081 | Planted records that count what an Observer passes "in silence"; two Observers a cell, three lineages | MANAGE 2.2; MEASURE 2.4; §3.2 redundancy; MEASURE 2.11's systematic error |
| ADR-0082, ADR-0083 | A workflow editor that "drafts and decides nothing"; a lease console that composes "requests an operator signs" | GOVERN 3.2; MAP 3.5; MAP 3.4 |
| ADR-0084 to ADR-0086 | Findings carry norm labels; norms held at three grades; a seat's norm history folded into its grants | GOVERN 4.3's "classify"; MANAGE 2.3's "in accordance with the severity"; MEASURE 3.3's overrides |

**Two things stand out against the draft.**

- **The overlay is where the corpus first writes about consequence.** Until ADR-0066 the pattern ordered and
  authorized effects and said little about how bad one was. The draft's Part 1 is organized around magnitude and
  reversibility. The effect class is the first field in the corpus that a risk assessment in the draft's sense
  could key on.
- **The norm records run opposite to one of the draft's cuts.** 1.0's MAP 1.1 named "context-specific laws, norms
  and expectations". The draft drops "norms". ADR-0084 to ADR-0086 are three records on how a norm is labelled,
  graded and remembered.

### 4.3 Not records

- **Two illustrative deployments from the use-case simulator**, each with bundles, workflows, planes, a mission
  and a deployment declaration: `derived/recon-fleet-7-2026.11.10/` and `derived/hhmi-cryoem-night-2026.12.06/`,
  the second also in a regulated variant. They are the nearest thing to Appendix E's use-case profile. They are
  illustrations, and no deployment exists.
- **The residual-risk statement of 2026.11.11**, the current one, against G11 at `bbda621`.
- **Three drafts for outside readers:** `ADOPTERS_GUIDE_README.md`, `AI_SAFETY_README.md` and
  `AI_ALIGNMENT_README.md`. Only their headers were read for this document.
- **The SICI assessment of 2026.11.16**, against a profile of AI RMF 1.0 for critical infrastructure. Its ten asks,
  SA-1 to SA-10, are sharper than anything in the draft on the same ground. The draft does not cite SICI.

---

## 5. What a re-mark would have to settle

Seven observations, numbered so a ledger row could cite one. None is entered.

| # | Observation | Rows |
|---|---|---|
| **SR-1** | MAP 1.6's M was earned on a reading the row's new title does not invite. Either the note is re-argued under "(as applicable)", or the mark falls to P until a text on user requirements is in force | MAP 1.6 |
| **SR-2** | "Declared out by havoc" scopes out a model. Where the draft changed a row's subject from the model to the system, the scope declaration no longer covers the row | MEASURE 2.9; also MEASURE 2.11 |
| **SR-3** | Six X rows are X on a subject the draft removed. Each needs a new scope argument or a mark | GOVERN 6.1, MAP 4.1, MEASURE 2.9, MEASURE 2.12, MEASURE 3.3, MANAGE 2.2 |
| **SR-4** | MEASURE 3.2 was a gap about undeclared numbers. The draft's row is about qualitative assessment. The numbers are still undeclared, and the overlay and ADR-0080 add more. The debt needs a row that still asks for it | MEASURE 3.2 → MEASURE 1.1, MEASURE 2.6 |
| **SR-5** | Four rows lost the half a mark was held on, and a fifth now asks for what the corpus specifies. Each could move up on wording alone | GOVERN 4.2, MAP 3.5, MANAGE 2.1, MANAGE 3.2; MAP 2.2 |
| **SR-6** | Two rows ask for more than a document, and the corpus has a document | MANAGE 1.3 ("implemented"), MANAGE 1.4 ("tracked and communicated") |
| **SR-7** | The basis for "matched" excludes Proposed records. Twenty-nine of the thirty-one since G11 are Proposed. A re-mark on that basis will show the wording's effect and little of the design's. A second column, "if ratified", as the 11.11 review used, would show the rest | All |

**By direction, and not as a tally:** five rows could rise on wording, one could fall, six leave X for a mark to be
decided, and the three gaps stay gaps with one changing what it is a gap in.

---

## 6. What TOPAK holds that the draft has no row for

The 10.03 inventory called these reverse deltas. Five show against this draft.

- **Failure direction.** The draft's resilience is to "withstand" and "maintain function". The corpus admits a
  component to the trusted base "only if its failure can only subtract". A system that stops safely scores against
  MEASURE 2.7's new clause, and nothing in the Core separates a safe stop from a failure.
- **Who grants.** The agent sentence asks for permission controls. It has no word for a grant that needs more than
  one party, that expires, or that the agent cannot widen.
- **Consequence as a type.** Irreversibility is in Part 1's prose and in no subcategory.
- **Watching the watcher in production.** MEASURE 2.13 evaluates TEVV. No row asks whether an overseer that is
  present is attending.
- **A recorded reason is not asked of the mechanism.** Appendix C wants the rationale of an override. The corpus
  records who and what, and says by construction that it cannot record why.

The comment period is open to 2027.02.08. Whether any of this is offered is the custodian's decision. This document
drafts no comment.

---

## 7. What this reading does not show

- **It is not a re-mark.** No row has a new mark. The 10.09 marks stand, with the 11.11 review's notes under them.
- **The draft is a draft.** Row text may change before a final version, and SR-1 to SR-6 are readings of this text.
- **1.0's Part 1 was recalled.** The Core comparison is mechanical. The Part 1 comparison is not, and each such
  line says so.
- **Thirty-one records were read by title and heading.** A clause inside one could change a cell of §4.2. Three
  were opened.
- **Nothing was run,** and no artifact was checked against its record. "In force" means the index and the History
  rows say so.
- **The reader is the drafter.** A change this reader missed in a row is missed here.
- **Whether the draft's publication details are as printed was not checked.**

---

## Sources

- *Super Intelligence Risk Management Framework (SI RMF 2.0), Initial Public Draft*, NIST SP 2400-101.IPD,
  December 2026. The PDF as supplied, `021f6c17e6752c523c7b940e940b20b55e779e7895501e9f3e4acffab33a614a`.
- NIST AI RMF Playbook, JSON export, `aecbee3d3c8820816d295b11d10fb61324b17c25c2ff39ee95e2aa5654555bba`.
- `derived/topak-external-alignment-2026.10.09.md`, Part I.
- `derived/topak-critical-review-2026.11.11.md`, §2.
- `derived/topak-sici-assessment-2026.11.16.md`, §0.
- `derived/topak-playbook-delta-inventory-2026.10.03.md`, for the term "reverse delta".
- `checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md`, head and §2.6.
- `decisions/README.md`; ADR-0016, ADR-0029, ADR-0033, ADR-0037, ADR-0046, ADR-0066, ADR-0075 and ADR-0078, at the
  places named in the header.
- `findings/ledger.tsv`, counted.
