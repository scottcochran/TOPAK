// The workflow file as the reference's `Definition` has it (mechanism/crates/topak-core/src/workflow.rs), and the
// edits the editor makes to it. Types here describe the file. They check nothing: whether a file is a workflow is
// the reference's answer (check.ts), and a field this file does not know is kept as it was read.

export type Digest = string;
export type Kind = "dag" | "mesh";
export type EdgeKind = "computed" | "chosen";
export type Delivery = "clear" | "handle";
export type Join = "any" | "all";
export type EndKind = "outcome" | "expired" | "fenced" | "revoked";
export type Cmp = "lt" | "le" | "eq" | "ge" | "gt";

export const RUN_ACTIONS = ["Consult", "Actuate", "Report", "Route"] as const;
export const END_KINDS: EndKind[] = ["outcome", "expired", "fenced", "revoked"];

export type Guard =
  | "true"
  | { not: Guard }
  | { all: Guard[] }
  | { any: Guard[] }
  | { outcome: { node: string; any_of: string[] } }
  | { end: { node: string; any_of: EndKind[] } }
  | { label: { node: string; has: string } }
  | { count: { node: string; of: "actuates"; cmp: Cmp; value: number } };

export interface Seating {
  seat: string;
  principal: string;
  persona: Digest;
  bundle: Digest;
  confinement: { digest: Digest; rung: number };
  alphabet: string[];
  ttl_ms: number;
  lineage: string;
  task: Digest;
  task_label?: string[];
}

export interface NodeDef extends Seating {
  outcomes: string[];
  outward?: boolean;
  join?: Join;
}

export interface EdgeDef {
  from: string;
  to: string;
  kind: EdgeKind;
  guard?: Guard;
  delivery: Delivery;
}

export interface Budget {
  n: number;
  per_node?: Record<string, number>;
}

export interface Definition {
  kind?: Kind;
  root: string;
  sinks: string[];
  nodes: Record<string, NodeDef>;
  edges: Record<string, EdgeDef>;
  orchestrator?: Seating | null;
  budget?: Budget | null;
}

export const kindOf = (d: Definition): Kind => d.kind ?? "dag";

/** Whether a parsed JSON value has the outline of a workflow file, enough to draw. Not whether it loads. */
export function drawable(v: unknown): v is Definition {
  const o = v as Definition;
  const isMap = (m: unknown) => !!m && typeof m === "object" && !Array.isArray(m);
  return isMap(o) && isMap(o.nodes) && isMap(o.edges);
}

export function emptyDefinition(): Definition {
  return { kind: "dag", root: "", sinks: [], nodes: {}, edges: {}, orchestrator: null, budget: null };
}

export function newSeating(seat: string, alphabet: string[]): Seating {
  return {
    seat,
    principal: "",
    persona: "",
    bundle: "",
    confinement: { digest: "", rung: 0 },
    alphabet,
    ttl_ms: 60000,
    lineage: "",
    task: "",
    task_label: [],
  };
}

const fresh = (taken: Record<string, unknown>, prefix: string): string => {
  for (let i = 1; ; i++) if (!(prefix + i in taken)) return prefix + i;
};

// ---- guards -----------------------------------------------------------------------------------

const CMP: Record<Cmp, string> = { lt: "<", le: "≤", eq: "=", ge: "≥", gt: ">" };

/** A guard in words, for an edge's label. `true` is ADR-0055 §2's "identically true". */
export function guardText(g: Guard | undefined): string {
  if (g === undefined || g === "true") return "always";
  if (typeof g !== "object" || g === null) return `unreadable guard ${JSON.stringify(g)}`;
  if ("not" in g) return `not (${guardText(g.not)})`;
  if ("all" in g) return g.all.length ? g.all.map((x) => `(${guardText(x)})`).join(" and ") : "always";
  if ("any" in g) return g.any.length ? g.any.map((x) => `(${guardText(x)})`).join(" or ") : "never";
  if ("outcome" in g) return `outcome of ${g.outcome.node} in {${g.outcome.any_of.join(", ")}}`;
  if ("end" in g) return `end of ${g.end.node} in {${g.end.any_of.join(", ")}}`;
  if ("label" in g) return `label of ${g.label.node} has ${g.label.has}`;
  if ("count" in g) return `${g.count.of} of ${g.count.node} ${CMP[g.count.cmp] ?? g.count.cmp} ${g.count.value}`;
  return `unreadable guard ${JSON.stringify(g)}`;
}

export const isAlways = (g: Guard | undefined): boolean => g === undefined || g === "true";

// ---- digests ----------------------------------------------------------------------------------

export type DigestKind = "persona" | "bundle" | "confinement" | "task";
export interface BookEntry {
  digest: Digest;
  kind: DigestKind;
  label: string;
}
export interface DigestUse {
  where: string;
  kind: DigestKind;
  digest: Digest;
}

const HEX64 = /^[0-9a-f]{64}$/;

/** Every digest the file pins, and where (ADR-0082 §3 W-3). */
export function digestUses(d: Definition): DigestUse[] {
  const out: DigestUse[] = [];
  const of = (where: string, s: Seating) => {
    out.push({ where, kind: "persona", digest: s?.persona });
    out.push({ where, kind: "bundle", digest: s?.bundle });
    out.push({ where, kind: "confinement", digest: s?.confinement?.digest });
    out.push({ where, kind: "task", digest: s?.task });
  };
  for (const [id, n] of Object.entries(d.nodes)) of(`node ${id}`, n);
  if (d.orchestrator) of("the orchestrator", d.orchestrator);
  return out;
}

export type Resolution = "resolved" | "unresolved" | "malformed";

/**
 * Whether the editor can say what a digest names. `unresolved` is not a refusal: the digest may be promoted
 * somewhere the editor cannot see. `malformed` is: it is not 64 lowercase hex characters, so it names nothing.
 */
export function resolve(digest: Digest | undefined, kind: DigestKind, book: BookEntry[]): Resolution {
  if (typeof digest !== "string" || !HEX64.test(digest)) return "malformed";
  return book.some((b) => b.digest === digest && b.kind === kind) ? "resolved" : "unresolved";
}

export const labelOf = (digest: Digest, kind: DigestKind, book: BookEntry[]): string | undefined =>
  book.find((b) => b.digest === digest && b.kind === kind)?.label;

/** A digest book is a list of `{digest, kind, label}`. Anything else in the file is dropped, and counted. */
export function parseBook(text: string): { book: BookEntry[]; dropped: number } {
  const v: unknown = JSON.parse(text);
  if (!Array.isArray(v)) throw new Error("a digest book is a JSON list of {digest, kind, label}");
  const kinds = ["persona", "bundle", "confinement", "task"];
  const book = v.filter(
    (e): e is BookEntry => e && HEX64.test(e.digest) && kinds.includes(e.kind) && typeof e.label === "string",
  );
  return { book, dropped: v.length - book.length };
}

// ---- edits ------------------------------------------------------------------------------------
// Each returns a new definition and leaves the one it was given alone.

export function addNode(d: Definition): { def: Definition; id: string } {
  const id = fresh(d.nodes, "n");
  const node: NodeDef = { ...newSeating("", ["Consult", "Report"]), outcomes: ["done"], outward: false, join: "any" };
  const def = { ...d, nodes: { ...d.nodes, [id]: node } };
  if (!def.root) def.root = id;
  return { def, id };
}

export function removeNode(d: Definition, id: string): Definition {
  const { [id]: _gone, ...nodes } = d.nodes;
  const edges = Object.fromEntries(Object.entries(d.edges).filter(([, e]) => e.from !== id && e.to !== id));
  const def: Definition = { ...d, nodes, edges, sinks: d.sinks.filter((s) => s !== id) };
  if (def.root === id) def.root = "";
  if (def.budget?.per_node && id in def.budget.per_node) {
    const { [id]: _b, ...per_node } = def.budget.per_node;
    def.budget = { ...def.budget, per_node };
  }
  return def;
}

/** Rename a node everywhere the file names it: the root, the sinks, edge ends, guards and the budget. */
export function renameNode(d: Definition, from: string, to: string): Definition {
  if (from === to || !to || to in d.nodes || !(from in d.nodes)) return d;
  const r = (s: string) => (s === from ? to : s);
  const g = (x: Guard | undefined): Guard | undefined => {
    if (x === undefined || x === "true" || typeof x !== "object") return x;
    if ("not" in x) return { not: g(x.not)! };
    if ("all" in x) return { all: x.all.map((y) => g(y)!) };
    if ("any" in x) return { any: x.any.map((y) => g(y)!) };
    if ("outcome" in x) return { outcome: { ...x.outcome, node: r(x.outcome.node) } };
    if ("end" in x) return { end: { ...x.end, node: r(x.end.node) } };
    if ("label" in x) return { label: { ...x.label, node: r(x.label.node) } };
    if ("count" in x) return { count: { ...x.count, node: r(x.count.node) } };
    return x;
  };
  const nodes = Object.fromEntries(Object.entries(d.nodes).map(([k, v]) => [r(k), v]));
  const edges = Object.fromEntries(
    Object.entries(d.edges).map(([k, e]) => {
      const out: EdgeDef = { ...e, from: r(e.from), to: r(e.to) };
      if (e.guard !== undefined) out.guard = g(e.guard);
      return [k, out];
    }),
  );
  const def: Definition = { ...d, nodes, edges, root: r(d.root), sinks: d.sinks.map(r) };
  if (d.budget?.per_node) {
    def.budget = { ...d.budget, per_node: Object.fromEntries(Object.entries(d.budget.per_node).map(([k, v]) => [r(k), v])) };
  }
  return def;
}

/**
 * A new edge is computed, always enabled, and delivered by handle. By handle because that is the mode in which
 * no bytes cross (ADR-0054 §5); the author changes it to clear on purpose.
 */
export function addEdge(d: Definition, from: string, to: string): { def: Definition; id: string } {
  const id = fresh(d.edges, "e");
  const edge: EdgeDef = { from, to, kind: "computed", guard: "true", delivery: "handle" };
  return { def: { ...d, edges: { ...d.edges, [id]: edge } }, id };
}

export function removeEdge(d: Definition, id: string): Definition {
  const { [id]: _gone, ...edges } = d.edges;
  return { ...d, edges };
}

export const setNode = (d: Definition, id: string, patch: Partial<NodeDef>): Definition => ({
  ...d,
  nodes: { ...d.nodes, [id]: { ...d.nodes[id], ...patch } },
});

export const setEdge = (d: Definition, id: string, patch: Partial<EdgeDef>): Definition => ({
  ...d,
  edges: { ...d.edges, [id]: { ...d.edges[id], ...patch } },
});

/**
 * Changing the kind is an explicit act with its consequence (ADR-0082 §3 W-2; ADR-0055 §1). To a mesh: the budget
 * the author states, since a mesh does not load without one. To a dag: the budget goes, since a dag carries none.
 */
export function setKind(d: Definition, kind: Kind, n?: number): Definition {
  if (kind === "mesh") return { ...d, kind, budget: { n: n ?? 0, per_node: d.budget?.per_node ?? {} } };
  return { ...d, kind, budget: null };
}

// ---- what the canvas may ask for -------------------------------------------------------------------
// The canvas's menu and keys make edits by naming one of these, and the editor's window applies it to the file
// it holds. A command that names a node or an edge the file no longer has changes nothing.

export type Selection =
  | { type: "workflow" }
  | { type: "node"; id: string }
  | { type: "edge"; id: string }
  | { type: "orchestrator" };

export type Action =
  | { type: "add-node" }
  | { type: "connect"; from: string; to: string }
  | { type: "remove-node"; id: string }
  | { type: "remove-edge"; id: string }
  | { type: "root"; id: string }
  | { type: "sink"; id: string }
  | { type: "outward"; id: string }
  | { type: "edge-kind"; id: string };
export type Command = Action | { type: "undo" } | { type: "redo" };

/** Apply one action. `pick` is what the editor then selects, when the action says. */
export function act(d: Definition, a: Action): { def: Definition; pick?: Selection } {
  const node = (id: string) => id in d.nodes;
  switch (a.type) {
    case "add-node": {
      const r = addNode(d);
      return { def: r.def, pick: { type: "node", id: r.id } };
    }
    case "connect": {
      if (!node(a.from) || !node(a.to)) return { def: d };
      const r = addEdge(d, a.from, a.to);
      return { def: r.def, pick: { type: "edge", id: r.id } };
    }
    case "remove-node":
      return node(a.id) ? { def: removeNode(d, a.id), pick: { type: "workflow" } } : { def: d };
    case "remove-edge":
      return a.id in d.edges ? { def: removeEdge(d, a.id), pick: { type: "workflow" } } : { def: d };
    case "root":
      return { def: node(a.id) && d.root !== a.id ? { ...d, root: a.id } : d };
    case "sink":
      if (!node(a.id)) return { def: d };
      return { def: { ...d, sinks: d.sinks.includes(a.id) ? d.sinks.filter((s) => s !== a.id) : [...d.sinks, a.id].sort() } };
    case "outward":
      return { def: node(a.id) ? setNode(d, a.id, { outward: !d.nodes[a.id].outward }) : d };
    case "edge-kind":
      return { def: a.id in d.edges ? setEdge(d, a.id, { kind: d.edges[a.id].kind === "chosen" ? "computed" : "chosen" }) : d };
  }
}

export const hasChosen = (d: Definition): boolean => Object.values(d.edges).some((e) => e.kind === "chosen");

/** What the file is, as the text the reference is asked about. Two spaces, as a person would keep it. */
export const toText = (d: Definition): string => JSON.stringify(d, null, 2) + "\n";
