// Drive the built page in a browser and hold it to ADR-0082's first ratification items (Proposed):
// it opens a dag and a mesh, what it saves is accepted by the reference with the digest it displayed,
// and its page asks nothing of any other origin.
//
//   npm run build && node tests/smoke.mjs        (needs Playwright with Chromium; not a package dependency)
//
// Writes screenshots to tests/out/, which is not tracked.
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { mkdirSync, readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { instantiate } from "../src/check.ts";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const at = (p) => new URL(p, import.meta.url);
const read = (p) => readFileSync(at(p), "utf8");
const expected = JSON.parse(read("../fixtures/expected.json"));
const rules = read("../fixtures/rules.json");
const native = await instantiate(readFileSync(at("../src/generated/topak_editor_check.wasm")));
const out = at("./out/");
mkdirSync(out, { recursive: true });

const ORIGIN = "http://127.0.0.1:4173";
const server = spawn(process.execPath, ["node_modules/vite/bin/vite.js", "preview", "--host", "127.0.0.1", "--port", "4173", "--strictPort"], {
  cwd: at("../").pathname,
  stdio: "pipe",
});
await new Promise((ok, bad) => {
  server.stdout.on("data", (d) => String(d).includes("4173") && ok());
  server.on("exit", (c) => bad(new Error(`the preview server exited with ${c}`)));
  setTimeout(() => bad(new Error("the preview server did not start")), 20000);
});

const steps = [];
const step = (name) => (steps.push(name), console.log(`ok  ${name}`));
const browser = await chromium.launch();
try {
  const context = await browser.newContext({ viewport: { width: 1680, height: 1000 }, deviceScaleFactor: 2, acceptDownloads: true });
  const page = await context.newPage();
  const problems = [];
  const elsewhere = [];
  page.on("console", (m) => m.type() === "error" && problems.push(m.text()));
  page.on("pageerror", (e) => problems.push(String(e)));
  page.on("request", (r) => !r.url().startsWith(ORIGIN) && !r.url().startsWith("data:") && !r.url().startsWith("blob:") && elsewhere.push(r.url()));

  const t = (id) => page.getByTestId(id);
  const choose = async (label, option, scope = page) => {
    await scope.getByRole("combobox", { name: label, exact: true }).click();
    await page.getByRole("option", { name: option, exact: true }).click();
  };
  const example = async (which) => {
    await t("examples").click();
    await t(`example-${which}`).click();
    await page.waitForSelector(".react-flow__node");
  };
  const save = async () => {
    const [d] = await Promise.all([page.waitForEvent("download"), t("save").click()]);
    return readFileSync(await d.path(), "utf8");
  };

  // Every node lies wholly inside the canvas: a node drawn half off the edge is a fact the picture hides.
  const inView = async () => {
    const pane = await page.locator(".react-flow").boundingBox();
    for (const node of await page.locator(".react-flow__node").all()) {
      const b = await node.boundingBox();
      const id = await node.getAttribute("data-id");
      assert.ok(
        b.x >= pane.x && b.y >= pane.y && b.x + b.width <= pane.x + pane.width && b.y + b.height <= pane.y + pane.height,
        `node ${id} is not wholly inside the canvas`,
      );
    }
  };

  await page.goto(ORIGIN);
  await t("draft-banner").waitFor();
  await assert.rejects(page.getByRole("button", { name: /^(run|deploy|load|grant|vote|approve)\b/i }).first().waitFor({ timeout: 300 }));
  step("the page starts, with a draft banner and no control named run, deploy, load, grant, vote or approve");

  // ---- the dag ----
  await example("dag");
  assert.match(await t("kind-heading").innerText(), /^DAG/);
  assert.match(await t("check-parse").innerText(), /^yes/);
  assert.match(await t("check-load").innerText(), /reports nothing/);
  assert.match(await t("check-pins").innerText(), /every pin is a digest · 20 named/);
  assert.equal(await t("canonical-digest").innerText(), expected.dag.canonical_digest);
  assert.match(await t("opened-digest").innerText(), /A save writes other bytes/);
  assert.equal(await page.locator(".react-flow__node").count(), 4);
  assert.equal(await page.locator(".react-flow__edge").count(), 4);
  assert.equal(await page.getByText("CHOSEN ◇").count(), 2);
  await page.waitForTimeout(400);
  await inView();
  await page.screenshot({ path: new URL("dag.png", out).pathname });
  step("the reference's dag opens: 4 nodes, 4 edges, 2 chosen, the load check reports nothing, the digest is the native one");

  const saved = await save();
  assert.equal(saved, expected.dag.canonical);
  const back = native.inspect(saved, rules);
  assert.equal(back.digest, expected.dag.canonical_digest);
  assert.deepEqual([back.parsed, back.checked, back.errors], [true, true, []]);
  step("what it saves is accepted by Definition::parse and check, and has the digest it displayed");

  await page.locator('input[type="file"]').setInputFiles({ name: "workflow.json", mimeType: "application/json", buffer: Buffer.from(saved) });
  await page.getByText("A save writes the same bytes.").waitFor();
  assert.equal(await save(), saved);
  step("a saved file, opened and saved again, is the same bytes");

  // ---- a cycle in a dag is refused, and is not a mesh until the author says so ----
  await t("add-edge").click();
  const dialog = page.getByRole("dialog");
  await choose("From", "j", dialog);
  await choose("To", "b", dialog);
  await t("confirm-edge").click();
  await page.getByText("the graph has a cycle and the workflow is a dag").waitFor();
  assert.match(await t("kind-heading").innerText(), /^DAG/);
  assert.match(await t("check-load").innerText(), /^REFUSED, 1/);
  await page.screenshot({ path: new URL("dag-with-cycle.png", out).pathname });
  step("drawing a cycle in a dag leaves it a dag, and the reference's refusal is shown");

  await page.locator(".react-flow__pane").click({ position: { x: 20, y: 20 } });
  await t("change-kind").click();
  await t("budget-n").fill("6");
  await t("confirm-kind").click();
  await page.waitForFunction(() => document.querySelector('[data-testid="kind-heading"]')?.textContent?.startsWith("MESH"));
  assert.doesNotMatch(await t("check-load").innerText(), /cycle/);
  const asMesh = JSON.parse(await save());
  assert.deepEqual([asMesh.kind, asMesh.budget.n], ["mesh", 6]);
  step("changing the kind is an explicit act that carries a budget, and the cycle is then allowed");

  // ---- the mesh ----
  await example("mesh");
  assert.match(await t("kind-heading").innerText(), /^MESH/);
  assert.match(await t("check-load").innerText(), /reports nothing/);
  assert.equal(await t("canonical-digest").innerText(), expected.mesh.canonical_digest);
  assert.equal(await save(), expected.mesh.canonical);
  await page.waitForTimeout(400);
  await inView();
  await page.screenshot({ path: new URL("mesh.png", out).pathname });
  step("the reference's mesh opens and saves, with the native digest");

  // ---- an edit through the forms: a chosen edge made computed leaves an orchestrator with nothing to choose ----
  await page.getByRole("row", { name: /^e1 / }).click();
  await choose("Kind", "computed: the mechanism fires it when its guard holds");
  await page.getByRole("row", { name: /^e2 / }).click();
  await choose("Kind", "computed: the mechanism fires it when its guard holds");
  await page.getByText("an orchestrator and no chosen edge").waitFor();
  assert.equal(await page.getByText("CHOSEN ◇").count(), 0);
  step("an edit made from the outline and the forms alone reaches the file, and the reference judges the result");

  // ---- a file the reference refuses is drawn, marked refused, and cannot be saved as a workflow ----
  await page.locator('input[type="file"]').setInputFiles({ name: "overlay.mesh.json", mimeType: "application/json", buffer: readFileSync(at("../fixtures/defect-overlay-field.workflow.json")) });
  await page.getByText("No canonical bytes").waitFor();
  assert.match(await t("check-parse").innerText(), /^REFUSED.*lease/s);
  assert.match(await t("check-load").innerText(), /^NOT RUN/);
  assert.equal(await page.locator(".react-flow__node").count(), 3);
  assert.equal(await t("save").isDisabled(), true);
  await page.screenshot({ path: new URL("refused-overlay-field.png", out).pathname });
  step("a mesh with the overlay's lease field is drawn, shown as refused at parse, not checked, and not savable as a workflow");

  assert.deepEqual(problems, [], "console errors");
  assert.deepEqual(elsewhere, [], "requests to another origin");
  step("no console error, and no request to any origin but the page's own");
} finally {
  await browser.close();
  server.kill();
}
console.log(`\n${steps.length} steps passed. Screenshots in editor/tests/out/.`);
process.exit(0);
