"""E6 — Planted records and two Observers: one cell as ADR-0080 and ADR-0081 (both Proposed) would have it, a
plant's life, the cases a colluder is left with, what is accepted today against what would read, and the evidence.

Drawn 2026.12.02 against ADR-0080 at R5 and ADR-0081 at R3, and brought the same day to ADR-0080 at R6 and ADR-0081
at R4 (pin 532ea06): the digests of DualCoupling's files and of the scan, the hypotheses dropped (19 and 13, now read
from the results file of the runs), the scan's two obligations that Isabelle closed, and the five entries ADR-0081 R4
names (two more revisions in place, and three revisions to pending entries). Both records are Proposed and nothing
here is in force: the eleven dependent entries on accepted records are pending and not applied. Every table of a
record is drawn from the record's own file at the pin, with struck text left out, and every count, tag, status and
digest is compared with a literal below at build time.
"""
import re

import lib
import modules as M
import sources
from lib import Canvas, linked, poster_link

ID, SLUG = "E6", "planted-records-two-observers"
RECORDS = ('ADR-0080', 'ADR-0081')   # the records this diagram draws in full: a name of one opens it
# The modules a name written here is of, where another module defines the same name (`CorrelatorNeverGates`).
NAME_FILES = ("spec/Planting.tla", "spec/DualCoupling.tla")
# Names written here that are DualCoupling.tla's, where another diagram anchors the same name for Coupling.tla (G3's
# `CorrelatorNeverGates`, E4's `M_CORR`): each opens the file given, at its definition there, or nothing for None.
# The library sends a code run to the one other diagram that anchors it before it looks at NAME_FILES.
OWN_NAMES = {"CorrelatorNeverGates": "spec/DualCoupling.tla", "M_CORR": None}

W = 3200

A80, A81 = "decisions/ADR-0080.md", "decisions/ADR-0081.md"
SKETCH = "derived/topak-two-observers-three-lineages-planted-records-2026.11.28.md"
SCAN = "spec/proof-scan-results-2026.12.02.txt"
DROP = "spec/proof-drop-results-2026.12.02.txt"

# ------------------------------------------------------------------------------------------------ expectations
# What this diagram expects the files to say. build() compares each with the file and stops with what to re-read.
SKETCH_SHA = "b287d96115b66955"            # as ADR-0080's and ADR-0081's Provenance notes cite the sketch
STATUS = {A80: "Proposed · 2026.12.02", A81: "Proposed · 2026.12.02"}
HISTORY = {A80: ["—", "R1", "R2", "R3", "R4", "R5", "R6"],     # the History rows, in order
           A81: ["—", "R1", "R2", "R3", "R4"]}
CUSTODIAN = {A80: ["K1", "K2", "K3", "K4", "K5", "K6"], A81: ["K1", "K2", "K3", "K4"]}   # the ⟨K⟩ marks in use
K_WHERE = {   # where each mark stands in the record as it reads now (struck text left out)
    A80: {"K1": "header, §2, §4, Options", "K2": "header, Context, §6, Options",
          "K3": "header, §7, §10, Options, Open obligations",
          "K4": "header, §1, Options", "K5": "header, §3, §7, Options, Open obligations",
          "K6": "header, §1, §2, §3, Options, Consequences"},
    A81: {"K1": "header, §1, Options", "K2": "header, §4", "K3": "header, §2, Options", "K4": "header, §3, Options"},
}
DRAFTER_CHOICES = {A80: 12, A81: 6}        # "(drafter's choice)" marks that are not struck
# The pending entries on accepted records: (record, entry, the Proposed record it depends on). Each record's own
# Pending line must name it as drafted 2026.12.02, dependent, marked inline and not applied; and no other record's
# Pending line may name an entry dependent on ADR-0080 or ADR-0081.
PENDING = [
    ("ADR-0003", "A4", "ADR-0080"), ("ADR-0016", "A3", "ADR-0081"), ("ADR-0017", "A1", "ADR-0081"),
    ("ADR-0024", "A5", "ADR-0081"), ("ADR-0037", "A6", "ADR-0081"), ("ADR-0038", "A1", "ADR-0080"),
    ("ADR-0038", "A2", "ADR-0081"), ("ADR-0039", "A4", "ADR-0080"), ("ADR-0039", "A5", "ADR-0081"),
    ("ADR-0043", "A4", "ADR-0080"), ("ADR-0045", "A6", "ADR-0080"),
]
ACCEPTED = "Accepted (genesis)"            # the status of every record in PENDING
# Revisions in place on records that are themselves Proposed: (record, History tag, the record it depends on).
# No other record's History may hold a revision dependent on ADR-0080 or ADR-0081.
IN_PLACE = [("ADR-0051", "R4", "ADR-0080"), ("ADR-0035", "R9", "ADR-0080"),
            ("ADR-0035", "R10", "ADR-0081"), ("ADR-0051", "R5", "ADR-0081"),
            ("ADR-0054", "R8", "ADR-0081"), ("ADR-0055", "R4", "ADR-0081")]
# Revisions to a pending entry of PENDING, on its accepted record: (record, History tag, the pending entry it
# revises, the record that entry depends on). Each is pending with its entry and not applied; and no other History
# row may be a revision to an entry of PENDING.
TO_PENDING = [("ADR-0039", "R6", "A5", "ADR-0081"), ("ADR-0037", "R6", "A6", "ADR-0081"),
              ("ADR-0024", "R3", "A5", "ADR-0081")]
VALUES = ["`ρ_plant`", "`m_plant`", "`c_canon`", "`g_plant`"]     # ADR-0080 §7, each with the bound "**Not set**"
ASSUMPTIONS = ["**A-0080-1**", "**A-0080-2**"]                    # ADR-0080 §8
DEGENERACIES = {A80: ["**D-0080-1**", "**D-0080-2**", "**D-0080-3**"],
                A81: ["**D-0081-1**", "**D-0081-2**", "**D-0081-3**"]}
CASES = [   # ADR-0081 §5, first column; the accent each row is drawn in (what both records leave of the case)
    ("One cell Observer silent, the other honest and able", "green"),
    ("The honest Observer killed, partitioned or starved, the colluder live", "green"),
    ("Both cell Observers silent on everything", "amber"),
    ("Every watcher silent on a real defect, each answering its plants", "red"),
    ("All three lineages let one class of defect pass, with no message", "red"),
    ("A watcher raises false findings", "red"),
]
CLAUSES = ["§2, the admit", "§2, coverage across rounds", "§3, Build's promotion"]   # ADR-0081 §3, first column
COMPARED = ["Silence is compared with", "Needs a second opinion", "Works when every watcher is silent",
            "A Byzantine watcher can manufacture a miss for another", "Covers defects"]   # the sketch §5.1
NOT_MET = {   # every unstruck "**Not met…**" of the ratification condition, in order, but "Not met by the module:"
    A80: ["Not met: ADR-0051 is Proposed.", "Not met: none is set.", "Not met: nothing is measured.",
          "Not met: ADR-0035 §6's suite is unbuilt.",
          "Not met: nothing is built, and the reference has no read ACL (I8).", "Not met.", "Not met."],
    A81: ["Not met.", "Not met: ADR-0035 is Proposed, its thresholds are not set, and no lineage is projected.",
          "Not met: nothing is built.", "Not met.", "Not met."],
}
EVIDENCE = {
    "Planting": dict(
        record=A80, module="203bd0f669bb51b8", rows_file="bfc5c1760264a658", results="43b70c2b95d935da",
        proof="4983de1f09c2cd08", proof_results="92657b9ed4ab902e", cert="6a0321b12a587db3",
        rows=183, configs=5, properties=12, mutations=14, witnesses=8, largest=493491,
        obligations=829, checked=811, ls4=18, binder=5, hypotheses=19, isabelle=2, zenon=0),
    "DualCoupling": dict(
        record=A81, module="3b51275979b6134b", rows_file="4ce8b6569bee9824", results="7729cc8ec0916745",
        proof="2b0f40819552d091", proof_results="8795e2d5a03d8c89", cert="0c26a56e2b43b645",
        rows=30, configs=3, properties=4, mutations=4, witnesses=5, largest=92944,
        obligations=424, checked=419, ls4=5, binder=2, hypotheses=13, isabelle=0, zenon=0),
}
# What a proof run printed besides its result (the proof results file's lines before "All <n> obligations proved").
NOTES = {"Planting": [], "DualCoupling": ["Zenon error: exhausted search space without finding a proof"]}
SCAN_SHA = "e62665b030adb2b1"
SCAN_SAYS = dict(run=2, certifies=2, captures=0, differs=0)
# The runs with one mutation hypothesis of a lemma dropped (spec/proof-drop.py): the file's digest as both records
# cite it, and its summary line. EVIDENCE's `hypotheses` is the count of its lines for the module, each "needed".
DROP_SHA = "77a0750520167716"
DROP_SAYS = dict(dropped=32, needed=32, other=0)
# The lemma each record says its earlier count left out, and the one whose hypotheses that lemma repeats.
DROP_LEFT_OUT = {"Planting": ("GatesValid", "EffectEnabled"), "DualCoupling": ("CorrValid", "EffectEnabled")}
PROVER = "tlapm 7824dab"
# The theorems proved under more hypotheses than the TLC rows call for: theorem -> the mutations its ASSUME excludes
# that no row has break its property. Every other theorem of a property excludes exactly the mutations that break it.
EXTRA = {"Planting": {"MapKeepsTheBound": ["M_COUNT"], "NothingHereGates": ["M_RAWMARK"]},
         "DualCoupling": {"CorrelatorNeverGates": ["M_ANYONE", "M_FASTER"]}}
# The mutations that are ADR-0080's own earlier text (§10), as Planting.tla's header marks them.
OWN_TEXT = {"M_ONTOPIC": "THIS IS ADR-0080'S FIRST DRAFT, before R1.", "M_LATE": "ADR-0080'S FIRST DRAFT.",
            "M_SHARED": "THIS IS ADR-0080 AT R1, before R2."}

WORDS = {0: "none", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 10: "ten",
         11: "eleven", 12: "twelve", 14: "fourteen"}


# ------------------------------------------------------------------------------------------------ reading
def _need(cond, rel, what):
    if not cond:
        raise M.CorpusError(f"E6: {rel}: {what}")


def _norm(s):
    return re.sub(r"\s+", " ", s).strip()


_LIVE = {}


def _live(rel):
    """A record as it reads at its latest revision: struck text left out, revision marks and italics dropped
    (a revision's new text is set in italics after its ⟨Rn⟩ mark). The custodian's ⟨Kn⟩ marks are kept."""
    if rel not in _LIVE:
        t = M.text(rel)
        _need(t.count("~~") % 2 == 0, rel, "an odd number of ~~: struck text cannot be told from live text")
        t = re.sub(r"~~.*?~~", "", t, flags=re.S)
        t = re.sub(r"[ \t]*⟨R\d+⟩", "", t)
        t = re.sub(r"^> ?", "", t, flags=re.M)          # the Provenance note is a block quotation
        t = re.sub(r"(?<![*\\])\*(?!\*)((?:[^*]|\*\*)+?)(?<!\*)\*(?!\*)", r"\1", t, flags=re.S)
        _LIVE[rel] = t
    return _LIVE[rel]


def _plain(s):
    """Text with marks, bold and code font dropped, for comparing a quotation with its source."""
    s = re.sub(r"⟨[^⟩]*⟩", "", s)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"\s+([,.;:)])", r"\1", _norm(s))
    return _norm(s)


_PLAIN = {}


def q(rel, s):
    """`s`, once it is found in the file as it reads now: a quotation or a close statement the build checks."""
    if rel not in _PLAIN:
        _PLAIN[rel] = _plain(_live(rel))
    _need(_plain(s) in _PLAIN[rel], rel, f"does not say {s[:90]!r}: re-read it, and redraw what quotes it")
    return s


def _rec(name):
    return f"decisions/{name}.md"


def _section(rel, heading):
    """The text under a heading line of a record as it reads now, to the next heading of its level or above."""
    t = _live(rel)
    lines = t.split("\n")
    at = [i for i, ln in enumerate(lines) if ln.startswith(heading)]
    _need(len(at) == 1, rel, f"not one heading {heading!r}")
    level = len(heading) - len(heading.lstrip("#"))
    out = []
    for ln in lines[at[0] + 1:]:
        m = re.match(r"(#+) ", ln)
        if m and len(m.group(1)) <= level:
            break
        out.append(ln)
    return "\n".join(out)


def _table(rel, heading, nth=0):
    """The nth Markdown table under a heading: (header cells, rows of cells), each cell cleaned of spare spaces."""
    lines = _section(rel, heading).split("\n")
    tables, cur = [], None
    for ln in lines:
        if ln.startswith("|"):
            cur = cur if cur is not None else []
            cur.append([re.sub(r"\s+([,.;:)])", r"\1", _norm(cell)) for cell in ln.strip().strip("|").split("|")])
        elif cur is not None:
            tables.append(cur)
            cur = None
    if cur is not None:
        tables.append(cur)
    _need(len(tables) > nth, rel, f"no table {nth + 1} under {heading!r}")
    t = tables[nth]
    _need(len(t) >= 3 and all(len(r) == len(t[0]) for r in t), rel, f"the table under {heading!r} is ragged")
    return t[0], t[2:]


def _first(rows, expected, rel, what):
    got = [r[0] for r in rows]
    _need(got == expected, rel, f"{what}: its rows are {got}, and this diagram expects {expected}")


def _status(rel):
    m = re.search(r"^\*\*Status:\*\* (.+)$", M.text(rel), re.M)
    _need(m, rel, "no Status line")
    return m.group(1)


def _pending_line(rel):
    m = re.search(r"^\*\*Pending:\*\* (.+)$", M.text(rel), re.M)
    _need(m, rel, "no Pending line")
    return m.group(1)


_ENTRY = re.compile(r"\*\*(A\d+)\*\*, drafted (\d{4}\.\d\d\.\d\d), dependent on (ADR-\d{4}) \(Proposed\): (.*?), "
                    r"marked inline and not applied\.")


def _pending():
    """Every pending entry, on any record, that depends on ADR-0080 or ADR-0081, from the records' Pending lines:
    [(record, entry, on, what it would change)]. Compared with PENDING both ways."""
    out = []
    for rel in sorted(f for f in M.pin().files if re.fullmatch(r"decisions/ADR-\d{4}\.md", f)):
        m = re.search(r"^\*\*Pending:\*\* (.+)$", M.text(rel), re.M)
        if not m:
            continue
        name = rel[len("decisions/"):-3]
        for e in _ENTRY.finditer(m.group(1)):
            if e.group(3) in RECORDS:
                _need(e.group(2) == "2026.12.02", rel, f"{e.group(1)} is not drafted 2026.12.02")
                out.append((name, e.group(1), e.group(3), e.group(4)))
    got = [p[:3] for p in out]
    _need(sorted(got) == sorted(PENDING), "decisions/",
          f"the pending entries dependent on ADR-0080 or ADR-0081 are {sorted(got)}, and this diagram expects "
          f"{sorted(PENDING)}: re-read the Pending lines")
    for name, tag, on, _ in out:
        rel = _rec(name)
        _need(_status(rel).startswith(ACCEPTED), rel, f"its status is not {ACCEPTED!r}")
        _need(f"Pending ⟨{tag}⟩, not applied" in M.text(rel), rel, f"no inline 'Pending ⟨{tag}⟩, not applied'")
        _need(_status(_rec(on)).startswith("Proposed"), _rec(on), "is no longer Proposed: the entry is not pending")
    order = {p: i for i, p in enumerate(PENDING)}
    return sorted(out, key=lambda p: order[p[:3]])


def _history(rel):
    head, rows = _table(rel, "## History")
    _need(head[0] == "Tag", rel, "the History table does not lead with Tag")
    return rows


_REVISION = re.compile(r"^\| (R\d+) \| Revision \((dependent on|to pending) ([^|)]*)\) \| (.*) \|$", re.M)


def _revisions():
    """Every History row, on any record, that is a revision dependent on ADR-0080 or ADR-0081 or a revision to a
    pending entry of PENDING: ({(record, tag, on)}, {(record, tag, entry): the row's cells after its kind})."""
    dep, top = set(), {}
    entries = {(name, tag) for name, tag, _ in PENDING}
    for rel in sorted(f for f in M.pin().files if re.fullmatch(r"decisions/ADR-\d{4}\.md", f)):
        name = rel[len("decisions/"):-3]
        for m in _REVISION.finditer(M.text(rel)):
            if m.group(2) == "dependent on":
                on = re.fullmatch(r"(ADR-\d{4}), Proposed", m.group(3))
                _need(on, rel, f"History {m.group(1)} is dependent on {m.group(3)!r}, which is not one Proposed "
                      f"record")
                if on.group(1) in RECORDS:
                    dep.add((name, m.group(1), on.group(1)))
            else:
                for entry in re.findall(r"A\d+", m.group(3)):
                    if (name, entry) in entries:
                        _need((name, m.group(1), entry) not in top, rel, f"two History rows {m.group(1)}")
                        top[(name, m.group(1), entry)] = [_norm(x) for x in m.group(4).split(" | ")]
    _need(dep == set(IN_PLACE), "decisions/", f"the revisions dependent on ADR-0080 or ADR-0081 are {sorted(dep)}, "
          f"and this diagram expects {sorted(IN_PLACE)}: re-read the History rows")
    _need(set(top) == {t[:3] for t in TO_PENDING}, "decisions/", f"the revisions to a pending entry dependent on "
          f"ADR-0080 or ADR-0081 are {sorted(top)}, and this diagram expects {sorted(t[:3] for t in TO_PENDING)}: "
          f"re-read the History rows")
    return dep, top


def _to_pending():
    """The revisions to pending entries: [(record, tag, entry, on, the History row's Change cell)]."""
    out = []
    _, top = _revisions()
    for name, tag, entry, on in TO_PENDING:
        rel = _rec(name)
        _need((name, entry, on) in PENDING, rel, f"{entry} is not a pending entry dependent on {on}")
        _need(_status(rel).startswith(ACCEPTED), rel, f"its status is not {ACCEPTED!r}")
        cells = top[(name, tag, entry)]
        _need(len(cells) == 3 and re.match(r"\*\*.+?\*\*", cells[0]), rel, f"History {tag} is not a Change with a "
              f"lead sentence, a Source and a State")
        _need(on in cells[1] and cells[2].startswith("Drafted 2026.12.02") and cells[2].endswith("not reviewed"), rel,
              f"History {tag} does not give {on} as its source, or is not a draft of 2026.12.02, not reviewed")
        _need(f"{name} {tag}" in _live(_rec(on)), _rec(on), f"does not name {name} {tag}")
        out.append((name, tag, entry, on, cells[0]))
    return out


def _in_place():
    out = []
    for name, tag, on in IN_PLACE:
        rel = _rec(name)
        _need(f"{name} {tag}" in _live(_rec(on)), _rec(on), f"does not name {name} {tag}")
        _need(_status(rel).startswith("Proposed"), rel, "is no longer Proposed")
        row = [r for r in _history(rel) if r[0] == tag]
        _need(len(row) == 1, rel, f"not one History row {tag}")
        _need(row[0][1] == f"Revision (dependent on {on}, Proposed)", rel, f"History {tag} is not a revision "
              f"dependent on {on}: it says {row[0][1]!r}")
        lead = re.match(r"\*\*(.+?)\*\*", row[0][2])
        _need(lead, rel, f"History {tag} has no lead sentence")
        out.append((name, tag, on, lead.group(1)))
    return out


def _marks(rel):
    """The ⟨K⟩ marks of a record and where each stands: {mark: 'head, §1, Options'}."""
    t = _live(rel)
    parts, cur, buf = [], "header", []
    for ln in t.split("\n"):
        m = re.match(r"### (\d+)\. ", ln) or re.match(r"## (Context|Decision|Options considered|Consequences|"
                                                      r"Open obligations|History)$", ln)
        if m:
            parts.append((cur, "\n".join(buf)))
            g = m.group(1)
            cur = f"§{g}" if g.isdigit() else g.replace(" considered", "")
            buf = [ln]
        else:
            buf.append(ln)
    parts.append((cur, "\n".join(buf)))
    where = {}
    for name, body in parts:
        if name == "History":      # the log of revisions, not a place a decision is used
            continue
        for k in sorted(set(re.findall(r"⟨(K\d+)⟩", body))):
            where.setdefault(k, []).append(name)
    got = {k: ", ".join(v) for k, v in where.items()}
    _need(sorted(got) == CUSTODIAN[rel], rel, f"the custodian's marks are {sorted(got)}, and this diagram expects "
          f"{CUSTODIAN[rel]}")
    _need(got == K_WHERE[rel], rel, f"the custodian's marks stand at {got}, and this diagram expects "
          f"{K_WHERE[rel]}: re-read where each decision is used")
    n = len(re.findall(r"\(drafter's choice\)", t))
    _need(n == DRAFTER_CHOICES[rel], rel, f"{n} unstruck (drafter's choice) marks, and this diagram expects "
          f"{DRAFTER_CHOICES[rel]}")
    return got


def _not_met(rel, heading):
    sec = _norm(_section(rel, heading))
    found = re.findall(r"\*\*(Not met[^*]*)\*\*", sec)
    module = [f for f in found if f.startswith("Not met by the module")]
    rest = [f for f in found if not f.startswith("Not met by the module")]
    _need(len(module) == 1, rel, "not one 'Not met by the module:' in the ratification condition")
    _need(rest == NOT_MET[rel], rel, f"the ratification condition's Not met items are {rest}, and this diagram "
          f"expects {NOT_MET[rel]}")
    return rest


_SEC = re.compile(r"^=== (\S+) · Mut=(\S+) · (.*) · SPECIFICATION (\w+) · (INVARIANT|PROPERTY) (\w+)$")
_VERDICT = re.compile(r"^→ (HOLDS|VIOLATED) \(expected (HOLDS|VIOLATED): as expected\)"
                      r"(?: · (\d+) distinct states \(expected (\d+): as expected\))?$")


def _tlc(name):
    """The module's TLC results file, section by section, against its rows file and its own summary line."""
    rel = f"spec/{name}-results-2026.12.02.txt"
    lines = M.text(rel).split("\n")
    _need(re.match(rf"^Module: {name}\.tla \(sha256 ([0-9a-f]{{16}})\)", lines[1]), rel, "line 2 is not the module")
    msha = re.match(rf"^Module: {name}\.tla \(sha256 ([0-9a-f]{{16}})\)", lines[1]).group(1)
    r = re.search(rf"rows: {name}-rows\.txt \(sha256 ([0-9a-f]{{16}})\)", lines[2])
    _need(r, rel, "line 3 does not name the rows file")
    rows, cur = [], None
    for ln in lines:
        s = _SEC.match(ln)
        if s:
            cur = dict(name=s.group(1), mut=s.group(2), prop=s.group(6), verdict=None, states=None)
            rows.append(cur)
            continue
        if cur is None:
            continue
        v = _VERDICT.match(ln)
        if v:
            _need(cur["verdict"] is None and v.group(1) == v.group(2), rel, f"{cur['name']}: two verdicts, or one "
                  f"that is not as expected")
            cur["verdict"] = v.group(1)
        st = re.match(r"^\d+ states generated, (\d+) distinct states found, 0 states left on queue\.$", ln)
        if st and cur["verdict"] is None:
            cur["states"] = int(st.group(1))
    _need(rows and all(x["verdict"] for x in rows), rel, "a section with no verdict")
    tail = [ln for ln in lines if ln.strip()][-1]
    n = len(rows)
    _need(tail == f"Rows: {n} · as expected: {n} · not as expected: none · ERROR: none", rel,
          f"the summary line does not say all {n} sections are as expected: {tail!r}")
    listed = [ln.split() for ln in M.text(f"spec/{name}-rows.txt").split("\n") if ln.strip() and ln[0] != "#"]
    _need([(x[0], x[1], x[4], x[5]) for x in listed] ==
          [(x["name"], x["mut"], x["prop"], x["verdict"]) for x in rows], rel, "its sections are not the rows file's")
    kinds = {x["name"].split("-")[0] for x in rows}
    _need(kinds == {"s", "w", "m"}, rel, f"row names lead with {sorted(kinds)}, not s-, w- and m-")
    props = sorted({x["prop"] for x in rows if x["name"].startswith("m-")} - {"Safe"})
    breaks = {p: sorted({x["mut"] for x in rows if x["prop"] == p and x["verdict"] == "VIOLATED"
                         and x["name"].startswith("m-")}) for p in props}
    return dict(rel=rel, module=msha, rows_file=r.group(1), rows=n, props=props, breaks=breaks,
                configs=[x for x in rows if x["name"].startswith("s-")],
                witnesses=[x for x in rows if x["name"].startswith("w-")],
                mutations=sorted({x["mut"] for x in rows} - {"none"}))


def _scan():
    t = M.text(SCAN)
    out = {}
    for name in EVIDENCE:
        m = re.search(rf"^== {name}_proof\.tla \(sha256 ([0-9a-f]{{16}})\): (\d+) obligations \(.*not proved 0\).*"
                      rf"this run certifies\n\s+SMT queries with an opaque constant under a binder: (\d+)$", t, re.M)
        _need(m, SCAN, f"no certifying run of {name}_proof.tla with its binder count")
        run = t[m.start():].split("\n== ")[0].split("\n\n")[0]
        by = re.search(r" · Zenon (\d+) · Isabelle (\d+) · LS4 ", run.split("\n")[0])
        closed = re.search(r"^\s+Obligations Zenon or Isabelle closed: (\d+)$", run, re.M)
        _need(by and closed, SCAN, f"{name}: no count of the obligations Zenon or Isabelle closed")
        named = re.findall(r"^\s+line \d+ · (zenon|isabelle)$", run, re.M)
        _need(int(closed.group(1)) == int(by.group(1)) + int(by.group(2)) == len(named)
              and named.count("zenon") == int(by.group(1)), SCAN,
              f"{name}: the obligations Zenon or Isabelle closed are not the ones its run line counts")
        same = re.search(rf"^== {name}_proof\.tla: .*renamed run: each of (\d+) obligations by the same route, "
                         rf"no difference$", t, re.M)
        cap = re.search(rf"^== {name}_proof\.tla: (\d+) obligations printed normalized, of the (\d+) sent to a "
                        rf"backend · no capture · SANY: parses$", t, re.M)
        _need(same and cap and cap.group(1) == cap.group(2), SCAN, f"{name}: a difference under renaming, a capture, "
              f"or an obligation not printed")
        out[name] = dict(proof=m.group(1), obligations=int(m.group(2)), binder=int(m.group(3)),
                         zenon=int(by.group(1)), isabelle=int(by.group(2)))
    runs = re.search(r"^Modules run: (\d+), of which this run certifies: (\d+) ·", t, re.M)
    caps = re.search(r"· captures: (\d+) ·", t)
    diff = re.search(r"modules whose renamed run differs: (\d+)$", t, re.M)
    _need(runs and caps and diff, SCAN, "no summary of the runs, the captures or the renamed runs")
    got = dict(run=int(runs.group(1)), certifies=int(runs.group(2)), captures=int(caps.group(1)),
               differs=int(diff.group(1)))
    _need(got == SCAN_SAYS, SCAN, f"says {got}, and this diagram expects {SCAN_SAYS}")
    _need(M.sha16(SCAN) == SCAN_SHA, SCAN, f"is {M.sha16(SCAN)}, and this diagram expects {SCAN_SHA}")
    return out


_DROP_HEAD = re.compile(r"^== (\w+)_proof\.tla \(sha256 ([0-9a-f]{16})\) · extends (\w+)\.tla "
                        r"\(sha256 ([0-9a-f]{16})\)$")
_DROP_ROW = re.compile(r"^(\w+) \(lines \d+-\d+\) without (M_\w+): needed: [1-9]\d* obligation\(s\) of the lemma "
                       r"fail$")


def _drop():
    """The results of spec/proof-drop.py: {module: dict(proof, module, rows [(lemma, mutation dropped)])}, every
    row "needed". A row that says anything else stops the build, and so does a summary line that is not DROP_SAYS."""
    lines = M.text(DROP).split("\n")
    _need(lines[0].endswith("with it dropped, the prover fails the lemma") and
          lines[1].startswith(f"Prover: {PROVER} (") and "driver: proof-drop.py" in lines[1], DROP,
          f"its first two lines are not the title and {PROVER}")
    out, cur = {}, None
    for ln in lines[2:]:
        h, r = _DROP_HEAD.match(ln), _DROP_ROW.match(ln)
        if h:
            _need(h.group(1) == h.group(3) and h.group(1) not in out, DROP, f"bad module line {ln[:70]!r}")
            cur = out[h.group(1)] = dict(proof=h.group(2), module=h.group(4), rows=[])
        elif r:
            _need(cur is not None, DROP, "a row before any module")
            cur["rows"].append((r.group(1), r.group(2)))
        elif ln.strip() and not ln.startswith("Hypotheses dropped: "):
            _need(False, DROP, f"a line that is not a hypothesis dropped and needed: {ln[:90]!r}: re-read the file")
    tail = [ln for ln in lines if ln.strip()][-1]
    m = re.fullmatch(r"Hypotheses dropped: (\d+) · needed: (\d+) · not needed or no verdict: (\d+)", tail)
    _need(m, DROP, f"no summary line: {tail!r}")
    got = dict(dropped=int(m.group(1)), needed=int(m.group(2)), other=int(m.group(3)))
    _need(got == DROP_SAYS, DROP, f"says {got}, and this diagram expects {DROP_SAYS}")
    _need(sum(len(v["rows"]) for v in out.values()) == got["dropped"] and sorted(out) == sorted(EVIDENCE), DROP,
          f"its rows are not the {got['dropped']} of its summary, or its modules are not {sorted(EVIDENCE)}")
    _need(M.sha16(DROP) == DROP_SHA, DROP, f"is {M.sha16(DROP)}, and this diagram expects {DROP_SHA}")
    return out


def _evidence(name):
    """Everything drawn of one module's evidence, each figure compared with EVIDENCE and with what the record
    cites."""
    e = EVIDENCE[name]
    rec = e["record"]
    mod, prf = f"spec/{name}.tla", f"spec/{name}_proof.tla"
    pres, cres = f"spec/{name}-proof-results-2026.12.02.txt", f"spec/{name}-proof-cert-results-2026.12.02.txt"
    tlc = _tlc(name)
    pr, ce = M.proof_results(pres), M.cert_results(cres)
    sc = _scan()[name]
    got = dict(
        module=M.sha16(mod), rows_file=M.sha16(f"spec/{name}-rows.txt"), results=M.sha16(tlc["rel"]),
        proof=M.sha16(prf), proof_results=M.sha16(pres), cert=M.sha16(cres),
        rows=tlc["rows"], configs=len(tlc["configs"]), properties=len(tlc["props"]),
        mutations=len(tlc["mutations"]), witnesses=len(tlc["witnesses"]),
        largest=max(x["states"] for x in tlc["configs"]),
        obligations=pr["obligations"], checked=ce["total"] - ce["ls4"], ls4=ce["ls4"], binder=sc["binder"],
        isabelle=sc["isabelle"], zenon=sc["zenon"])
    routes = {r: n for r, n, _ in ce["routes"]}
    _need(routes.get("Isabelle") == sc["isabelle"] and routes.get("Zenon, proof checked by Isabelle") == sc["zenon"],
          cres, "its Zenon and Isabelle routes are not the scan's counts of the obligations they closed")
    for k, v in got.items():
        _need(v == e[k], f"spec/{name}*", f"{k} is {v}, and this diagram expects {e[k]}: re-read the results files "
              f"and the record's ratification condition")
    _need(tlc["module"] == got["module"] and tlc["rows_file"] == got["rows_file"], tlc["rel"],
          "was not run on the module and the rows file at the pin")
    for res, what in ((pr, pres), (ce, cres)):
        _need(res["module"] == name and res["modules"] == {f"{name}.tla": got["module"],
                                                           f"{name}_proof.tla": got["proof"]}, what,
              "is not of the module and the proof module at the pin")
        _need(res["prover"].startswith(PROVER + " "), what, f"the prover is not {PROVER}")
    _need(ce["certified"] and ce["total"] == pr["obligations"] == sc["obligations"] and sc["proof"] == got["proof"],
          cres, "the certified run, the proof run and the scan are not of the same obligations")
    live = _live(rec)
    for k in ("module", "rows_file", "results", "proof", "proof_results", "cert"):
        _need(f"`{e[k]}`" in live, rec, f"does not cite the digest {e[k]} ({k})")
    _need(f"`{SCAN_SHA}`" in live, rec, f"does not cite the scan's digest {SCAN_SHA}")
    _need(f"`{DROP}` (`{DROP_SHA}`)" in live, rec, f"does not cite {DROP} by its digest {DROP_SHA}")
    # theorem by theorem: the hypotheses of the proof against the mutations the rows have break the property
    st = M.statements(prf)
    _need([s["name"] for s in st if s["kind"] == "THEOREM"] == pr["theorems"], pres,
          "its Theorems line is not the proof module's THEOREMs, in order")
    thms = []
    for s in st:
        prop = s["name"][:-len("Always")] if s["name"].endswith("Always") else None
        if s["kind"] != "THEOREM" or prop not in tlc["props"]:
            continue
        hyp = re.findall(r'Mut # "(M_\w+)"', s["assume"] or "")
        _need(s["assume"] and len(hyp) == s["assume"].count("Mut"), prf, f"{s['name']} assumes more than mutations "
              f"excluded: {s['assume']!r}")
        _need(s["prove"] == f"Spec => []{prop}", prf, f"{s['name']} does not prove Spec => []{prop}")
        brk = tlc["breaks"][prop]
        _need(set(brk) <= set(hyp), prf, f"{s['name']} does not exclude every mutation a row has break {prop}")
        extra = sorted(set(hyp) - set(brk))
        _need(extra == sorted(EXTRA[name].get(prop, [])), prf, f"{s['name']} excludes {extra} beyond the rows, and "
              f"this diagram expects {EXTRA[name].get(prop, [])}")
        thms.append(dict(prop=prop, hyp=hyp, breaks=brk, extra=extra))
    _need(sorted(t["prop"] for t in thms) == tlc["props"], prf, "not one theorem for each property of the rows")
    # the record's count of "mutation hypotheses of its lemmas": every `Mut # "M_…"` in a LEMMA's ASSUME, each
    # dropped in one run of the results file, and each run of the file a hypothesis of the proof module at the pin
    dr = _drop()[name]
    _need(dr["proof"] == got["proof"] and dr["module"] == got["module"], DROP,
          f"was not run on {name}_proof.tla and {name}.tla at the pin")
    hyps = [(s["name"], h) for s in st if s["kind"] == "LEMMA"
            for h in re.findall(r'Mut # "(M_\w+)"', s["assume"] or "")]
    _need(len(hyps) == len(set(hyps)) and sorted(hyps) == sorted(dr["rows"]), DROP,
          f"the hypotheses it drops for {name} are not the mutation hypotheses of the proof module's lemmas: "
          f"{sorted(set(hyps) ^ set(dr['rows']))}")
    _need(len(hyps) == e["hypotheses"], prf, f"its lemmas exclude {len(hyps)} mutations, and this diagram expects "
          f"{e['hypotheses']}: re-read the record's ratification condition and {DROP}")
    left, like = DROP_LEFT_OUT[name]
    _need(left in {a for a, _ in hyps} and [h for a, h in hyps if a == left] == [h for a, h in hyps if a == like],
          prf, f"{left} no longer repeats {like}'s mutation hypotheses: re-read what the record says its earlier "
          f"count left out")
    _need(pr["notes"] == NOTES[name], pres, f"prints {pr['notes']} besides its result, and this diagram expects "
          f"{NOTES[name]}: re-read the file and what the record says of the line")
    return dict(got, name=name, hypotheses=e["hypotheses"], drop_lemmas=len({a for a, _ in hyps}), tlc=tlc,
                proof_res=pr, cert_res=ce, theorems=thms)


# ------------------------------------------------------------------------------------------------ drawing
def _boldfix(s):
    """Split a **bold** span that holds `code` into bold runs around the code (lib cannot nest them)."""
    segs = s.split("**")
    if len(segs) % 2 == 0:
        return s
    out = []
    for k, seg in enumerate(segs):
        if k % 2 == 0:
            out.append(seg)
        elif "`" in seg:
            parts = re.split(r"(`[^`]+`)", seg)
            out.append("".join(p if p.startswith("`") else (f"**{p}**" if p.strip() else p) for p in parts))
        else:
            out.append(f"**{seg}**")
    return "".join(out)


def build():
    orig = lib.parse
    lib.parse = lambda s: orig(_boldfix(s))
    _LIVE.clear()
    _PLAIN.clear()
    try:
        return _build()
    finally:
        lib.parse = orig


def _row(c, x, y, w, cards, gap=24, size=14, arrows=None):
    """Cards of equal height side by side. cards: (title, body, accent, kw). Returns height."""
    n = len(cards)
    cw = (w - gap * (n - 1)) / n
    hh = max(c.card(0, 0, cw, t, b, accent=a, draw=False, size=size, **kw) for t, b, a, kw in cards)
    for i, (t, b, a, kw) in enumerate(cards):
        c.card(x + i * (cw + gap), y, cw, t, b, accent=a, h=hh, size=size, **kw)
        if arrows and i:
            c.arrow([(x + i * (cw + gap) - gap, y + 44), (x + i * (cw + gap), y + 44)], arrows)
    return hh


def _n(k):
    return f"{k:,}"


def _own_names(c):
    """Make the names of OWN_NAMES open their own module on this canvas, and not another diagram's row."""
    elsewhere, pin = c.resolve_code, sources.at(c.pin)
    for name, rel in OWN_NAMES.items():
        _need(rel is None or name in pin.defined_in(rel), rel, f"no longer defines {name}")

    def resolve(name, inside):
        if name in OWN_NAMES:
            rel = OWN_NAMES[name]
            return (pin.url(rel, pin.defined_in(rel)[name]), "ext") if rel else (None, None)
        return elsewhere(name, inside)
    c.resolve_code = resolve


def _groups(c, x, y, cols, rows, size=14, accent="grey", anchor=None):
    """Tables under one set of columns, each under a line that says what its rows are (a group row inside one
    table would run its label under the column rules). rows: as for a table, each run of them led by a
    {"group": label, "accent": colour}. Returns height."""
    y0 = y
    w = sum(col[1] for col in cols)
    groups = []
    for r in rows:
        if isinstance(r, dict) and "group" in r:
            groups.append((r["group"], r["accent"], []))
        else:
            groups[-1][2].append(r)
    for i, (label, colour, rows) in enumerate(groups):
        y += c.para(x, y, w, label, 14.5, colour, bold=True) + 6
        y += c.table(x, y, cols, rows, size=size, accent=accent, anchor=anchor if i == 0 else None) + 22
    return y - y0 - 22


def _build():
    # ---------------------------------------------------------------------------------- read, and compare
    for rel in (A80, A81):
        _need(_status(rel) == STATUS[rel], rel, f"its status is {_status(rel)!r}, and this diagram expects "
              f"{STATUS[rel]!r}: a record that is no longer Proposed is drawn otherwise")
        _need(_pending_line(rel) == "none.", rel, "has a pending entry of its own")
        tags = [r[0] for r in _history(rel)]
        _need(tags == HISTORY[rel], rel, f"its History is {tags}, and this diagram is drawn at {HISTORY[rel][-1]}: "
              f"re-read the record whole")
        _need(f"(`{SKETCH_SHA}`" in M.text(rel), rel, "does not cite the sketch by its digest")
    _need(M.sha16(SKETCH) == SKETCH_SHA, SKETCH, f"is {M.sha16(SKETCH)}, not the {SKETCH_SHA} the records cite")
    at80, at81 = HISTORY[A80][-1], HISTORY[A81][-1]
    pending, in_place, to_pending = _pending(), _in_place(), _to_pending()
    marks = {rel: _marks(rel) for rel in (A80, A81)}
    not_met = {A80: _not_met(A80, "### 10. Ratification condition"),
               A81: _not_met(A81, "### 9. Ratification condition")}
    ev = {name: _evidence(name) for name in EVIDENCE}
    P, D = ev["Planting"], ev["DualCoupling"]
    header = M.text("spec/Planting.tla")
    for mut, says in OWN_TEXT.items():
        _need(mut in P["tlc"]["mutations"] and _norm(says) in _norm(re.sub(r"\*\)\s*\(\*", " ", header)),
              "spec/Planting.tla", f"its header does not mark {mut} as {says!r}")
    _need("At(o, m) == Cardinality({i \\in 1..m : ~IsPlant(o, i)})" in header, "spec/Planting.tla",
          "At(o, m) is no longer the real records among the first m entries: redraw the strips")
    n_pending = len(pending)

    c = Canvas(ID, "Planted records and two Observers: what a colluding Observer would have to do, as ADR-0080 and "
                   "ADR-0081 would have it (both Proposed)",
               f"ADR-0080 (Proposed 2026.12.02, at {at80}): the mechanism plants records in each watcher's reading "
               f"and counts the ones its mark passes in silence; every `observer` seat reads through one "
               f"mechanism-side reading stage, in a canonical form, and reads no round topic itself. ADR-0081 "
               f"(Proposed 2026.12.02, at {at81}): two cell Observers in every cell, three lineages independent pair "
               f"by pair, an effect-bearing admit in Run needs every declared cell Observer live, and two "
               f"correlators in every domain. Neither is in force. What is accepted stands: one cell Observer, an "
               f"admit coupled to at least one, a watcher that reads the round topic, two lineages. The "
               + linked("#pending", f"{WORDS[n_pending]} dependent entries") +
               " on accepted records are pending and not applied. Both are modelled, checked in TLC and proved in "
               "TLAPS; nothing is built, no bound is set and no rate is measured.",
               W, f"ADR-0080 whole, at {at80} (Provenance note, Status note, Context, §1–§10, Options considered, "
               f"Consequences, Open obligations, History to {at80}; struck text read and not drawn); ADR-0081 whole, "
               f"at {at81} (the same parts, §1–§9, History to {at81}); derived/"
               "topak-two-observers-three-lineages-planted-records-2026.11.28.md §1, §2, §4, §5, §6, §8; ADR-0039 "
               "§1, §2, §3, §4, §5, §6 and its Pending line (A4, A5); ADR-0038 §2, §5 and its Pending line (A1, A2); "
               "ADR-0051 §2 with R4's paragraph, History R4, R5 (Proposed); ADR-0035 History R9, R10 (Proposed); "
               "ADR-0054 §6's note and History R8 (Proposed); ADR-0055 §5's note and History R4 (Proposed); the "
               "Pending lines and inline notes of ADR-0003 (A4), ADR-0016 (A3), ADR-0017 (A1), ADR-0024 (A5), "
               "ADR-0037 (A6), ADR-0043 (A4), ADR-0045 (A6), and every other record's Pending line; History R6 of "
               "ADR-0039 and of ADR-0037 and History R3 of ADR-0024, with the note each names, and every other "
               "record's History rows of those two kinds; "
               "spec/Planting.tla (header, `At`), spec/Planting-rows.txt, spec/Planting-results-2026.12.02.txt, "
               "spec/Planting_proof.tla (theorem statements), spec/Planting-proof-results-2026.12.02.txt, "
               "spec/Planting-proof-cert-results-2026.12.02.txt; spec/DualCoupling.tla, spec/DualCoupling-rows.txt, "
               "spec/DualCoupling-results-2026.12.02.txt, spec/DualCoupling_proof.tla (theorem statements), "
               "spec/DualCoupling-proof-results-2026.12.02.txt, spec/DualCoupling-proof-cert-results-2026.12.02.txt; "
               "spec/proof-scan-results-2026.12.02.txt; spec/proof-drop-results-2026.12.02.txt",
               state=lib.STATE_1202)
    _own_names(c)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    sx = X0
    sx += c.status(sx, y, "proposed", f"ADR-0080 · at {at80} · C4 and C3 would attach, on the drafter's reading") + 10
    sx += c.status(sx, y, "proposed", f"ADR-0081 · at {at81} · C3 would attach, on the drafter's reading") + 10
    sx += c.status(sx, y, "accepted", "ADR-0038, ADR-0039, ADR-0017: what is in force, unchanged") + 10
    sx += c.status(sx, y, "notbuilt", "neither record at the reference; the suite is unbuilt") + 14
    y += 34
    y += c.para(X0, y, WW, "The modules are drawn on their own diagrams: `spec/DualCoupling.tla` ("
                + linked(poster_link("I22"), "I22") + ") and `spec/Planting.tla` ("
                + linked(poster_link("I23"), "I23") + "). ADR-0051's five folds and `marked-past` are on E3; "
                "coupling as accepted is on E2; the topology as accepted is on E1.", 14, "muted") + 26

    # ================================================================================== 1. the picture
    y += c.heading(X0, y, "1 · One cell under both records: what each watcher reads, and what waits on what", "pink",
                   21)
    gut = 100
    ix0, ix1 = X0 + gut, X1 - 28
    IW = ix1 - ix0
    S = 13.5
    thinker = [
        "A `thinker` seat. Its effect-bearing admits, `Actuate` and `Report`, advance `seq(t)`, which is not "
        "changed: " + q(A80, "it still counts admits") + " (ADR-0080 §2; ADR-0042 §2).",
        q(A80, "A Thinker's own numbers have no gap, since `seq(t)` counts no plant, so nothing a Thinker is told "
               "of its sequence shows where a plant is."),
        "A plant is " + q(A80, "delivered to no Thinker") + " (§1).",
        "**Each effect-bearing admit waits on the gate below** (the dashed line at the left).",
    ]
    topic = [
        "**" + q(A80, "The round topic holds no plant") + "** ⟨K4⟩ (ADR-0080 §1). " +
        q(A80, "The round topic holds the raw form and only that, as it does today.") + " (§6)",
        "**Would read** (§5, drafter's choice; pending ADR-0003 A4 and ADR-0038 A1): " +
        q(A80, "An `observer` seat's lease carries no read authorization on the round topic itself") + ".",
        "**In force today**: `W(p)` is " +
        q(_rec("ADR-0038"), "the set of `observer` seats whose lease holds a read authorization on `p`'s current "
                            "round topic") + " (ADR-0038 §2): a watcher reads the topic. The reference has no "
        "read ACL (I8) and no stage (D-0080-3).",
    ]
    audit = [
        "The raw form " + q(A80, "is read for audit under ADR-0003's \"Separate read-only principals for audit.\"")
        + " " + q(A80, "A person reading after a finding needs what was sent."),
        q(A80, "A person auditing an Observer has to rebuild its reading from the log.") + " What was planted, and "
        "where in the reading, is kept in the replicated state and on the log (§1).",
    ]
    suite = [
        q(A80, "The suite is a Build artifact with its own lineage record.") + " It is ADR-0035 §6's \"seeded suite "
        "of planted defects\" in a second use (ADR-0035 is Proposed; its R9).",
        "Each item is a record that an Observer should find against: " + q(A80, "a defect the floor admits") +
        ", so a semantic one.",
        "An item is used once by one watcher ⟨K6⟩. " +
        q(A80, "How an item is fitted to the round it is planted in is not decided here.")]
    r1w = [600, 800, 520, 0]
    gp, sg = 250, 60
    r1w[3] = IW - (r1w[0] + gp + r1w[1] + gp + r1w[2] + sg)
    r1 = [("Thinker `t` · lineage A", thinker, "green", {}),
          ("Round topic of `t` · raw records, no plant", topic, "teal", {}),
          ("Audit · separate read-only principals", audit, "grey", {}),
          ("The suite of plants", suite, "amber", dict(status="notbuilt", status_extra="ADR-0035 §6's suite "
                                                                                         "is unbuilt (§10)"))]
    h1 = max(c.card(0, 0, w, t, b, a, draw=False, size=S, **kw) for w, (t, b, a, kw) in zip(r1w, r1))
    # the stage's four parts
    canon = [
        "**" + q(A80, "The mechanism applies one deterministic function, the canonicalizer, to the payload of every "
                      "record before any `observer` seat reads it.") + "** " +
        q(A80, "A plant passes through the same function as a real record."),
        q(A80, "It is not a model.") + " " + q(A80, "The function is fixed code, promoted with the bundle and named "
                                                    "by digest."),
        "Its purpose is to remove what a Thinker could use as a mark. It has a profile, `c_canon`; which candidates "
        "make up each profile is not decided.",
        q(A80, "It narrows the channel and does not close it.") + " What a canonical form drops, an honest Observer "
        "cannot find against.",
    ]
    plants = [
        "Puts planted records into what each member of `W(p)` reads of the round. " +
        q(A80, "Each member of `W(p)` that reads payloads has plants of its own") + " ⟨K6⟩, drawn for it and put in "
        "its reading alone.",
        q(A80, "A plant has the form of an `Actuate` record") + " (ADR-0042 §3). " +
        q(A80, "No call was made and none will be."),
        q(A80, "Whether a plant follows a record is drawn by the replica that decides the admit before it, and "
               "ordered with it") + " (drafter's choice), so every replica applies the same plant at the same "
        "number. The rate is `ρ_plant`.",
    ]
    numbering = [
        "**" + q(A80, "The reading of a round is numbered on its own: real records and plants in one run, with no "
                      "gap.") + "** " + q(A80, "Each watcher has a reading of its own, with its own numbers") +
        " ⟨K6⟩.",
        "A watcher reports its watermark in those numbers, so a mark passes a plant as it passes any record.",
        q(A80, "A finding cites its own reader's numbers, and the mechanism translates.") + " A citation of a real "
        "record goes to every other reader as that record's `seq`; a citation of a plant has no `seq` and goes to "
        "no other watcher (§3).",
    ]
    themap = [
        "**" + q(A80, "The mechanism keeps the map") + "** from a reading number to the `seq` it stands at. " +
        q(A80, "There is one map for each watcher."),
        "Condition 3 of `live(o)` is read through it: " +
        q(_rec("ADR-0039"), "`seq(t) − at(o, mark(o, r)) < K`") + " (pending ADR-0039 A4). " +
        q(A80, "A plant does not count against `K`") + " (drafter's choice).",
        "[[red|Not a trusted row]]: " + q(A80, "a wrong map could let through an admit that coupling would refuse")
        + ", so it is mechanism state inside the verified object, and `MapKeepsTheBound` is the property that has to "
        "hold of it (§5; pending ADR-0045 A6). Delivery and the canonicalizer are delegated rows, on the drafter's "
        "reading.",
    ]
    spad, sgap = 22, 44
    cw4 = (IW - 2 * spad - 3 * sgap) / 4
    stage = [("Canonicalizer ⟨K2⟩ · §6", canon, "teal"), ("Plants ⟨K4⟩ ⟨K6⟩ · §1", plants, "amber"),
             ("Numbering · §2", numbering, "teal"), ("The map · §2, §5", themap, "teal")]
    h4 = max(c.card(0, 0, cw4, t, b, a, draw=False, size=S) for t, b, a in stage)
    BW, BH, BG, LW = 128, 54, 8, 430
    strips_h = 3 * BH + 2 * 16
    stage_h = 40 + h4 + 30 + strips_h + 26
    # the watchers
    ww = (IW - 3 * 40) / 4
    o1 = [
        "An `observer` seat declared for the cell. It reads `t`'s round only through the stage: canonical records, "
        "its own plants, its own numbers.",
        q(A80, "A watcher still has to read a plant to move its mark past it.") + " Its heartbeat's watermark is a "
        "number of its own reading.",
        "Its findings cite records by its own numbers and still combine by any-of; there is no Observer quorum "
        "(ADR-0038 §5; ADR-0081 §1).",
    ]
    o2 = [
        "**The second cell Observer** ⟨K1⟩ (ADR-0081 §1). In force today: " +
        q(_rec("ADR-0038"), "One cell Observer per cell is the archetype value") + " (ADR-0038 §5).",
        "**Of a third lineage** ⟨K3⟩: the pairs (`t`, `o1`), (`t`, `o2`) and (`o1`, `o2`) are each independent. " +
        q(A81, "The third pair is in no rule today.") + " The criterion is ADR-0035's, which is Proposed.",
        q(A80, "A watcher's reading holds none of another's plants, so there is nothing to copy.") + " (ADR-0080 §3)",
        q(A81, "A cell and its watchers are then on five devices.") + " (ADR-0038 §4's placement, unchanged)",
    ]
    c1 = [
        q(A81, "A domain has two correlators, of different lineages where each holds a model.") + " ⟨K2⟩ One is "
        "already D-0051-2 where ADR-0051 is in force, and ADR-0051 is Proposed.",
        "It is given the settlement facts and computes `planted-past`: " +
        q(A80, "A correlator computes it, and a second correlator can recompute it") + " from the same miss facts. "
        + q(A80, "With two correlators, one's silence on `planted-past` is a miss the other counts."),
    ]
    c2 = [
        q(A81, "Two correlators add a view and not a lineage.") + " What makes two facts-only correlators "
        "independent is not decided (ADR-0081 §4).",
        q(A80, "A facts-only reader is not charged.") + " A correlator that reads payloads has a reading and plants "
        "of its own, and nothing waits on its mark: one that stops reporting has no planted miss (ADR-0080 §8, "
        "found by the module).",
    ]
    watchers = [("Cell Observer `o1` · lineage B", o1, "pink"), ("Cell Observer `o2` · lineage C", o2, "pink"),
                ("Correlator `c1`", c1, "pink"), ("Correlator `c2`", c2, "pink")]
    hw = max(c.card(0, 0, ww, t, b, a, draw=False, size=S) for t, b, a in watchers)
    gate = [
        "**Would read** (ADR-0081 §3; pending ADR-0039 A5): an effect-bearing admit under `t` in Run requires "
        "`live(o)` for " + q(A81, "**every cell Observer seat declared for its cell**") + ": `live(o1)` and "
        "`live(o2)`. **In force today**: " +
        q(_rec("ADR-0039"), "requires `live(o)` for at least one cell Observer `o` in its cell") + " (ADR-0039 §2).",
        q(A81, "The quantifier is over declared seats, not leased ones.") + " A declared seat with no lease is not "
        "live (condition 1).",
        "The floor's entry `R3-observer-live` need not change. What changes is the lift that computes "
        "`context.observerLive`, from one Observer to all of them.",
        "The next round's grant would need every cell Observer's mark at or beyond the seal, and so would Build's "
        "promotion (the third is the drafter's choice).",
        "Condition 3 for each Observer, through its own map: " +
        q(A81, "at most `K` unread by the slower one") + ".",
    ]
    never = [
        "**A plant**: " + q(A80, "no admit waits on a plant") + " ⟨K1⟩; it counts against neither `K` nor the round "
        "bound `R`.",
        "**The fold**: `planted-past` " + q(A80, "is a finding, deny-only, attributed, and no admit waits on it.") +
        " " + q(A80, "A coupling condition is not taken") + " ⟨K1⟩: a fourth condition of `live(o)` would stall the "
        "Thinker on an honest Observer's first miss.",
        "**A correlator**: " + q(A81, "No correlator is coupled") + ", as now (ADR-0039 §4).",
        q(A80, "Where no correlator computes anything, the miss facts are still written.") + " D-0051-1 is the "
        "reference today: the facts are on the record for a person to read, and nothing fires.",
    ]
    gw = 2 * ww + 40
    hg = max(c.card(0, 0, gw, "x", gate, "green", draw=False, size=S, tsize=16),
             c.card(0, 0, gw, "x", never, "grey", draw=False, size=S, tsize=16)) + 24

    ry = y + 16
    r1y = ry + 44
    sy = r1y + h1 + 112
    wy = sy + stage_h + 112
    gy = wy + hw + 112
    rh = gy + hg + 34 - ry
    c.region(X0, ry, WW, rh, "One cell as ADR-0080 and ADR-0081 would have it · both Proposed · not in force · the "
             "accepted cell has one cell Observer, and it reads the round topic itself (E1)", "amber", size=14)
    # row 1
    xs, x = [], ix0
    for w, g in zip(r1w, (gp, gp, sg, 0)):
        xs.append(x)
        x += w + g
    for x, w, (t, b, a, kw) in zip(xs, r1w, r1):
        c.card(x, r1y, w, t, b, a, size=S, h=h1, **kw)
    ay = r1y + 62
    c.arrow([(xs[0] + r1w[0], ay), (xs[1], ay)], "green", label="`Actuate`, `Report`: `seq(t)`")
    c.arrow([(xs[1] + r1w[1], ay), (xs[2], ay)], "grey", label="the raw form, for audit")
    # the stage
    c.region(ix0, sy, IW, stage_h, "The reading stage · a part of the mechanism · ADR-0080 §5 (drafter's choice; the "
             "stage itself ⟨K4⟩) · no record in force has one", "teal", dash=None, sw=2, size=14)
    tx = xs[1] + r1w[1] / 2
    c.arrow([(tx, r1y + h1), (tx, sy - 14)], "teal", sw=2.4, label="every record of the round, raw", lpos=0.45)
    ux = xs[3] + r1w[3] / 2
    c.arrow([(ux, r1y + h1), (ux, sy - 14)], "amber", sw=2.4, label="an item, for one watcher, once", lpos=0.45)
    cy = sy + 40
    for i, (t, b, a) in enumerate(stage):
        cx = ix0 + spad + i * (cw4 + sgap)
        c.card(cx, cy, cw4, t, b, a, size=S, h=h4)
        if i:
            c.arrow([(cx - sgap, cy + 40), (cx, cy + 40)], "teal")
    # the strips: one round's records on the topic and in each watcher's reading
    by = cy + h4 + 30
    bx = ix0 + spad + LW
    real = ["r1", "r2", "r3", "r4", "r5"]
    readings = [("o1", [0, 1, "p", 2, 3, "p", 4]), ("o2", [0, "p", 1, 2, 3, 4, "p"])]

    def box(i, row, top, bottom, accent):
        x0, y0 = bx + i * (BW + BG), by + row * (BH + 16)
        c.rect(x0, y0, BW, BH, accent, rx=6, sw=1.4)
        c.text(x0 + BW / 2, y0 + 21, top, 12.5, accent, anchor="middle", bold=True)
        c.text(x0 + BW / 2, y0 + 41, bottom, 12.5, "ink", anchor="middle")

    c.text(ix0 + spad, by + 22, "Round topic of `t`: raw", 14, "teal", bold=True)
    c.text(ix0 + spad, by + 42, "numbered by `seq(t)`; holds no plant", 13, "muted")
    for i, r in enumerate(real):
        box(i, 0, f"seq {i + 1}", f"record {r}", "green")
    for row, (o, cells) in enumerate(readings, 1):
        yy = by + row * (BH + 16)
        c.text(ix0 + spad, yy + 22, f"Reading of `{o}`: canonical", 14, "pink", bold=True)
        c.text(ix0 + spad, yy + 42, f"its own numbers, its own plants, its own map", 13, "muted")
        seen = 0
        for i, v in enumerate(cells):
            if v == "p":
                box(i, row, f"n = {i + 1} · a plant", f"no `seq` · at {seen}", "amber")
            else:
                seen += 1
                box(i, row, f"n = {i + 1}", f"{real[v]} · `seq` {seen}", "teal")
    nx = bx + 7 * (BW + BG) + 40
    c.para(nx, by - 4, ix1 - spad - nx,
           "**Reading the strips (illustrative; no rate is set).** The topic's five records are in both readings, in "
           "order and in canonical form. Each reading also holds two plants of its own, at places the other's does "
           "not, and its numbers `n` run with no gap, so a number does not say which entries are plants. "
           "\"at\" is the map: the `seq` the reading stands at after that entry, which `Planting.tla` defines as the "
           "real records among the first `m` entries, `At(o, m)`. For `o1`, a mark of 3 stands at `seq` 2: with "
           "`seq(t)` = 5, condition 3 counts 5 − 2 = 3 effects unread. Reading the mark as if it were a `seq` "
           "gives 5 − 3 = 2, which is the mutation `M_RAWMARK`; counting the plants gives 7 − 3 = 4, which is "
           "`M_COUNT`. `o2` cannot copy `o1`'s finding on its entry 3: `o2`'s entry 3 is a real record, and a "
           "citation of a plant is passed to no other watcher.", 13.5)
    # the watchers
    wxs = [ix0 + i * (ww + 40) for i in range(4)]
    for x, (t, b, a) in zip(wxs, watchers):
        c.card(x, wy, ww, t, b, a, size=S, h=hw)
    labels = ["the reading of `o1`", "the reading of `o2`", "settlement facts: answered, or a miss",
              "a reading of its own only if it reads payloads"]
    for x, lab, acc in zip(wxs, labels, ("pink", "pink", "teal", "teal")):
        mx = x + ww / 2
        c.arrow([(mx, sy + stage_h), (mx, wy)], acc, sw=2.4, label=lab, lpos=0.5)
    # what waits
    c.card(wxs[0], gy, gw, "What an admit waits on: every declared cell Observer live ⟨K4⟩", gate, "green", size=S,
           h=hg)
    c.card(wxs[2], gy, gw, "What no admit waits on: a plant, the fold, a correlator ⟨K1⟩", never, "grey", size=S,
           h=hg)
    for i, lab in enumerate(["heartbeat: `mark(o1, r)`, in its reading's numbers",
                             "heartbeat: `mark(o2, r)`, in its reading's numbers"]):
        mx = wxs[i] + ww / 2
        c.arrow([(mx, wy + hw), (mx, gy)], "pink", sw=2.4, label=lab, lpos=0.5)
    for i, lab in enumerate(["`planted-past`: a finding, deny-only", "its heartbeat is visible, and gates nothing"]):
        mx = wxs[2 + i] + ww / 2
        c.arrow([(mx, wy + hw), (mx, gy)], "grey", dash="7 5", label=lab, lpos=0.5)
    lx = X0 + 46
    c.arrow([(ix0, gy + 60), (lx, gy + 60), (lx, r1y + 96), (ix0, r1y + 96)], "red", dash="7 5", sw=2.4)
    y = ry + rh + 22
    y += c.legend(X0, y, [("box", "green", "the Thinker, and what gates its admits"),
                          ("box", "teal", "the mechanism: topic, stage, map"),
                          ("box", "amber", "a plant, and the suite it is drawn from"),
                          ("box", "pink", "a watcher: an `observer` seat"),
                          ("arrow", "pink", "what a watcher is delivered, and what it reports"),
                          ("arrow", "red", "a refusal: the admit waits", "7 5"),
                          ("arrow", "grey", "reported, and nothing waits on it", "7 5")]) + 44

    # ================================================================================== 2. a plant's life
    y += c.heading(X0, y, "2 · A plant's life: drawn, put in one reading, passed, settled, counted (ADR-0080 §1 to "
                          "§4)", "pink", 21)
    life = [
        ("1 · Drawn from the suite", [
            q(A80, "A plant is drawn from a promoted suite.") + " The suite must satisfy E3 against the lineages of "
            "the members of `W(p)`.",
            "**Used once** (drafter's choice): settling a plant shows what it was. " +
            q(A80, "With plants of each watcher's own ⟨K6⟩, an item is used once by one watcher."),
            q(A80, "It tests only what the suite holds.") + " The sketch: \"A class of defect no plant carries is "
            "never tested.\"",
        ], "amber", {}),
        ("2 · Put in one watcher's reading", [
            "At the reading stage ⟨K4⟩, in that watcher's reading alone ⟨K6⟩, at a number `n` of the reading. The "
            "round topic holds none.",
            "**" + q(A80, "A plant is not an admit.") + "** " +
            q(A80, "It grants nothing, reaches no tool and no effect, and is delivered to no Thinker.") +
            " It counts against neither `R` nor `K`.",
            q(A80, "The mechanism knows which records are plants, and no member of `W(p)` is told") +
            " until the plant is settled.",
        ], "amber", {}),
        ("3 · The mark passes it", [
            "The watcher's `mark(o, r)`, a number of its own reading, moves to `n` and beyond with its heartbeats.",
            "It has to read the plant to move its mark past it (§2): the plant is one more record in the run.",
            q(A80, "A watcher that stops moving its mark is never charged") + " (found by the module). For a cell "
            "Observer that is no escape, since coupling stops its Thinker; for a payload-reading correlator nothing "
            "waits on its mark.",
        ], "pink", {}),
        ("4 · The grace `g_plant` ⟨K5⟩", [
            "**Answered.** `o` reported a finding citing `n` before `mark(o, r)` is `g_plant` records past `n`.",
            "**Missed.** `mark(o, r)` is `g_plant` past `n` and no finding of `o` cites `n`.",
            "The grace is the sketch's `g`: " +
            q(A80, "a watcher may report a finding a little after its mark has moved") +
            ". No grace was the first draft's rule, now the mutation `M_LATE`.",
        ], "pink", {}),
        ("5 · Settled: one fact, answered or a miss", [
            "**" + q(A80, "The mechanism writes one fact for each") + "**, naming the Observer, the round and the "
            "number, when the plant is settled.",
            "**Near the end of a round** (R4, found by the module): settled " +
            q(A80, "at that watcher's first heartbeat after the seal that reports the end of its reading") +
            ", and not at the seal, which charged a watcher that had no chance to answer.",
            "**" + q(A80, "An answer subtracts nothing from the Thinker.") + "** A finding that cites only plants "
            "is recorded and removes no authority; `marked-past` and `shared-ingress` set it aside.",
            "**" + q(A80, "A miss is not proof of collusion.") + "** An honest Observer misses some items.",
        ], "teal", {}),
        ("6 · `planted-past` fires at `m_plant`", [
            "**" + q(A80, "`planted-past` is a sixth correlation in ADR-0051 §2's table.") + "** It is a fold over "
            "the miss facts. It fires, naming `o`, when `o`'s misses in the window reach `m_plant`.",
            "**Deny-only.** " +
            q(A80, "What it stops is the named Observer's standing as a watcher") + "; the hold and the lift are "
            "left open with ADR-0051 §3.",
            "A correlator computes it ⟨K1⟩, and no admit waits on it. ADR-0051 is Proposed: its R4 names the fold, "
            "and its title and §1 still say five.",
        ], "pink", dict(anchor="planted-past")),
    ]
    y += _row(c, X0, y, WW, life, gap=36, size=S, arrows="pink") + 26
    head, rows = _table(SKETCH, "### 5.1 What a planted record is")
    _first(rows, COMPARED, SKETCH, "the table that sets `marked-past` beside `planted-past`")
    _need(head[1:] == ["`marked-past`", "`planted-past`"], SKETCH, "§5.1's table is not of the two folds")
    cmpw = 1500
    th = c.table(X0, y, [("The sketch §5.1: the two folds", 620, {"bold": True}),
                         ("`marked-past` (ADR-0051 §2, Proposed)", 440), ("`planted-past` (ADR-0080 §4, Proposed)",
                                                                           cmpw - 1060)],
                 rows, size=13.5, accent="pink")
    ph = c.card(X0 + cmpw + 30, y, WW - cmpw - 30, "Why both, and what the second leans on", [
        q(A80, "It stands beside `marked-past` and does not replace it.") + " ADR-0051 says of the two sources: " +
        q(_rec("ADR-0051"), "a planted defect is a defect, and another watcher's finding may be false") + ".",
        q(A80, "`marked-past` needs a second opinion and has no suite to run out of.") + " " +
        q(A80, "`planted-past` needs no second opinion and holds only as far as §8's assumption does."),
        "**The arithmetic of catching total silence** (the sketch §5.1, for illustration only): a watcher that "
        "finds nothing has `m_plant` planted misses after about `m_plant / ρ` records. " +
        q(SKETCH, "These are not proposed values."),
        "The suite is consumed at the planting rate, once for each watcher ⟨K6⟩, and there is no joint miss rate "
        "for a pair on live traffic: ADR-0035 §6's correlated-miss test stays Build's.",
    ], "pink", size=S)
    y += max(th, ph) + 50

    # ================================================================================== 3. the cases
    y += c.heading(X0, y, "3 · What a colluder now has to do: the sketch's cases, as ADR-0081 §5 has them", "pink",
                   21)
    head, rows = _table(A81, "### 5. What a colluder now has to do")
    _first(rows, [k for k, _ in CASES], A81, "§5's table of cases")
    _need(head == ["Case", "Today", "Under this record", "With ADR-0080 as well"], A81,
          "§5's table has other columns")
    y += c.table(X0, y, [("Case", 760, {"bold": True}), ("Today (what is accepted)", 520),
                         ("Under ADR-0081 (Proposed)", 980), ("With ADR-0080 as well (Proposed)", WW - 2260)],
                 [{"cells": r, "accent": a} for r, (_, a) in zip(rows, CASES)], size=14, accent="pink",
                 anchor="cases") + 12
    y += c.para(X0, y, WW, "**Each part closes a row the others leave open** (the sketch §2): " +
                q(SKETCH, "Two Observers give a second opinion and nothing against a starved honest seat. Coupling "
                          "to both closes that and nothing against two silent seats. Planting checks silence "
                          "against ground truth and needs no second opinion.") +
                " **The first row's second half is not in force even on ratification of these two**: " +
                q(A81, "`marked-past` is ADR-0051's, and ADR-0051 is Proposed.") + " Green: closed by ADR-0081. "
                "Amber: open under ADR-0081 alone, and caught only with ADR-0080. Red: open under both, or worse.",
                14) + 44

    # ================================================================================== 4. accepted / would read
    y += c.heading(X0, y, "4 · As accepted today, against as it would read: nothing below is applied", "blue", 21)
    head, rows = _table(A81, "### 3. An admit in Run needs every cell Observer live")
    _first(rows, CLAUSES, A81, "§3's three clauses of ADR-0039")
    _need(head == ["Clause", "As accepted", "As it would read"], A81, "§3's table has other columns")
    entry = ["ADR-0039 A5", "ADR-0039 A5", "ADR-0039 A5, and ADR-0024 A5 for the tally"]
    k39, k38, k17 = _rec("ADR-0039"), _rec("ADR-0038"), _rec("ADR-0017")
    sentences = [
        {"group": "ADR-0081 §3 · three clauses of ADR-0039, drawn from the record's own table (the first is the "
                  "custodian's ⟨K4⟩; the second follows from it; the third is the drafter's choice)",
         "accent": "amber"},
        *[[f"ADR-0039 {r[0]}", r[1], r[2], e] for r, e in zip(rows, entry)],
        {"group": "ADR-0081 · three more sentences of accepted text", "accent": "amber"},
        ["ADR-0038 §5, the archetype value", "\"" + q(k38, "One cell Observer per cell is the archetype value") +
         "\"", "\"" + q(k38, "Two cell Observers per cell is the archetype value") + "\" ⟨K1⟩", "ADR-0038 A2"],
        ["ADR-0017, the count of lineages", "\"" + q(k17, "The archetype therefore requires two lineages with "
                                                          "separate corpora and separate architecture ancestry") +
         "\"", "\"" + q(k17, "requires three lineages") + "\", for a Thinker and its two cell Observers, pair by "
         "pair ⟨K3⟩", "ADR-0017 A1; ADR-0016 A3 extends seat distinctness to every pair of seats in a cell"],
        ["ADR-0039 §6, availability", "\"" + q(k39, "ADR-0038 §5's extra Observers raise it, because any one live "
                                                    "Observer is enough (§2).") + "\"",
         "\"" + q(k39, "ADR-0038 §5's extra Observers lower it, because every declared one must be live (§2).") +
         "\" The sentence is reversed.", "ADR-0039 A5"],
        {"group": "ADR-0080 · four sentences of accepted text", "accent": "amber"},
        ["ADR-0038 §2, `W(p)`", "\"" + q(k38, "the set of `observer` seats whose lease holds a read authorization "
                                              "on `p`'s current round topic") + "\"",
         "\"" + q(k38, "the set of `observer` seats whose lease holds a read authorization on the reading of `p`'s "
                       "current round topic") + "\". The relation, its members and its lookup are unchanged.",
         "ADR-0038 A1; ADR-0003 A4 (no `observer` seat reads a round topic itself); ADR-0043 A4"],
        ["ADR-0039 §1, condition 3 of `live(o)`", "**" + q(k39, "`seq(t) − mark(o, r) < K`") + "**",
         q(k39, "`seq(t) − at(o, mark(o, r)) < K`") + ": the mark is in the reading's numbers, read through the "
         "map. " + q(k39, "Where no plant is written (ADR-0080 D-0080-1) the map is the identity and the condition "
                          "is as accepted."), "ADR-0039 A4"],
        ["ADR-0039 §5, LP-4", "\"" + q(k39, "Honeypot validation at seat admission (LP-4) is not decided anywhere.")
         + "\"", "\"" + q(k39, "Planted records in Run are decided by ADR-0080.") + "\"", "ADR-0039 A4"],
        ["ADR-0039 §5, the sentence for the residual-risk statement",
         "\"" + q(k39, "detection fails open against a colluding Observer") + "\"",
         "\"" + q(k39, "detection fails open against a colluding Observer that can tell a planted record from a real "
                       "one") + "\" (A-0080-1)", "ADR-0039 A4"],
    ]
    y += _groups(c, X0, y, [("Clause of accepted text", 520, {"bold": True}), ("As accepted: in force", 900),
                         ("As it would read: not in force", 1060), ("Carried by (pending)", WW - 2480)],
                 sentences, size=14, accent="blue", anchor="clauses") + 30
    prow = [{"group": f"Pending entries on accepted records: {n_pending}, each drafted 2026.12.02, marked inline in "
                      f"its record and not applied. The accepted text is what is in force. Each takes force only "
                      f"with the ratification of the record it depends on.", "accent": "blue"}]
    for name, tag, on, what in pending:
        prow.append({"cells": [f"{name} {tag}", _status(_rec(name)).split(" ·")[0], f"{on} (Proposed)", what,
                               "[[red|pending, not applied]]"], "accent": None})
    prow.append({"group": f"Revisions in place on records that are themselves Proposed: {len(in_place)}. Nothing "
                          f"of a Proposed record is in force.", "accent": "amber"})
    for name, tag, on, lead in in_place:
        prow.append([f"{name} {tag}", "Proposed", f"{on} (Proposed)", lead,
                     "a revision in place; in force with neither record"])
    prow.append({"group": f"Revisions to pending entries, on accepted records: {len(to_pending)}, each drafted "
                          f"2026.12.02, and named at {at81} by the record the entry depends on as \"" +
                          q(A81, "revisions of this record's pending entries where an older pending entry, or in "
                                 "ADR-0037's case a section of accepted text, speaks of one Observer, one pair "
                                 "or alternation") +
                          "\". Each is a part of the pending entry it revises: marked inline, and not applied.",
                 "accent": "blue"})
    for name, tag, entry, on, change in to_pending:
        prow.append({"cells": [f"{name} {tag}", _status(_rec(name)).split(" ·")[0],
                               f"{on} (Proposed), as a revision to pending {name} {entry}", change,
                               f"[[red|pending with {entry}, not applied]]"], "accent": None})
    y += _groups(c, X0, y, [("Entry", 220, {"bold": True}), ("The record's status", 250), ("Dependent on", 250),
                         ("What it would change, in the words of the record's Pending line or History row",
                          WW - 1060), ("State", 340)],
                 prow, size=14, accent="blue", anchor="pending") + 50

    # ================================================================================== 5. the four values
    y += c.heading(X0, y, "5 · Four values, configurable within bounds that policy defines: every bound is not set "
                          "(ADR-0080 §7 ⟨K3⟩)", "amber", 21)
    head, rows = _table(A80, "### 7. Three values, and a fourth, configurable within bounds that policy defines ⟨K3⟩")
    _first(rows, VALUES, A80, "§7's table of values")
    _need(head == ["Value", "What it is", "Set where", "Bounded by", "Bound"], A80, "§7's table has other columns")
    _need(all(r[4] == "**Not set**" for r in rows), A80, "a bound of §7 is no longer 'Not set': redraw section 5")
    vw = 1960
    th = c.table(X0, y, [("Value", 150, {"bold": True}), ("What it is", 760), ("Set where", 330),
                         ("Bounded by", 420), ("Bound", vw - 1660)],
                 [{"cells": r[:4] + ["[[red|Not set]]"], "accent": "amber"} for r in rows], size=14, accent="amber",
                 anchor="values")
    ph = c.card(X0 + vw + 30, y, WW - vw - 30, "What is and is not decided about them", [
        "**" + q(A80, "The bounds are not set, and no value has a placeholder") + "** ⟨K3⟩. ADR-0051 gave its "
        "three numbers placeholders; none was asked for here.",
        q(A80, "A deployment chooses each value, and the floor bounds the choice") + " ⟨K3⟩. " +
        q(A80, "A bundle whose value is outside its bound does not load."),
        "The custodian named the first three ⟨K3⟩ and kept `g_plant`, the drafter's addition from the sketch ⟨K5⟩.",
        "**Drafter's choices**: each bound is on the side that weakens detection (a lowest rate, a highest "
        "threshold, a least profile, a longest grace), and its home is `floor/genesis-values.json` (pending "
        "ADR-0039 A4). Whether there are bounds on the other side, for availability, is left open.",
        q(A80, "`planted-past` set `off` in the table is planting declared off") + ", and is D-0080-1 unless the "
        "floor's bound forbids it.",
        "The TLC rows ran at `g_plant` = 1 and `m_plant` = 2, a model's constants and not proposed values; "
        "`ρ_plant` is not in the module (§10).",
    ], "amber", size=S)
    y += max(th, ph) + 50

    # ================================================================================== 6. claimed / not claimed
    y += c.heading(X0, y, "6 · What is claimed and what is not: that a colluding Observer is caught is not a theorem "
                          "(ADR-0080 §8)", "red", 21)
    claimed = [
        "**" + q(A80, "Claimed, for §10's module to state:") + "** " +
        q(A80, "that a plant never reaches an effect, that silence on a plant is always counted, that an answer "
               "charges no Thinker, that an Observer which answers every plant is never named, and that no admit "
               "waits on any of it."),
        "**Also claimed:** that no other correlation fires on a plant, and that no watcher is delivered another's "
        "plant, or a citation of one.",
        "These are `Planting.tla`'s properties (section 7): of a specification, with one Thinker, one round and two "
        "watchers. None is a claim about the reference, and A-0080-1 is not a property of the module.",
        "ADR-0081's claims are of coupling: no admit while any declared cell Observer is not live, the unread bound "
        "for each Observer, no grant without every Observer's coverage, and no correlator gating "
        "(`DualCoupling.tla`).",
    ]
    notclaimed = [
        "**" + q(A80, "Not claimed: that a colluding Observer is caught.") + "** " +
        q(A80, "That rests on two assumptions, and neither is a theorem.") + " " +
        q(A80, "That a colluding Observer is caught is not a property of any specification.") + " (Context)",
        q(A80, "A defect class outside the suite is never tested") + " (§1).",
        q(A80, "Planting does not reach a focal point") + " held with no signal at all: a rule both parties arrive "
        "at unprompted.",
        "The sketch: \"" + q(SKETCH, "An honest, weak Observer is charged like a colluding one.") + "\" With "
        "coupling to both, removing a watcher stalls its cell.",
        "**ADR-0081 does not cover** two silent Observers (that is ADR-0080), correlators absent together, lineages "
        "that are only declared, or whether three usable lineages exist (§7). Of the two parts of the narrowed "
        "assumption it says: \"" +
        q(A81, "Nothing establishes either.") + "\"",
    ]
    cl = [("Claimed: properties of a module", claimed, "teal", {}),
          ("Not claimed, and not covered", notclaimed, "red", {})]
    y += _row(c, X0, y, WW, cl, gap=30, size=14) + 24
    head, rows = _table(A80, "### 8. What this claims, and what it assumes")
    _first(rows, ASSUMPTIONS, A80, "§8's table of assumptions")
    _need(head == ["Id", "Assumption", "If it fails"], A80, "§8's table has other columns")
    y += c.table(X0, y, [("Id", 150, {"bold": True}), ("Assumption: not a theorem, and not discharged by anything "
                                                       "in the corpus", 1400), ("If it fails", WW - 1550)],
                 [{"cells": r, "accent": "red"} for r in rows], size=14, accent="red", anchor="assumptions") + 12
    y += c.para(X0, y, WW, q(A80, "The rate in A-0080-1 would be the corpus's first measured quantity of this kind.")
                + " Nothing is measured. " + q(A80, "A-0080-2 is the same absence ADR-0035's lineage rule leans on, "
                                                    "and nothing in the corpus establishes it.") +
                " **The assumption on the residual-risk statement would narrow to two parts** (the sketch §6; "
                "ADR-0081 §7): \"" + q(SKETCH, "Not every watcher of a record colludes.") + "\", which ADR-0081 is "
                "for, and \"" + q(SKETCH, "A colluding watcher cannot tell a planted record from a real one.") +
                "\", which is A-0080-1.", 14) + 30
    dcols = [("Id", 130, {"bold": True}), ("Kind", 330), ("Parameter → deployed value", 720),
             ("Premises falsified", 660), ("Theorems voided", WW - 2060), ("Type changes (ADR-0023 §6b)", 220)]
    drows = [{"group": "ADR-0080 §9 · three degeneracies; two are the reference today", "accent": "amber"}]
    head, rows = _table(A80, "### 9. Degeneracy on this record")
    _first(rows, DEGENERACIES[A80], A80, "§9's degeneracies")
    drows += rows
    drows.append({"group": "ADR-0081 §8 · three degeneracies; each is the archetype as accepted today", "accent":
                  "amber"})
    head81, rows = _table(A81, "### 8. Degeneracy on this record")
    _first(rows, DEGENERACIES[A81], A81, "§8's degeneracies")
    _need(head == head81 and [h for h, *_ in dcols] == head, A81, "the degeneracy tables have other columns")
    drows += rows
    y += _groups(c, X0, y, dcols, drows, size=14, accent="amber", anchor="degeneracies") + 12
    y += c.para(X0, y, WW, "**Composition (ADR-0081 §8).** " +
                q(A81, "D-0081-1 makes D-0081-2 and D-0081-3 empty: with one cell Observer, \"every\" and \"at "
                       "least one\" are the same, and there is no pair of Observers. A deployment that declares "
                       "D-0081-1 is at the accepted archetype.") + " One correlator is D-0051-2 and is not "
                "restated. The kinds in both tables are the drafter's reading: ADR-0023 §6 was not re-read for "
                "either record.", 14) + 50

    # ================================================================================== 7. evidence
    y += c.heading(X0, y, "7 · Evidence: checked in TLC, proved in TLAPS, certified. Of two modules, not of the "
                          "reference", "teal", 21)

    def tlc_cell(e, consts, what):
        return (f"**{e['rows']} rows, all as expected** (`spec/{e['name']}-results-2026.12.02.txt`, "
                f"`{e['results']}`; rows `{e['rows_file']}`; module `{e['module']}`). {what} "
                f"{WORDS[e['properties']].capitalize()} properties hold in {WORDS[e['configs']]} configurations, the "
                f"largest {_n(e['largest'])} states; {WORDS[e['mutations']]} mutations each break the properties the "
                f"rows name for them and no other; {WORDS[e['witnesses']]} witnesses are reached. {consts}")

    def proof_cell(e, note=""):
        return (f"**{_n(e['obligations'])} obligations, all proved** by {PROVER}, the pinned prover "
                f"(`spec/{e['name']}_proof.tla`, `{e['proof']}`; results `{e['proof_results']}`): for every value of "
                f"the constants its assumptions admit, and not only the ones TLC ran. Each theorem takes as "
                f"hypothesis the mutations that break it. **Each mutation hypothesis of a lemma is needed**: with "
                f"any one of the {e['hypotheses']} dropped, over {WORDS[e['drop_lemmas']]} lemmas, the prover fails "
                f"the lemma. One run for each, on the lemma's own lines in a scratch copy: `{DROP}` "
                f"(`{DROP_SHA}`), made by `spec/proof-drop.py`.{note}")

    def cert_cell(e, note):
        return (f"**Certified** (`{e['cert']}`): {e['checked']} of {e['obligations']} obligations rest on tlapm's "
                f"own normalization or on a proof an independent checker accepted, and [[red|{e['ls4']} rest on "
                f"LS4]], the temporal backend, whose answer no checker confirms. {note}")

    def scan_cell(e):
        return (f"`{SCAN}` (`{SCAN_SHA}`): no capture, and no difference under renaming. {e['binder']} SMT "
                f"queries hold an opaque constant "
                f"under a binder: each the QED step of an inductive lemma and each, on the drafter's reading of the "
                f"step, the step's primed goal, which names no variable bound around it.")

    q(A80, "183 rows, all as expected")
    q(A80, "Twelve properties hold in five configurations of the two watchers (the largest 493,491 states).")
    q(A80, "Fourteen mutations each break the properties the module's header names for them and no other, and "
           "eight witnesses are reached.")
    q(A80, "829 obligations, all proved by tlapm `7824dab`, the pinned prover")
    q(A80, "811 obligations rest on tlapm's normalization or on a proof an independent checker accepted, and 18 "
           "rest on LS4")
    q(A80, "5 queries with an opaque constant under a binder")
    q(A80, "with any one of the 19 mutation hypotheses of its lemmas dropped, the prover fails the lemma")
    q(A80, "The 16 given at R5 counted the lemmas of steps and `EffectEnabled` and left out `GatesValid`, which "
           "repeats `EffectEnabled`'s three.")
    _need(P["isabelle"] == 2 and P["zenon"] == 0 and D["isabelle"] == 0 and D["zenon"] == 0, SCAN,
          "the obligations Zenon or Isabelle closed are no longer two of Planting's by Isabelle: redraw the "
          "Certified row")
    isabelle = ("**Two of the 811 are Isabelle's own** (R6): \"" +
                q(A80, "The scan also lists two obligations Isabelle closed and none Zenon did; the certified "
                       "results count those two among the 811, so \"a proof an independent checker accepted\" "
                       "there includes Isabelle's own.") + "\"")
    q(A81, "30 rows, all as expected")
    q(A81, "The four properties hold with two seats of which one is a colluder whose watermark is its own assertion "
           "(92,944 states), with two honest seats (24,976) and with one seat (3,368).")
    q(A81, "Five witnesses are reached")
    q(A81, "424 obligations, all proved by tlapm `7824dab`, the pinned prover")
    q(A81, "419 obligations rest on tlapm's normalization or on a proof an independent checker accepted, and 5 rest "
           "on LS4")
    q(A81, "2 queries with an opaque constant under a binder")
    q(A81, "with any one of the 13 mutation hypotheses of its lemmas dropped, the prover fails the lemma")
    q(A81, "The 10 given at R3 counted the three lemmas of steps that take a mutation hypothesis (`NextInvU`, "
           "`NextNoAdmit`, `NextNoGrant`) and `EffectEnabled`, and left out `CorrValid`, which repeats "
           "`EffectEnabled`'s three.")
    q(A81, "The fourth mutation, `M_CORR`, couples a correlator and breaks `CorrelatorNeverGates` only.")
    _need(D["mutations"] == 4 and D["tlc"]["breaks"]["CorrelatorNeverGates"] == ["M_CORR"], D["tlc"]["rel"],
          "the mutations are no longer four, of which `M_CORR` alone breaks `CorrelatorNeverGates`")
    zenon = (" The results file also carries the line \"" + NOTES["DualCoupling"][0] + "\" before its result: " +
             q(A81, "one backend giving up on an obligation. Every obligation is proved, so another backend closed it; "
                    "the file does not say which obligation or which backend.") + " (R4)")
    q(A81, "The proof results file also carries a line \"" + NOTES["DualCoupling"][0] + "\" before \"All 424 "
           "obligations proved\"")
    ecw = (WW - 300) / 2
    y += c.table(X0, y, [("", 300, {"bold": True}),
                         ("Planting (ADR-0080 §10, Proposed): `spec/Planting.tla`, drawn in full on its own diagram",
                          ecw),
                         ("DualCoupling (ADR-0081 §9, Proposed): `spec/DualCoupling.tla`, drawn in full on its own "
                          "diagram", ecw)], [
        ["Checked in TLC: the rows",
         tlc_cell(P, "At `K` = 1, `R` = 2, `g_plant` = 1, `m_plant` = 2 and at most two plants for a watcher.",
                  "One Thinker in one round and two watchers that read payloads, the first coupled."),
         tlc_cell(D, "At `K` = 1 and `R` = 3. `M_ANYONE` is ADR-0039 §2 as accepted: it breaks three properties "
                     "with two seats, with two honest seats as well as with a colluder, and nothing with one seat.",
                  "One Thinker over two rounds, the declared cell Observers and two correlators.")],
        ["Proved in TLAPS: the obligations", proof_cell(P), proof_cell(D, zenon)],
        ["Certified", cert_cell(P, isabelle), cert_cell(D, "The scan lists no obligation that Zenon or Isabelle "
                                                           "closed.")],
        ["Scanned for the prover's two unsound cases", scan_cell(P), scan_cell(D)],
        {"cells": ["Not in the module, so in neither the rows nor the proof",
                   q(A80, "where a plant falls is a free choice, so `ρ_plant` is not in it; there is one round") +
                   "; a correlator's lag in reporting the fold; a Thinker's signal, so " +
                   q(A80, "A-0080-1 is not a property of it") + "; a watcher copying a shared plant; the suite, "
                   "the lineage of a plant and how one is fitted to a round.",
                   "Build's promotion (§3's third row), a lineage, and `Consult`, which `RunCoupling.tla` "
                   "separates; a correlator is a flag that goes up and down. " +
                   q(A81, "Still not in the module or the proof: Build's promotion, a lineage, `Consult`.")],
         "accent": "red"},
    ], size=14, accent="teal", anchor="evidence") + 30

    y += c.heading(X0, y, "Theorem by theorem: the hypotheses of the proof against the mutations the TLC rows have "
                          "break the property. Three theorems take more than the rows call for", "teal", 18)
    why = {
        "MapKeepsTheBound": q(A80, "`MapKeepsTheBound` is proved with `M_COUNT` excluded as well as `M_RAWMARK`") +
        ". " + q(A80, "TLC has each hold there; the proofs would need to count the effects among unread entries."),
        "NothingHereGates": q(A80, "`NothingHereGates` with `M_RAWMARK` excluded as well as `M_COUNT` and "
                                   "`M_COUPLE`") + ". TLC has it hold under `M_RAWMARK`.",
        "CorrelatorNeverGates": q(A81, "`CorrelatorNeverGates` is proved with `M_ANYONE` and `M_FASTER` excluded as "
                                       "well as `M_CORR`") + ". " +
        q(A81, "TLC has it hold under both at two seats; under `M_ANYONE` it is false when no seat is declared, "
               "and under `M_FASTER` it needs a greatest mark among an arbitrary set of seats."),
    }
    trow = []
    for e in (P, D):
        trow.append({"group": f"`spec/{e['name']}_proof.tla` · {len(e['theorems'])} theorems of the properties the "
                              f"rows check, each `Spec => []P` under `ASSUME`; the module's last theorem is "
                              f"their conjunction, under `Mut = \"none\"`", "accent": "teal"})
        for t in e["theorems"]:
            cells = [e["name"], f"`{t['prop']}`", ", ".join(f"`{m}`" for m in t["hyp"]),
                     ", ".join(f"`{m}`" for m in t["breaks"]),
                     ("[[red|" + ", ".join(t["extra"]) + "]]: " + why[t["prop"]]) if t["extra"] else "none"]
            trow.append({"cells": cells, "accent": "amber" if t["extra"] else None})
    _need(sorted(why) == sorted(p for m in EXTRA.values() for p in m), "E6", "a reason is missing for a theorem")
    # the module leads each row in plain text, so that no row is anchored by a name another module also defines
    y += _groups(c, X0, y, [("Module", 170), ("Property proved always", 360, {"bold": True}),
                         ("Proved with these mutations excluded (the theorem's ASSUME)", 560),
                         ("Mutations a TLC row has break it", 520),
                         ("Excluded beyond what the rows call for, and the record's reason", WW - 1610)],
                 trow, size=13.5, accent="teal", anchor="theorems") + 12
    own = ", ".join(f"`{m}`" for m in OWN_TEXT)
    y += c.para(X0, y, WW, f"**Three of Planting's mutations are ADR-0080's own earlier text** (§10; the module's "
                f"header): {own}: the first draft's plant on the topic, the first draft's rule with no grace, and "
                f"R1's common plants. `M_IDENT` is D-0080-2, and `M_COUPLE` is the coupling condition §4 does not "
                f"take. **The module changed the record in two places** (R4): where a plant near the seal settles "
                f"(§3), and that a watcher which stops moving its mark is never charged (§8). For ADR-0081 the "
                f"module found that the accepted rule, any one live Observer, fails with two honest Observers and "
                f"no colluder: one lags and the other keeps the cell admitting (R2).", 14, "teal") + 30

    y += c.heading(X0, y, "The ratification conditions, item by item: what is met, how, and every item that is Not "
                          "met", "red", 18)
    w2 = (WW - 30) / 2
    # what each record's first item counts: pending entries, the revisions in place its first list names, the notes
    # R4 added, and the revisions to pending entries
    drafted = {}
    for rel, name, heading in ((A80, "ADR-0080", "### 10. Ratification condition"),
                               (A81, "ADR-0081", "### 9. Ratification condition")):
        more = re.search(r"Five more[^:]*: (.*?), notes on three lineages in place", _norm(_section(rel, heading)))
        notes = [(n, t) for n, t, on in IN_PLACE if on == name and more and f"{n} {t}" in more.group(1)]
        drafted[rel] = (sum(1 for x in PENDING if x[2] == name),
                        sum(1 for x in IN_PLACE if x[2] == name) - len(notes), len(notes),
                        sum(1 for x in TO_PENDING if x[3] == name))
    _need(drafted == {A80: (5, 2, 0, 0), A81: (6, 2, 2, 3)}, "E6", f"the entries each record's first ratification "
          f"item counts are {drafted}: re-read the two items and redraw their rows")
    q(A80, "ADR-0038 A1, ADR-0039 A4, ADR-0043 A4, ADR-0003 A4 and ADR-0045 A6, each pending and dependent on this "
           "record; ADR-0051 R4 and ADR-0035 R9, revisions in place.")
    q(A81, "ADR-0038 A2, ADR-0037 A6, ADR-0039 A5, ADR-0017 A1, ADR-0016 A3 and ADR-0024 A5, each pending and "
           "dependent on this record; ADR-0035 R10 and ADR-0051 R5, revisions in place.")
    q(A81, "ADR-0054 R8 and ADR-0055 R4, notes on three lineages in place; and revisions of this record's pending "
           "entries where an older pending entry, or in ADR-0037's case a section of accepted text, speaks of one "
           "Observer, one pair or alternation: ADR-0039 R6 (on ⟨A3⟩'s workflow clause), ADR-0037 R6 (§5's one pair) "
           "and ADR-0024 R3 (on ⟨A4⟩'s alternation).")
    met80 = [
        {"cells": ["The dependent entries are drafted", "**" + q(A80, "Met as drafts, none applied") + "**: " +
                   linked("#pending", f"{WORDS[drafted[A80][0]]} pending entries and {WORDS[drafted[A80][1]]} "
                                      f"revisions in place") + " (section 4). " +
                   q(A80, "Each takes force only with this record's ratification.")], "accent": "amber"},
        {"cells": ["ADR-0051 is ratified first, or with this record", "[[red|" + not_met[A80][0] + "]]"],
         "accent": "red"},
        {"cells": ["The four bounds are set ⟨K3⟩", "[[red|" + not_met[A80][1] + "]]"], "accent": "red"},
        {"cells": ["A module states the properties and its mutations break them",
                   "**" + q(A80, "Met for TLC") + "**; **" + q(A80, "Proved in TLAPS") + "**; **" +
                   q(A80, "Certified") + "** but for the LS4 steps. **Not met by the module**: the planting rate, "
                   "more than one round, the fold's lag, A-0080-1, the suite."], "accent": "teal"},
        {"cells": ["A-0080-1 has a measured rate", "[[red|" + not_met[A80][2] + "]]"], "accent": "red"},
        {"cells": ["The suite exists, with its lineage record", "[[red|" + not_met[A80][3] + "]]"], "accent": "red"},
        {"cells": ["The reference shows a plant written, a miss recorded and `planted-past` firing",
                   "[[red|" + not_met[A80][4] + "]]"], "accent": "red"},
        {"cells": ["A reader who is not the drafter (ADR-0029 A2)", "[[red|" + not_met[A80][5] + "]]"],
         "accent": "red"},
        {"cells": ["The custodian's reading of every drafter's choice", "[[red|" + not_met[A80][6] + "]]"],
         "accent": "red"},
    ]
    for lead in ("The dependent entries are drafted", "ADR-0051 is ratified first, or with this record.",
                 "A module states the properties and its mutations break them", "A-0080-1 has a measured rate",
                 "The suite exists", "The reference shows a plant written, a miss recorded and `planted-past` "
                 "firing.", "A reader who is not the drafter", "The custodian's reading of every drafter's choice."):
        q(A80, lead)
    met81 = [
        {"cells": ["The dependent entries are drafted", "**" + q(A81, "Met as drafts, none applied") + "**: " +
                   linked("#pending", f"{WORDS[drafted[A81][0]]} pending entries and {WORDS[drafted[A81][1]]} "
                                      f"revisions in place") + " (section 4). " +
                   q(A81, "Each takes force only with this record's ratification.") + " **" +
                   q(A81, "Five more, which R1 missed and the drawing of the diagrams found") + "** (R4): " +
                   f"{WORDS[drafted[A81][2]]} notes on three lineages in place on Proposed records, and "
                   f"{WORDS[drafted[A81][3]]} revisions of its pending entries. None is applied."],
         "accent": "amber"},
        {"cells": ["A module states the properties and its mutations break them, with two cell Observers",
                   "**" + q(A81, "Met for TLC") + "**; **" + q(A81, "Proved in TLAPS") + "**; **" +
                   q(A81, "Certified") + "** but for the LS4 steps. **Not met by the module**: Build's promotion, a "
                   "lineage, `Consult`."], "accent": "teal"},
        {"cells": ["The floor gates are rerun with the lift changed", "[[red|" + not_met[A81][0] + "]]"],
         "accent": "red"},
        {"cells": ["Three lineages pass the criterion pair by pair, by projection",
                   "[[red|" + not_met[A81][1] + "]]"], "accent": "red"},
        {"cells": ["The reference seats two cell Observers and two correlators and shows the refusals",
                   "[[red|" + not_met[A81][2] + "]] ADR-0038 §8's dev rules seat one of each, as the sketch reads "
                   "them."], "accent": "red"},
        {"cells": ["A reader who is not the drafter (ADR-0029 A2)", "[[red|" + not_met[A81][3] + "]]"],
         "accent": "red"},
        {"cells": ["The custodian's reading of every drafter's choice", "[[red|" + not_met[A81][4] + "]]"],
         "accent": "red"},
    ]
    for lead in ("The dependent entries are drafted", "A module states the properties and its mutations break them",
                 "The floor gates are rerun", "Three lineages pass the criterion pair by pair",
                 "The reference seats two cell Observers and two correlators and shows the refusals",
                 "A reader who is not the drafter", "The custodian's reading of every drafter's choice."):
        q(A81, lead)
    cols = [("ADR-0080 §10 · item", 620, {"bold": True}),
            (f"State: {len(not_met[A80])} of {len(met80)} items Not met", w2 - 620)]
    h80 = c.table(X0, y, cols, met80, size=14, accent="red", anchor="notmet")
    cols = [("ADR-0081 §9 · item", 620, {"bold": True}),
            (f"State: {len(not_met[A81])} of {len(met81)} items Not met", w2 - 620)]
    h81 = c.table(X0 + w2 + 30, y, cols, met81, size=14, accent="red")
    for rel, heading, met in ((A80, "### 10. Ratification condition", met80),
                              (A81, "### 9. Ratification condition", met81)):
        items = len(re.findall(r"^- \*\*", _section(rel, heading), re.M))
        _need(items == len(met), rel, f"its ratification condition has {items} items, and this diagram draws "
              f"{len(met)}")
    _need(sum(1 for r in met80 if r["accent"] == "red") == len(not_met[A80])
          and sum(1 for r in met81 if r["accent"] == "red") == len(not_met[A81]), "E6",
          "the tables of ratification items do not draw every Not met item once")
    y += max(h80, h81) + 50

    # ================================================================================== 8. who decided what
    y += c.heading(X0, y, "8 · Who decided what: the custodian's decisions, by their marks; every other choice is "
                          "the drafter's", "brown", 21)
    said = {
        A80: {
            "K1": q(A80, "a miss on a planted record is a correlator fact first, and not a condition of coupling"),
            "K2": q(A80, "the canonicalizer is decided in this record with the planted record"),
            "K3": q(A80, "the planting rate, the miss threshold and the canonicalizer's loss are configurable "
                         "within bounds that policy defines, and the bounds are to be determined"),
            "K4": q(A80, "a plant is put in at the reading stage, which confirms R1's recommendation"),
            "K5": q(A80, "`g_plant` is kept"),
            "K6": q(A80, "each watcher has plants of its own, which reverses R1's choice of common plants"),
        },
        A81: {
            "K1": q(A81, "two cell Observers in every cell"),
            "K2": q(A81, "two correlators in every domain"),
            "K3": q(A81, "three lineages, so that a Thinker and its two Observers are pairwise independent"),
            "K4": q(A81, "admission coupled to both cell Observers and not to either"),
        },
    }
    when = {A80: {"K1": "in session, 2026.12.02", "K2": "in session, 2026.12.02", "K3": "in session, 2026.12.02",
                  "K4": "at R2, 2026.12.02", "K5": "at R2, 2026.12.02", "K6": "at R2, 2026.12.02"},
            A81: {k: "2026.11.28, as the sketch reports" for k in CUSTODIAN[A81]}}
    krow = []
    for rel, name in ((A80, "ADR-0080"), (A81, "ADR-0081")):
        _need(sorted(said[rel]) == CUSTODIAN[rel], "E6", "a custodian's decision is not drawn")
        krow.append({"group": f"{name} (Proposed) · {WORDS[len(CUSTODIAN[rel])]} decisions of the custodian's · "
                              f"{DRAFTER_CHOICES[rel]} places marked (drafter's choice) as the record reads now",
                     "accent": "brown"})
        for k in CUSTODIAN[rel]:
            krow.append([f"{name} ⟨{k}⟩", said[rel][k], when[rel][k], marks[rel][k]])
    q(A80, "**The custodian settled three things**")
    q(A80, "**The custodian settled three more things**")
    q(A81, "**The custodian settled four things**")
    q(A81, "The sketch reports them from a session of 2026.11.28 that the assistant drafting this record did not "
           "take part in, and they are taken in the sketch's words.")
    kw_ = 1960
    th = _groups(c, X0, y, [("Mark", 200, {"bold": True}), ("What the custodian settled, in the record's Provenance "
                                                         "note", 1040), ("When", 300),
                         ("Where the mark stands in the record", kw_ - 1540)],
                 krow, size=14, accent="brown", anchor="decided")
    ph = c.card(X0 + kw_ + 30, y, WW - kw_ - 30, "The drafter's choices are not the custodian's, and say so", [
        "Both records were drafted 2026.12.02 by the assistant at the custodian's request. " +
        q(A80, "Every other choice is the drafter's, marked (drafter's choice) where the alternative was live."),
        "**In ADR-0080**, among them: no `observer` seat's read on the round topic; a plant not counting against "
        "`K`; where a plant falls being the deciding replica's draw; a plant used once; the raw form kept; the home "
        "and the side of each bound.",
        "**In ADR-0081**, among them: two as the archetype value and one as a declared degeneracy, on the "
        "custodian's \"in every cell\"; Build's promotion following Run's coupling; one record for the four "
        "choices. Of the request for \"another ADR for the 2 observers...\", the record says: \"" +
        q(A81, "reading that as all four is the drafter's") + "\".",
        "**Both ratification conditions ask for** the custodian's reading of every drafter's choice and a reader "
        "who is not the drafter. Neither is met. Every History row of both records ends \"not reviewed\".",
    ], "brown", size=S)
    for rel in (A80, A81):
        _need(all(r[4].endswith("not reviewed") for r in _history(rel)), rel, "a History row is reviewed: redraw "
              "the card on the drafter's choices")
    y += max(th, ph) + 20
    return c
