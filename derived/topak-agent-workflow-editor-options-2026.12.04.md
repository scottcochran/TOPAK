# An open-source editor for TOPAK workflows: nothing fits off the shelf, and what a canvas library would have to carry

> is there an open source? gooey for designing agent workflows with dag and mesh that would support topak control
> plane and mesh?

> write this as a derived doc.

(The custodian's prompts of 2026.12.04, the second after the answer had been given in the session.)

**2026.12.04** · derived · an answer, not a record · prepared by Claude at the custodian's request · basis: the tree
at `48e233e` (`main` after pull request #144), with `mechanism/crates/topak-core/src/workflow.rs`,
`mechanism/crates/topak-node/src/ops.rs`, `mechanism/README.md`, `narrative/glossary.md`, ADR-0054, ADR-0055,
ADR-0059 and ADR-0060 (all Proposed), and `derived/recon-fleet-7-2026.11.10/` · two web searches on 2026.12.04,
**read as search summaries and not in full** · one command was run, in §5 · no editor, library or platform named
here was installed or run

Nothing here is ratified, and this document proposes no decision text. ADR-0082 and ADR-0083, drafted the same day,
are where the decisions are proposed. §7 says what was not checked.

---

## 0. Verdict

1. **No open-source agent-workflow builder supports a TOPAK workflow as it stands.** Each one found is the front end
   of its own runtime, and its graph is that runtime's graph. A TOPAK workflow is a promoted artifact with a closed
   schema that those graphs cannot hold. §2, §3.
2. **Using one would mean discarding its engine and keeping its canvas**, and the canvas is the part that comes as a
   library anyway. §3.
3. **The realistic route is a small editor on a graph-canvas library**, with the reference's own loader as the
   validator. React Flow is the default choice on licence, fit and the number of agent builders already built on it.
   §4.
4. **The workflow half has a real target today and the plane half does not.** The reference parses and checks
   `workflow.json`. Nothing in the tree loads a charter or a plane file: ADR-0059 to ADR-0068 are Proposed and
   unbuilt, and the only files of that shape are a derived illustration. §5, §6.

---

## 1. What "supports TOPAK's control plane and mesh" is taken to mean

An editor in which a person can draw a workflow of kind `dag` or `mesh`, see the planes it is promoted at and runs
at, and get out the file the mechanism loads, with the mechanism's own load checks run on it before anyone votes.

It is not taken to mean an editor that runs the workflow, grants anything, or stands in for a promotion. "**Its
promotion is the grant**" (`narrative/glossary.md`, the Workflow entry), so whatever draws the graph draws a draft.

## 2. What a TOPAK workflow carries

Read from `mechanism/crates/topak-core/src/workflow.rs`, whose structs are `deny_unknown_fields`, and from ADR-0054
§1 and ADR-0055 §1 and §2.

| Part | What it holds | Why a generic builder's graph cannot hold it |
|---|---|---|
| **Node** | A seating: `seat`, `principal`, `persona`, `bundle`, `confinement` (a digest and a rung), `alphabet`, `ttl_ms`, `lineage`, `task` (a digest) and `task_label`; then `outcomes` (a closed enum), `outward` and `join` (`any` or `all`) | A builder's node is a prompt, a model and a tool list. It has no digest pins, no seat and no closed outcome set |
| **Edge** | `from`, `to`, `kind` (`computed` or `chosen`), a `guard` over lifted attributes, and `delivery` (`clear` or `handle`) | A builder's edge is a wire that carries data or control. It has no guard the mechanism evaluates and no delivery mode |
| **Orchestrator** | A seating, present if and only if the graph has a chosen edge | A builder's router or supervisor is a model that decides what runs next. TOPAK's orchestrator "may only narrow" (glossary; ADR-0054 §3) |
| **Budget** | For a mesh: `n`, the most leases the promotion may ever issue, and an optional bound per node | A builder's loop is unbounded or carries an iteration cap on one loop |
| **Kind** | `dag`, acyclic and refused at load if it has a cycle, or `mesh`, refused at load without a budget | A builder allows or forbids cycles as a whole |

The command-chain overlay adds more that the reference does not parse: a node's `lease` (a count and a `ttl` in
ticks) and `observer` placement, and the mesh's `topics` (ADR-0062, ADR-0065; the fields are those of
`derived/recon-fleet-7-2026.11.10/2-workflows/recon-sectors.mesh.json`).

The load checks an editor would want to run are already written. `Definition::check` reports, among others: a cycle
in a `dag`; a mesh with no budget or a budget of zero; an `all` join in a mesh, which the reference does not build;
a chosen edge with no orchestrator, and the reverse; a seat that is undeclared, of the wrong kind or not a Run seat;
an alphabet outside the seat's kind; a guard that reads a node that does not dominate its source; and a clear edge
that joins one lineage on both ends.

## 3. Why the existing agent builders do not fit

**Each is tied to its own runtime.** The well-known open-source builders are Langflow, Flowise, Dify, n8n and
AutoGen Studio. **None of the five was read or run for this document**, and what is said of them is the drafter's
general knowledge of the category. The first search returned smaller projects instead, each described by its own
page as a canvas over a runtime of its own:

| Project | As its page describes it (search summary) |
|---|---|
| EpicStaff | A visual workflow builder with a Django backend for multi-agent orchestration, on the f-flow canvas library |
| FlowWeaver | A React Flow canvas for agno-style workflows, with node kinds agent, ask, branch, flow, loop and tool |
| OpenFlow | A visual builder for multi-agent workflows on the opencode engine, launched 2026.08.18 |
| Agentic Signal | A React Flow builder for local-model workflows, under AGPL v3 |
| CrewForm | A React Flow and dagre canvas for agent teams |
| Open Agent Builder, open-agentkit-builder | A Firecrawl-based builder under MIT, and a Next.js clone of another vendor's builder whose execution engine is not built |

**Three mismatches are structural and would not be closed by a plug-in:**

- **Who decides what runs next.** In these tools a model's output steers the next step. ADR-0054's Context sorts
  orchestration methods by that test and keeps only those in which "a component that is not a model decides what
  runs next".
- **Where authority comes from.** In these tools pressing run executes the graph with the builder's credentials. In
  TOPAK the graph is voted on, and "the mechanism grants each node's lease when the node is reached" (glossary).
- **What a loop is.** A mesh is bounded by a voted budget, and "running out fails the workflow" (glossary). An
  iteration cap in a builder is a setting on a node.

So adopting one would mean keeping its canvas and its file handling and replacing its node model, its edge model,
its validation and its run button. The canvas is a library in every case found.

## 4. The canvas libraries

| Library | Licence | Fit |
|---|---|---|
| **React Flow** (`@xyflow/react`, version 12 line) | MIT, by its repository and its npm listing (search summary) | The default. Custom node and edge types map onto `nodes{}` and `edges{}`. Three of the projects in §3 are built on it. Layout is separate: elkjs or dagre |
| Svelte Flow | MIT, same repository | The same library for Svelte. No reason to prefer it unless the rest of the tool is Svelte |
| Rete.js | MIT *(not re-checked)* | Brings its own dataflow engine, which is the part not wanted |
| JointJS, open-source core | MPL-2.0 *(not re-checked)* | Stronger for formal diagram notations, and heavier |
| Cytoscape.js | MIT *(not re-checked)* | Good for viewing a large mesh or a plane tree, weaker for editing |

ADR-0073 (Proposed) already chooses React with Material UI for the documentation reader, so a React canvas adds no
second front-end stack to the tree.

## 5. How an editor would plug into TOPAK

- **The file is the interface.** Import and export exactly `workflow.json` as `Definition::parse` reads it. A
  workflow "is the JSON text of a single-file workspace" (`mechanism/GAPS-AND-ASSUMPTIONS.md`, I49), and its artifact
  digest is computed over that one file.
- **The reference validates.** `Definition::check` needs the definition and a lookup of seat kinds from the issued
  rules. Run it rather than rewrite it, so the editor and the mechanism cannot disagree about what loads.
  **One thing was run:** `cargo build -p topak-core --target wasm32-unknown-unknown --release` finished without
  error at `48e233e` under rustc 1.97.0, so the crate that holds the checks compiles for a browser target. No
  binding was written, nothing was linked into a page, and nothing was executed.
- **The canvas shows what the vote is on.** `chosen` edges drawn differently from `computed`, the delivery mode on
  each edge, the outcome set on each node, the orchestrator seat, and for a mesh the budget and the per-node bounds.
- **A second view for planes.** A tree of planes with their charters, and a check that each charter field is "the
  parent's or narrower" (ADR-0059 §1). This half has no reference loader (§6).
- **Output only.** The editor writes files for a Build round. It loads nothing into a plane and holds no key.

## 6. Limits

- **ADR-0054 and ADR-0055 are Proposed.** The file shape is the reference's, and it can still change.
- **The plane and charter files have no parser in the tree.** Their only instances are in
  `derived/recon-fleet-7-2026.11.10/3-planes/`, an illustration whose README says "Nothing here can run today".
- **The overlay's mesh fields are refused by the reference.** The same README: "The mesh is refused as written, on
  the overlay's `lease` field." An editor that writes them writes a file the reference will not load.
- **The reference's `workflow_status` returns each live lease's session token**, as a bootstrap for a scripted
  occupant (`ops.rs`). A status view built on that call as it stands would hold every worker's session.

## 7. What was not checked

- Langflow, Flowise, Dify, n8n and AutoGen Studio were not read or run. No claim here is specific to any of them.
- The six smaller projects are described from search summaries of their own pages. None was cloned.
- Licences for Rete.js, JointJS and Cytoscape.js are from the drafter's knowledge. React Flow's is from a search
  summary of its repository and npm page. The highest version number seen for `@xyflow/react` was 12.12.0, on a
  mirror, and the current npm `latest` was not confirmed.
- The WebAssembly build in §5 shows that the crate compiles. It does not show that the checks give the same answers
  there, and no test was run on that target.

## Sources

- EpicStaff, <https://github.com/EpicStaff/EpicStaff>
- FlowWeaver, <https://raw.githubusercontent.com/ckfanzhe/FlowWeaver/main/README.md>
- OpenFlow, <https://letsdatascience.com/news/openflow-launches-visual-multi-agent-workflow-builder-948b5fc1>
- Agentic Signal, <https://github.com/code-forge-temple/agentic-signal>
- CrewForm, <https://dev.to/vincent_grobler_776512b17/how-we-built-a-visual-drag-and-drop-workflow-builder-for-ai-agent-teams-react-flow-dagre-211j>
- Open Agent Builder, <https://github.com/geekcheng/open-agent-builder>; open-agentkit-builder,
  <https://github.com/01-ai/open-agentkit-builder>
- React Flow, <https://github.com/xyflow/xyflow> and <https://www.npmjs.com/package/@xyflow/react>
