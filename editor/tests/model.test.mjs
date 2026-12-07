// The editor's edits leave a file the reference still accepts, and say what they changed.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { instantiate } from "../src/check.ts";
import * as m from "../src/model.ts";

const at = (p) => new URL(p, import.meta.url);
const read = (p) => readFileSync(at(p), "utf8");
const checker = await instantiate(readFileSync(at("../src/generated/topak_editor_check.wasm")));
const rules = read("../fixtures/rules.json");
const dag = () => JSON.parse(read("../fixtures/dag.workflow.json"));
const mesh = () => JSON.parse(read("../fixtures/mesh.workflow.json"));
const errors = (def) => {
  const r = checker.inspect(m.toText(def), rules);
  assert.equal(r.parsed, true, r.parse_error ?? "");
  assert.equal(r.checked, true);
  return r.errors;
};

test("opening and writing a file back changes nothing the reference reads", () => {
  for (const def of [dag(), mesh()]) {
    const before = checker.inspect(JSON.stringify(def), rules);
    const after = checker.inspect(m.toText(def), rules);
    assert.equal(after.canonical, before.canonical);
    assert.deepEqual(after.errors, []);
  }
});

test("a rename reaches the root, the sinks, the edges, the guards and the budget", () => {
  let def = mesh();
  def.budget.per_node = { s: 3 };
  def = m.renameNode(def, "s", "start");
  assert.equal(def.root, "start");
  assert.deepEqual(def.budget.per_node, { start: 3 });
  assert.equal(def.edges.e2.guard.outcome.node, "start");
  assert.equal(def.edges.e3.to, "start");
  assert.deepEqual(errors(def), []);
  assert.equal(m.renameNode(def, "start", "w"), def, "a name already taken is refused");
});

test("removing a node removes its edges and its place in the sinks and the budget", () => {
  const def = m.removeNode(dag(), "c");
  assert.deepEqual(Object.keys(def.edges).sort(), ["e1", "e3"]);
  assert.equal(def.sinks.includes("c"), false);
  assert.equal(m.hasChosen(def), true, "e1 is still chosen, so the orchestrator still has an edge to choose");
  assert.deepEqual(errors(def), []);
});

test("drawing a cycle in a dag does not make it a mesh: the reference refuses it", () => {
  const { def } = m.addEdge(dag(), "j", "b");
  assert.equal(m.kindOf(def), "dag");
  assert.ok(errors(def).some((e) => e.includes("the graph has a cycle and the workflow is a dag")));
});

test("changing the kind is explicit, and carries the budget with it", () => {
  const cyclic = m.addEdge(dag(), "j", "b").def;
  const asMesh = m.setKind(cyclic, "mesh", 6);
  assert.deepEqual(asMesh.budget, { n: 6, per_node: {} });
  assert.ok(!errors(asMesh).some((e) => e.includes("cycle")));
  assert.ok(errors(m.setKind(cyclic, "mesh")).some((e) => e.includes("a mesh's budget is zero")));
  const back = m.setKind(mesh(), "dag");
  assert.equal(back.budget, null);
  assert.ok(errors(back).some((e) => e.includes("cycle")));
});

test("a new edge is computed, always enabled, and by handle", () => {
  const { def, id } = m.addEdge(dag(), "s", "j");
  assert.deepEqual(def.edges[id], { from: "s", to: "j", kind: "computed", guard: "true", delivery: "handle" });
});

test("a new node parses, and its empty digests are malformed, not unresolved", () => {
  const { def, id } = m.addNode(dag());
  assert.equal(checker.inspect(m.toText(def), rules).parsed, true, "the reference takes any string as a digest");
  const uses = m.digestUses(def).filter((u) => u.where === `node ${id}`);
  assert.equal(uses.length, 4);
  assert.ok(uses.every((u) => m.resolve(u.digest, u.kind, []) === "malformed"));
});

test("a digest is resolved only by an entry of its own kind", () => {
  const { book, dropped } = m.parseBook(read("../fixtures/digests.json"));
  assert.equal(dropped, 0);
  const uses = m.digestUses(dag());
  assert.equal(uses.length, 5 * 4);
  assert.ok(uses.every((u) => m.resolve(u.digest, u.kind, book) === "resolved"));
  const persona = uses.find((u) => u.kind === "persona");
  assert.equal(m.resolve(persona.digest, "bundle", book), "unresolved");
  assert.equal(m.resolve(persona.digest, "persona", []), "unresolved");
});

test("a guard reads as words", () => {
  assert.equal(m.guardText(undefined), "always");
  assert.equal(m.guardText("true"), "always");
  assert.equal(m.guardText(dag().edges.e1.guard), "outcome of s in {ok}");
  assert.equal(
    m.guardText({ all: [{ not: { end: { node: "a", any_of: ["expired"] } } }, { count: { node: "a", of: "actuates", cmp: "ge", value: 2 } }] }),
    "(not (end of a in {expired})) and (actuates of a ≥ 2)",
  );
});

test("a file with a field the reference does not know can be drawn and is not accepted", () => {
  const def = JSON.parse(read("../fixtures/defect-overlay-field.workflow.json"));
  assert.equal(m.drawable(def), true);
  const r = checker.inspect(m.toText(def), rules);
  assert.equal(r.parsed, false);
  assert.match(r.parse_error, /lease/);
  assert.equal(m.toText(def).includes('"lease"'), true, "the field is kept as it was read");
});

test("the canvas's commands make the edits the forms make, and one that names nothing changes nothing", () => {
  const d = dag();
  const added = m.act(d, { type: "add-node" });
  assert.deepEqual(added.pick, { type: "node", id: "n1" });
  const joined = m.act(added.def, { type: "connect", from: "n1", to: "j" });
  assert.deepEqual(joined.pick, { type: "edge", id: "e5" });
  assert.deepEqual(joined.def.edges.e5, { from: "n1", to: "j", kind: "computed", guard: "true", delivery: "handle" });
  assert.equal(m.act(joined.def, { type: "edge-kind", id: "e5" }).def.edges.e5.kind, "chosen");
  const gone = m.act(joined.def, { type: "remove-node", id: "n1" });
  assert.deepEqual(gone.def, d);
  assert.deepEqual(errors(gone.def), []);

  assert.equal(m.act(d, { type: "root", id: "b" }).def.root, "b");
  assert.deepEqual(m.act(d, { type: "sink", id: "b" }).def.sinks, ["b", "j"]);
  assert.deepEqual(m.act(m.act(d, { type: "sink", id: "b" }).def, { type: "sink", id: "b" }).def, d);
  assert.equal(m.act(d, { type: "outward", id: "b" }).def.nodes.b.outward, true);
  assert.deepEqual(m.act(d, { type: "remove-edge", id: "e1" }).def.edges.e1, undefined);

  for (const a of [
    { type: "connect", from: "b", to: "nowhere" },
    { type: "remove-node", id: "nowhere" },
    { type: "remove-edge", id: "nowhere" },
    { type: "root", id: "nowhere" },
    { type: "root", id: d.root },
    { type: "sink", id: "nowhere" },
    { type: "outward", id: "nowhere" },
    { type: "edge-kind", id: "nowhere" },
  ]) {
    assert.equal(m.act(d, a).def, d, JSON.stringify(a));
  }
});
