// The forms: with the outline, the complete interface to the file (ADR-0082 §2 L-5; Proposed).
import { Alert, Box, Button, Checkbox, Divider, FormControlLabel, Stack, Typography } from "@mui/material";
import type { Selection } from "./Canvas";
import { Checks, DigestPick, Names, Num, Pick, Text } from "./fields";
import {
  END_KINDS,
  RUN_ACTIONS,
  guardText,
  hasChosen,
  kindOf,
  newSeating,
  removeEdge,
  removeNode,
  renameNode,
  setEdge,
  setNode,
  type BookEntry,
  type Cmp,
  type Definition,
  type EdgeDef,
  type EndKind,
  type Guard,
  type Seating,
} from "./model";

export interface SeatInfo {
  kind: string;
  domain: string;
  rung?: number; // the reference's rules give a seat no rung today
}

interface Common {
  def: Definition;
  book: BookEntry[];
  seats: Record<string, SeatInfo> | null;
  change(def: Definition): void;
  select(s: Selection): void;
}

function SeatingForm(p: { s: Seating; set(patch: Partial<Seating>): void; book: BookEntry[]; seats: Common["seats"]; want: string }) {
  const { s, set } = p;
  const declared = p.seats ? Object.entries(p.seats) : null;
  return (
    <Stack spacing={1.25}>
      {declared ? (
        <Pick
          label="Seat"
          value={s.seat ?? ""}
          onChange={(seat) => set({ seat })}
          options={declared.map(([id, d]) => ({ value: id, label: `${id} · ${d.kind}, ${d.domain}${typeof d.rung === "number" ? `, rung ${d.rung}` : ""}` }))}
          help={`From the issued rules. The reference wants a ${p.want} seat in Run.`}
        />
      ) : (
        <Text label="Seat" value={s.seat ?? ""} onCommit={(seat) => set({ seat })} help="No issued rules are open, so the seat is not checked" />
      )}
      <Text label="Principal" value={s.principal ?? ""} onCommit={(principal) => set({ principal })} />
      <DigestPick label="Persona" kind="persona" value={s.persona} book={p.book} onChange={(persona) => set({ persona })} />
      <DigestPick label="Bundle revision" kind="bundle" value={s.bundle} book={p.book} onChange={(bundle) => set({ bundle })} />
      <DigestPick
        label="Confinement profile"
        kind="confinement"
        value={s.confinement?.digest}
        book={p.book}
        onChange={(digest) => set({ confinement: { rung: s.confinement?.rung ?? 0, digest } })}
      />
      <Num label="Confinement rung" value={s.confinement?.rung ?? 0} onCommit={(rung) => set({ confinement: { digest: s.confinement?.digest ?? "", rung } })} />
      <Checks label="Alphabet: what this seating's lease may express" all={RUN_ACTIONS} value={s.alphabet ?? []} onChange={(alphabet) => set({ alphabet })} />
      <Num label="Lease ttl, ms" value={s.ttl_ms} onCommit={(ttl_ms) => set({ ttl_ms })} />
      <Text label="Lineage (declared)" value={s.lineage ?? ""} onCommit={(lineage) => set({ lineage })} help="Compared across clear edges at load (ADR-0054 §6, D-0054-1)" />
      <DigestPick label="Task template" kind="task" value={s.task} book={p.book} onChange={(task) => set({ task })} />
      <Names label="Labels a task may carry" value={s.task_label} onCommit={(task_label) => set({ task_label })} />
    </Stack>
  );
}

type GuardShape = "always" | "outcome" | "end" | "label" | "count" | "composite";
const shapeOf = (g: Guard | undefined): GuardShape => {
  if (g === undefined || g === "true") return "always";
  if (typeof g === "object" && g) for (const k of ["outcome", "end", "label", "count"] as const) if (k in g) return k;
  return "composite";
};

function GuardForm(p: { edge: EdgeDef; def: Definition; set(g: Guard): void }) {
  const g = p.edge.guard;
  const shape = shapeOf(g);
  const nodes = Object.keys(p.def.nodes).map((id) => ({ value: id, label: id }));
  const from = p.edge.from;
  const make = (s: GuardShape): Guard =>
    s === "always"
      ? "true"
      : s === "outcome"
        ? { outcome: { node: from, any_of: p.def.nodes[from]?.outcomes?.slice(0, 1) ?? [] } }
        : s === "end"
          ? { end: { node: from, any_of: ["outcome"] } }
          : s === "label"
            ? { label: { node: from, has: "" } }
            : s === "count"
              ? { count: { node: from, of: "actuates", cmp: "eq", value: 0 } }
              : { all: [g ?? "true"] };
  return (
    <Stack spacing={1.25}>
      <Typography sx={{ fontSize: 12 }}>
        Guard: <b>{guardText(g)}</b>
      </Typography>
      <Pick
        label="Guard reads"
        value={shape}
        onChange={(s) => p.set(make(s))}
        options={[
          { value: "always", label: "nothing: always enabled" },
          { value: "outcome", label: "a node's declared outcome" },
          { value: "end", label: "how a node's round ended" },
          { value: "label", label: "a label in a node's clear set" },
          { value: "count", label: "a node's count of actuations" },
          { value: "composite", label: "a combination (edited as JSON)" },
        ]}
        help="A guard is a mechanism check over attributes lifted when a round ended. It is not policy"
      />
      {typeof g === "object" && "outcome" in g && (
        <>
          <Pick label="Node" value={g.outcome.node} options={nodes} onChange={(node) => p.set({ outcome: { ...g.outcome, node } })} />
          <Names
            label="Outcome is any of"
            value={g.outcome.any_of}
            onCommit={(any_of) => p.set({ outcome: { ...g.outcome, any_of } })}
            help={`${g.outcome.node} declares: ${(p.def.nodes[g.outcome.node]?.outcomes ?? []).join(", ") || "nothing"}`}
          />
        </>
      )}
      {typeof g === "object" && "end" in g && (
        <>
          <Pick label="Node" value={g.end.node} options={nodes} onChange={(node) => p.set({ end: { ...g.end, node } })} />
          <Checks label="Round ended by any of" all={END_KINDS} value={g.end.any_of} onChange={(v) => p.set({ end: { ...g.end, any_of: v as EndKind[] } })} />
        </>
      )}
      {typeof g === "object" && "label" in g && (
        <>
          <Pick label="Node" value={g.label.node} options={nodes} onChange={(node) => p.set({ label: { ...g.label, node } })} />
          <Text label="Clear set has label" value={g.label.has} onCommit={(has) => p.set({ label: { ...g.label, has } })} />
        </>
      )}
      {typeof g === "object" && "count" in g && (
        <>
          <Pick label="Node" value={g.count.node} options={nodes} onChange={(node) => p.set({ count: { ...g.count, node } })} />
          <Pick
            label="Actuations"
            value={g.count.cmp}
            onChange={(cmp: Cmp) => p.set({ count: { ...g.count, cmp } })}
            options={[
              { value: "lt", label: "fewer than" },
              { value: "le", label: "at most" },
              { value: "eq", label: "exactly" },
              { value: "ge", label: "at least" },
              { value: "gt", label: "more than" },
            ]}
          />
          <Num label="Value" value={g.count.value} onCommit={(value) => p.set({ count: { ...g.count, value } })} />
        </>
      )}
      {shape === "composite" && (
        <Text
          label="Guard, as JSON"
          mono
          multiline
          value={JSON.stringify(g, null, 2)}
          onCommit={(s) => {
            try {
              p.set(JSON.parse(s));
            } catch {
              /* Not JSON: the field keeps the text and the file keeps its guard. */
            }
          }}
          help="not, all, any over outcome, end, label and count. The reference says whether it parses"
        />
      )}
    </Stack>
  );
}

export function Inspector(p: Common & { selection: Selection; askKind(): void }) {
  const { def, change, selection, select } = p;
  const nodeIds = Object.keys(def.nodes);
  const nodeOptions = nodeIds.map((id) => ({ value: id, label: id }));
  const head = (t: string) => <Typography sx={{ fontWeight: 700, fontSize: 15 }}>{t}</Typography>;

  if (selection.type === "node" && def.nodes[selection.id]) {
    const id = selection.id;
    const n = def.nodes[id];
    const incoming = Object.values(def.edges).filter((e) => e.to === id).length;
    return (
      <Stack spacing={1.25}>
        {head(`Node ${id}: one round of one cell`)}
        <Text
          label="Name"
          value={id}
          onCommit={(to) => {
            const next = renameNode(def, id, to.trim());
            if (next !== def) {
              change(next);
              select({ type: "node", id: to.trim() });
            }
          }}
          help="Renaming follows through the root, sinks, edges, guards and budget"
        />
        <Stack direction="row">
          <FormControlLabel label="root" control={<Checkbox size="small" checked={def.root === id} onChange={(e) => change({ ...def, root: e.target.checked ? id : "" })} />} />
          <FormControlLabel
            label="sink"
            control={<Checkbox size="small" checked={def.sinks.includes(id)} onChange={(e) => change({ ...def, sinks: e.target.checked ? [...def.sinks, id].sort() : def.sinks.filter((s) => s !== id) })} />}
          />
          <FormControlLabel label="reaches outward" control={<Checkbox size="small" checked={!!n.outward} onChange={(e) => change(setNode(def, id, { outward: e.target.checked }))} />} />
        </Stack>
        <Names label="Outcomes: the closed set a worker's report may name" value={n.outcomes} onCommit={(outcomes) => change(setNode(def, id, { outcomes }))} />
        <Pick
          label="Join"
          value={n.join ?? "any"}
          onChange={(join) => change(setNode(def, id, { join }))}
          options={[
            { value: "any", label: "any: the first incoming edge to fire" },
            { value: "all", label: "all: every incoming edge has fired or cannot" },
          ]}
          help={`${incoming} incoming edge${incoming === 1 ? "" : "s"}`}
        />
        <Divider />
        <Typography sx={{ fontWeight: 700 }}>Seating</Typography>
        <SeatingForm s={n} set={(patch) => change(setNode(def, id, patch))} book={p.book} seats={p.seats} want="thinker" />
        <Divider />
        <Button color="error" variant="outlined" onClick={() => { change(removeNode(def, id)); select({ type: "workflow" }); }}>
          Remove node {id} and its edges
        </Button>
      </Stack>
    );
  }

  if (selection.type === "edge" && def.edges[selection.id]) {
    const id = selection.id;
    const e = def.edges[id];
    return (
      <Stack spacing={1.25}>
        {head(`Edge ${id}`)}
        <Pick label="From" value={e.from} options={nodeOptions} onChange={(from) => change(setEdge(def, id, { from }))} />
        <Pick label="To" value={e.to} options={nodeOptions} onChange={(to) => change(setEdge(def, id, { to }))} />
        <Pick
          label="Kind"
          testid="edge-kind"
          value={e.kind}
          onChange={(kind) => change(setEdge(def, id, { kind }))}
          options={[
            { value: "computed", label: "computed: the mechanism fires it when its guard holds" },
            { value: "chosen", label: "CHOSEN: an orchestrator picks it, among those whose guards hold" },
          ]}
          help="A chosen edge brings a model into routing, and needs an orchestrator seating (ADR-0054 §3)"
        />
        <Pick
          label="Delivery of the source's output"
          value={e.delivery}
          onChange={(delivery) => change(setEdge(def, id, { delivery }))}
          options={[
            { value: "handle", label: "handle: a handle and the label. No bytes cross" },
            { value: "clear", label: "clear: the bytes, with their label" },
          ]}
          help="A clear edge's two ends must be of different lineages (ADR-0054 §6)"
        />
        <Divider />
        <GuardForm edge={e} def={def} set={(guard) => change(setEdge(def, id, { guard }))} />
        <Divider />
        <Button color="error" variant="outlined" onClick={() => { change(removeEdge(def, id)); select({ type: "workflow" }); }}>
          Remove edge {id}
        </Button>
      </Stack>
    );
  }

  if (selection.type === "orchestrator") {
    const o = def.orchestrator;
    return (
      <Stack spacing={1.25}>
        {head("Orchestrator")}
        <Typography sx={{ fontSize: 12 }}>
          Seated if and only if the graph has a chosen edge. It selects one enabled edge at a decision point with <code>Route</code>, and can enable none
          (ADR-0054 §3). The reference checks both directions at load.
        </Typography>
        {!o ? (
          <>
            <Alert severity={hasChosen(def) ? "warning" : "info"}>
              {hasChosen(def) ? "The graph has a chosen edge and no orchestrator is seated." : "No chosen edge, and no orchestrator: the mechanism runs this graph alone."}
            </Alert>
            <Button variant="outlined" onClick={() => change({ ...def, orchestrator: newSeating("", ["Report", "Route"]) })}>
              Add an orchestrator seating
            </Button>
          </>
        ) : (
          <>
            <SeatingForm s={o} set={(patch) => change({ ...def, orchestrator: { ...o, ...patch } })} book={p.book} seats={p.seats} want="orchestrator" />
            <Button color="error" variant="outlined" onClick={() => change({ ...def, orchestrator: null })}>
              Remove the orchestrator seating
            </Button>
          </>
        )}
      </Stack>
    );
  }

  const mesh = kindOf(def) === "mesh";
  const per = def.budget?.per_node ?? {};
  return (
    <Stack spacing={1.25}>
      {head("Workflow")}
      <Box>
        <Typography sx={{ fontSize: 13 }}>
          Kind: <b>{mesh ? "mesh" : "dag"}</b>
        </Typography>
        <Button size="small" variant="outlined" onClick={p.askKind} data-testid="change-kind">
          Change the kind to {mesh ? "dag" : "mesh"}…
        </Button>
        <Typography sx={{ fontSize: 11, color: "text.secondary" }}>
          A mesh is a declared widening. Drawing a cycle in a dag does not make it one.
        </Typography>
      </Box>
      <Pick label="Root" value={def.root ?? ""} options={nodeOptions} onChange={(root) => change({ ...def, root })} />
      <Checks label="Sinks" all={nodeIds} value={def.sinks ?? []} onChange={(sinks) => change({ ...def, sinks })} />
      {mesh && (
        <>
          <Divider />
          <Typography sx={{ fontWeight: 700 }}>Activation budget</Typography>
          <Num
            label="N: the most leases this workflow may ever issue"
            value={def.budget?.n ?? 0}
            onCommit={(n) => change({ ...def, budget: { ...(def.budget ?? {}), n } })}
            help="Voted with the graph. The orchestrator's rounds are charged. Running out fails the workflow (ADR-0055 §2)"
          />
          {nodeIds.map((id) => (
            <Text
              key={id}
              label={`Bound for ${id} (empty for none)`}
              value={id in per ? String(per[id]) : ""}
              onCommit={(s) => {
                const { [id]: _old, ...rest } = per;
                const v = Number(s);
                const per_node = s.trim() !== "" && Number.isInteger(v) && v >= 0 ? { ...rest, [id]: v } : rest;
                change({ ...def, budget: { n: def.budget?.n ?? 0, per_node } });
              }}
            />
          ))}
        </>
      )}
      <Divider />
      <Typography sx={{ fontSize: 12, color: "text.secondary" }}>
        Select a node or an edge on the canvas or in the outline to edit it. The step bound and <code>T_wf</code> of ADR-0054 §1 are not in the reference's file, so they
        are not here.
      </Typography>
    </Stack>
  );
}
