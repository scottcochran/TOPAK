# Reading "Is the autonomous lab finally achievable?" against the cryoem-night and MHS write-ups: the regulated-lab view confirms the missing boundary, and makes the pinned procedure the only admissible form

> @"…/Is_the_autonomous_lab_finally_achievable.pdf" How does this article inform?

> write this up as a derived document

(The custodian's prompts of 2026.12.06, the second after the answer had been given in the session. The first carried
the article as a six-page PDF.)

**2026.12.06** · derived · an answer, not a record · prepared by Claude at the custodian's request · basis: the tree
at `02d77e0` (branch `claude/sweet-curie-r9mjn0`), with
`derived/topak-cryoem-night-openshift-and-mhs-2026.12.06.md`, `derived/hhmi-cryoem-night-2026.12.06/` and
`derived/hhmi-cryoem-night-simulation-2026.12.06/README.md` · one article, **read in full** as the PDF the custodian
supplied: Trish Meek, "Is the autonomous lab finally achievable?", *Drug Discovery News*, 2026.10.19, "brought to
you by Waters" · none of the article's own sources was read: not the draft of EU GMP Annex 22, not the FDA material,
not the Model Hardware Standard's specification, not the Carnegie Mellon or Janelia case studies · the PDF is not in
the repository · nothing was run

Nothing here is ratified, and this document proposes no decision text. It does not revise the document it reads
against, which is frozen. Section numbers written "MHS §n" are that document's. §5 says what was not checked.

---

## 0. Verdict

1. **The article confirms the earlier reading of MHS on its main point.** As announced and as this author reads it,
   MHS reaches an instrument directly and brings no audit or access-control model of its own. §2.
2. **It adds a view the earlier document lacked: the regulated laboratory's.** There the open question is who
   validates the instrument's control and carries that burden, and the article's answer is that MHS may hand it back
   to the lab. §3.2.
3. **It gives a regulatory reason for something the earlier document counted as a cost.** MHS §6.2 said a stack's
   run-time script would have to become a pinned, voted allowlist entry, and that improvisation is lost. The article
   reports a draft rule under which a fixed, deterministic procedure is the only form allowed where it matters. §3.1.
4. **It weakens one suggestion in the earlier document.** MHS §6.1 proposed filling the instrument bundle's limits
   from a driver's reference file. For a complex instrument the article expects that file to be far from complete.
   §3.3.
5. **It does not bear on the cryoem-night use case directly.** That is basic research, outside the rules the article
   discusses, and the article's own advice is to begin in such work. §4.

## 1. What the article says

The article asks whether two standards from Anthropic, the Model Context Protocol (MCP) for software and the Model
Hardware Standard (MHS) for instruments, make an autonomous laboratory achievable where results are regulated (GxP).
Its claims, in its order:

- Integration is the hard part of laboratory informatics. Each point-to-point link must be specified, tested,
  documented and validated, and revalidated when either end changes.
- **MCP keeps a boundary.** An agent reaches a LIMS, a notebook, a chromatography data system or a quality system
  only through that validated software. The software's own access controls and audit trail govern what the agent
  sees and does. MCP "relies on and honors the controls already configured".
- **The rules are unsettled.** The current draft of EU GMP Annex 22 covers AI in critical applications and, within
  that scope, permits only static, deterministic models. The article quotes it: the document "does not apply to
  Generative AI and Large Language Models (LLM) and such models should not be used in critical GMP applications".
  The word "agent" does not appear in the draft. The FDA has so far held back from enforceable rules.
- **The article's reading of that:** a lab may use an agent to optimise a method in development, then take "the
  resulting deterministic procedure through validation and change control like any other", and not use the agent to
  create GMP data.
- **MHS, as the article describes it:** read and write commands, discovery, control by MCP, command line or code
  files, and a reference file of what a device measures, what can be adjusted and which limits apply. Examples so
  far are positional: a robot arm, a microscope stage. "MHS has not yet been used to control an analytical
  instrument."
- **A pilot.** Carnegie Mellon induced six faults, among them a missing plate, a rotated plate, an unreachable device
  and an active emergency stop. "The system blocked all six before any device moved."
- **The doubt.** A complex analytical instrument has thousands of edge cases across software and firmware versions.
  Today the vendor tests them and qualifies the driver, which fits regulators' risk-based approach. It is unclear
  whether MHS "pushes the burden for validation of instrument control and data acquisition back onto the lab".
- **The conclusion.** MHS is a month old and a gated preview. Its self-documentation "fall[s] short of existing
  documentation and audit requirements for GxP operations". It could be used to create an automation protocol "that
  is then deployed as a fixed integration". Start with non-GxP work and proofs of concept.

## 2. What it confirms

| Earlier document | The article |
|---|---|
| MHS §5: the announcement describes no permission or access-control model | MHS's documentation falls short of GxP audit requirements |
| MHS §6.2: MHS gives an agent a direct path to a device, against assumption A-0068-1 | MCP has a boundary at the validated software. The article names no such boundary for MHS |
| MHS §7: no driver for a cryo-EM microscope is known | No analytical instrument has been controlled yet. The examples move things |
| MHS §6.1: a driver's own limits are a floor below the governor | Six induced faults, all blocked before motion |

The second row is the same observation from two sides. The article sees that MCP inherits a validated system's
controls. The earlier document sees that MHS, reached directly, inherits none, and puts the governor where the
validated software would be.

## 3. What it adds

### 3.1 The pinned procedure is required, not just tolerated

MHS §6.2 said that under the cryoem-night configuration a stack's code file of driver commands "would have to be a
promoted allowlist entry: pinned by digest, with a declared extent, voted in the tally", and counted the loss of
run-time authorship as the price. The article describes the same shape as the admissible one under the draft Annex:
an agent finds the method, and a fixed procedure goes through validation and change control.

The two line up closely. A promoted entry is a deterministic artifact with a digest. The tally is a recorded
approval by named people. A change is a new digest and a new vote. What the corpus has not done is say whether that
is what a regulator means by validation and change control. That is a question for someone who knows the rules.

### 3.2 Who qualifies the driver

The configuration pins a tool's digest and shows the voters a declaration. It names nobody who has tested that the
driver does what it says on this instrument at this firmware. `5-deployment/overlay.declaration.yaml` gives
A-0068-4, the safe-state bound, to "instrument vendors", and that is the only place a vendor appears.

The article's question lands there. If a lab takes an MHS driver in place of a vendor's qualified one, the lab owns
that test. A deployment that uses MHS under a governor would need a row for it: who qualified each driver, against
what, and what the tally's voters were shown.

### 3.3 The reference file is thinner than hoped

MHS §6.1 suggested that a driver's reference file could supply the instrument bundle's constants, and that its
digest could be pinned. The article expects that, for a complex instrument, covering the edge cases would mean
giving the model "each of those permutations". A file written from a description will not hold them.

The suggestion survives in a weaker form. The file is one input to the people who write the instrument bundle. The
vendor's own interlocks stay the real floor, and the bundle's limits stay a narrowing above them.

### 3.4 The record as an audit trail: a lead

The article lists what a regulated lab expects of software: least-privilege access, an immutable audit trail, review
and approval steps. The configuration has seats with closed alphabets, an ordered record of every admission and
refusal, a person at the go/no-go, and a person-held seat for irreversible effects.

That resemblance is a lead and nothing more. No record in the corpus mentions GxP, Annex 22 or 21 CFR Part 11, and
none claims the record meets any such requirement. The simulator's trace is hash-chained. Whether the mechanism's
own record would satisfy an auditor was not examined.

## 4. What it does not change

- **The use case.** cryoem-night is an invented research campaign. Nothing it produces is GMP data.
- **The findings of the simulated run.** They concern leases, the watermark, the Observer ring and the release seat.
  The article touches none of them.
- **The OpenShift sketch.** The article notes that most laboratory software remains on premises, which is consistent
  with it and adds nothing.

## 5. What was not checked

- **The article's sources.** The Annex 22 quotation is the article's. The draft was not read, and neither was its
  scope, its status after consultation, or what it means by "critical".
- **The pilot.** "Blocked all six" is the article's sentence. Which layer blocked them (the driver, the harness, the
  model) is not stated there and was not looked up.
- **MHS itself.** As before, the specification was not read and is not public.
- **Any regulation.** The alignment in §3.1 and §3.4 is a resemblance of shape, drawn by a reader with no standing
  in regulatory affairs.

**On the source.** The article is sponsored by an instrument and informatics vendor, names that vendor's products,
and argues for the vendor-qualification model that vendor operates under. Its author states that it was drafted with
an AI assistant and edited. Neither makes its claims wrong. Both are reasons to read its doubts about MHS as one
party's.

## Sources

- Trish Meek, "Is the autonomous lab finally achievable?", *Drug Discovery News*, 2026.10.19, sponsored by Waters.
  Read as a PDF supplied by the custodian on 2026.12.06. Publisher's site: `https://www.drugdiscoverynews.com`.
- `derived/topak-cryoem-night-openshift-and-mhs-2026.12.06.md`, §5 to §7.
- `derived/hhmi-cryoem-night-2026.12.06/5-deployment/overlay.declaration.yaml`.
- `derived/hhmi-cryoem-night-simulation-2026.12.06/README.md`.
