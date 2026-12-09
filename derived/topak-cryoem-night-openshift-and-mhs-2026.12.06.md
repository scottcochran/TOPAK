# The cryoem-night deployment on OpenShift, and what the Model Hardware Standard changes: a driver layer the configuration lacks, and a direct path the governor has to close

> What would a deployment of this look like on an OpenShift platform?

> How does the Model Hardware Standard(MHS) influence this integration?:
> https://www.anthropic.com/news/model-hardware-standard-research-preview

> write this up as a derived document

(The custodian's prompts of 2026.12.06, the third after both answers had been given in the session.)

**2026.12.06** · derived · an answer, not a record · prepared by Claude at the custodian's request · basis: the tree
at `1719cfc` (branch `claude/sweet-curie-r9mjn0`), with `derived/hhmi-cryoem-night-2026.12.06/` and
`derived/hhmi-cryoem-night-simulation-2026.12.06/`, `mechanism/docker-compose.yml`, one row of ADR-0034 (Accepted),
and ADR-0060, ADR-0066, ADR-0067 and ADR-0068 (all Proposed) as the cryoem-night configuration reads them · one web
page, the announcement at the address above, published 2026.08.27, **read through a fetching agent's summary and
not in full**; the specification itself was not read, and is not public · nothing was installed, deployed or run for
this document · no manifest, Helm chart or operator for TOPAK exists in the tree

Nothing here is ratified, and this document proposes no decision text. The cryoem-night configuration is
illustrative and rests on Proposed records. The institute in it is invented. §7 says what was not checked.

---

## 0. Verdict

1. **The two commanded planes fit OpenShift well. The autonomous plane fits only in part.** The root and the intent
   boundary are replicated services with Kafka, a policy sidecar and object storage, which is what the platform is
   for. The instrument plane is seven governors that must each sit between a stack and an actuator, keep working
   with the control cluster unreachable, and never be moved. §2, §3.
2. **OpenShift should carry packaging and lifecycle, and stay out of the admission path.** Its leases are not
   TOPAK's leases (ADR-0034 rejects them as the grant), and cluster-admin becomes a trust root the records do not
   name. A deployment has to declare it. §3.
3. **MHS supplies the layer the configuration leaves abstract**: the driver between a governor's tool host and the
   instrument, and the source of the facts the governor lifts. §5.
4. **MHS also gives an agent a direct path to a device, and the configuration assumes there is none.** If a stack
   can reach an MHS driver, assumption A-0068-1 is void for that body. The driver has to be reachable from the
   governor only. §6.
5. **The two are complements.** The announcement describes how a model operates hardware and says little yet about
   who may. TOPAK is the reverse. Neither replaces the other. §6.

## 1. What is being deployed

`derived/hhmi-cryoem-night-2026.12.06/README.md` describes it. In short:

| Plane | Kind | Replicas | Bundle chain | What it is |
|---|---|---|---|---|
| `root` | commanded | 5, Paxos | standing | Institute IT. Issues the release roster |
| `ib1` | commanded | 3, Paxos, declared unexposed | standing, command | The facility's control cluster. Staff DAG, operators, grant seats, the release seat |
| `ap1` | autonomous | 7, signed PBFT | standing, command, instrument, campaign | One governor on each of two microscopes, four processing nodes and an archive node. The mesh |

Each body of `ap1` is a trusted governor and a stack assumed hostile. Three effects are irreversible and held by a
person at `ib1`: ejecting a grid, deleting raw frames, releasing a dataset outside.

What exists today is the reference's replica, the bundle engine, the linked Cedar floor and the workflow `Run`, with
a `docker-compose.yml` that starts Kafka and an OPA server. The governor, the charter tree, the watermark and the
release seat are unbuilt. Everything below is a sketch of where they would go.

## 2. What goes where

| Part | OpenShift shape | Note |
|---|---|---|
| `root` replicas | A StatefulSet of 5 on a hub cluster across two sites, local persistent volumes, anti-affinity | A replica's log is its identity. It is not rescheduled onto fresh storage |
| `root` and `ib1` log transport | Kafka by operator (AMQ Streams) | As `docker-compose.yml` does with one broker |
| `ib1` replicas | A StatefulSet of 3, on its own cluster or a hard-isolated set of namespaces | The configuration puts `ib1` at a different site from the root |
| Bundle engine at `root` and `ib1` | An OPA container in each replica's pod, at `127.0.0.1` | The configuration already assumes a loopback sidecar with an in-process Wasm fallback |
| Archive | Object storage (ODF or any S3-compatible store) | Retention is the deployment's |
| Staff agent cells | One Deployment per cell and one per Observer | §4 |
| Literature proxy | A Deployment with the only egress rule in the namespace | The one outward path |
| Promotion gate | A Job or a pipeline task that runs `opa test` and records the result | It refuses nothing. The grant seats vote |
| Staff console | A web application behind a Route, with two OIDC providers | `actor: person` is what a provider asserts |
| Bundles | OCI artifacts referenced by digest | The charters pin the same digests |
| `ap1` governors | Not one cluster | §3 |

## 3. The autonomous plane does not map onto a cluster

Five things in the configuration and its records stand against running `ap1` as ordinary workloads.

- **The governor must be the only path to the actuator.** That is A-0068-1 in ADR-0068, and the record says that
  without it "every property here is void". A governor pod and a stack pod on one node are separated by the
  platform. Whoever holds cluster-admin can replace the governor's image or mount the device into the stack's pod.
  The platform's control plane becomes a trust root.
- **A microscope is not a node.** It is a vendor's computer. The governor there is a separate controller in front of
  it.
- **`ap1` runs with the control cluster unreachable.** The simulated run cut the link for 200 minutes. A pod keeps
  running when its node loses the API server, which suits that case. Rescheduling does not: a governor's identity is
  a key in hardware on its body, and it must never be started elsewhere.
- **No Kafka and no cluster network below the intent boundary.** The configuration reads ADR-0060 §3 that way. The
  governors exchange PBFT messages, ticks and peer topics over the instrument VLAN. On a cluster node that is a
  secondary network, not the pod network.
- **Kubernetes leases are not TOPAK leases.** ADR-0034's alternatives table reads: "The orchestrator's leases
  (Kubernetes, etcd) as the grant: Rejected. Clock-dependent, and it makes cluster-admin a grant authority".

**A workable arrangement.** On each processing node and the archive node, single-node OpenShift or MicroShift, with
the governor as a pinned static pod and the stack in a sandboxed container beside it. On each microscope, a small
dedicated controller that holds the governor. `root` and `ib1` on ordinary clusters managed from a hub. `ap1` has no
policy sidecar: the configuration reads ADR-0067 §2 as in-process Wasm only.

**What that costs.** Cluster-admin on each edge node is a trust root, and the deployment's overlay declaration
should list it beside the instrument gateway. The simulation's finding 4, that each Observer runs on another body's
host and one loss becomes two, is unchanged by the platform.

## 4. Confining the agents

The platform adds a second fence around what the bundles already refuse.

- A staff cell's pod has no service-account token, runs under the restricted security context, and sits behind a
  default-deny network policy.
- Only the literature cell may open a connection outward, and only to the proxy. An egress firewall holds that even
  if a bundle is wrong. It does not close the simulation's finding 5: a query is still a channel.
- A processing node's stack is a GPU workload assumed hostile. A sandboxed runtime is the reasonable choice. Its
  only network peer is its own governor.

## 5. What the Model Hardware Standard is, as announced

From the announcement, through a summary of it:

- It is "a shared specification for AI agents to safely operate physical devices", begun as a collaboration between
  Anthropic and HHMI Janelia Research Campus. It is an early version shared with partners, and is not yet open
  source.
- It specifies a standard driver with read and write primitives, and a standard format by which devices are
  discovered.
- A driver produces a reference file for its device: general characteristics, what it can measure, what can be
  adjusted, and the safety limits the driver enforces. The file can be generated from a description in natural
  language, given directly or through an agent that interviews the user.
- An agent reaches a driver by the Model Context Protocol, by command line, or by code files. The standard is
  described as model-agnostic.
- For long-running or fast work, an agent can chain driver commands into a code file, and the devices then run it
  without the agent reasoning at each step.
- It works with any device that has a programmable interface, and not yet with one that lacks it. Microscopes are
  among the named device types. Janelia's case is a microscopy rig on which seven vendor programs were unified.
- The announcement describes no permission, authorization or access-control model, and no trust boundaries. It says
  safety evaluations and a physical safety roadmap are in progress, and that physical and spatial reasoning "still
  require expert oversight".

## 6. What MHS changes

### 6.1 Where it helps

| In the configuration | With MHS |
|---|---|
| An allowlist entry such as `scope.acquire` or `scope.load_grid` is a name with a placeholder digest | Each entry is a short, fixed sequence of driver writes. The vendor's interface is behind the driver |
| An "instrument gateway" supplies drift, nitrogen level, the loaded slot and scratch space | Driver reads supply them |
| The instrument bundle's limits (dose, exposure count, slot range) are typed by hand | The reference file states the device's ranges. Its digest can be pinned in the tally with the other artifacts |
| The bundles are the only limit | The driver's own enforced limits sit below the governor and hold when a policy is wrong |

The first row is the largest. Putting a governor in front of a microscope means speaking to the vendor's software,
and that is the work the announcement says MHS shortens.

### 6.2 Where it conflicts

- **A direct path.** MHS lets an agent harness reach a driver. The configuration requires that a stack reach nothing
  but its governor. The driver's endpoint must accept connections from the governor's partition alone, and a stack's
  request arrives as a proposal the governor admits or refuses. In the arrangement of §3 that is one network rule a
  body: only the governor opens a connection to an MHS endpoint.
- **Scripts.** A stack that writes a code file of driver commands and runs it has authored an actuator the policy
  never saw. Under the configuration, such a file would have to be a promoted allowlist entry: pinned by digest,
  with a declared extent, voted in the tally. The long-running benefit is kept. Writing one at run time is not.
- **Discovery.** A hostile stack should not be able to find and address another lab's instrument. The mesh already
  fixes which body holds which entries. Discovery belongs at bring-up, with what it found pinned.
- **The reference file's origin.** It may be written with an agent's help from a person's description. It is
  evidence for the voters. It is not a limit until people have voted it.
- **Reversibility.** As announced, a write is a write: ejecting a grid and setting a temperature are the same kind of
  command. Which effects are irreversible, who holds them, and the governor's check of a person's act (ADR-0066)
  remain the deployment's to declare and the mechanism's to enforce.

### 6.3 On the platform

The microscope's controller in §3 becomes one small machine holding the governor and the MHS driver host, in front
of the vendor's computer. On a processing node the driver runs in the governor's pod, not the stack's.

## 7. What was not checked

- **The MHS specification.** Only the announcement was read, and that through a fetching agent's summary. Every
  statement in §5 and §6 about what MHS does or lacks is about the announcement. The specification may contain an
  authorization model the announcement does not mention.
- **Whether an MHS driver exists for any cryo-EM microscope.** The announcement names microscopes and one Janelia
  rig. It does not name a cryo-EM vendor.
- **Any OpenShift behaviour.** No cluster was used. Statements about static pods, sandboxed containers, secondary
  networks and egress firewalls are from general knowledge of the platform, not from a test or its documentation.
- **The records.** ADR-0060 §3, ADR-0066 and ADR-0067 §2 are cited as the cryoem-night and recon-fleet-7
  configurations read them. They were not re-read whole for this document. The ADR-0034 row and the A-0068-1 row
  were read directly.
- **How any real facility works.** None was consulted.

## Sources

- `derived/hhmi-cryoem-night-2026.12.06/`, especially `README.md`, `5-deployment/deployment.yaml` and
  `5-deployment/overlay.declaration.yaml`.
- `derived/hhmi-cryoem-night-simulation-2026.12.06/README.md`, findings 4 and 5.
- `mechanism/docker-compose.yml`.
- `decisions/ADR-0034.md`, the alternatives table. `decisions/ADR-0068.md`, the row for A-0068-1.
- Anthropic, "Previewing the Model Hardware Standard", 2026.08.27,
  `https://www.anthropic.com/news/model-hardware-standard-research-preview`, fetched 2026.12.06.
