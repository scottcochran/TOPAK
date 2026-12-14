#!/usr/bin/env python3
"""Survey what in decisions/ could be ratified, and what each item waits on.

    readiness.py                 the survey: every Proposed record and every pending amendment or erratum
    readiness.py ADR-0057 ...    the same, with every condition line of the named records
    readiness.py --json          the survey as JSON
    readiness.py --selftest      run the script against small records made to exercise each rule

Run from anywhere inside the repository, or pass --root. It reads and writes nothing but its output.

It reads form only. It reports how a record marks its own ratification condition ("Met", "Not met"), which records
a condition names, and whether a digest a condition cites is still the file's. It cannot tell that a line marked Met
is met, and a record it calls open for the custodian is ready only if the custodian says so (ADR-0029 section 2).
Exit status is 0 unless the script cannot run or its self-test fails.
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys
import tempfile

PINS = "mechanism/corpus-pins.sha256"

MET, PART, NOT, UNMARKED = "met", "met in part", "not met", "unmarked"
EVIDENCE, CUSTODIAN, READER, WAITS = "evidence", "custodian", "reader", "waits on a record"


def find_root(start):
    for p in [start, *start.parents]:
        if (p / "decisions").is_dir() and (p / PINS).is_file():
            return p
    sys.exit("readiness: not inside a TOPAK checkout (no decisions/ with mechanism/corpus-pins.sha256)")


def unstruck(text):
    """The text with ~~struck~~ spans removed: a revision's old wording is not what the record says."""
    return re.sub(r"~~.*?~~", "", text, flags=re.S)


def adr_ids(text):
    """Every ADR number in text, with 'ADR-0059 to ADR-0066' expanded."""
    ids = set()
    for a, b in re.findall(r"ADR-(\d{4}) to (?:ADR-)?(\d{4})", text):
        ids |= {f"ADR-{n:04d}" for n in range(int(a), int(b) + 1)}
    ids |= {f"ADR-{n}" for n in re.findall(r"ADR-(\d{4})", text)}
    return ids


# ---------------------------------------------------------------- one record

def header_field(text, name):
    m = re.search(rf"^\*\*{name}:\*\*(.*)$", text, re.M)
    return m.group(1).strip() if m else ""


def condition_section(text):
    """(heading line number, body) of the ratification condition, or (None, '')."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if re.match(r"^(#{2,4} .*Ratification condition|\*\*Ratification condition:\*\*)", line):
            body = []
            for nxt in lines[i + 1:]:
                if re.match(r"^(#{2,4} |---\s*$|\*\*[A-Z][A-Za-z ]+:\*\*)", nxt):
                    break
                body.append(nxt)
            return i + 1, "\n".join(body)
    return None, ""


def bullets(body):
    """Top-level bullets of a section, each with its continuation lines."""
    out, cur = [], None
    for line in body.split("\n"):
        if line.startswith("- "):
            cur = [line[2:]]
            out.append(cur)
        elif cur is not None and (line.startswith(" ") or not line.strip()):
            cur.append(line)
        else:
            cur = None
    return ["\n".join(b).strip() for b in out]


def label_of(bullet):
    flat = " ".join(unstruck(bullet).split())
    flat = re.sub(r"^(⟨[^⟩]+⟩\s*)+", "", flat)
    m = re.match(r"\*\*(.+?)\*\*", flat)
    text = m.group(1) if m else flat
    text = text.rstrip(":.,")
    return text if len(text) <= 96 else text[:93].rstrip() + "..."


def mark_of(bullet):
    t = unstruck(bullet)
    has_not = bool(re.search(r"\bNot met\b", t))
    has_part = bool(re.search(r"\bMet in part\b|\bMet\b[^.]{0,60}\bnot (?:on|at|in)\b|\bMet, but for\b", t))
    has_met = bool(re.search(r"\bMet\b", re.sub(r"\bNot met\b", "", t)))
    if has_met and (has_not or has_part):
        return PART
    if has_not:
        return NOT
    if has_met:
        return MET
    return UNMARKED


def kind_of(bullet):
    lab = label_of(bullet)
    flat = " ".join(unstruck(bullet).split())
    if re.search(r"reader who is not the drafter", lab, re.I):
        return READER
    if re.search(r"custodian", lab, re.I):
        return CUSTODIAN
    if re.search(r"ADR-\d{4}", lab) and re.search(
            r"ratified|in force|confirmed first|no longer provisional", lab + " " + flat[:240], re.I):
        return WAITS
    if re.search(r"records? .{0,40}(are|is) in force", lab, re.I):
        return WAITS
    return EVIDENCE


def waits_named(bullet):
    """Records a waiting line names. The line's own marks ('Not met: ADR-0069 is Proposed') are part of it."""
    return adr_ids(unstruck(bullet))


def cited_digests(body, root):
    """(path, cited, actual) for each `path` (`16 hex`) the section cites whose file now differs."""
    out, seen = [], set()
    t = unstruck(body)
    for m in re.finditer(r"`([^`\s]+)`\s*\((?:[^`()]{0,40})`([0-9a-f]{16})`", t):
        path, cited = m.group(1), m.group(2)
        f = root / path
        if (path, cited) in seen or not f.is_file():
            continue
        seen.add((path, cited))
        actual = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
        if actual != cited:
            out.append({"path": path, "cited": cited, "tree": actual})
    return out


def pending_rows(text):
    """History rows by tag whose last cell begins with Pending."""
    out = {}
    for m in re.finditer(r"^\| ((?:A|E)\d+) \| (.*)$", text, re.M):
        cells = m.group(2).rstrip().rstrip("|").split(" | ")
        state = cells[-1].strip()
        if re.match(r"\*\*Pending\*\*", state):
            title = re.match(r"\*\*(.+?)\*\*", cells[1].strip() if len(cells) > 1 else "")
            out[m.group(1)] = {"kind": cells[0].strip(), "state": state,
                               "title": title.group(1).rstrip(".") if title else ""}
    return out


def dependence(state, own):
    """What a pending item's state cell says it takes force with: ('alone'|'with'|'unstated', [targets])."""
    s = " ".join(state.split())
    if re.search(r"Stands alone|Takes force on its own ratification", s):
        return "alone", []
    m = re.search(r"Takes force only with (.+?) ratification", s)
    if not m:
        m = re.search(r"[Rr]atif(?:ies|y) (?:in one batch )?with (.+?)(?:, or not at all|\.|$)", s)
    if m:
        targets = []
        for adr, item in re.findall(r"(ADR-\d{4})(?:'s)?(?: ((?:A|E)\d+))?", m.group(1)):
            targets.append(f"{adr} {item}".strip())
        return ("with", targets) if targets else ("unstated", [])
    return "unstated", []


def read_record(path, root):
    text = path.read_text()
    rid = path.stem
    status = header_field(text, "Status")
    title = re.search(r"^# (.+)$", text, re.M)
    rec = {"id": rid, "title": title.group(1).strip() if title else "", "status": status,
           "proposed": status.startswith("Proposed"), "provisional": "provisional" in status.lower(),
           "lines": [], "condition_at": None, "digests_moved": [], "pending": [], "stale_rows": []}

    if rec["proposed"]:
        at, body = condition_section(text)
        rec["condition_at"] = at
        for b in bullets(body):
            kind = kind_of(b)
            rec["lines"].append({"label": label_of(b), "mark": mark_of(b), "kind": kind,
                                 "names": sorted(waits_named(b) - {rid})})
        rec["digests_moved"] = cited_digests(body, root)

    listed = set(re.findall(r"\*\*((?:A|E)\d+)\*\*", header_field(text, "Pending")))
    rows = pending_rows(text)
    for tag in sorted(listed, key=lambda t: (t[0], int(t[1:]))):
        row = rows.get(tag)
        how, targets = dependence(row["state"], rid) if row else ("unstated", [])
        rec["pending"].append({"tag": tag, "title": row["title"] if row else "", "how": how, "targets": targets,
                               "has_row": row is not None})
    rec["stale_rows"] = sorted(set(rows) - listed, key=lambda t: (t[0], int(t[1:])))
    return rec


# ---------------------------------------------------------------- the corpus

def cycles(edges):
    """Strongly connected components of size > 1, by Tarjan's algorithm."""
    index, low, on, stack, out, n = {}, {}, set(), [], [], [0]

    def visit(v):
        index[v] = low[v] = n[0]
        n[0] += 1
        stack.append(v)
        on.add(v)
        for w in sorted(edges.get(v, ())):
            if w not in index:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on.discard(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1:
                out.append(sorted(comp))

    for v in sorted(edges):
        if v not in index:
            visit(v)
    return sorted(out)


def survey(root):
    recs = {r["id"]: r for r in (read_record(p, root) for p in sorted((root / "decisions").glob("ADR-*.md")))}
    edges = {}
    for r in recs.values():
        if not r["proposed"]:
            continue
        blockers = set()
        for line in r["lines"]:
            # A waiting line holds the record up by what it names. So does an evidence line that is not marked
            # met and names a Proposed record ("The floor's stage carries FD1 to FD3 (ADR-0067)").
            if line["kind"] in (CUSTODIAN, READER) or (line["kind"] == EVIDENCE and line["mark"] == MET):
                continue
            only_proposed = line["kind"] == EVIDENCE
            open_ = []
            for other in line["names"]:
                o = recs.get(other)
                if o is None:
                    if not only_proposed:
                        open_.append(f"{other} (no file)")
                elif o["proposed"]:
                    open_.append(f"{other} (Proposed)")
                    blockers.add(other)
                elif not only_proposed and o["provisional"] and re.search(r"provisional|confirmed", line["label"], re.I):
                    open_.append(f"{other} (provisional)")
            line["open"] = open_
        edges[r["id"]] = blockers

        ev = [x for x in r["lines"] if x["kind"] == EVIDENCE]
        r["counts"] = {m: sum(1 for x in ev if x["mark"] == m) for m in (MET, PART, NOT, UNMARKED)}
        r["waits_on"] = sorted({o for x in r["lines"] for o in x.get("open", [])})
        people = [x for x in r["lines"] if x["kind"] in (CUSTODIAN, READER) and x["mark"] != MET]
        c = r["counts"]
        if r["condition_at"] is None or not r["lines"]:
            r["verdict"] = "no ratification condition found"
        elif c[NOT]:
            r["verdict"] = "blocked"
        elif c[PART]:
            r["verdict"] = "met in part"
        elif c[UNMARKED]:
            r["verdict"] = "unmarked"
        elif r["waits_on"]:
            r["verdict"] = "waits"
        elif people:
            r["verdict"] = "open for the custodian"
        else:
            r["verdict"] = "every line marked met"
        r["people_open"] = len(people)

    for r in recs.values():
        for p in r["pending"]:
            waiting = []
            for t in p["targets"]:
                adr, _, item = t.partition(" ")
                o = recs.get(adr)
                if o is None:
                    waiting.append(f"{t} (no file)")
                elif item:
                    if any(q["tag"] == item for q in o["pending"]):
                        waiting.append(f"{t} (pending)")
                elif o["proposed"]:
                    waiting.append(f"{t} (Proposed)")
            p["waiting"] = waiting
            if not p["has_row"]:
                p["verdict"] = "no History row"
            elif p["how"] == "alone":
                p["verdict"] = "stands alone"
            elif p["how"] == "with" and not waiting:
                p["verdict"] = "its lead is in force"
            elif p["how"] == "with":
                p["verdict"] = "waits"
            else:
                p["verdict"] = "dependence unstated"
    return {"records": recs, "cycles": cycles(edges)}


# ---------------------------------------------------------------- output

ORDER = ["every line marked met", "open for the custodian", "waits", "met in part", "unmarked", "blocked",
         "no ratification condition found"]


def render(s, detail=()):
    recs = s["records"]
    prop = [r for r in recs.values() if r["proposed"]]
    out = ["TOPAK: what could be ratified, read from the records' own marks",
           "Form only. A line marked Met is the record's claim, and ratifying is the custodian's act.", ""]

    out.append(f"== Proposed records: {len(prop)}")
    for v in ORDER:
        group = sorted((r for r in prop if r["verdict"] == v),
                       key=lambda r: (r.get("counts", {}).get(NOT, 0), len(r.get("waits_on", [])), r["id"]))
        if not group:
            continue
        out.append(f"\n-- {v}: {len(group)}" + (", fewest unmet lines first" if v == "blocked" else ""))
        for r in group:
            c = r["counts"] if "counts" in r else {}
            bits = []
            if c:
                bits.append(f"evidence lines: {c[MET]} met, {c[PART]} in part, {c[NOT]} not met, "
                            f"{c[UNMARKED]} unmarked")
            if r.get("people_open"):
                bits.append(f"{r['people_open']} for the custodian or a reader")
            if r.get("waits_on"):
                bits.append("open records its unmet lines name: " + ", ".join(r["waits_on"]))
            if r["digests_moved"]:
                bits.append(f"{len(r['digests_moved'])} cited digest(s) differ from the tree")
            out.append(f"   {r['id']}  " + " · ".join(bits))

    if s["cycles"]:
        out.append("\n== Records whose conditions name each other: one batch, or the custodian changes one")
        for comp in s["cycles"]:
            out.append("   " + ", ".join(comp))

    pend = [(r["id"], p) for r in recs.values() for p in r["pending"]]
    out.append(f"\n== Pending amendments and errata: {len(pend)}")
    for v in ["stands alone", "its lead is in force", "dependence unstated", "no History row", "waits"]:
        group = [(i, p) for i, p in pend if p["verdict"] == v]
        if not group:
            continue
        out.append(f"\n-- {v}: {len(group)}")
        if v == "waits":
            by = {}
            for i, p in group:
                by.setdefault(", ".join(p["waiting"]), []).append(f"{i} {p['tag']}")
            for lead in sorted(by):
                out.append(f"   on {lead}: " + ", ".join(by[lead]))
        else:
            for i, p in group:
                out.append(f"   {i} {p['tag']}  {p['title']}")

    stale = [(r["id"], r["stale_rows"]) for r in recs.values() if r["stale_rows"]]
    if stale:
        n = sum(len(t) for _, t in stale)
        out.append(f"\n== History rows whose state still says Pending, not on their record's Pending line: {n}")
        out.append("   (ratified or withdrawn by a later row; the earlier practice left the row as drafted)")
        for i, tags in stale:
            out.append(f"   {i}: " + ", ".join(tags))

    for rid in detail:
        r = recs.get(rid)
        if r is None:
            out.append(f"\n== {rid}: no such record")
            continue
        out.append(f"\n== {rid}  {r['title']}")
        out.append(f"   Status: {r['status'][:110]}")
        if r["proposed"]:
            where = f"decisions/{rid}.md:{r['condition_at']}" if r["condition_at"] else "none found"
            out.append(f"   Ratification condition: {where} · {r['verdict']}")
            for x in r["lines"]:
                extra = ""
                if x["kind"] == WAITS:
                    extra = "  -> " + (", ".join(x.get("open", [])) or "nothing it names is open")
                elif x.get("open"):
                    extra = "  -> names " + ", ".join(x["open"])
                out.append(f"   [{x['mark']:<11}] ({x['kind']}) {x['label']}{extra}")
            for d in r["digests_moved"]:
                out.append(f"   digest moved: {d['path']} cited {d['cited']}, tree {d['tree']}")
        for p in r["pending"]:
            w = (" on " + ", ".join(p["waiting"])) if p["waiting"] else ""
            out.append(f"   pending {p['tag']}: {p['verdict']}{w} · {p['title']}")
        if r["stale_rows"]:
            out.append("   rows still marked Pending: " + ", ".join(r["stale_rows"]))
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- self-test

def selftest():
    def rec(n, status, cond="", pending="none.", rows=""):
        body = f"# ADR-{n}: test\n\n**Status:** {status}\n**Pending:** {pending}\n\n"
        if cond:
            body += f"### 9. Ratification condition\n\n{cond}\n\n---\n\n"
        return body + "## History\n\n| Rev | Kind | Change | Source | State |\n|---|---|---|---|---|\n" + rows

    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        (root / "decisions").mkdir()
        (root / "mechanism").mkdir()
        (root / PINS).write_text("")
        (root / "spec").mkdir()
        (root / "spec/M.tla").write_text("module\n")
        good = hashlib.sha256(b"module\n").hexdigest()[:16]
        files = {
            "9001": rec("9001", "Accepted (genesis) · 2026.01.01", pending="**A1**, drafted. **A2**, drafted. "
                        "**A4**, drafted. **A5**, drafted.",
                        rows="| A1 | Amendment | **One.** x | s | **Pending**: drafted. Stands alone |\n"
                             "| A2 | Amendment (dependent) | **Two.** x | s | **Pending** — drafted. Takes force "
                             "only with ADR-9002's ratification |\n"
                             "| A3 | Amendment | **Three.** x | s | **Pending** — drafted 2026.01.01 |\n"
                             "| A4 | Amendment (dependent) | **Four.** x | s | **Pending** — drafted. Takes force "
                             "only with ADR-9001 A1's ratification |\n"
                             "| A5 | Amendment (dependent) | **Five.** x | s | **Pending** — drafted. Takes force "
                             "only with ADR-9005's ratification |\n"),
            "9002": rec("9002", "Proposed · 2026.01.02",
                        "- **A module states it.** **Met** ⟨R1⟩: `spec/M.tla` (`%s`).\n"
                        "- **The reference shows it.** ~~**Not met.**~~ ⟨R2⟩ **Met** at `abc`.\n"
                        "- **A reader who is not the drafter** (ADR-0029 A2). **Not met.**\n"
                        "- **The custodian's reading of every drafter's choice.** **Not met.**" % good),
            "9003": rec("9003", "Proposed · 2026.01.03",
                        "- **ADR-9004 is ratified first**, or with this record.\n"
                        "- **A module states it.** **Met**: `spec/M.tla` (`0000000000000000`).\n"
                        "- **The floor carries it.** **Met on this record's branch, not on `main`.**\n"
                        "- **The reference shows it.** **Not met: nothing is built.**"),
            "9007": rec("9007", "Proposed · 2026.01.07",
                        "- **ADR-9008 is ratified first**, or with this record.\n"
                        "- **A module states it.** **Met** (ADR-9002).\n"
                        "- **The reference.** **Met in part**: the cells are the tests'."),
            "9008": rec("9008", "Proposed · 2026.01.08",
                        "- **The floor's stage** carries F1 (ADR-9007).\n"
                        "- **A module states it.** **Met.**"),
            "9004": rec("9004", "Proposed · 2026.01.04",
                        "- **ADR-9003 is ratified**, or the custodian takes another route.\n"
                        "- Gate cases over synthetic records,\n  each seen to fire."),
            "9005": rec("9005", "Accepted (genesis) · provisional · 2026.01.05"),
            "9006": rec("9006", "Proposed · 2026.01.06",
                        "- **ADR-9005 is no longer provisional**, and ADR-9001 is ratified.\n"
                        "- **A module states it.** **Met.**"),
        }
        for n, text in files.items():
            (root / f"decisions/ADR-{n}.md").write_text(text)
        s = survey(root)
        r = s["records"]
        pend = {p["tag"]: p for p in r["ADR-9001"]["pending"]}
        checks = [
            ("an accepted record has no condition lines", r["ADR-9001"]["lines"] == []),
            ("a pending item that stands alone", pend["A1"]["verdict"] == "stands alone"),
            ("a pending item waits on a Proposed record",
             pend["A2"]["verdict"] == "waits" and pend["A2"]["waiting"] == ["ADR-9002 (Proposed)"]),
            ("a row marked Pending and off the Pending line is reported", r["ADR-9001"]["stale_rows"] == ["A3"]),
            ("a pending item waits on a pending amendment",
             pend["A4"]["verdict"] == "waits" and pend["A4"]["waiting"] == ["ADR-9001 A1 (pending)"]),
            ("a pending item whose lead is accepted", pend["A5"]["verdict"] == "its lead is in force"),
            ("struck Not met does not count", r["ADR-9002"]["lines"][1]["mark"] == MET),
            ("a reader line is classed as a reader's", r["ADR-9002"]["lines"][2]["kind"] == READER),
            ("a custodian line is classed as the custodian's", r["ADR-9002"]["lines"][3]["kind"] == CUSTODIAN),
            ("only people's lines open", r["ADR-9002"]["verdict"] == "open for the custodian"),
            ("a digest that matches is not reported", r["ADR-9002"]["digests_moved"] == []),
            ("a waiting line names its record", r["ADR-9003"]["lines"][0]["names"] == ["ADR-9004"]),
            ("a digest that differs is reported", len(r["ADR-9003"]["digests_moved"]) == 1),
            ("met on a branch and not on main is in part", r["ADR-9003"]["lines"][2]["mark"] == PART),
            ("a Not met evidence line blocks", r["ADR-9003"]["verdict"] == "blocked"),
            ("a line with no mark is unmarked",
             r["ADR-9004"]["lines"][1]["mark"] == UNMARKED and r["ADR-9004"]["verdict"] == "unmarked"),
            ("a continuation line stays with its bullet", len(r["ADR-9004"]["lines"]) == 2),
            ("circular waits are found, one of them through an unmet evidence line",
             s["cycles"] == [["ADR-9003", "ADR-9004"], ["ADR-9007", "ADR-9008"]]),
            ("a met evidence line that names a Proposed record is no wait",
             r["ADR-9007"]["waits_on"] == ["ADR-9008 (Proposed)"]),
            ("evidence in part and none unmet", r["ADR-9007"]["verdict"] == "met in part"),
            ("a provisional record holds up a line that asks it not be",
             r["ADR-9006"]["waits_on"] == ["ADR-9005 (provisional)"] and r["ADR-9006"]["verdict"] == "waits"),
            ("the report renders", "ADR-9003" in render(s, ["ADR-9003", "ADR-9999"])),
        ]
    failed = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(("ok    " if ok else "FAIL  ") + name)
    print(f"self-test: {len(checks) - len(failed)} of {len(checks)}")
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("records", nargs="*", help="records to show line by line, as ADR-0057 or 57")
    ap.add_argument("--root", type=pathlib.Path)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    root = a.root or find_root(pathlib.Path.cwd().resolve())
    s = survey(root)
    if a.json:
        json.dump(s, sys.stdout, indent=1, ensure_ascii=False)
        print()
        return
    detail = [x if x.startswith("ADR-") else f"ADR-{int(x):04d}" for x in a.records]
    sys.stdout.write(render(s, detail))


if __name__ == "__main__":
    main()
