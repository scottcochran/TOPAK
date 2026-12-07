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
  const watch = (pg) => {
    pg.on("console", (m) => m.type() === "error" && problems.push(m.text()));
    pg.on("pageerror", (e) => problems.push(String(e)));
    pg.on("request", (r) => !r.url().startsWith(ORIGIN) && !r.url().startsWith("data:") && !r.url().startsWith("blob:") && elsewhere.push(r.url()));
  };
  watch(page);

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

  // ---- a rename leaves the picture as it was, and a seat's label says only what the rules say ----
  const boxes = async () => {
    const out = {};
    for (const n of await page.locator(".react-flow__node").all()) out[await n.getAttribute("data-id")] = await n.boundingBox();
    return out;
  };
  const rename = async (to) => {
    await page.getByRole("textbox", { name: "Name", exact: true }).fill(to);
    await page.keyboard.press("Enter");
    await page.locator(`.react-flow__node[data-id="${to}"]`).waitFor();
    await page.waitForTimeout(400);
  };
  // Node c is dragged first, so that a layout computed again would show: it would put c back.
  const tidyWas = await boxes();
  await page.mouse.move(tidyWas.c.x + 60, tidyWas.c.y + 10);
  await page.mouse.down();
  await page.mouse.move(tidyWas.c.x + 60, tidyWas.c.y - 30, { steps: 8 });
  await page.mouse.up();
  await page.locator('.react-flow__node[data-id="b"]').click();
  const { b: bWas, ...othersWere } = await boxes();
  assert.notDeepEqual(othersWere.c, tidyWas.c);
  await rename("review");
  const { review, ...others } = await boxes();
  assert.deepEqual(review, bWas);
  assert.deepEqual(others, othersWere);
  await rename("b");
  assert.deepEqual(await boxes(), { b: bWas, ...othersWere });
  assert.equal(await save(), saved);
  await page.getByRole("combobox", { name: "Seat", exact: true }).click();
  const seatLabels = await page.getByRole("option").allInnerTexts();
  assert.ok(seatLabels.includes("wb · thinker, run"), seatLabels.join("; "));
  assert.ok(!seatLabels.some((l) => /undefined/.test(l)), seatLabels.join("; "));
  await page.keyboard.press("Escape");
  await page.getByRole("listbox").waitFor({ state: "detached" });
  await page.getByRole("button", { name: "Tidy layout" }).click();
  await page.waitForTimeout(400);
  assert.deepEqual(await boxes(), tidyWas);
  step("a rename, and renaming back, moves no node and leaves the same bytes; a seat's label has no rung the rules do not give");

  // ---- the canvas in a window of its own ----
  // Node b sits below every other node: true after the drag below, and of no layout the editor computes.
  const bLowest = async (pg) => {
    const box = (id) => pg.locator(`.react-flow__node[data-id="${id}"]`).boundingBox();
    const b = await box("b");
    for (const id of ["s", "c", "j"]) {
      const o = await box(id);
      if (b.y < o.y + o.height) return false;
    }
    return true;
  };
  const undock = async () => {
    const [w] = await Promise.all([context.waitForEvent("page"), t("undock-canvas").click()]);
    watch(w);
    await w.waitForSelector(".react-flow__node");
    return w;
  };
  let canvas = await undock();
  await t("canvas-undocked").waitFor();
  assert.equal(await page.locator(".react-flow").count(), 0);
  assert.equal(await canvas.locator(".react-flow__node").count(), 4);
  assert.equal(await canvas.locator(".react-flow__edge").count(), 4);
  assert.match(await canvas.getByTestId("kind-heading").innerText(), /^DAG/);
  await canvas.getByTestId("draft-banner").waitFor();
  await assert.rejects(canvas.getByRole("button", { name: /^(run|deploy|load|grant|vote|approve|open|save)\b/i }).first().waitFor({ timeout: 300 }));
  await canvas.screenshot({ path: new URL("canvas-window.png", out).pathname });
  step("the canvas undocks into its own window, which draws the same file and has no control that opens, saves or decides");

  await canvas.locator('.react-flow__node[data-id="b"]').click();
  await page.getByText("Node b: one round of one cell").waitFor();
  const outward = canvas.locator('.react-flow__node[data-id="b"]').getByText("reaches outward");
  assert.equal(await outward.count(), 0);
  await page.getByRole("checkbox", { name: "reaches outward" }).check();
  await outward.waitFor();
  await page.getByRole("checkbox", { name: "reaches outward" }).uncheck();
  await outward.waitFor({ state: "detached" });
  await page.getByRole("row", { name: /^e1 / }).click();
  await canvas.locator(".react-flow__edge.selected").waitFor();
  assert.equal(await save(), saved);
  step("a pick in the canvas's window reaches the forms, and an edit in the forms reaches the canvas's window");

  assert.equal(await bLowest(canvas), false);
  const grip = await canvas.locator('.react-flow__node[data-id="b"]').boundingBox();
  await canvas.mouse.move(grip.x + 140, grip.y + 12);
  await canvas.mouse.down();
  await canvas.mouse.move(grip.x + 140, grip.y + 500, { steps: 12 });
  await canvas.mouse.up();
  assert.equal(await bLowest(canvas), true);
  await Promise.all([canvas.waitForEvent("close"), canvas.getByTestId("dock-canvas").click()]);
  await page.waitForSelector(".react-flow__node");
  assert.equal(await page.locator(".react-flow__node").count(), 4);
  assert.equal(await bLowest(page), true);
  step("docking closes the window and puts the canvas back, with a node where it was dragged to");

  canvas = await undock();
  assert.equal(await bLowest(canvas), true);
  await canvas.close();
  await page.waitForSelector(".react-flow__node");
  assert.equal(await bLowest(page), true);
  await page.getByRole("button", { name: "Tidy layout" }).click();
  await page.waitForFunction(() => document.querySelectorAll(".react-flow__node").length === 4);
  await page.waitForTimeout(400);
  assert.equal(await bLowest(page), false);
  await inView();
  assert.equal(await save(), saved);
  step("closing the canvas's window docks it, and the file is the same bytes after all of it");

  const stray = await context.newPage();
  watch(stray);
  await stray.goto(`${ORIGIN}/?canvas`);
  await stray.getByTestId("canvas-alone").waitFor();
  await stray.close();
  step("the canvas's page, opened with no editor window behind it, says so and draws nothing");

  // ---- authoring in the canvas: the menu and the keys ----
  const node = (id, pg = page) => pg.locator(`.react-flow__node[data-id="${id}"]`);
  const count = (what, pg = page) => pg.locator(`.react-flow__${what}`).count();
  const sWas = await node("s").boundingBox();
  const pane = await page.locator(".react-flow__pane").boundingBox();
  await page.locator(".react-flow__pane").click({ button: "right", position: { x: 200, y: 60 } });
  await page.getByRole("menuitem", { name: /^Add a node here/ }).click();
  await node("n1").waitFor();
  await page.getByText("Node n1: one round of one cell").waitFor();
  await page.waitForTimeout(300);
  const n1 = await node("n1").boundingBox();
  assert.ok(Math.abs(n1.x + n1.width / 2 - (pane.x + 200)) < 8, "the new node is not under the pointer, across");
  assert.ok(Math.abs(n1.y + n1.height / 2 - (pane.y + 60)) < 8, "the new node is not under the pointer, down");
  assert.deepEqual(await node("s").boundingBox(), sWas);
  step("a right click on the empty canvas offers a node there, and adding it moves no other node");

  await node("n1").click({ button: "right" });
  await page.getByRole("menuitem", { name: /^Add an edge from n1…/ }).waitFor();
  await page.waitForTimeout(300);
  await page.screenshot({ path: new URL("canvas-menu.png", out).pathname, clip: { x: 400, y: 80, width: 900, height: 520 } });
  await page.getByRole("menuitem", { name: /^Add an edge from n1…/ }).click();
  await t("linking").waitFor();
  await node("j").click();
  await t("linking").waitFor({ state: "detached" });
  await page.locator(".react-flow__edge.selected").waitFor();
  assert.equal(await count("edge"), 5);
  await page.locator('[data-edge="e5"]').click({ button: "right" });
  await page.getByRole("menuitem", { name: /^Make it chosen/ }).click();
  await page.waitForFunction(() => document.querySelector('[data-edge="e5"]')?.textContent?.includes("CHOSEN"));
  await page.keyboard.press("k");
  await page.waitForFunction(() => document.querySelector('[data-edge="e5"]')?.textContent?.includes("computed"));
  step("a node's menu starts an edge and a click on another node ends it; the edge's menu and K change its kind");

  await page.keyboard.press("Delete");
  await page.waitForFunction(() => document.querySelectorAll(".react-flow__edge").length === 4);
  await page.keyboard.press("Control+z");
  await page.waitForFunction(() => document.querySelectorAll(".react-flow__edge").length === 5);
  await page.keyboard.press("Control+Shift+z");
  await page.waitForFunction(() => document.querySelectorAll(".react-flow__edge").length === 4);
  await page.keyboard.press("Control+z");
  await node("n1").click();
  await page.keyboard.press("s");
  await node("n1").getByText("sink").waitFor();
  await page.keyboard.press("e");
  await t("linking").waitFor();
  await page.keyboard.press("Escape");
  await t("linking").waitFor({ state: "detached" });
  const n1Was = await node("n1").boundingBox();
  await page.keyboard.press("Backspace");
  await node("n1").waitFor({ state: "detached" });
  assert.equal(await count("edge"), 4);
  await page.keyboard.press("Control+z");
  await node("n1").waitFor();
  assert.equal(await count("edge"), 5);
  assert.deepEqual(await node("n1").boundingBox(), n1Was);
  await page.keyboard.press("Control+y");
  await node("n1").waitFor({ state: "detached" });
  assert.equal(await save(), saved);
  await t("canvas-frame").focus();
  await page.keyboard.press("?");
  await page.getByRole("dialog", { name: "Keys in the canvas" }).waitFor();
  await page.keyboard.press("Escape");
  await page.getByRole("dialog").waitFor({ state: "detached" });
  step("Delete, undo and redo, S, E and Esc act from the keys; an undo brings a deleted node back where it was; with the node gone again the file is the same bytes");

  canvas = await undock();
  await canvas.keyboard.press("n");
  await node("n1", canvas).waitFor();
  await page.getByText("Node n1: one round of one cell").waitFor();
  await node("n1", canvas).click({ button: "right" });
  await canvas.getByRole("menuitem", { name: /^Delete node n1/ }).click();
  await node("n1", canvas).waitFor({ state: "detached" });
  await canvas.keyboard.press("Control+z");
  await node("n1", canvas).waitFor();
  await canvas.keyboard.press("Control+z");
  await node("n1", canvas).waitFor({ state: "detached" });
  await Promise.all([canvas.waitForEvent("close"), canvas.getByTestId("dock-canvas").click()]);
  await page.waitForSelector(".react-flow__node");
  await page.getByRole("button", { name: "Tidy layout" }).click();
  await page.waitForTimeout(400);
  await inView();
  assert.equal(await save(), saved);
  step("the same keys and menu act in the canvas's own window, on the file the editor's window holds");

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
