// The WebAssembly build of the reference's checks gives, for every fixture, the report the native build gave.
// The native reports are fixtures/expected.json, written and kept by editor/wasm/tests/fixtures.rs.
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { test } from "node:test";
import { instantiate } from "../src/check.ts";

const at = (p) => new URL(p, import.meta.url);
const read = (p) => readFileSync(at(p), "utf8");
const checker = await instantiate(readFileSync(at("../src/generated/topak_editor_check.wasm")));
const rules = read("../fixtures/rules.json");
const expected = JSON.parse(read("../fixtures/expected.json"));

const names = readdirSync(at("../fixtures/")).filter((f) => f.endsWith(".workflow.json")).map((f) => f.slice(0, -14));

test("every fixture has an expected report, and the other way round", () => {
  assert.deepEqual([...names, "dag-without-rules"].sort(), Object.keys(expected).sort());
});

for (const name of names) {
  test(`${name}: the page's module reports what the native build reported`, () => {
    assert.deepEqual(checker.inspect(read(`../fixtures/${name}.workflow.json`), rules), expected[name]);
  });
}

test("with no rules no load check is run, and the report says so", () => {
  const r = checker.inspect(read("../fixtures/dag.workflow.json"), "");
  assert.deepEqual(r, expected["dag-without-rules"]);
  assert.equal(r.checked, false);
});

test("the module survives many calls and a large input", () => {
  const dag = read("../fixtures/dag.workflow.json");
  for (let i = 0; i < 2000; i++) checker.inspect(dag, rules);
  const big = " ".repeat(4 << 20) + dag;
  assert.equal(checker.inspect(big, rules).parsed, true);
  assert.deepEqual(checker.inspect(dag, rules), expected.dag);
});
