// The running helper, asked as the page asks it (ADR-0082 §2 L-3, §5 V-1 to V-4; Proposed).
//
//   npm run helper:build && npm run build && node --test tests/helper.test.mjs
//
// V-1 and V-2 need the pinned OPA: the binary tools/install-opa.sh fetches, or docker for the pinned image. Where
// neither is here the test holds the helper to saying NOT RUN, and says that it could show no more.
// V-4's two programs are asked only with TOPAK_EDITOR_V4=1: the first needs docker, the second builds the
// reference's engine.
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { cpSync, existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, realpathSync, rmSync, symlinkSync, unlinkSync, writeFileSync } from "node:fs";
import http from "node:http";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { after, before, test } from "node:test";

const here = new URL("../", import.meta.url).pathname;
const repo = realpathSync(join(here, ".."));
const bin = join(here, "helper/target/release/topak-editor-helper");
const dist = join(here, "dist");
assert.ok(existsSync(bin), "build the helper first: npm run helper:build");
assert.ok(existsSync(join(dist, "index.html")), "build the page first: npm run build");

const running = [];
async function start(root) {
  const child = spawn(bin, ["--root", root, "--dist", dist, "--port", "0"], { stdio: ["ignore", "pipe", "inherit"] });
  running.push(child);
  const line = await new Promise((ok, bad) => {
    child.stdout.once("data", (d) => ok(String(d)));
    child.once("exit", (c) => bad(new Error(`the helper exited with ${c}`)));
  });
  const port = Number(/127\.0\.0\.1:(\d+)/.exec(line)[1]);
  return { port, origin: `http://127.0.0.1:${port}` };
}

/** One request, with exactly the headers given. `fetch` cannot set Host or Origin, and this can. */
function request(h, method, path, headers = {}, body) {
  return new Promise((ok, bad) => {
    const r = http.request({ host: "127.0.0.1", port: h.port, method, path, headers: { Host: `127.0.0.1:${h.port}`, ...headers } }, (res) => {
      let text = "";
      res.on("data", (d) => (text += d));
      res.on("end", () => ok({ status: res.statusCode, headers: res.headers, text, json: () => JSON.parse(text) }));
    });
    r.on("error", bad);
    r.end(body);
  });
}
const mark = { "X-Topak-Editor": "1" };
const post = (h, path, value, extra = {}) =>
  request(h, "POST", path, { ...mark, "Content-Type": "application/json", Origin: h.origin, ...extra }, JSON.stringify(value));
const check = async (h, name, dir, rules = null) => (await post(h, "/api/check", { check: name, dir, rules })).json();

let own, planted, scratch, tree;
before(async () => {
  own = await start(repo);
  tree = (await request(own, "GET", "/api/tree", mark)).json();
  // A second tree, with the first's programs and pin and with bundles this test writes. The first is not written.
  scratch = realpathSync(mkdtempSync(join(tmpdir(), "topak-editor-helper-")));
  for (const f of ["tools/OPA-PIN", "tools/opa", "editor/scripts/opa-image.sh"]) cpSync(join(repo, f), join(scratch, f));
  if (existsSync(join(repo, `tools/opa-${tree.opa.release}`))) symlinkSync(join(repo, `tools/opa-${tree.opa.release}`), join(scratch, `tools/opa-${tree.opa.release}`));
  cpSync(join(repo, "policies"), join(scratch, "good"), { recursive: true });
  cpSync(join(repo, "policies"), join(scratch, "unparsed"), { recursive: true });
  writeFileSync(join(scratch, "unparsed/planted.rego"), "package planted\n\nallow if {\n");
  cpSync(join(repo, "policies"), join(scratch, "failing"), { recursive: true });
  writeFileSync(join(scratch, "failing/planted_test.rego"), "package planted_test\n\ntest_planted if {\n\t1 == 2\n}\n");
  mkdirSync(join(scratch, "outside"));
  planted = await start(scratch);
});
after(() => {
  for (const c of running) c.kill();
  rmSync(scratch, { recursive: true, force: true });
});

test("it says what tree it reads, and that it writes nothing", () => {
  assert.equal(tree.helper, "topak-editor-helper");
  assert.equal(tree.root, repo);
  assert.equal(tree.writes, false);
  assert.deepEqual(tree.checks, ["V-1", "V-2", "V-3", "V-4.build", "V-4.engines"]);
  assert.ok(["binary", "image", "none"].includes(tree.opa.how));
});

test("it serves the built page, with a policy that keeps the page to its own origin", async () => {
  const r = await request(own, "GET", "/");
  assert.equal(r.status, 200);
  assert.match(r.headers["content-type"], /^text\/html/);
  assert.match(r.headers["content-security-policy"], /connect-src 'self'/);
  assert.equal(r.headers["access-control-allow-origin"], undefined);
  assert.equal(r.text, readFileSync(join(dist, "index.html"), "utf8"));
  for (const path of ["/../package.json", "/..%2fpackage.json", "/assets/../../package.json", "/.gitignore-not-here"]) {
    assert.equal((await request(own, "GET", path)).status, 404, path);
  }
});

test("the revision is the name of the tarball the tree tracks", async () => {
  const b = (await post(own, "/api/bundle", { dir: "policies" })).json();
  assert.deepEqual(readdirSync(join(repo, "mechanism/bundles")).filter((f) => f.endsWith(".tar.gz")), [`${b.revision}.tar.gz`]);
  assert.equal(b.tarball, true);
  assert.deepEqual(b.files.filter((f) => f.kind === "test").map((f) => f.path), ["actuate_test.rego", "bundle_test.rego", "tool_invocation_test.rego"]);
  // the same sources in another tree are the same revision, and one more source is another
  assert.equal((await post(planted, "/api/bundle", { dir: "good" })).json().revision, b.revision);
  assert.notEqual((await post(planted, "/api/bundle", { dir: "unparsed" })).json().revision, b.revision);
  assert.equal((await post(planted, "/api/bundle", { dir: "failing" })).json().revision, b.revision, "a test is not in the revision");
});

test("a request that is not the helper's own page is refused", async () => {
  const body = JSON.stringify({ check: "V-3", dir: "policies" });
  const json = { "Content-Type": "application/json" };
  const refused = [
    ["another name for the address", () => request(own, "GET", "/api/tree", { ...mark, Host: `evil.example:${own.port}` })],
    ["another name, for the page", () => request(own, "GET", "/", { Host: "evil.example" })],
    ["no mark", () => request(own, "GET", "/api/tree")],
    ["another origin", () => request(own, "POST", "/api/check", { ...mark, ...json, Origin: "http://evil.example" }, body)],
    ["the other helper's origin", () => request(own, "POST", "/api/check", { ...mark, ...json, Origin: planted.origin }, body)],
    ["no origin on a POST", () => request(own, "POST", "/api/check", { ...mark, ...json }, body)],
    ["a form's content type", () => request(own, "POST", "/api/check", { ...mark, "Content-Type": "text/plain", Origin: own.origin }, body)],
    ["another site", () => request(own, "GET", "/api/tree", { ...mark, "Sec-Fetch-Site": "cross-site" })],
    ["asking first, as a page of another origin must", () => request(own, "OPTIONS", "/api/check", { Origin: "http://evil.example", "Access-Control-Request-Method": "POST", "Access-Control-Request-Headers": "x-topak-editor" })],
  ];
  for (const [what, go] of refused) {
    const r = await go();
    assert.equal(r.status, 403, what);
    assert.equal(r.headers["access-control-allow-origin"], undefined, what);
  }
  assert.equal((await request(own, "GET", "/api/check", mark)).status, 404);
  assert.equal((await post(own, "/api/check", "not an object")).status, 400);
  assert.equal((await request(own, "POST", "/api/bundle", { ...mark, "Content-Type": "application/json", Origin: own.origin }, "x".repeat(70000))).status, 400);
});

test("a directory outside the tree is not read, and a check on one is not run", async () => {
  symlinkSync(join(scratch, "outside"), join(scratch, "good/link"));
  for (const dir of ["..", "../outside", "/etc", "good/../../outside", "good/link/..", "nowhere", ""]) {
    assert.equal((await post(planted, "/api/bundle", { dir })).status, 400, dir);
    const o = await check(planted, "V-3", dir);
    assert.equal(o.status, "not_run", dir);
  }
  unlinkSync(join(scratch, "good/link"));
  assert.equal((await check(planted, "V-9", "good")).status, "not_run");
});

test("V-3 is clean on the tree's allowlist and refuses a planted field", async () => {
  const o = await check(own, "V-3", "policies");
  assert.equal(o.status, "clean", o.output);
  assert.equal(o.programs[0].name, "mechanism/crates/topak-bundle/src/allowlist.rs");
  assert.match(o.programs[0].note, /the tree's file is the same/);
  const data = JSON.parse(readFileSync(join(scratch, "good/data.json"), "utf8"));
  Object.values(data.topak.tools)[0].planted = 1;
  mkdirSync(join(scratch, "badlist"));
  writeFileSync(join(scratch, "badlist/data.json"), JSON.stringify(data));
  const bad = await check(planted, "V-3", "badlist");
  assert.equal(bad.status, "refused");
  assert.match(bad.output, /planted/);
});

test("V-1 and V-2 run the pinned OPA, and refuse a planted defect", async (t) => {
  if (tree.opa.how === "none") {
    for (const name of ["V-1", "V-2"]) {
      const o = await check(own, name, "policies");
      assert.equal(o.status, "not_run");
      assert.match(o.summary, /no pinned OPA/);
    }
    t.diagnostic(`NO PINNED OPA HERE, so only NOT RUN was shown: ${tree.opa.says}`);
    return;
  }
  t.diagnostic(`OPA ${tree.opa.release} as ${tree.opa.how}`);
  const pin = (o) => o.programs.find((p) => p.name === "tools/OPA-PIN");
  const v1 = await check(own, "V-1", "policies");
  assert.equal(v1.status, "clean", v1.output);
  assert.equal(v1.command, "opa check policies".replace("opa", tree.opa.how === "binary" ? "tools/opa" : "opa"));
  assert.ok(pin(v1));
  const v2 = await check(own, "V-2", "policies");
  assert.equal(v2.status, "clean", v2.output);
  assert.match(v2.output, /PASS: \d+\/\d+/);
  assert.equal(v2.revision, v1.revision);

  // a source that does not parse: V-1 refuses, and so does V-2, which cannot load it
  const unparsed = await check(planted, "V-1", "unparsed");
  assert.equal(unparsed.status, "refused", unparsed.output);
  assert.match(unparsed.output, /planted\.rego/);
  assert.notEqual(unparsed.exit, 0);
  // a test that fails: V-1 is clean, since the sources parse, and V-2 refuses
  assert.equal((await check(planted, "V-1", "failing")).status, "clean");
  const failing = await check(planted, "V-2", "failing");
  assert.equal(failing.status, "refused", failing.output);
  assert.match(failing.output, /test_planted/);
  // and the same sources in the second tree are clean, so the refusals above are the plants'
  assert.equal((await check(planted, "V-2", "good")).status, "clean");
});

test("V-4 runs the reference's two programs", { skip: process.env.TOPAK_EDITOR_V4 ? false : "set TOPAK_EDITOR_V4=1: needs docker and a build of the reference's engine" }, async (t) => {
  const build = await check(own, "V-4.build", "policies");
  assert.notEqual(build.status, "not_run", build.summary);
  assert.equal(build.command, "mechanism/scripts/check-bundle.sh policies");
  assert.equal(build.status === "clean", build.exit === 0);
  assert.equal(build.status === "clean", /^ok\s/m.test(build.output), build.output);
  t.diagnostic(`V-4.build ${build.status}: ${build.summary}`);

  const engines = await check(own, "V-4.engines", "policies");
  assert.notEqual(engines.status, "not_run", engines.summary);
  assert.equal(engines.command, "python3 mechanism/scripts/compare-engines.py --policies policies --strict");
  const counts = /linked engine\s+same (\d+) · ERROR (\d+) · DIFFERS (\d+)/.exec(engines.output);
  assert.ok(counts, engines.output);
  // --strict: clean only when the linked engine raised no error and decided nothing differently
  assert.equal(engines.status === "clean", counts[2] === "0" && counts[3] === "0" && engines.exit === 0, engines.output);
  t.diagnostic(`V-4.engines ${engines.status}: same ${counts[1]}, ERROR ${counts[2]}, DIFFERS ${counts[3]}`);

  // the second tree holds neither program, and saying so is not a pass
  for (const name of ["V-4.build", "V-4.engines"]) {
    const o = await check(planted, name, "good");
    assert.equal(o.status, "not_run");
    assert.match(o.summary, /does not hold the program/);
  }
});
