# Rung 3 confinement: what the records fix, what exists outside the tree, and where the two do not yet meet

> What solutions exist for rung 3 containment?

> write this up as a derived doc on rung 3 options

(The custodian's prompts of 2026.12.17, the second after the first had been answered in the session. An earlier
prompt in the same session asked what containment options the recent derived documents had identified; §4.4 carries
the part of that answer that bears on rung 3.)

**2026.12.17** · derived · an answer, not a record · prepared by Claude at the custodian's request · basis: the tree
at `5acae4f` (branch `claude/gracious-ptolemy-imo3o3`, `main` after pull request 174): ADR-0034 (Accepted,
confirmation required), the rows T-0045-16 to T-0045-22 of ADR-0045 (Accepted, confirmation required), the status
lines of ADR-0035 and ADR-0036 (both Proposed), `mechanism/GAPS-AND-ASSUMPTIONS.md` rows I36, I42, G1, G2 and G19,
`mechanism/crates/topak-contain/src/seams.rs` and part of `appraise.rs`, the Theory of Operation §12 item 1, and
three earlier derived documents named in Sources · the outside material is **from web-search summaries and from
memory, each marked; no page was read at its source** · nothing was built, launched or run for this document, and
no confidential-computing hardware was used

Nothing here is ratified, and this document proposes no decision text. "Fits" and "does not fit" below are the
drafter's readings of the records against products nobody here has run. §7 says what was not checked.

---

## 0. Verdict

1. **The records fix rung 3's shape closely, and nothing in the tree meets it.** The only rung-3 backend that runs
   is a simulation under test keys. The two hardware backends and the network verifier are seams that refuse. §1,
   §2.
2. **Every part exists outside the tree, and no stock assembly of the parts meets the profile.** The misfits are
   four and specific: a guest with no network device (P1), a launch measurement that covers the workload and not
   only a generic guest (§2 of the record, P7), a verifier that is neither the host operator nor the mechanism, and
   evidence bound to the log's nonce and the guest's session key. §3.
3. **The smallest real rung 3 has no accelerator.** P5 reads "An accelerator, if used". A small in-house Persona
   running on the CPU inside the guest meets P5 with the CPU's report alone, and leaves accelerator attestation,
   which the records call unspecified and partly research, for later. §3.4, §4.1.
4. **The verifier's independence is a fact about who runs it.** The open-source verifiers are software. Run by the
   host operator or by the deployment, any of them fails the record's sentence. No choice of software supplies the
   independence. §3.3.
5. **Rung 3 takes the host operator out of the trusted base only while the operator has no hands on the machine.**
   The record carries physical interposers as a residual. Attacks published in 2025 use an interposer to take keys
   from both platforms, and both CPU vendors have said physical attacks are outside what they defend. For whoever
   houses the hardware, that power adds authority; it does not subtract. §5.
6. **A real rung 3 would still leave `Contained` empty.** The fourth conjunct is ADR-0035, Proposed, and no shipped
   rules set a criterion. §5.

---

## 1. What the records fix

ADR-0034 §2 defines the rung in one row: evidence is a "Confidential-VM hardware report (the SEV-SNP or TDX class),
with the launch measurement covering firmware, kernel, initrd, root hash, profile digest and Persona digest",
appraised by "An **independent verifier**: not the host operator, not the mechanism (RFC 9334 roles)". What an
untrusted host can then do is "Only subtract".

Read as requirements on whatever is bought or built, the record asks nine things.

| # | Requirement | Where |
|---|---|---|
| Q1 | A hardware report whose launch measurement covers firmware, kernel, initrd, root hash, profile digest and Persona digest | ADR-0034 §2; P5; ADR-0016 §6 |
| Q2 | The evidence binds a nonce taken from the log (epoch, committed index, principal, round) and a session public key the guest generated | ADR-0034 §3.1 |
| Q3 | A verifier that is not the host operator and not the mechanism returns a signed result; its key is in the issued rules, and every replica checks the signature at apply | ADR-0034 §2, §3.2; ADR-0025 §1 (f); T-0045-17 |
| Q4 | One of three verdicts: Attested, Unattestable (refuse, never a lower rung) or Contested (refuse and revoke the principal) | ADR-0034 §3.3, §3.4 |
| Q5 | The guest's only device is one host–guest channel to the front door, "such as vsock". "There is no network device" | P1 |
| Q6 | A measured read-only root; no shell, package manager or interpreter the principal can reach; tools as Wasm components | P2, P3, P4 |
| Q7 | The Persona's weights are inside the guest and in the measurement. "An accelerator, if used, runs in confidential-compute mode, and its attestation is part of the evidence" | P5; T-0045-21 |
| Q8 | One principal per guest and one guest per round, launched for the grant and destroyed at its end | P6 |
| Q9 | The profile carries the launch measurement it expects and "the minimum platform TCB version it accepts"; a withdrawn value is a revocation by profile digest | P7; ADR-0034 A3 |

Two further sentences bound any choice. Every action after the grant is authenticated by the attested session key,
which "replaces the reference's bearer token for principals" at rungs 2 and 3 (§3.5). And re-attestation "measures
the launch again, not the running guest" (§3.6, finding 5): integrity of the running guest rests on the hardware
row, never on a second report.

The trusted base at rung 3 is three rows of ADR-0045: the CPU vendor's root of trust and firmware (T-0045-16), the
independent verifier (T-0045-17) and the promoted image with its Wasm runtime and profile (T-0045-20). A fourth,
T-0045-21, "Whatever attests inference at rung 3", is reserved and "Not yet defined".

---

## 2. What is in the tree

- **The pipeline is built for every rung, and rung 3 runs only simulated.** `topak-contain` has one path, launch,
  appraise, grant, bridge. Behind it, rung 1 is real on a host process and in a container. Rung 3 is the `sim`
  feature: "a platform key measures the launch and signs reports; a verifier key checks them and signs verdicts",
  and "every surface says SIMULATED" (I42).
- **The hardware backends are seams.** `SnpBackend` refuses with "an SEV-SNP backend is not built: it needs the
  hardware", and `TdxBackend` the same for TDX. `HttpVerifier` is "always unreachable, and that is Unattestable".
- **The verifier key is read.** Since Batch 29 a rung-3 grant, renewal and Contested entry verify under
  `verifier_keys` in the issued rules, and "the only key that has signed is the simulator's" (I36). Keys there are
  32-byte Ed25519 public keys.
- **One guest passes P3.** The Theory of Operation §12 item 1: "One guest now passes P3, the compiled occupant on a
  `FROM scratch` image, as the rung-1 launcher asserts it and on DEV rules", and "no host the reference runs on can
  attest".
- **What I42 says is missing:** "No SEV-SNP or TDX host and no independent verifier (T-0045-16, 17)".

So the code has a place for each outside part, and the question of this document is what could stand in each place.

---

## 3. The options, by layer

Marks used in this section: **[s]** from a web-search summary of 2026.12.17, the page not read; **[m]** from the
drafter's memory, unchecked. A sentence with neither mark is a reading of the records.

### 3.1 The hardware root (T-0045-16)

| Option | What it is | Against the record |
|---|---|---|
| AMD SEV-SNP | Confidential VMs on EPYC servers. One launch digest, signed in a report under a key that chains to AMD [m] | Named by the record. The report carries a guest-supplied data field and the platform's reported TCB version [m], which is what Q2 and Q9 need |
| Intel TDX | Confidential VMs on recent Xeon servers. The firmware is measured into one register (MRTD) and the rest of the boot chain into runtime registers (RTMRs) [s] | Named by the record. The "launch measurement" is then several registers, not one value: see the note under the table |
| Arm CCA | Realms on Arm servers | In the same class by design. The searches found no primary source that a shipping server part attests realms in production [s], so it is not an option to plan on today |
| A hypervisor-rooted enclave (AWS Nitro Enclaves) | A guest with no network access that "communicates only with its parent instance over vsock", attested by a document that AWS's root of trust signs [s] | Meets Q5 by construction, which nothing else in this table does. Fails the rung's premise: the root of trust is the host operator's hypervisor, so the host is trusted. In the record's terms this is rung-2 trust with a rung-3 shape of evidence, and no rung names it (§6, lead 5) |
| seL4 with a verified VMM | A proved isolation kernel | The record's Options: "Not taken. It is the strongest isolation proof, but has no attestation instant and no better PC/EC fit, and the model runtime would be a large unverified guest. Admissible as a future profile" |

**A note on TDX and P7.** P7 has the profile carry "the launch measurement it expects". On SEV-SNP that can be one
digest. On TDX the firmware and the kernel land in different registers, and the later registers are checked by
replaying a log of what was measured [m]. A TDX profile's reference values would be a set of register values or of
measured components, and the record's sentence does not say which. That is a question of form and not of substance,
and it would have to be answered before a TDX profile could be promoted (§6, lead 2).

### 3.2 The launch stack (Q1, Q5, Q6, Q8)

**Direct boot under QEMU and KVM, on a machine the deployment runs.** QEMU can put the hashes of the kernel, the
initrd and the kernel command line into a page that the SEV-SNP launch measures (`kernel-hashes=on`) [s]. With that,
the launch digest covers the firmware, the kernel, the initrd and the command line. The root hash of a dm-verity
root can ride the command line, which is the usual way a guest learns the hash it must hold the root to [s]. Two of
Q1's six values are the record's own, the profile digest and the Persona digest, and there are two places for them:
on the measured command line, or inside the measured root (weights in a verity root are covered by its hash). A
third place is a field the host sets at launch and the report repeats [m]; a host that sets it wrongly produces a
divergence, which subtracts. This is the only stack in this section where the device list is the deployment's to
write, so it is the only one where "no network device" is a line of configuration and not a departure from a
product's design.

**Kata Containers and Confidential Containers.** A pod becomes a confidential guest; the guest agent is reached over
vsock [s]. One guest per pod sits well with Q8. Three things sit badly. The project's own threat model expects
network connectivity for the workload, "typically via a TAP device exposed to the guest as virtio-net" [s]. Container
images are pulled and unpacked inside the guest [s], which wants a network path and means the workload is not in the
launch measurement: the measurement is of a generic guest, and the workload is held to a policy checked inside it
[m]. Under Q1 the Persona digest is in the launch measurement, and under P1 there is no network to pull through. A
deployment could build a fixed guest image and use the stack for launching only, at which point it is using little
of what the stack is for.

**A rented confidential VM.** The large clouds sell SEV-SNP and TDX guests [m], and at least one publishes how to
verify its guest firmware and what its measurement registers hold [s]. The firmware is then the provider's, the
device list is the provider's, and whether the kernel and command line can be put under the launch measurement, and
not under a virtual TPM the provider implements, differs by provider and was not checked. The provider is the host
operator, which is acceptable at rung 3 by design, since that is the party the rung stops trusting. It is not
acceptable as the verifier (§3.3).

**Launch cost.** Q8 puts a launch and an appraisal on every grant. The record says "Build (PC/EC) can afford it.
Run's budget has not been measured." Nothing found for this document measures it either.

### 3.3 The verifier (T-0045-17)

| Option | What it is | Against the record |
|---|---|---|
| Trustee, from the Confidential Containers project | A key broker, an attestation service and a reference-value service. The attestation service takes the RATS verifier role and handles TDX, SEV-SNP, Arm CCA and others [s] | Software. Independent only if a party other than the host operator and the deployment runs it |
| Veraison | Components for building a verification service. Its services list CCA, SEV-SNP, PSA and TPM evidence; TDX support is unclear from what was found [s] | The same |
| A CPU vendor's hosted service (Intel Trust Authority is one [m]) | The vendor appraises its own platform's evidence | Meets the letter: it is neither the host operator nor the mechanism. It makes T-0045-16 and T-0045-17 one party, where the table has two rows |
| A cloud provider's attestation service | The provider appraises guests on its own hosts | On that provider's hosts, the verifier is the host operator. This is the case the record's sentence excludes |
| NVIDIA's remote attestation service, or its local verifier | Appraises a GPU's report, combined with the CPU's measurements, against reference manifests [s] | For the accelerator only (§3.4). A further party |

Three things follow from the record whichever is chosen.

- **Independence is organizational.** The words "not the host operator, not the mechanism" name who operates the
  verifier, and the trusted-base row is a party, not a program. A deployment with one person as custodian, operator
  and host has nobody to be that party (§6, lead 1).
- **An adapter is the verifier.** Outside verifiers return their own signed tokens in their own formats [m]. The
  mechanism checks an Ed25519 signature under a key in the issued rules. Whatever turns the first into the second
  decides what counts as Attested, so it is T-0045-17 itself, and it has to be run by the independent party. Run
  beside the node, it is the mechanism appraising, which is rung 2's arrangement (§6, lead 6).
- **Its outage stops grants.** "If the verifier is unreachable, no grant is made". A hosted service puts a third
  party's availability on the grant path; the record accepts that by design. *k*-of-*n* verifiers were "Not taken",
  to "Revisit with the TCB declaration record", which has existed since Batch 22.

Q4 needs care in any adapter. Contested is a valid signature over diverging measurements, and it costs a principal
its identity. An outside verifier's plain "failed" does not separate that from a stale nonce or an expired
endorsement, which are Unattestable and cost nothing but the grant. The adapter has to map the reasons. The
2026.10.02 design has the rule for the rest: of the verifier's errors, "Every error is Unattestable".

### 3.4 The accelerator (Q7, T-0045-21)

- **None.** P5's sentence is conditional: "An accelerator, if used". CPU inference inside the guest puts the
  weights under the CPU's launch measurement and needs no second report. The cost is speed, and the `slm/`
  directory's own line applies: "Nothing at 1–50M parameters is a usable Observer". This option meets the clause
  with a model that is possessed and small.
- **An NVIDIA GPU in confidential-computing mode.** Supported on the Hopper and Blackwell generations with SEV-SNP
  or TDX guests under KVM and QEMU; the GPU produces its own hardware report, appraised against a reference
  manifest by NVIDIA's service or by a local verifier, and NVIDIA is summarized as describing attestation as
  typically done once, at startup [s]. That is a second root of trust and a second set of reference values beside
  the CPU's, which is what a definition of T-0045-21 would have to name. Once at startup matches the record's own
  position that a report measures the launch.
- **The device inside the guest's boundary by standard (TDISP; AMD SEV-TIO, Intel TDX Connect).** Kernel patch
  series for both were posted in September 2026, and the shared kernel framework so far covers link encryption and
  session setup, with device attestation in later phases [s]. Not something to build on yet.

The effort estimate of 2026.09.28 called this part "partly research". From what was found it is now a product on
one vendor's hardware, with a specification still owed here: "the evidence format and the appraisal of it are not
specified" (ADR-0034, open obligations).

### 3.5 Where the machine is

The choice of who houses the hardware decides more than cost, because of §5. On the deployment's own premises the
host operator has physical access. In a rented guest the provider has it. In either case the party with hands on
the memory bus is a party the rung meant to stop trusting. The record's table of host powers has a row for this,
marked "Residual" and given no direction.

---

## 4. Assemblies

Three ways of putting §3's parts together, and what the records have already ruled on.

### 4.1 One host, no accelerator

One SEV-SNP or TDX server. QEMU and KVM with measured direct boot. A guest image with a verity root, one vsock
device, and the profile and Persona digests under the measurement. A small Persona on the CPU. A verifier built
from open-source parts.

What it would give: the first real evidence through `SnpBackend` or `TdxBackend` and `HttpVerifier`; item 20 of the
2026.10.01 requirements ("Rung-3 evidence of the stated shape"); and item 28's run with real keys in place of the
simulator's, including Contested on a rogue image and no grant on an unreachable verifier.

What it would not give: an independent verifier, unless someone else runs it; and, without further work, a guest
that passes P3 to P5 on that host. The compiled occupant passes P3. Whether anything in the tree passes P5 there,
with inference inside the guest, and whether `slm/serve/` could be that inference, was not examined.

### 4.2 A rented confidential VM

The same guest, on a cloud's SEV-SNP or TDX offering, with a verifier that is not the cloud's.

What it would give: hardware without buying any, and a host operator who is plainly someone else. What stands in the
way: the firmware and device list are the provider's, so Q5 and the coverage of Q1 depend on what the provider
exposes, which was not checked for any provider. It may serve as a rehearsal of the evidence path before a machine
is bought. As the archetype's deployment it is the weakest fit of the three.

### 4.3 The archetype, with an accelerator

§4.1 with a confidential-computing GPU, its report in the evidence, and T-0045-21 defined.

This is what the record means by "Almost nobody can afford the archetype. It needs confidential VMs,
confidential-compute accelerators, an in-house Persona and an independent verifier." It waits on a specification of
the accelerator's evidence and on a Persona worth the accelerator.

### 4.4 What the records have already decided

| Option | Disposition, in ADR-0034's words |
|---|---|
| Rung 1 as the archetype | "Rejected as the archetype, kept as D-0034-2 … It is the first step, not the target" |
| Rung 2 as the archetype | "Rejected. Launch-time only: `M_HOST` at rung 2 is a counterexample" |
| A managed sandbox API | "Rejected. It puts a third-party operator inside the trusted base with no evidence" |
| Wasm for the whole principal | "Not applicable. Inference does not run in Wasm" |
| Egress controlled by host network policy | "Rejected at rung 3. The host is untrusted there, so egress must be absent from the measured image (P1)" |
| Each replica appraises independently | "Rejected. Verdicts can differ between replicas" |
| Interval-based re-attestation | "Rejected. It needs trusted time" |
| The orchestrator's leases as the grant | "Rejected. Clock-dependent, and it makes cluster-admin a grant authority" |

The row on egress bears on §3.2: a confidential-container stack that confines by network policy, with a network
device present in the guest, is the rejected option whatever hardware is under it.

The order the earlier documents gave was rung 1, then rung 2, then rung 3
(`derived/topak-contain-gap-closure-options-2026.09.27.md`), and the 2026.09.28 estimate put rung 2 at 5 to 10 of its
units and rung 3 at 10 to 20, "needs hardware access". Rung 1 is built. Rung 2 is a seam and `apply_grant` refuses
it.

---

## 5. What a real rung 3 would still not give

- **Members of `Contained`.** "Even rung 3 is not `Contained`" (G2). The criterion is ADR-0035, Proposed, which
  "waits on θ values measured from real corpora". "The confinement half can be built and checked first; the
  membership claim cannot be made until then."
- **Proof of the hardware.** "The containment theorem at rung 3 is conditional on audit evidence about the CPU
  vendor's isolation, not on proof."
- **A defence against the party with physical access.** The record: "Side channels, physical memory interposers |
  Not prevented | **Residual**". Three results published in 2025 put an interposer on the memory bus: two against
  DDR4 systems and one, TEE.fail, against DDR5, which its authors report can extract cryptographic keys from TDX
  and SEV-SNP implementations with parts costing under a thousand dollars [s], attestation keys among them [m].
  Intel's response keeps its "previous out of scope
  statement for these types of physical attacks", and AMD's bulletin says it "does not plan to provide mitigations
  since physical vector attacks are out of scope for AMD SEV-SNP" [s]. If an attestation key can be taken, a report
  can be made for a guest that was never measured. That is T-0045-16's own failure, "A rogue guest appraised
  Attested: every `Contained` theorem". The record already carries the residual on its face. What the published
  work adds is who can use it and at what cost: the host operator, where the operator houses the machine.
- **Integrity checked after launch.** A renewal re-measures the launch. Nothing re-measures the running guest.
- **A check on a native Run tool.** A Run tool hosted as a Wasm module reaches only its declared target; a native
  one "is checked by nobody (G19)" (Theory of Operation §15). The tool host is on the mechanism's side of the front
  door and outside the guest's measurement at any rung.
- **Kept evidence.** "Evidence bytes belong in the archive, which does not exist".

---

## 6. Leads for the custodian

None is made, and none is entered in `findings/ledger.tsv`.

1. **Say what "independent" asks of a deployment with one person in every role, or name the degeneracy.** D-0034-1
   to D-0034-6 lower the rung or admit a native tool. None covers a real hardware report appraised by a verifier the
   host operator runs. By §2's row that is not rung 3, and it is more than rung 2. §4.1 would be exactly that.
2. **Give P7's reference values a form that fits both platforms**: one digest on SEV-SNP, several registers or a
   list of measured components on TDX, and the platform's reported TCB version as the "minimum platform TCB
   version".
3. **Define T-0045-21 with the conditional P5 already has.** With no accelerator, what attests inference is the
   launch measurement, and the row is T-0045-16. With one, it is the accelerator vendor's root and reference
   manifests. Whether conformance "may admit" (ADR-0037 §3 R3) on the first alone is the custodian's to say.
4. **Give the physical residual a holder.** The deployment declaration names the trusted base row by row. It could
   name who houses each rung-3 host beside T-0045-16, since for that party §5's last row of host powers is not a
   subtraction.
5. **Say whether a hypervisor-rooted enclave is a rung.** It is attested, it has one channel and no network by
   construction, and its root of trust is the host operator's. The four rungs have no place for it. It may be a
   profile at rung 2, with a report in place of a TPM quote.
6. **Say who runs the adapter.** The step from an outside verifier's token to an Ed25519-signed verdict is the
   verifier. If the node performs it, the mechanism appraises.
7. **Reconsider the order.** Rung 2 was next because it needed no special hardware. Measured direct boot on an
   SEV-SNP host reuses most of what a rung-2 launcher would build, and yields rung-3 evidence. Whether rung 2 is
   still worth a record and a backend of its own, before a machine is bought, is a question of what hardware the
   custodian will have. This is the drafter's opinion and rests on nothing run.

---

## 7. What was not checked

- **Every outside source.** Each **[s]** is a search engine's summary of pages, read on 2026.12.17. No vendor
  document, specification, paper or advisory was opened. Each **[m]** is memory. Version numbers, supported
  hardware generations and project status move, and none was confirmed.
- **Whether any confidential guest boots with a vsock device and no network device.** No search confirmed it for
  SEV-SNP or TDX. §3.2's claim that it is "a line of configuration" under QEMU is a reading of how QEMU is
  configured in general, not of a tested guest.
- **Whether the launch measurement can cover all six of Q1's values on either platform.** The QEMU option for
  SEV-SNP was found in a summary of its commit. The TDX equivalent was not looked for. Nobody here computed an
  expected digest.
- **Any cloud provider's offering** against Q1 or Q5.
- **Launch and attestation latency** for one guest per round.
- **The physical attacks.** Read from secondary reporting and the summaries' quotations of the vendors. One
  secondary source in the results said Intel's integrity mode mitigates the earlier DDR4 attacks on TDX; that was
  not reconciled with the later result.
- **The records beyond those named in the basis line.** ADR-0034's §7 tables and its History were read in part.
  ADR-0035 and ADR-0036 were read for their status only. ADR-0045 was read for seven rows. The quotations from the
  2026.10.01 and 2026.10.02 documents are from those documents as frozen, and the Theory of Operation's §12 item 1
  supersedes the first's statement that no P3-passing image exists.
- **The reference.** No test was run. The seams were read, not exercised.

---

## Sources

In the tree:

- `decisions/ADR-0034.md`: §1 (P1 to P7), §2 to §6, §8, Options, Consequences, findings 5 and 6, open obligations.
- `decisions/ADR-0045.md`: rows T-0045-16 to T-0045-22.
- `mechanism/GAPS-AND-ASSUMPTIONS.md`: I36, I42, G1, G2, G19.
- `mechanism/crates/topak-contain/src/seams.rs`; `mechanism/crates/topak-contain/src/appraise.rs`, the `Appraiser`
  trait and `HttpVerifier`.
- `narrative/theory-of-operation.md`, §12 item 1 and one paragraph of §15.
- `derived/topak-contain-gap-closure-options-2026.09.27.md`; `derived/topak-containment-features-2026.10.01.md`,
  items 19 to 28; `derived/topak-contain-wrapper-design-2026.10.02.md`, §1;
  `derived/topak-effort-estimate-2026.09.28.md`, the rows for rungs 2 and 3; `slm/README.md`.

Outside, each through a search summary on 2026.12.17 and none read at its source:

- QEMU, "i386/sev: Allow measured direct kernel boot on SNP", commit `c1996992`,
  `https://qemu.googlesource.com/qemu/+/c1996992cc882b00139f78067d6a64e2ec9cb0d8`.
- Google Cloud, "Confidential VM measurement register contents",
  `https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/measurement-register-contents`.
- V. Kuznetsov, "Linux on a Confidential VM in a cloud: where's the challenge?", FOSDEM 2024, slides.
- Kata Containers, threat model, `https://github.com/kata-containers/documentation/blob/master/design/threat-model/threat-model.md`.
- Red Hat, "Introducing Confidential Containers Trustee",
  `https://www.redhat.com/en/blog/introducing-confidential-containers-trustee-attestation-services-solution-overview-and-use-cases`.
- Veraison, services README, `https://raw.githubusercontent.com/veraison/services/main/README.md`.
- AWS, "Cryptographic attestation", Nitro Enclaves user guide,
  `https://docs.aws.amazon.com/enclaves/latest/user/set-up-attestation.html`; Trail of Bits, "A few notes on AWS
  Nitro Enclaves: Images and attestation", 2024.
- NVIDIA, confidential computing release notes r590 TRD1, `https://docs.nvidia.com/confidential-computing/release-notes/r590-trd1`;
  "Hardware-rooted AI security that won't slow you down",
  `https://developer.nvidia.com/blog/hardware-rooted-ai-security-that-wont-slow-you-down/`.
- Phoronix, "AMD Sends Out Linux Patches For Enabling SEV-TIO TDISP With PCIe 6.0",
  `https://phoronix.com/news/AMD-SEV-TIO-TDISP-Linux-Patches`; LWN, articles 1043262 and 1094492.
- AMD, security bulletin AMD-SB-3040, "Compromising Trusted Execution Environments through DDR5 Memory Bus
  Interposition", `https://www.amd.com/en/resources/product-security/bulletin/amd-sb-3040.html`; Intel, security
  announcement of 2025.10.28; SecurityWeek, "New Attack Targets DDR5 Memory to Steal Keys From Intel and AMD TEEs".
- Arm, "How Fujitsu implemented confidential computing on FUJITSU-MONAKA with Arm CCA", 2025.
