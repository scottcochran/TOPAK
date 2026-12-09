"""The bands of a module's diagram (family I) for a module whose TLC results are spec/live-gen-results.sh's: a rows
file run row by row, each section closed by a verdict line, rows that differ by their constants as well as by their
mutation, and a record that is Proposed. Used by I22 (DualCoupling) and I23 (Planting), drawn 2026.12.02.
The drop results (spec/proof-drop.py) are read by drops() and drawn by drop_table().

Reads through modules.py (rows_file, rows_results, evidence) and draws with modpage.py's helpers. The verdicts are
drawn in the files' own words, HOLDS and VIOLATED. Not a diagram itself: the generator imports only d_*.py.
"""
import pathlib
import re

import modules as M
import modpage as P

H, V = "HOLDS", "VIOLATED"
RUNNER = "spec/live-gen-results.sh"


def _need(cond, where, what):
    if not cond:
        raise M.CorpusError(f"{where}: {what}")


def _base(rel):
    return pathlib.PurePosixPath(rel).name


# ---------------------------------------------------------------------------------------------- the evidence
def evidence(name):
    """modules.evidence(name), with the module's live-gen-results.sh results as ev["tlc"]: every section compared
    with its row of the rows file (name, mutation, property, constants, expected verdict, expected states), the
    file's expected line with the rows file's, its defaults with the rows file's Run line, and the digests it
    cites with the files at the pin. Rows: dict(name, mut, prop, verdict, states, over (the row's own constants,
    as the rows file writes them), consts)."""
    ev = M.evidence(name)
    m = M.MODULES[name]
    f = m["live"]
    res, want = M.rows_results(f), M.rows_file(m["rows"])

    def cite(rel, sha):
        got = M.sha16(rel)
        _need(got == sha, f, f"cites {rel} as {sha}, but it is {got}")
        ev["sha"][rel] = got
        ev["cited"].setdefault(rel, []).append(f)

    _need(res["module"][0] == _base(m["module"]), f, f"is a run of {res['module'][0]}")
    cite(m["module"], res["module"][1])
    _need(res["rows_file"][0] == _base(m["rows"]), f, f"ran the rows of {res['rows_file'][0]}")
    cite(m["rows"], res["rows_file"][1])
    cite(RUNNER, res["runner"])
    _need(want["expected"] == res["expected"], f, "its expected line is not the rows file's")
    d = re.search(r"DEFAULTS='([^']*)'", want["run"] or "")
    _need(d and dict(kv.split("=", 1) for kv in d.group(1).split()) == res["defaults"], f,
          "its defaults are not the rows file's Run line's")
    _need([r["name"] for r in want["rows"]] == [r["name"] for r in res["rows"]], f,
          "its sections are not the rows file's rows, in order")
    rows = []
    for w, r in zip(want["rows"], res["rows"]):
        for k in ("mut", "spec", "kind", "prop"):
            _need(w[k] == r[k], f, f"section {r['name']}: {k} is {r[k]}, the row says {w[k]}")
        _need(r["consts"] == dict(res["defaults"], **w["consts"]), f, f"section {r['name']}: its constants")
        _need(r["as_expected"] and r["verdict"] == r["expected"] == w["expected"], f,
              f"section {r['name']}: {r['verdict']}, the row expects {w['expected']}")
        _need(w["states"] == r["states_expected"] and (w["states"] is None or w["states"] == r["states"]), f,
              f"section {r['name']}: the states the row expects")
        _need(r["kind"] == "INVARIANT" and r["spec"] == "Spec", f, f"section {r['name']}: not an invariant of Spec")
        rows.append(dict(name=r["name"], mut=r["mut"], prop=r["prop"], verdict=r["verdict"], states=r["states"],
                         over=" ".join(f"{k}={v}" for k, v in w["consts"].items()), consts=r["consts"]))
    s = res["summary"]
    _need(s["rows"] == s["ok"] == len(rows) and s["notok"] == "none" and s["error"] == "none", f,
          "its summary line does not say every row is as expected")
    ev["tlc"] = dict(file=f, rows=rows, defaults=res["defaults"], expected=res["expected"], summary=s,
                     head=res["head"], rows_file=m["rows"])
    return ev


def defaults_text(ev):
    return ", ".join(f"`{k} = {v}`" for k, v in ev["tlc"]["defaults"].items())


def split(ev, props):
    """The rows by kind: safe (unmutated, Safe), witnesses (unmutated, Never...), cells {(mutation, property): row}
    (a mutation at the defaults on one property), other (a mutation at other constants, or on Safe)."""
    rows = ev["tlc"]["rows"]
    safe = [r for r in rows if r["mut"] == "none" and r["prop"] == "Safe"]
    wit = [r for r in rows if r["mut"] == "none" and r["prop"].startswith("Never")]
    cl = [r for r in rows if r["mut"] != "none" and not r["over"] and r["prop"] in props]
    cells = {(r["mut"], r["prop"]): r for r in cl}
    _need(len(cells) == len(cl), ev["tlc"]["file"], "a mutation is run twice on one property at the defaults")
    other = [r for r in rows if r["mut"] != "none" and (r["over"] or r["prop"] not in props)]
    _need(len(safe) + len(wit) + len(cl) + len(other) == len(rows), ev["tlc"]["file"],
          "a row that is neither Safe, a witness nor a mutation's")
    return safe, wit, cells, other


def check(ev, props, breaks, other, safe, witnesses):
    """The diagram's literals against the results, both ways. breaks: {mutation: [the properties it breaks at the
    defaults]}, in the order run, each mutation run on every property; other: {row: verdict}; safe: {row: states};
    witnesses: [property], each VIOLATED."""
    f = ev["tlc"]["file"]
    s_, w_, cells, o_ = split(ev, props)
    muts = list(dict.fromkeys(m for m, _ in cells))
    _need(muts == list(breaks), f, f"the mutations run are {muts}, the diagram expects {list(breaks)}")
    for mt, br in breaks.items():
        run = {p: cells[(m, p)]["verdict"] for m, p in cells if m == mt}
        _need(list(run) == props, f, f"{mt} is not run on every property, in order")
        got = [p for p in props if run[p] == V]
        _need(got == [p for p in props if p in br] and len(got) == len(br), f,
              f"{mt} breaks {got}, the diagram expects {br}")
    _need({r["name"]: r["verdict"] for r in o_} == other, f, "the rows at other constants are not the diagram's")
    _need({r["name"]: r["states"] for r in s_} == safe and all(r["verdict"] == H for r in s_), f,
          "the unmutated Safe rows, or their states, are not the diagram's")
    _need([r["prop"] for r in w_] == list(witnesses) and all(r["verdict"] == V for r in w_), f,
          "the witnesses are not the diagram's, or one is not VIOLATED")


def header_says(rel, props):
    """{mutation: (the header's description, [the properties it names])}, a name broken over two lines joined."""
    out = {}
    for mt, d in M.header_mutations(rel):
        d = re.sub(r"(\w)- (\w)", r"\1\2", d)
        out[mt] = (d, [p for p in props if re.search(rf"\b{p}\b", d)])
    return out


def header_props(rel):
    """modules.header_properties, with a section list ("§2, §4") the reader leaves in the words moved out."""
    out = []
    for name, sec, words in M.header_properties(rel):
        m = re.match(r"^((?:§[\d.]+,? ?)+)\s+(.*)$", words) if sec is None else None
        if m:
            sec, words = m.group(1).strip(), m.group(2)
        out.append((name, sec, words))
    return out


def breakers(ev, prop):
    """The mutated rows that violate `prop`, at any constants."""
    return [r for r in ev["tlc"]["rows"] if r["mut"] != "none" and r["prop"] == prop and r["verdict"] == V]


def excluded(stmt):
    """The mutations a statement's hypotheses exclude (Mut # "M_X")."""
    return re.findall(r'Mut # "(M_\w+)"', stmt["assume"] or "")


def extra_hypotheses(ev, props, expect):
    """{theorem: [the mutations it excludes that no TLC row has break its property]}, compared with `expect`; a
    mutation that breaks a property and is not excluded by its theorem raises."""
    out = {}
    for p in props:
        t = P.theorem_for(ev, p)
        _need(t is not None, ev["files"]["proof"], f"no theorem states {p}")
        ex = excluded(t)
        br = list(dict.fromkeys(r["mut"] for r in breakers(ev, p)))
        _need(all(b in ex for b in br), ev["files"]["proof"],
              f"{t['name']} does not exclude a mutation that breaks it")
        more = [m for m in ex if m not in br]
        if more:
            out[t["name"]] = more
    _need(out == expect, ev["files"]["proof"], f"the theorems that take more hypotheses than the rows call for are "
          f"{out}, the diagram expects {expect}")
    return out


# ---------------------------------------------------------------------------------------------- the record
def current(s):
    """A record's text as it reads now: struck runs, revision marks and emphasis asterisks dropped, whitespace
    collapsed."""
    s = re.sub(r"~~.*?~~", "", s, flags=re.S)
    s = re.sub(r"⟨R\d+⟩", "", s)
    s = s.replace("*", "")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\( ", "(", s)      # a struck run dropped just inside a bracket leaves a space there
    return re.sub(r" ([,.;:)])", r"\1", s).strip()


def section(rel, heading):
    """The lines of the record's section under `heading` (a whole heading line), to the next heading or rule."""
    lines = M.text(rel).split("\n")
    hits = [i for i, ln in enumerate(lines) if ln == heading]
    _need(len(hits) == 1, rel, f"the heading {heading!r} is there {len(hits)} times, not once")
    out = []
    for ln in lines[hits[0] + 1:]:
        if ln.startswith(("#", "---")):
            break
        out.append(ln)
    return out


def last_revision(rel):
    """The tag of the record's last History row."""
    rows = [ln for ln in M.text(rel).split("\n") if re.match(r"^\| (R\d+|—) \|", ln)]
    _need(rows, rel, "no History rows")
    return rows[-1].split("|")[1].strip()


def condition_table(c, x, y, w, rel, heading, items, where):
    """The record's ratification condition, item by item: (lead, [states], accent), each lead and state a run of
    the section as it reads now; the items are as many as the section's top-level bullets. Returns the height."""
    sec = section(rel, heading)
    cur = current("\n".join(sec))
    bullets = [ln for ln in sec if ln.startswith("- ")]
    _need(len(bullets) == len(items), rel, f"{where} has {len(bullets)} items, the diagram draws {len(items)}")
    at = -1
    rows = []
    for lead, states, acc in items:
        for s in [lead] + list(states):
            _need(s in cur, rel, f"{where} no longer reads {s[:70]!r}")
        _need(cur.index(lead) > at, rel, f"{where}: the items are not in the diagram's order")
        at = cur.index(lead)
        rows.append({"cells": [f"**{lead}**", "\n".join(_state(s) for s in states)], "accent": acc})
    return c.table(x, y, [(f"What {where} asks for (its words)", 760, {}),
                          ("Where it stands (its words)", w - 760)], rows, size=13.5, accent="amber",
                   anchor="condition")


def _state(s):
    """A state of a condition's item, its verdict words marked: red where it is not met."""
    m = re.match(r"^(Not met by the module:|Not met[:.]|Still not in the module or the proof:)(.*)$", s, re.S)
    if m:
        return f"[[red|{m.group(1)}]]{m.group(2)}"
    m = re.match(r"^(What the module does not hold \(above\) the proof does not either:)(.*)$", s, re.S)
    if m:
        return f"[[red|{m.group(1)}]]{m.group(2)}"
    return f"**{s}**"


# ---------------------------------------------------------------------------------------------- the tables
def _cell(r, compact=False):
    word = f"[[red|{V}]]" if r["verdict"] == V else f"**{H}**"
    if compact:
        return f"{word}\n{P.n(r['states'])}"
    return f"{word} · {P.n(r['states'])} states · row `{r['name']}`"


def properties_table(c, x, y, w, ev, hp, extra, sec_of):
    """One row per property: the section the header gives it, the header's words, its definition, the mutations
    that break it per TLC (at which constants), and the theorem that proves it, with its hypotheses."""
    rel = ev["files"]["module"]
    rows = []
    for p, sec, words in list(hp) + [("Safe", None, None)]:
        ln, src = M.definition(rel, p)
        br = [f"`{r['mut']}`" + (f" at `{r['over']}`" if r["over"] else "") for r in breakers(ev, p)]
        t = P.theorem_for(ev, p)
        proved = f"`{t['name']}`, under `{t['assume']}`"
        if t["name"] in extra:
            proved += ("\n[[red|More than the TLC rows call for:]] " +
                       ", ".join(f"`{m}`" for m in extra[t["name"]]) + " excluded, and no row has it break there.")
        rows.append({"cells": [f"`{p}`", sec_of(sec) if p != "Safe" else "their conjunction",
                               f"\"{words}\"" if words else "—", " ".join(P.code_lines(src)),
                               ", ".join(br) if br else "—", proved],
                     "accent": "red" if t["name"] in extra else "grey"})
    return c.table(x, y, [("Property", 290, {}), ("States (the module's header)", 200),
                          ("The header's words", 500), ("Its definition", 900), ("Broken, per TLC, by", 520),
                          (f"Proved as (`{_base(ev['files']['proof'])}`), under its hypotheses", w - 2410)],
                   rows, size=13.5, accent="teal", anchor="properties")


def mutations_table(c, x, y, w, ev, props, says, breaks, notes=None):
    """One row per mutation: the header's words, every code line that names it, what the header says must fail,
    what TLC has it break at the defaults, and the proof module's lemma about it."""
    rel = ev["files"]["module"]
    lines = M.text(rel).split("\n")
    rows = []
    for mt in breaks:
        at = M.code_lines_with(rel, f'"{mt}"')
        _need(at, rel, f"{mt} acts on no line of code")
        lem = [s for s in ev["statements"] if s["kind"] == "LEMMA" and s["name"].startswith("Mut")
               and f'"{mt}"' in (s["assume"] or "")]
        hs = says[mt][1]
        elsewhere_ = [r for r in ev["tlc"]["rows"] if r["mut"] == mt and r["over"] and r["verdict"] == V]
        broken = set(breaks[mt]) | {r["prop"] for r in elsewhere_}
        _need(set(hs) <= broken, rel, f"{mt}: the header says must fail what no row has fail")
        same = set(hs) == broken
        tl = ", ".join(f"`{p}`" for p in breaks[mt]) or "nothing"
        if elsewhere_:
            tl += "".join(f"\nAt `{r['over']}`: `{r['prop']}` (row `{r['name']}`)" for r in elsewhere_)
        if not same:
            tl += "\n[[red|More than the header names:]] " + ", ".join(f"`{p}`" for p in props
                                                                        if p in broken and p not in hs)
        rows.append({"cells": [
            f"`{mt}`", says[mt][0] + (f"\n{notes[mt]}" if notes and mt in notes else ""),
            "; ".join(f"`{M.enclosing(rel, ln)}`, line {ln}: {P.code(lines[ln - 1])}" for ln in at),
            ", ".join(f"`{p}`" for p in hs), tl,
            "; ".join(f"`{s['name']}` (line {s['line']}): `{s['prove']}`" for s in lem) or "—"],
            "accent": "red" if not same or (notes and mt in notes) else "grey"})
    return c.table(x, y, [("Mutation", 200, {}), ("What it does (the module's header)", 640), ("Where it acts", 800),
                          ("Must fail (the header)", 320), ("Breaks, per TLC, at the defaults", 440),
                          ("Why it must fail (the proof module's lemma; the counterexample is TLC's)", w - 2400)],
                   rows, size=13.5, accent="red", anchor="mutations")


def matrix_table(c, x, y, w, ev, props, breaks, compact=False):
    """Every mutation by every property at the defaults, each cell from the results file."""
    _, _, cells, _ = split(ev, props)
    rows = []
    for mt in breaks:
        rows.append([f"`{mt}`"] + [_cell(cells[(mt, p)], compact) for p in props])
    lw = 200
    cw = (w - lw) / len(props)
    return c.table(x, y, [("Mutation", lw, {})] + [(f"`{p}`", cw) for p in props], rows,
                   size=12.5 if compact else 13.5, anchor="matrix")


def rows_table(c, x, y, w, rows, readings, head, accent="grey", anchor=None):
    """Rows at constants of their own: the row, its mutation, the constants it overrides, its property, TLC's
    verdict, and a reading. readings: {row name: text}, one per row, in order."""
    _need([r["name"] for r in rows] == list(readings), "the results", f"rows {[r['name'] for r in rows]}, the "
          f"diagram reads {list(readings)}")
    out = [[f"`{r['name']}`", f"`{r['mut']}`", f"`{r['over']}`" if r["over"] else "the defaults", f"`{r['prop']}`",
            _cell(r).rsplit(" · row", 1)[0], readings[r["name"]]] for r in rows]
    return c.table(x, y, [("Row", 280, {}), ("`Mut`", 170), ("Constants, where not the defaults", 420),
                          ("Property", 330), ("TLC", 300), (head, w - 1500)], out, size=13.5, accent=accent,
                   anchor=anchor)


def witnesses_table(c, x, y, w, ev, props, readings):
    """The Never... rows: the definition, the module's own comment on it (else the diagram's reading, marked), the
    constants and TLC's verdict. readings: {property: text or None (the module's comment)}."""
    rel = ev["files"]["module"]
    _, wit, _, _ = split(ev, props)
    rows = []
    for r in wit:
        ln, src = M.definition(rel, r["prop"])
        code_, _, com = src.partition("\\*")
        said = readings[r["prop"]]
        _need(bool(com.strip()) != bool(said), rel, f"{r['prop']}: a comment and a reading, or neither")
        rows.append([f"`{r['prop']}`", P.code(code_),
                     f"\"{com.strip()}\" (the module's comment)" if com.strip() else said,
                     f"`{r['over']}`" if r["over"] else "the defaults", _cell(r)])
    return c.table(x, y, [("Witness", 300, {}), (f"Its definition (`{_base(rel)}`)", 980),
                          ("What its violation shows reachable", 760), ("Constants", 330),
                          ("TLC, unmutated", w - 2370)], rows, size=13.5, anchor="witnesses")


def not_proved_table(c, x, y, w, ev, props, extra, why):
    """Every property's theorem: the mutations its hypotheses exclude, the ones a TLC row has break it, and, where
    it excludes more, the rows in which TLC has the property hold there and the proof module's reason. why:
    {theorem: a run of the proof module's header}."""
    prf = ev["files"]["proof"]
    head = re.sub(r"\s+", " ", " ".join(M.header_comment(prf)))
    rows = []
    for p in props:
        t = P.theorem_for(ev, p)
        ex = excluded(t)
        br = list(dict.fromkeys(r["mut"] for r in breakers(ev, p)))
        more = extra.get(t["name"], [])
        held = []
        for m in more:
            hs = [r for r in ev["tlc"]["rows"] if r["mut"] == m and r["prop"] == p]
            _need(hs and all(r["verdict"] == H for r in hs), ev["tlc"]["file"], f"{p} under {m}: no row holds")
            held += [f"`{m}`: {_cell(r)}" for r in hs]
        if more:
            _need(why[t["name"]] in head, prf, f"its header no longer reads {why[t['name']][:60]!r}")
        rows.append({"cells": [f"`{t['name']}`", f"`Spec => []{p}`", ", ".join(f"`{m}`" for m in ex),
                               ", ".join(f"`{m}`" for m in br),
                               "[[red|" + ", ".join(more) + "]]\n" + "\n".join(held) if more else "none",
                               f"\"{why[t['name']]}\"" if more else "—"],
                     "accent": "red" if more else "grey"})
    t = P.theorem_for(ev, "Safe")
    rows.append({"cells": [f"`{t['name']}`", "`Spec => []Safe`", f"all of them: `{t['assume']}`", "—", "—",
                           "—"], "accent": "grey"})
    return c.table(x, y, [("Theorem", 330, {}), ("Proves", 380), ("Mutations its hypotheses exclude", 430),
                          ("Of those, break it per TLC", 430),
                          ("Excluded, and holding per TLC: not proved there", 760),
                          ("Why (the proof module's header)", w - 2330)], rows, size=13.5, accent="red",
                   anchor="not-proved")


# ---------------------------------------------------------------------------------------------- the scan
def scan(rel, ev):
    """What spec/proof-scan.sh's file says of the module: dict(sources {file: (sha16, summary, [listed lines])},
    run (its line), binder [(line, rest)], closed [(line, backend)], names (its line), capture (its line), totals
    [the three closing lines], words (the file's line on the binder case)). The digests, the obligations and the
    routes are compared with the files at the pin, the proof run and the certified run."""
    name = ev["name"]
    prf = f"{name}_proof.tla"
    lines = M.text(rel).split("\n")
    _need(lines[0].startswith("TOPAK — the prover's unsound cases"), rel, "line 1 is not the scan's title")
    marks = {k: lines.index(k) for k in ("1. Sources", "2. Runs", "3. Names", "4. Capture")}
    out = dict(file=rel, sources={}, binder=[], closed=[], words=lines[2])
    _need(out["words"].startswith("An opaque constant under a binder is sound when"), rel, "line 3")
    for i in range(marks["1. Sources"] + 1, marks["2. Runs"]):
        m = re.fullmatch(rf"  ({name}(?:_proof)?\.tla) \(sha256 ([0-9a-f]{{16}})\): (.+)", lines[i])
        if m:
            listed = []
            j = i + 1
            while lines[j].startswith("    "):
                listed.append(lines[j].strip())
                j += 1
            out["sources"][m.group(1)] = (m.group(2), m.group(3), listed)
    _need(sorted(out["sources"]) == sorted([f"{name}.tla", prf]), rel, f"no Sources lines for {name}")
    for f_, (sha, _, _) in out["sources"].items():
        _need(M.sha16(f"spec/{f_}") == sha, rel, f"cites spec/{f_} as {sha}")
    i = next((i for i in range(marks["2. Runs"], marks["3. Names"]) if lines[i].startswith(f"== {prf} ")), None)
    _need(i is not None, rel, f"no run of {prf}")
    m = re.fullmatch(rf"== {prf} \(sha256 ([0-9a-f]{{16}})\): (\d+) obligations \(trivial (\d+) · SMT (\d+) · "
                     r"Zenon (\d+) · Isabelle (\d+) · LS4 (\d+) · not proved (\d+)\) · (\d+) results reused · "
                     r"tlapm exit 0 · this run certifies", lines[i])
    _need(m, rel, f"the run line of {prf} does not parse, or the run does not certify")
    out["run"] = lines[i][3:]
    routes = {r.split(",")[0]: k for r, k, _ in ev["cert"]["routes"]}
    _need(m.group(1) == ev["sha"][ev["files"]["proof"]] and int(m.group(2)) == ev["proof"]["obligations"]
          and [int(m.group(k)) for k in (3, 4, 5, 6, 7, 8)] ==
          [routes["trivial"], routes["SMT"], routes["Zenon"], routes["Isabelle"], routes["LS4"], 0], rel,
          f"its run of {prf} is not the certified run's counts")
    b = re.fullmatch(r"   SMT queries with an opaque constant under a binder: (\d+)", lines[i + 1])
    _need(b, rel, "no binder line")
    j = i + 2
    while lines[j].startswith("     line "):
        q = re.fullmatch(r"     line (\d+) · (.+)", lines[j])
        out["binder"].append((int(q.group(1)), q.group(2)))
        j += 1
    z = re.fullmatch(r"   Obligations Zenon or Isabelle closed: (\d+)", lines[j])
    _need(z and len(out["binder"]) == int(b.group(1)), rel, "the binder listing")
    j += 1
    while lines[j].startswith("     line "):
        q = re.fullmatch(r"     line (\d+) · (\w+)", lines[j])
        out["closed"].append((int(q.group(1)), q.group(2)))
        j += 1
    _need(len(out["closed"]) == int(z.group(1)) == routes["Zenon"] + routes["Isabelle"], rel,
          "the Zenon or Isabelle listing")
    for key, a, b_ in (("names", "3. Names", "4. Capture"), ("capture", "4. Capture", None)):
        seg = lines[marks[a]:marks[b_] if b_ else len(lines)]
        hit = [ln for ln in seg if ln.startswith(f"== {prf}: ")]
        _need(len(hit) == 1, rel, f"no {key} line for {prf}")
        out[key] = hit[0][3:]
    _need(out["names"].endswith(f"renamed run: each of {ev['proof']['obligations']} obligations by the same route, "
                                f"no difference"), rel, "the renamed run differs")
    _need(" · no capture · SANY: parses" in out["capture"], rel, "a capture, or SANY does not parse")
    out["totals"] = [ln for ln in lines if ln.startswith(("Modules run: ", "Modules: "))]
    _need(len(out["totals"]) == 3, rel, "not three closing lines")
    out["ran"] = [ln[3:].split(" ")[0] for ln in lines[marks["2. Runs"]:marks["3. Names"]] if ln.startswith("== ")]
    _need(out["totals"][0].startswith(f"Modules run: {len(out['ran'])},"), rel, "the modules run")
    return out


def qed_of(rel, line):
    """The statement whose proof holds `line`, when the line before it is that proof's top-level QED step."""
    lines = M.text(rel).split("\n")
    _need(lines[line - 2].strip() == "<1> QED" and lines[line - 1].strip().startswith("BY "), rel,
          f"line {line} is not the BY of a top-level QED step")
    st = [s for s in M.statements(rel) if s["line"] < line]
    _need(st, rel, f"line {line} is in no statement's proof")
    return st[-1]


def scan_table(c, x, y, w, ev, sc):
    """What the scan file says of the module, line by line, and what the build compared."""
    prf = ev["files"]["proof"]
    bl = []
    for ln, rest in sc["binder"]:
        s = qed_of(prf, ln)
        bl.append(f"line {ln} · {rest}: the `BY` of the `<1> QED` step of {s['kind']} `{s['name']}` (line "
                  f"{s['line']}; found at build time)")
    cl = [f"line {ln} · {be}" for ln, be in sc["closed"]]
    src = []
    for f_, (sha, summ, listed) in sc["sources"].items():
        src.append(f"`{f_}` (`{sha}`): {summ}" + "".join(f"\n{P.code(x_)}" for x_ in listed))
    rows = [
        ["The certified run, repeated by the scan", sc["run"],
         "The digest is the proof module's at the pin, and the counts are the certified run's (compared)."],
        ["SMT queries that hold an opaque constant under a binder", f"**{len(sc['binder'])}**\n" + "\n".join(bl),
         f"\"{sc['words'].split('. The listings')[0]}.\" (the file) Which case each is, the file leaves to \"the "
         f"step at each line\"."],
        ["Obligations Zenon or Isabelle closed", f"**{len(sc['closed'])}**" + "".join(f"\n{x_}" for x_ in cl),
         "The certified run's Zenon and Isabelle lines count the same obligations."],
        ["Names: the run against a run over renamed sources", sc["names"], "\"no difference\": compared."],
        ["Capture: the obligations as tlapm prints them", sc["capture"], "\"no capture\": compared."],
        ["Untranslated operators in the sources", "\n".join(src), "Each digest is the file's at the pin."],
        ["The file's closing lines, over both modules it ran", "\n".join(sc["totals"]),
         f"The scan ran {len(sc['ran'])} proof modules: " + " and ".join(f"`{x_}`" for x_ in sc["ran"]) +
         ". These lines are of them together."]]
    return c.table(x, y, [("What the scan looked for", 420, {}),
                          (f"What `{_base(sc['file'])}` says of this module", 1760),
                          ("What the build compared, and the file's own words", w - 2180)], rows, size=13.5,
                   accent="blue", anchor="scan")


# ---------------------------------------------------------------------------------------------- the drops
DROP_RUNNER = "spec/proof-drop.py"
_DROP_HEAD = "TOPAK — each mutation hypothesis of a lemma is needed: with it dropped, the prover fails the lemma"


def drops(rel, ev):
    """What spec/proof-drop.py's file says of the module: dict(file, sha, title, prover (its line), head (the
    module's own == line), rows [dict(lemma, first, last, mut, failed)], lemmas {lemma: [(mut, failed)]} in the
    file's order, total (its last line), dropped (the count over every module in the file), modules [the proof
    modules it ran]). Compared both ways: the digests it names with the files at the pin, its prover with the
    proof run's, and its rows with every `Mut # "M_X"` hypothesis of every LEMMA of the proof module, in order,
    each lemma at the line the file gives. Every row must read "needed", and the last line must count the rows."""
    name = ev["name"]
    prf = ev["files"]["proof"]
    lines = M.text(rel).rstrip("\n").split("\n")
    _need(lines[0] == _DROP_HEAD, rel, "line 1 is not the drop results' title")
    m = re.fullmatch(r"Prover: (tlapm \w+ \(binary sha256 [0-9a-f]{16}\)) · driver: proof-drop\.py \(sha256 "
                     r"([0-9a-f]{16})\) · each run: tlapm --toolbox <first> <last> on a scratch copy", lines[1])
    _need(m, rel, "line 2 is not the prover line")
    _need(ev["proof"]["prover"].startswith(m.group(1) + " · "), rel, "its prover is not the proof run's")
    _need(M.sha16(DROP_RUNNER) == m.group(2), rel, f"cites {DROP_RUNNER} as {m.group(2)}")
    out = dict(file=rel, sha=M.sha16(rel), title=lines[0], prover=lines[1], rows=[], lemmas={}, modules=[])
    n_all, mine = 0, False
    for ln in lines[2:-1]:
        h = re.fullmatch(r"== (\w+)\.tla \(sha256 ([0-9a-f]{16})\) · extends (\w+)\.tla \(sha256 "
                         r"([0-9a-f]{16})\)", ln)
        if h:
            out["modules"].append(h.group(1) + ".tla")
            mine = h.group(1) == f"{name}_proof"
            if mine:
                _need(h.group(3) == name and h.group(2) == ev["sha"][prf]
                      and h.group(4) == ev["sha"][ev["files"]["module"]], rel, f"its digests of {name}")
                out["head"] = ln[3:]
            continue
        if not ln.strip():
            continue
        r = re.fullmatch(r"(\w+) \(lines (\d+)-(\d+)\) without (M_\w+): (.+)", ln)
        _need(r, rel, f"a line that is neither a module's nor a drop's: {ln[:60]!r}")
        n_all += 1
        v = re.fullmatch(r"needed: (\d+) obligation\(s\) of the lemma fail", r.group(5))
        _need(v and int(v.group(1)) > 0, rel, f"{r.group(1)} without {r.group(4)}: {r.group(5)}")
        if mine:
            out["rows"].append(dict(lemma=r.group(1), first=int(r.group(2)), last=int(r.group(3)), mut=r.group(4),
                                    failed=int(v.group(1))))
    _need("head" in out, rel, f"no section for {name}_proof.tla")
    stm = {s["name"]: s for s in ev["statements"] if s["kind"] == "LEMMA"}
    want = [(s["name"], mt) for s in ev["statements"] if s["kind"] == "LEMMA" for mt in excluded(s)]
    _need([(r["lemma"], r["mut"]) for r in out["rows"]] == want, rel,
          f"its drops are not every mutation hypothesis of every lemma of {_base(prf)}, in order")
    for r in out["rows"]:
        _need(stm[r["lemma"]]["line"] == r["first"] <= r["last"], rel, f"{r['lemma']} is not at line {r['first']}")
        out["lemmas"].setdefault(r["lemma"], []).append((r["mut"], r["failed"]))
    t = re.fullmatch(r"Hypotheses dropped: (\d+) · needed: (\d+) · not needed or no verdict: (\d+)", lines[-1])
    _need(t and int(t.group(1)) == int(t.group(2)) == n_all and t.group(3) == "0", rel,
          "its last line does not count its rows, or a hypothesis is not needed")
    out["total"], out["dropped"] = t.group(0), n_all
    return out


def drop_table(c, x, y, w, ev, dr):
    """The drop results of the module, a row for each lemma that takes a mutation hypothesis: where the file has
    it, and for each hypothesis dropped the obligations of the lemma the prover then fails."""
    stm = {s["name"]: s for s in ev["statements"]}
    rows = []
    for lem, ds in dr["lemmas"].items():
        r0 = next(r for r in dr["rows"] if r["lemma"] == lem)
        rows.append([f"`{lem}`", f"lines {r0['first']} to {r0['last']}", f"`{stm[lem]['assume']}`",
                     "\n".join(f"without `{mt}`: **needed**, {k} obligation{'s' if k != 1 else ''} of the lemma "
                               f"fail{'' if k != 1 else 's'}" for mt, k in ds), str(len(ds))])
    rows.append({"cells": ["**The module**", "", f"{dr['head']}",
                           f"**{len(dr['rows'])}** dropped, each needed. The file's last line, over the "
                           f"{len(dr['modules'])} proof modules it ran: \"{dr['total']}\"", f"**{len(dr['rows'])}**"],
                 "accent": "teal"})
    return c.table(x, y, [("Lemma", 300, {}), ("Its lines (the file)", 260),
                          ("Its hypotheses (the proof module)", 1100),
                          (f"With one mutation hypothesis dropped (`{_base(dr['file'])}`)", w - 1880),
                          ("Dropped", 220)], rows, size=13.5, accent="teal", anchor="drops")


def elsewhere(c, x, y, w, ev, ids):
    """modpage.elsewhere, for a module that may be named by no other diagram: then a sentence, and the same
    check that the list is the set of diagrams whose committed SVGs name the module's file."""
    if ids:
        return P.elsewhere(c, x, y, w, ev, ids)
    import json
    import lib
    manifest = json.loads((P.HERE / "manifest.json").read_text("utf-8"))
    fname = _base(ev["files"]["module"])
    rx = re.compile(rf"(?<![\w_]){re.escape(fname)}")
    found = [pid for pid in manifest if not pid.startswith(lib.LOCAL_FAMILIES)
             and rx.search(re.sub(r"<[^>]+>", " ", (P.HERE / manifest[pid]["file"]).read_text("utf-8")))]
    _need(not found, "the manifest", f"the diagrams that name {fname} are {sorted(found)}, the diagram lists none")
    return y + c.para(x, y, w, f"No other diagram's committed SVG names `{fname}` in its text (the I family aside; "
                      "found at build time, 2026.12.02). The module and its record were written on 2026.12.02.",
                      14, "ink")
