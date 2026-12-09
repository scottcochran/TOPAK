#!/usr/bin/env python3
"""Does the engine the mechanism links answer as OPA's own evaluator does, on every input the bundle's tests use?

    scripts/compare-engines.py [--policies DIR] [--bundle FILE] [--strict]

`opa test` runs a bundle's tests on OPA's evaluator, over the sources. The mechanism does not: its local
fallback runs the bundle's compiled policy.wasm on the opa-wasm engine topak-bundle links. A bundle whose tests
pass can therefore still answer differently where it is enforced. This program asks both the same questions.

What it does:
  1. Runs the bundle's own tests (`opa test`), and says how many passed.
  2. Draws the cases out of the tests. A case is one `with input as ...` in a test rule, with the values of any
     `with data.<path> as ...` beside it. The values are computed by OPA from the test's own text, so a test
     that builds its input with a function or a local variable gives the case it really uses.
  3. Asks OPA's evaluator for the entrypoint's value on each case (`data.topak.bundle.allow`).
  4. Asks the linked engine for the same, on the tracked bundle for the sources' revision
     (the `engine_cases` example of topak-bundle).
  5. Compares. Three outcomes for a case:
       same      both allow, or both do not.
       ERROR     the linked engine raised an error where OPA's evaluator answered. The mechanism turns an error
                 into a refusal, so nothing is admitted that should not be. The reason for the refusal is lost.
       DIFFERS   one allows and the other does not.
     A statement in a test whose case could not be drawn out is listed as NOT COMPARED, and is not counted as same.

Exit status: 1 if any case DIFFERS, a test fails, or a case allowed by OPA's evaluator raises an error at the
linked engine. With --strict, 1 on any ERROR as well. Otherwise 0.

OPA is tools/opa, which runs the build tools/OPA-PIN names and refuses another. The linked engine is built by
cargo from this workspace's lock.
"""
import argparse
import base64
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent.parent
ROOT = HERE.parent
OPA = str(ROOT / "tools" / "opa")
ENTRY = "data.topak.bundle.allow"


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def text_of(node):
    return base64.b64decode(node["location"]["text"]).decode()


def revision(policies):
    """The bundle's content revision, as scripts/build-bundle.sh computes it."""
    files = sorted(
        (str(p.relative_to(policies)) for p in policies.rglob("*")
         if p.is_file() and ((p.suffix == ".rego" and not p.name.endswith("_test.rego")) or p.name == "data.json")),
        key=lambda s: ("./" + s).encode(),
    )
    h = hashlib.sha256()
    for f in files:
        h.update(("./" + f).encode() + b"\0" + (policies / f).read_bytes() + b"\0")
    return h.hexdigest()


def cause(error):
    """One line for an engine error: the rule it was in, and what the engine said last."""
    lines = error.strip().splitlines()
    frames = [ln.split("!", 1)[1].split(":")[0].strip() for ln in lines if "!" in ln and " - " in ln]
    rule = next((f.split("g0.", 1)[1] for f in frames if f.startswith("g0.")), None)
    last = lines[-1].rsplit(": ", 1)[-1].strip() if lines else ""
    return (f"in {rule}: {last}" if rule else (lines[0] if lines else "no message"))[:110]


def generated(test_file):
    """A module in the test file's package with one rule for each `with input as` statement of each test rule.

    The rule repeats the statements of the test that come before it and carry no `with`, so that a local variable
    has the value the test gives it, and then binds the case and OPA's answer for it."""
    r = run([OPA, "parse", "--format", "json", "--json-include", "locations", str(test_file)])
    if r.returncode:
        sys.exit(f"opa parse {test_file}: {r.stderr.strip()}")
    ast = json.loads(r.stdout)
    package = ".".join(t["value"] for t in ast["package"]["path"][1:])
    out = [f"package {package}", ""]
    for imp in ast.get("imports", []):
        path = ".".join(str(t["value"]) for t in imp["path"]["value"])
        out.append(f"import {path}" + (f" as {imp['alias']}" if imp.get("alias") else ""))
    wanted = []
    for rule in ast.get("rules", []):
        head = rule["head"]
        name = head["ref"][0]["value"] if head.get("ref") else head.get("name", "")
        if not name.startswith("test_"):
            continue
        before, n = [], 0
        for expr in rule["body"]:
            withs = expr.get("with")
            if not withs:
                before.append(text_of(expr))
                continue
            n += 1
            ident = f"{test_file.name}:{name}:{n}"
            given_input, given_data = None, []
            for w in withs:
                target = text_of(w["target"])
                if target == "input":
                    given_input = text_of(w["value"])
                elif target.startswith("data."):
                    given_data.append((target[len("data."):], text_of(w["value"])))
                else:
                    given_data.append((None, target))
            if given_input is None or any(path is None for path, _ in given_data):
                wanted.append((ident, "the statement replaces something other than input and data"))
                continue
            wanted.append((ident, None))
            lines = list(before) + [f"__i := {given_input}"]
            lines += [f"__d{k} := {value}" for k, (_, value) in enumerate(given_data)]
            replaced = " ".join(f"with data.{path} as __d{k}" for k, (path, _) in enumerate(given_data))
            lines.append(f"__o := {ENTRY} with input as __i {replaced}".rstrip())
            data = ", ".join(f"{json.dumps(path)}: __d{k}" for k, (path, _) in enumerate(given_data))
            body = "\n\t".join(lines)
            out.append(
                f"\n__topak_case contains {{\"id\": {json.dumps(ident)}, \"input\": __i, "
                f"\"data\": {{{data}}}, \"opa\": __o}} if {{\n\t{body}\n}}"
            )
    return package, "\n".join(out) + "\n", wanted


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--policies", default=str(ROOT / "policies"))
    ap.add_argument("--bundle", help="the bundle tarball; default: mechanism/bundles/<revision>.tar.gz")
    ap.add_argument("--strict", action="store_true", help="exit 1 on any ERROR, not only on one that loses an allow")
    args = ap.parse_args()
    policies = pathlib.Path(args.policies).resolve()
    rev = revision(policies)
    bundle = pathlib.Path(args.bundle) if args.bundle else HERE / "bundles" / f"{rev}.tar.gz"
    if not bundle.is_file():
        sys.exit(f"no bundle at {bundle}: build it with scripts/build-bundle.sh")

    version = run([OPA, "version"])
    if version.returncode:
        sys.exit(version.stderr.strip())
    print(f"opa                 {version.stdout.splitlines()[0].split(': ')[1]} (tools/OPA-PIN)")
    print(f"policies            {policies.relative_to(ROOT) if policies.is_relative_to(ROOT) else policies}, revision {rev[:16]}")
    print(f"bundle              {bundle.name[:16]}….tar.gz, sha256 {hashlib.sha256(bundle.read_bytes()).hexdigest()[:16]}")

    # 1. the bundle's own tests
    t = run([OPA, "test", "--format", "json", str(policies)])
    tests = json.loads(t.stdout) if t.stdout.strip() else []
    failed = [x["name"] for x in tests if x.get("fail") or x.get("error")]
    print(f"opa test            {len(tests) - len(failed)} of {len(tests)} pass" + (f"; FAILED: {', '.join(failed)}" if failed else ""))

    # 2 and 3. the cases, and OPA's evaluator on each
    cases, wanted = {}, []
    with tempfile.TemporaryDirectory() as tmp:
        for test_file in sorted(policies.rglob("*_test.rego")):
            package, module, want = generated(test_file)
            wanted += want
            if not any(reason is None for _, reason in want):
                continue
            gen = pathlib.Path(tmp) / f"cases_{test_file.stem}.rego"
            gen.write_text(module)
            r = run([OPA, "eval", "--format", "json", "-d", str(policies), "-d", str(gen), f"data.{package}.__topak_case"])
            if r.returncode:
                sys.exit(f"opa eval on the cases of {test_file.name}: {r.stderr.strip() or r.stdout.strip()}")
            for c in json.loads(r.stdout)["result"][0]["expressions"][0]["value"]:
                cases[c["id"]] = c

        # 4. the linked engine, on each distinct case
        distinct = {}
        for ident, c in sorted(cases.items()):
            key = json.dumps([c["input"], c["data"]], sort_keys=True)
            distinct.setdefault(key, {"id": key, "input": c["input"], "data": c["data"], "ids": []})["ids"].append(ident)
        asked = pathlib.Path(tmp) / "cases.json"
        asked.write_text(json.dumps([{k: v for k, v in d.items() if k != "ids"} for d in distinct.values()]))
        cargo = ["cargo", "run", "--quiet", "--release", "--locked", "-p", "topak-bundle", "--example", "engine_cases", "--",
                 str(bundle), str(asked)]
        e = run(cargo, cwd=str(HERE))
        if e.returncode:
            sys.exit(f"the linked engine did not run: {e.stderr.strip()[-2000:]}")
        answered = json.loads(e.stdout)
    if answered["revision"] != rev:
        sys.exit(f"the bundle is revision {answered['revision'][:16]}, and the sources are {rev[:16]}")
    engine = {a["id"]: a for a in answered["answers"]}

    # 5. compare
    rows, counts = [], {"same": 0, "ERROR": 0, "DIFFERS": 0}
    lost_allow = 0
    for key, d in distinct.items():
        opa = cases[d["ids"][0]]["opa"] is True
        a = engine[key]
        if "error" in a:
            verdict, said = "ERROR", "error: " + cause(a["error"])
            lost_allow += opa
        else:
            verdict, said = ("same" if a["allow"] == opa else "DIFFERS"), ("allow" if a["allow"] else "no allow")
        counts[verdict] += 1
        rows.append((verdict, "allow" if opa else "no allow", said, d["ids"]))
    not_compared = [(i, reason or "OPA gave no value for the case: a statement before it does not hold") for i, reason in wanted
                    if reason is not None or i not in cases]

    print(f"statements          {len(wanted)} `with` statements in {len(tests)} tests; {len(cases)} drawn out, "
          f"{len(distinct)} distinct cases, {len(not_compared)} NOT COMPARED")
    print(f"linked engine       same {counts['same']} · ERROR {counts['ERROR']} · DIFFERS {counts['DIFFERS']}")
    print()
    for verdict, opa, said, ids in sorted(rows, key=lambda r: (["DIFFERS", "ERROR", "same"].index(r[0]), r[3][0])):
        if verdict == "same":
            continue
        print(f"{verdict:8} OPA: {opa:9} linked engine: {said}")
        for i in ids:
            print(f"           {i}")
    for i, reason in not_compared:
        print(f"NOT COMPARED  {i}: {reason}")
    if counts["ERROR"]:
        print()
        print(f"An ERROR is refused by the mechanism, so it admits nothing. {lost_allow} of the {counts['ERROR']} "
              f"would have been allowed by OPA's evaluator.")
    bad = bool(failed) or counts["DIFFERS"] or lost_allow or (args.strict and counts["ERROR"])
    print()
    print("THE ENGINES DO NOT AGREE" if bad else
          ("the engines agree on every decision; the linked engine loses the reason where it raises an error"
           if counts["ERROR"] else "the engines agree"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
