#!/usr/bin/env python3
"""What the proof modules contain of the shapes upstream's soundness defects need (README.md beside this file).

usage: python3 read_fixes.py [spec-dir]      print the counts and every line found
       python3 read_fixes.py --controls      plant one instance of each shape and show that it is found

It reads the sources as text, with comments blanked. It is not a TLA+ parser: levels are an upper bound (a name is
state-level if its definition reaches a VARIABLE, and so on), so a shape can be reported that is not there. Standard
library only. Nothing is proved or run.
"""
import collections, glob, os, re, shutil, sys, tempfile

ID = r"[A-Za-z_][A-Za-z0-9_]*"
KW = r"THEOREM|LEMMA|PROPOSITION|COROLLARY"


def strip(t):
    out, i, d, s = [], 0, 0, False
    while i < len(t):
        if s:
            out.append(t[i]); s = t[i] != '"'; i += 1
        elif t.startswith("(*", i): d += 1; out.append("  "); i += 2
        elif d and t.startswith("*)", i): d -= 1; out.append("  "); i += 2
        elif d: out.append("\n" if t[i] == "\n" else " "); i += 1
        elif t[i] == '"': s = True; out.append('"'); i += 1
        elif t.startswith("\\*", i):
            while i < len(t) and t[i] != "\n": out.append(" "); i += 1
        else: out.append(t[i]); i += 1
    return "".join(out)


def nocase(t):
    """Blank the [] between CASE arms, which is not the temporal []."""
    out = list(t)
    for m in re.finditer(r"\[\]", t):
        if not re.search(r"\bCASE\b", t[:m.start()]): continue
        d, j = 0, m.end()
        while j < len(t) - 1:
            if t.startswith("[]", j): break
            if t[j] in "([{": d += 1
            elif t[j] in ")]}":
                d -= 1
                if d < 0: break
            elif d == 0 and t.startswith("->", j) and t[j - 1] != "|":
                out[m.start()] = out[m.start() + 1] = " "; break
            j += 1
    return "".join(out)


class Corpus:
    def __init__(self, spec):
        self.spec, self.cache = spec, {}
        self.proofs = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(spec, "*_proof.tla")))

    def load(self, m):
        if m in self.cache: return self.cache[m]
        p = os.path.join(self.spec, m + ".tla")
        if not os.path.exists(p): return None
        M = self.cache[m] = type("M", (), {})()
        M.text = t = strip(open(p, encoding="utf-8").read())
        e = re.search(r"^EXTENDS\s+([^\n]*(?:,\s*\n[^\n]*)*)", t, re.M)
        M.ext = re.findall(ID, e.group(1)) if e else []
        M.vars = []
        for x in re.finditer(rf"^\s*VARIABLES?\b(.*?)(?=^\s*(?:CONSTANT|VARIABLE|ASSUME|THEOREM|LEMMA|LOCAL|----"
                             rf"|{ID}\s*(?:\([^)]*\))?\s*==)|\n\s*\n)", t, re.M | re.S):
            M.vars += re.findall(ID, x.group(1))
        st = [x for x in re.finditer(rf"^(?:LOCAL\s+)?({ID})(?:\(([^)\n]*(?:\([^)]*\)[^)\n]*)*)\)|\[([^\]]*)\])?\s*==(?!=)", t, re.M)]
        ends = sorted([x.start() for x in st] + [x.start() for x in re.finditer(
            r"^(?:THEOREM|LEMMA|ASSUME|CONSTANT|VARIABLE|----|====|<\d+>|PROPOSITION|USE|HIDE)", t, re.M)] + [len(t)])
        M.defs = {}
        for x in st:
            en = min(z for z in ends if z > x.start())
            ps = [a.strip() for a in re.split(r",(?![^(]*\))", x.group(2))] if x.group(2) else []
            M.defs[x.group(1)] = (ps, nocase(t[x.end():en].strip()))
        return M

    def closure(self, m, seen=None):
        seen = [] if seen is None else seen
        M = self.load(m)
        if M and m not in seen:
            for e in M.ext: self.closure(e, seen)
            seen.append(m)
        return seen

    def units(self, m):
        """(name, line, statement, steps) of each theorem; a step is (depth, label, line, text, BY-part)."""
        t = self.load(m).text
        stops = [x.start() for x in re.finditer(
            rf"^(?:{KW}|----|====|(?:LOCAL\s+)?{ID}(?:\([^)\n]*\))?\s*==|ASSUME|CONSTANT|VARIABLE|USE|HIDE)", t, re.M)] + [len(t)]
        for h in re.finditer(rf"^({KW})\s*(?:({ID})\s*==)?", t, re.M):
            body = t[h.end():min(z for z in stops if z > h.start())]
            m1 = re.search(r"(?<!\w)(?:PROOF\b|<\d+>|BY\b|OBVIOUS\b|OMITTED\b)", body)
            cut = m1.start() if m1 else len(body)
            pr, po, steps = body[cut:], h.end() + cut, []
            sp = [x for x in re.finditer(r"<(\d+)>(\w*)\.?\s", pr) if not pr[:x.start()].split("\n")[-1].strip()]
            if not sp: steps.append((0, "", t[:po].count("\n") + 1, "", pr.strip()))
            for i, x in enumerate(sp):
                seg = pr[x.end():(sp[i + 1].start() if i + 1 < len(sp) else len(pr))]
                q = re.search(r"(?<!\w)(?:BY\b|OBVIOUS\b|OMITTED\b)", seg)
                steps.append((int(x.group(1)), x.group(2), t[:po + x.start()].count("\n") + 1,
                              (seg[:q.start()] if q else seg).strip(), (seg[q.start():] if q else "").strip()))
            yield h.group(2), t[:h.start()].count("\n") + 1, body[:cut].strip(), steps


class Env:
    def __init__(self, C, m):
        self.mods, self.defs, self.vars, self.lv, self.thms = C.closure(m), {}, set(), {}, {}
        for q in self.mods:
            self.defs.update(C.load(q).defs); self.vars |= set(C.load(q).vars)
            for n, _, st, _ in C.units(q):
                if n: self.thms[n] = st

    def level(self, txt, bound=frozenset(), stack=()):
        """0 constant, 1 state, 2 action, 3 temporal; an upper bound."""
        t = nocase(re.sub(r'"[^"]*"', '""', txt))
        if re.search(r"\[\]|<>(?!>)|~>|\bWF_|\bSF_", t): return 3
        l = 2 if "'" in t or "UNCHANGED" in t or re.search(r"\]_|>>_", t) else 1 if "ENABLED" in t else 0
        for x in re.finditer(ID, t):
            w = x.group(0)
            if w in bound or (x.start() and t[x.start() - 1] == "."): continue
            if w in self.vars: l = max(l, 1)
            elif w in self.defs and w not in stack:
                if w not in self.lv:
                    ps, b = self.defs[w]
                    self.lv[w] = self.level(b, frozenset(re.sub(r"\(.*", "", p) for p in ps), stack + (w,))
                l = max(l, self.lv[w])
        return l


def split(s):
    o, d, c = [], 0, ""
    for ch in s:
        d += (ch in "([{") - (ch in ")]}")
        if ch == "," and d == 0: o.append(c); c = ""
        else: c += ch
    return o + [c]


def calls(t, w):
    for m in re.finditer(rf"(?<![\w.!]){w}\(", t):
        d = 0
        for j in range(m.end() - 1, len(t)):
            d += (t[j] == "(") - (t[j] == ")")
            if d == 0: break
        yield t[:m.start()].count("\n") + 1, split(t[m.end():j])


def hyps(st):
    m = re.match(r"\s*(?:SUFFICES\s+)?ASSUME\b(.*?)\bPROVE\b", st, re.S)
    return [re.sub(r"\s+", " ", x).strip() for x in split(m.group(1)) if x.strip()] if m else None


def rigid(E, h):
    """A hypothesis whose truth does not depend on the state: NEW constant, constant domain, or constant formula."""
    if re.match(r"NEW\s+(?:CONSTANT\s+)?\w+$", h): return True
    m = re.match(r"NEW\s+(?:CONSTANT\s+)?\w+\s+\\in\s+(.*)$", h, re.S)
    return E.level(m.group(1) if m else h) == 0 if m or not h.startswith("NEW") else False


def facts(pf): return re.findall(r"<\d+>\w+|\w+", re.split(r"\bDEFS?\b", re.sub(r"^BY\b", "", pf))[0])
def defs(pf): return re.findall(ID, " ".join(re.split(r"\bDEFS?\b", pf)[1:]))


def ptl(C):
    """#346, #350 (and #310's capture half in PTL): is everything a PTL step uses valid in every state?"""
    n, bad, cnt = 0, [], collections.Counter()
    for p in C.proofs:
        E = Env(C, p)
        for name, _, st, steps in C.units(p):
            for i, (d, lab, l, txt, pf) in enumerate(steps):
                if not re.search(r"\bPTL\b", pf): continue
                n += 1
                for h in hyps(st) or []:
                    cnt["theorem hypotheses"] += 1
                    if not rigid(E, h): bad.append((p, l, "hypothesis depends on the state", h))
                if d > 1: bad.append((p, l, "nested step", str(d)))
                for dj, _, _, tj, _ in steps[:i]:
                    if dj <= d and re.match(r"(SUFFICES|HAVE|TAKE|PICK|WITNESS|CASE)\b", tj) and not re.match(r"CASE", tj):
                        bad.append((p, l, "context from an earlier step", tj[:80]))
                if re.match(r"(CASE|ASSUME)\b", txt): bad.append((p, l, "step has its own hypotheses", txt[:80]))
                for f in facts(pf):
                    if f in ("PTL", "ONLY"): continue
                    cnt["facts"] += 1
                    if f.startswith("<"):
                        c = [s for s in steps[:i] if f == f"<{s[0]}>{s[1]}"]
                        s = c[-1][3] if c else None
                    else:
                        s = E.thms.get(f)
                        if s is None:
                            for q in E.mods:
                                m = re.search(rf"^ASSUME\s+{f}\s*==([^\n]*)", C.load(q).text, re.M)
                                if m: s = "ASSUME " + m.group(1) + " PROVE TRUE"
                    if s is None: bad.append((p, l, "fact not found", f)); continue
                    for h in hyps(s) or []:
                        if not rigid(E, h): bad.append((p, l, "fact with a hypothesis that depends on the state", f + ": " + h))
                    if re.match(r"CASE\b", s): bad.append((p, l, "fact is a CASE", f))
                for w in defs(pf):
                    cnt["definitions expanded"] += 1
                    if w in E.defs and E.defs[w][0]: bad.append((p, l, "expands a definition with parameters", w))
    return f"PTL steps {n}, " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())), bad


def boxes(C):
    """#358: a temporal formula with a visible body, outside PTL, whose body starts with a quantifier over a state-level set."""
    n, bad = 0, []
    for p in C.proofs:
        E = Env(C, p)
        for name, _, st, steps in C.units(p):
            loc = {}
            for d, lab, l, txt, pf in steps:
                if lab: loc[f"<{d}>{lab}"] = txt
                if not pf or re.search(r"\bPTL\b", pf): continue
                seen = [txt or st] + ([st] if re.match("QED", txt) else []) + [loc.get(f) or E.thms.get(f) or "" for f in facts(pf)]
                body = " ".join(seen + [E.defs[w][1] for w in defs(pf) if w in E.defs])
                body = nocase(body)
                if E.level(" ".join(seen)) == 3: n += 1
                for x in re.finditer(r"(?:\[\]|<>(?!>))\s*\(?\s*(\[)?\s*\\[AE]\s*([^:]*):", body):
                    doms = re.findall(r"\\in\s+(.*?)(?=,\s*\w+(?:\s*,\s*\w+)*\s*\\in|$)", x.group(2), re.S)
                    if not doms or any(E.level(q) for q in doms): bad.append((p, l, "quantifier over a state-level set", x.group(0)[:90]))
    return f"steps outside PTL that state or cite a temporal formula {n}", bad


def nonsub(E):
    """Parameters under a prime, ENABLED, UNCHANGED, fairness or a temporal operator, directly or through a call."""
    ops, out = {w: v for w, v in E.defs.items() if v[0]}, collections.defaultdict(set)
    for w, (ps, b) in ops.items():
        for i, p in enumerate(ps):
            pn = re.sub(r"\(.*", "", p).strip()
            if re.search(rf"\b{pn}'", b): out[w].add(i)
            for m in re.finditer(r"[)\]}]'", b):
                k = b.rfind("\n", 0, m.start())
                if re.search(rf"\b{pn}\b", b[k + 1:m.start()]): out[w].add(i)
            for kw in ("ENABLED", "UNCHANGED", "WF_", "SF_", "[]", "<>", "~>"):
                at = re.search(r"<>(?!>)", b) if kw == "<>" else re.search(re.escape(kw), b)
                if at and re.search(rf"\b{pn}\b", b if kw == "~>" else b[at.start():]): out[w].add(i)
    go = True
    while go:
        go = False
        for w, (ps, b) in ops.items():
            for v in list(out):
                for _, args in calls(b, v):
                    for i in list(out[v]):
                        for j, p in enumerate(ps):
                            if i < len(args) and j not in out[w] and re.search(rf"\b{re.sub(chr(92)+'(.*', '', p).strip()}\b", args[i]):
                                out[w].add(j); go = True
    return out


def params(C):
    """#357: an operator with such a parameter, applied to an argument that depends on the state."""
    n, bad, seen = 0, [], set()
    for p in C.proofs:
        E = Env(C, p); ns = nonsub(E)
        for q in E.mods:
            t = C.load(q).text
            local = {x for x in re.findall(rf"\b({ID}) *==(?!=)", t) if x not in E.defs}
            for w in ns:
                for l, args in calls(t, w):
                    for i in ns[w]:
                        if i >= len(args) or (q, l, w, i, args[i]) in seen: continue
                        seen.add((q, l, w, i, args[i])); n += 1
                        if E.level(args[i]) or set(re.findall(ID, args[i])) & local:
                            bad.append((q, l, f"{w}, argument {i + 1}", args[i].strip()[:80]))
    return f"arguments in such a place {n}", bad


def coalesced(C):
    """#376: an ENABLED the step leaves unexpanded, applied to an argument or under a binder."""
    n, bad = 0, []
    for p in C.proofs:
        E = Env(C, p)
        for name, _, st, steps in C.units(p):
            loc = {}
            for d, lab, l, txt, pf in steps:
                if lab: loc[f"<{d}>{lab}"] = txt
                if not pf or "PTL" in pf or "ExpandENABLED" in pf: continue
                body = " ; ".join([txt or st] + ([st] if re.match("QED", txt) else []) + [loc.get(f) or E.thms.get(f) or "" for f in facts(pf)]
                                + [E.defs[w][1] for w in defs(pf) if w in E.defs])
                en = re.findall(r"ENABLED\s*(\(?\s*\w+\(?)", body)
                if en: n += 1
                bad += [(p, l, "unexpanded ENABLED with an argument", "ENABLED " + x) for x in en if "(" in x]
    return f"steps that leave an ENABLED unexpanded {n}", bad


def shapes(C):
    """The forms of the remaining defects, over every module of spec/ the proofs read."""
    mods, out = sorted({q for p in C.proofs for q in C.closure(p)}), []
    pats = [("#344, #387", "LAMBDA", r"\bLAMBDA\b"), ("#348, #388", "LevelComparison", r"LevelComparison"),
            ("#353", "-+->", r"-\+->"), ("#148, #385", "INSTANCE", r"\bINSTANCE\b"),
            ("#148, #389", "an ENABLED tactic besides ExpandENABLED", r"ENABLEDaxioms|ENABLEDrewrites|ENABLEDrules|AutoUSE"),
            ("#387", "a definition that takes an operator", r"^\w+\([^)\n]*\w+\(_[^\n]*=="),
            ("#387", "NEW STATE, ACTION, TEMPORAL or VARIABLE", r"NEW\s+(?:STATE|ACTION|TEMPORAL|VARIABLE)\b"),
            ("#393", "a \\b, \\o or \\h literal", r"\\[bBoOhH][0-9a-fA-F]+\b"),
            ("#336, 9a52faf", "\\X or \\times", r"\\X\b|\\times\b"), ("9a52faf", "a label", r"\b\w+(?:\([^)]*\))?\s*::(?!=)"),
            ("#336", "SUBSET, UNION or DOMAIN x \\op y", r"\b(?:SUBSET|UNION|DOMAIN)\s+[\w.]+(?:\[[^\]]*\])?\s*(?:\\cap|\\cup|\\union|\\intersect|\\)\s"),
            ("#336", "%", r"%"), ("\\cdot", "\\cdot", r"\\cdot\b")]
    res = {k: [] for k in [(a, b) for a, b, _ in pats] + [("#391", "a string with | or \\"), ("#386", "@ outside EXCEPT in a proof step"),
           ("#373", "a function of two or more arguments"), ("#266, #390", "a set {e : x \\in S, y \\in T}"), ("#392", "a record set with _ in a field name")]}
    for m in mods:
        t = C.load(m).text; ln = lambda i: t[:i].count("\n") + 1
        for a, b, r in pats: res[(a, b)] += [(m, ln(x.start()), t[x.start():x.end()][:80]) for x in re.finditer(r, re.sub(r'"[^"]*"', lambda s: '"' + "_" * (len(s.group(0)) - 2) + '"', t), re.M)]
        res[("#391", "a string with | or \\")] += [(m, ln(x.start()), x.group(0)) for x in re.finditer(r'"([^"\n]*)"', t) if "|" in x.group(1) or "\\" in x.group(1)]
        u = re.sub(r'"[^"]*"', lambda s: '"' + "q" * (len(s.group(0)) - 2) + '"', t)
        for o, c in ("[]", "{}"):
            st = []
            for i, ch in enumerate(u):
                if ch == o: st.append(i)
                elif ch == c and st:
                    a = st.pop(); s, d = "", 0
                    for k in u[a + 1:i]:
                        d -= k in ")]}"; s += k if d == 0 else " "; d += k in "([{"
                    txt = re.sub(r"\s+", " ", u[a:i + 1])[:90]
                    if o == "[":
                        k = s.find("|->")
                        if k > 0 and "\\in" in s[:k] and "," in s[:k]: res[("#373", "a function of two or more arguments")].append((m, ln(a), txt))
                        f = re.findall(r"(\w+)\s*:(?!=)", s) if "\\in" not in s else []
                        if any("_" in x for x in f): res[("#392", "a record set with _ in a field name")].append((m, ln(a), txt))
                    else:
                        k = s.find(":")
                        if k > 0 and s[k:].count("\\in") and not re.match(r"\s*(\w+|<<.*?>>)\s*\\in", s) and (s[k:].count("\\in") > 1 or re.match(r":\s*\w+\s*,", s[k:])):
                            res[("#266, #390", "a set {e : x \\in S, y \\in T}")].append((m, ln(a), txt))
        for x in re.finditer(rf"^{ID}\[[^\]]*,[^\]]*\]\s*==", u, re.M): res[("#373", "a function of two or more arguments")].append((m, ln(x.start()), x.group(0)))
    for p in C.proofs:
        for _, _, _, steps in C.units(p):
            for d, lab, l, txt, pf in steps:
                if "@" in txt and "EXCEPT" not in txt: res[("#386", "@ outside EXCEPT in a proof step")].append((p, l, txt[:80]))
    return mods, res


def report(spec, out=print):
    C, found = Corpus(spec), {}
    out(f"Proof modules: {len(C.proofs)}")
    for f in (ptl, boxes, params, coalesced):
        head, bad = f(C); found[f.__name__] = bad
        out(f"\n{f.__doc__}\n  {head}. Found: {len(bad)}")
        for b in bad: out("    " + " · ".join(map(str, b)))
    mods, res = shapes(C)
    out(f"\nOther forms, over the {len(mods)} modules of spec/ the proofs read, proof modules included")
    for (a, b), v in res.items():
        found[b] = v; out(f"  {a}: {b}: {len(v)}")
        for x in v: out("    " + " · ".join(map(str, x)))
    return found


CONTROL = r'''---- MODULE Control_proof ----
EXTENDS Naturals, TLAPS
CONSTANT S
VARIABLES x, acts
Next == x' = x
Spec == x = 0 /\ [][Next]_x
P(a) == [](x = a)
Moves(a) == a' = a
Go(a) == x' = a
Pairs == [i \in S, j \in S |-> i]
F(G(_)) == G(0)
Grid == {i + j : i \in S, j \in S}
Rs == [a_b : S, c : S]
Cross == S \X S
Str == "a|b"
Oct == \o17
AllLive == [](\A i \in acts : i = x)
THEOREM T1 == ASSUME x = 0 PROVE [](x = 0)
BY PTL
THEOREM T2 == Spec => [](x = 0)
<1>1. ASSUME NEW i \in acts PROVE x = 0
    OBVIOUS
<1> QED BY <1>1, PTL DEF Spec, P
THEOREM T3 == Spec => AllLive
BY DEF AllLive
THEOREM T4 == Moves(x) = Moves(acts)
OBVIOUS
THEOREM T5 == ASSUME NEW a, NEW b PROVE ENABLED Go(a) => ENABLED Go(b)
OBVIOUS
THEOREM T6 == ASSUME NEW STATE y PROVE F(LAMBDA z : z = y) = @
<1>1. @ = y OBVIOUS
<1> QED BY <1>1, LevelComparison, ENABLEDrewrites
====
'''


def controls():
    d = tempfile.mkdtemp()
    try:
        open(os.path.join(d, "Control_proof.tla"), "w").write(CONTROL)
        found = report(d, out=lambda *_: None)
    finally: shutil.rmtree(d)
    want = ["ptl", "boxes", "params", "coalesced", "LAMBDA", "LevelComparison", "an ENABLED tactic besides ExpandENABLED",
            "a definition that takes an operator", "NEW STATE, ACTION, TEMPORAL or VARIABLE", "a \\b, \\o or \\h literal", "\\X or \\times",
            "a string with | or \\", "@ outside EXCEPT in a proof step", "a function of two or more arguments",
            "a set {e : x \\in S, y \\in T}", "a record set with _ in a field name"]
    kinds = {b[2] for b in found["ptl"]}
    ok = True
    for w in want: ok &= bool(found[w]); print(("found   " if found[w] else "MISSED  ") + w)
    for k in ("hypothesis depends on the state", "fact with a hypothesis that depends on the state", "expands a definition with parameters"):
        ok &= k in kinds; print(("found   " if k in kinds else "MISSED  ") + "ptl: " + k)
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--controls"]: sys.exit(controls())
    here = os.path.dirname(os.path.abspath(__file__))
    report(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "..", "spec"))
