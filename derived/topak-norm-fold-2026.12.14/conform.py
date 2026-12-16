#!/usr/bin/env python3
"""Compares the steps fold.py takes with the steps spec/NormFold.tla takes. AN ILLUSTRATION.
2026.12.14 · derived/topak-norm-fold-2026.12.14/

Why this file exists: fold.py and spec/NormFold.tla each state the fold of ADR-0086, and norms.rego and the
module each state the rule of ADR-0085 §4. Tests of one say nothing of the other. This runs both from the same
start, under the module's table and the module's bounds, and compares every state reached and every step taken:

  the module   TLC explores Spec at Mut = "none" and dumps its state graph, each step labelled with the action
               that took it. Each state is projected onto what the program holds: the grant ordinal, the entries
               (norm label, labeller, record, grant, state), the evidence and the count of records. The ghosts
               (tr, via, all) and the round number are dropped.
  the program  A breadth-first search over fold.py with the module's steps: a record, an admit of each action
               norms.rego does not refuse on what the fold lifts, a successor grant with each dispensation the
               fold accepts, evidence, the seat's own report, and a seating. The policy is the pinned OPA
               image's, over module-table.json, which is the module's table as bundle data.

A step is (state before, action name, state after), and a step that changes nothing is left out on both sides.
Equal sets say that, at these bounds, the program with the policy and the module reach the same states by the
same steps. The action's arguments are not compared, and nothing is said past the bounds or of another table.

Run: python3 conform.py --jar <tla2tools.jar> [--java <java>] [MaxSkip=2 ...]    (needs Docker and Java)
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fold      # noqa: E402
import policy    # noqa: E402

SPEC = os.path.join(policy.ROOT, "spec")
TABLE_FILE = os.path.join(HERE, "module-table.json")
DEFAULTS = {"MaxGrant": 4, "MaxRaise": 2, "MaxSkip": 1, "H": 2}
ROWS = ("m", "d", "c", "t")
ACTIONS = ("Consult", "Actuate", "Report")
KIND = "covered-to-the-seal"
BY = {"o": ("o", "cell-observer"), "mech": ("mech", "mechanism")}


def d16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


# --- the module's states ------------------------------------------------------------------------------

TOKEN = re.compile(r'\s*(\|->|<<|>>|[{}\[\],]|"[^"]*"|-?\d+|[A-Za-z_][A-Za-z_0-9]*)')


def parse_value(text):
    toks = TOKEN.findall(text)
    pos = [0]

    def value():
        t = toks[pos[0]]
        pos[0] += 1
        if t == "{":
            out = []
            while toks[pos[0]] != "}":
                out.append(value())
                if toks[pos[0]] == ",":
                    pos[0] += 1
            pos[0] += 1
            return out
        if t == "[":
            out = {}
            while toks[pos[0]] != "]":
                name = toks[pos[0]]
                assert toks[pos[0] + 1] == "|->", toks[pos[0]:pos[0] + 3]
                pos[0] += 2
                out[name] = value()
                if toks[pos[0]] == ",":
                    pos[0] += 1
            pos[0] += 1
            return out
        if t.startswith('"'):
            return t[1:-1]
        if t in ("TRUE", "FALSE"):
            return t == "TRUE"
        return int(t)

    v = value()
    assert pos[0] == len(toks), (text, toks[pos[0]:])
    return v


def project(grant, flags, ev_grant, raises):
    return (grant, frozenset(flags), ev_grant, raises)


NODE = re.compile(r'^(-?\d+) \[label="(.*)"(?:,style = filled)?\];?$')
EDGE = re.compile(r'^(-?\d+) -> (-?\d+) \[label="(\w+)"')


def module_graph(jar, java, consts):
    with tempfile.TemporaryDirectory(prefix="topak-conform.") as tmp:
        cfg = os.path.join(tmp, "c.cfg")
        with open(cfg, "w") as f:
            f.write('SPECIFICATION Spec\nINVARIANT TypeOK\nCONSTANTS\n  Mut = "none"\n')
            for k, v in consts.items():
                f.write("  %s = %s\n" % (k, v))
        os.mkdir(os.path.join(tmp, "jt"))
        p = subprocess.run([java, "-XX:+UseParallelGC", "-Djava.io.tmpdir=%s/jt" % tmp, "-cp", jar, "tlc2.TLC",
                            "-config", cfg, "-workers", "1", "-fp", "0", "-deadlock",
                            "-dump", "dot,actionlabels", os.path.join(tmp, "graph"),
                            "-metadir", os.path.join(tmp, "md"), "NormFold.tla"],
                           cwd=SPEC, capture_output=True, text=True)
        if p.returncode != 0:
            raise SystemExit("TLC did not complete:\n" + p.stdout[-2000:])
        distinct = int(re.search(r"(\d+) distinct states found, 0 states left", p.stdout).group(1))
        version = re.search(r"Version [0-9.]+ of [^ ]+ [^ ]+ [0-9]+", p.stdout).group(0)
        nodes, raw = {}, []
        for line in open(os.path.join(tmp, "graph.dot")):
            m = EDGE.match(line)
            if m:
                raw.append(m.groups())
                continue
            m = NODE.match(line.rstrip("\n"))
            if m:
                text = m.group(2).replace("\\n", "\n").replace('\\"', '"').replace("\\\\", "\\")
                vs = {}
                for part in re.split(r"^/\\ ", text, flags=re.M)[1:]:
                    name, val = part.split(" = ", 1)
                    vs[name.strip()] = parse_value(val)
                flags = [(f["norm"], f["by"], f["rec"], f["g"], f["st"]) for f in vs["flags"]]
                assert len(set(flags)) == len(flags), "two entries of the module differ only in a ghost"
                nodes[m.group(1)] = project(vs["grant"], flags, vs["ev"]["g"] if vs["ev"]["has"] else None,
                                            vs["raises"])
    assert len(nodes) == distinct, (len(nodes), distinct)
    edges = {(nodes[a], label, nodes[b]) for a, b, label in raw if nodes[a] != nodes[b]}
    return set(nodes.values()), edges, distinct, len(raw), version


# --- the program's states -----------------------------------------------------------------------------

def restore(table, horizon, state):
    grant, flags, ev_grant, _ = state
    s = fold.SeatFold(table, horizon, "thinker", "s1")
    s.grant = grant
    s.flags = [{"norm": n, "by": b, "class": BY[b][1], "record": r, "grant": g, "index": 0, "state": st}
               for (n, b, r, g, st) in sorted(flags)]
    if ev_grant is not None:
        s.evidence[KIND] = ev_grant
    return s


def snapshot(s, raises):
    return project(s.grant, [(f["norm"], f["by"], f["record"], f["grant"], f["state"]) for f in s.flags],
                   s.evidence.get(KIND), raises)


def program_graph(pol, consts):
    norms = json.load(open(TABLE_FILE))["norms"]
    table, horizon = norms["table"], norms["horizon"]
    assert horizon == consts["H"], "module-table.json's horizon is not the module's H"
    first = fold.SeatFold(table, horizon, "thinker", "s1")
    first.seated()
    start = snapshot(first, 0)
    seen, queue, edges, taken = {start}, [start], set(), 0
    while queue:
        state = queue.pop()
        raises = state[3]
        nxt = []

        def step(label, fn, raises=raises):
            s = restore(table, horizon, state)
            try:
                fn(s)
            except fold.Refused:
                return
            nxt.append((label, snapshot(s, raises)))

        if raises < consts["MaxRaise"]:
            for n in ROWS:
                for rec in ("finding", "note"):
                    step("Raise", lambda s, n=n, rec=rec: s.recorded(rec, n, *BY["o"]), raises + 1)
            step("Raise", lambda s: s.recorded("fact", "d", *BY["mech"]), raises + 1)
        refused = pol.refused(restore(table, horizon, state).input("Consult"))
        for a in ACTIONS:
            if a not in refused:
                step("Admit", lambda s, a=a: s.admitted(a))
        if state[0] < consts["MaxGrant"]:
            step("Regrant", lambda s: s.regranted())
            for (n, b, r, g, st) in state[1]:
                step("Regrant", lambda s, n=n, b=b, g=g: s.regranted(dispense=[{"norm": n, "by": b, "grant": g}]))
        step("Attest", lambda s: s.evidenced(KIND, "o"))
        step("SelfReport", lambda s: s.evidenced(KIND, "s1"))    # the seat's own report: the fold records nothing
        step("Seat", lambda s: s.seated())
        taken += len(nxt)
        for label, t in nxt:
            if t != state:
                edges.add((state, label, t))
            if t not in seen:
                seen.add(t)
                queue.append(t)
    return seen, edges, taken


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jar", required=True)
    ap.add_argument("--java", default="java")
    ap.add_argument("--port", type=int, default=18181)
    ap.add_argument("consts", nargs="*", help="K=V, overriding %r" % (DEFAULTS,))
    args = ap.parse_args()
    consts = dict(DEFAULTS)
    for kv in args.consts:
        k, v = kv.split("=")
        consts[k] = int(v)
    shown = " ".join("%s=%s" % kv for kv in consts.items())
    print("NormFold.tla (sha256 %s) · fold.py (sha256 %s) · norms.rego (sha256 %s) · module-table.json (sha256 %s)"
          % (d16(os.path.join(SPEC, "NormFold.tla")), d16(os.path.join(HERE, "fold.py")),
             d16(os.path.join(policy.POLICY, "norms.rego")), d16(TABLE_FILE)))
    t0 = time.time()
    mod, mod_edges, distinct, raw, version = module_graph(os.path.abspath(args.jar), args.java, consts)
    print("the module, %s · Mut=none · TLC %s (jar sha256 %s): %d distinct states and %d steps; with the ghosts "
          "and the round number dropped, %d states and %d steps that change one (%.0f s)"
          % (shown, version, d16(args.jar), distinct, raw, len(mod), len(mod_edges), time.time() - t0))
    t0 = time.time()
    with policy.serving(TABLE_FILE, args.port) as pol:
        prog, prog_edges, taken = program_graph(pol, consts)
        asked = pol.asked
    print("the program, MaxGrant=%d MaxRaise=%d: %d states and %d steps that change one, of %d taken; %d questions "
          "asked of the policy (%.0f s)"
          % (consts["MaxGrant"], consts["MaxRaise"], len(prog), len(prog_edges), taken, asked, time.time() - t0))
    same = True
    for what, m, p, show in (("states", mod, prog, lambda st: "grant %s, evidence %s, records %s, flags %s"
                              % (st[0], st[2], st[3], sorted(st[1]))),
                             ("steps", mod_edges, prog_edges, lambda e: "%s from grant %s, flags %s to grant %s, "
                              "evidence %s, flags %s" % (e[1], e[0][0], sorted(e[0][1]), e[2][0], e[2][2],
                                                         sorted(e[2][1])))):
        only_m, only_p = m - p, p - m
        same = same and not only_m and not only_p
        print("%s in the module and not the program: %d · in the program and not the module: %d"
              % (what, len(only_m), len(only_p)))
        for label, extra in (("module only", only_m), ("program only", only_p)):
            for x in sorted(extra, key=repr)[:3]:
                print("  %s: %s" % (label, show(x)))
    print("→ %s" % ("THE SAME STATES AND STEPS" if same else "NOT THE SAME"))
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
