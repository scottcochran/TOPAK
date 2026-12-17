"""The findings ledger as H12, H13 and H14 read it, and the layout helpers the three share.

Everything here is read with git at the diagram's pin (modules.text: the tree's copy must
be the same bytes), or, where
a diagram compares the pin with an earlier commit, at that commit (sources.at). Nothing reads the working tree alone,
and nothing runs a tool of the repository: the counts of ADR-0078 §7 are recomputed here from the ledger's cells, the
way tools/findings-lint.py --counts states them, and each diagram compares them with what it expects.
"""
import collections
import hashlib
import re
import subprocess

import modules as M
import sources
from lib import STATUS, text_width

LEDGER = "findings/ledger.tsv"
NOT_ENTERED = "findings/not-entered.tsv"
README = "findings/README.md"
PASSES = "findings/passes"
INDEX = "manifests/index.tsv"
COLUMNS = ["id", "entered", "source", "source_id", "kind", "severity", "statement", "against",
           "state", "checked_at", "evidence", "carrier",
           "proposed", "disposition", "disposed", "ref", "same_as", "note"]
FOUND, STATE, DISPOSITION, FREE = COLUMNS[:8], COLUMNS[8:12], COLUMNS[12:16], COLUMNS[16:]
KINDS = ["finding", "gap", "exposure", "stale sentence", "suggested entry", "question"]
SEVERITIES = ["High", "Medium-High", "Medium", "Low-Medium", "Low", "ungraded"]
STATES = ["open", "partly addressed", "appears addressed", "superseded", "cannot tell"]
DISPOSITIONS = ["applied", "declined", "carried"]
NONE = "not dispositioned"
SERIOUS = ("High", "Medium-High")
PASS_FILES = ["pass.txt", "presentation.md", "selection.txt", "sheet.tsv"]

# One colour for each value, the same on the three diagrams. A state is never drawn in a disposition's colour:
# `appears addressed` is teal and `applied` is green, because the first is a grading and the second a decision.
DISP_ACCENT = {"applied": "green", "declined": "grey", "carried": "red", NONE: "violet"}
STATE_ACCENT = {"open": "red", "partly addressed": "pink", "appears addressed": "teal", "superseded": "grey",
                "cannot tell": "violet"}
SEV_ACCENT = {"High": "red", "Medium-High": "pink", "Medium": "violet", "Low-Medium": "blue", "Low": "teal",
              "ungraded": "grey"}
KIND_ACCENT = {"finding": "blue", "gap": "red", "exposure": "pink", "stale sentence": "brown",
               "suggested entry": "teal", "question": "violet"}

need = M._need


# ---------------------------------------------------------------------------------------------- reading
def read(rel):
    """`rel` at the diagram's pin; the tree's copy has to be the same bytes."""
    return M.text(rel)


def at(commit, rel):
    """`rel` at another commit of the repository, for a comparison with the pin."""
    t = sources.at(commit).text(rel)
    need(t is not None, rel, f"not tracked at {commit[:7]}")
    return t


def sha16(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def parse_ledger(text, where=LEDGER):
    lines = text.split("\n")
    need(lines and lines[-1] == "", where, "does not end with a line break")
    cells = [ln.split("\t") for ln in lines[:-1]]
    need(cells and cells[0] == COLUMNS, where, "the header is not ADR-0078 §4's eighteen columns: re-read §4")
    rows = []
    for n, r in enumerate(cells[1:], 1):
        need(len(r) == len(COLUMNS), where, f"row {n} has {len(r)} cells")
        need(r[0] == f"FL-{n:04d}", where, f"row {n} is {r[0]}: identifiers are FL-0001 onward with no gap")
        rows.append(dict(zip(COLUMNS, r)))
    return rows


def ledger():
    """(rows, the file's sha256) at the pin."""
    t = read(LEDGER)
    return parse_ledger(t), hashlib.sha256(t.encode("utf-8")).hexdigest()


def ledger_at(commit):
    return parse_ledger(at(commit, LEDGER), f"{LEDGER} at {commit[:7]}")


def effective(rows):
    """Each row's disposition as the lint's --counts counts it: a row with a `same_as` under the row it names."""
    by_id = {r["id"]: r for r in rows}
    return {r["id"]: (by_id.get(r["same_as"], r) if r["same_as"] else r)["disposition"] for r in rows}


def tally(rows, key, order):
    t = collections.Counter(key(r) if callable(key) else r[key] for r in rows)
    need(set(t) <= set(order), LEDGER, f"a value outside {order}: {sorted(set(t) - set(order))}")
    return {k: t[k] for k in order}


def dispositions(rows, eff=None):
    """Rows by disposition: the cells as written, or (eff) as the lint counts them."""
    return tally(rows, (lambda r: eff[r["id"]] or NONE) if eff else (lambda r: r["disposition"] or NONE),
                 DISPOSITIONS + [NONE])


def fl(n):
    return f"FL-{n:04d}"


def span(rows, a, b):
    """The rows FL-a to FL-b."""
    need(len(rows) >= b, LEDGER, f"has no {fl(b)}")
    return rows[a - 1:b]


# ---------------------------------------------------------------------------------------------- commits
def _git(*args):
    return subprocess.run(["git", "-C", str(sources.ROOT), *args], capture_output=True)


def full(commit):
    r = _git("rev-parse", "--verify", "--quiet", commit + "^{commit}")
    need(r.returncode == 0, commit, "not a commit of this checkout (the checkout needs the full history)")
    return r.stdout.decode().strip()


def contains(ancestor, descendant):
    return _git("merge-base", "--is-ancestor", ancestor, descendant).returncode == 0


def commit_date(commit):
    """The commit's author date, as the corpus writes dates."""
    return _git("log", "-1", "--format=%ad", "--date=format:%Y.%m.%d", commit).stdout.decode().strip()


def latest_cut():
    """(manifest name, date, commit) of the last checkpoint row of manifests/index.tsv, as the lint reads it."""
    cut = None
    for ln in read(INDEX).split("\n"):
        cells = ln.split("\t")
        if len(cells) > 3 and cells[1] == "checkpoint":
            cut = (cells[0], cells[2], cells[3])
    need(cut, INDEX, "lists no checkpoint")
    return cut


# The two cuts the three diagrams name. G12's tree holds no ledger; G13's is the first that does.
G12_CUT = ("SHA256SUMS-G12", "2026.11.16", "0a1bc8d")
G13_CUT = ("SHA256SUMS-G13", "2026.12.16", "618ef9c")
G13 = "checkpoints/topak-genesis-checkpoint-G13-2026.12.16.md"
G13_FILES = 39          # entries under findings/ in SHA256SUMS-G13 (G13 §9)
G13_STALE = 869         # G13 §7's stale count, against G12's commit


def at_g13(rows, who):
    """What G13 says of the ledger, each figure compared with the ledger's cells, and the ledger at the cut with the
    ledger at the pin: they are the same bytes, so nothing has moved since the cut. `who` is the diagram that asks."""
    def same(got, want, what):
        need(got == want, G13, f"{what}: it says {got!r} and the ledger or {who} says {want!r}. Re-read both, and amend "
                               f"{who}")
    need(latest_cut() == G13_CUT, INDEX, f"the latest checkpoint is {latest_cut()}, not G13: read it, and amend {who}")
    cut = full(G13_CUT[2])
    need(LEDGER not in sources.at(full(G12_CUT[2])).files, LEDGER, f"is tracked at G12: amend {who}")
    text = read(LEDGER)
    need(at(cut, LEDGER) == text, LEDGER, f"has moved since G13: the period after the cut is no longer empty. Amend {who}")
    need(sorted(f for f in sources.at(cut).files if f.startswith("findings/"))
         == sorted(f for f in M.pin().files if f.startswith("findings/")), "findings/",
         f"holds other files than at G13: amend {who}")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    entries = dict(reversed(ln.split("  ", 1)) for ln in read("manifests/" + G13_CUT[0]).strip().split("\n"))
    need(entries.get(LEDGER) == digest, "manifests/" + G13_CUT[0], f"does not measure the ledger at {digest[:16]}")
    same(sum(f.startswith("findings/") for f in entries), G13_FILES, "the manifest's entries under findings/")
    g = read(G13)
    flat = re.sub(r"\s+", " ", g)
    eff = effective(rows)
    counted = dispositions(rows, eff)
    # §4: the genesis debt ledger's line (ADR-0029 A5)
    for line in (f"| **Digest** of `{LEDGER}` | `{digest}` |",
                 f"| **Rows carried** as named debt | **{counted['carried']}** |",
                 f"| **Rows with no disposition** | **{counted[NONE]}**, of {len(rows):,} |"):
        need(line in g, G13, f"§4 no longer has the line {line!r}: re-read it, and amend {who}")
    # §7: the digest and the counts (C-2)
    need(f"Digest `{digest[:16]}`, {len(rows):,} rows." in flat, G13, f"§7 gives another digest or size: amend {who}")
    said = dict(re.findall(r"^\| (State|Disposition|Severity|Stale \(S-4\)) \| (.+?) \|$", g, re.M))
    nums = lambda s: {k: int(n) for k, n in re.findall(r"([A-Za-z][A-Za-z -]*?) (\d+)(?= ·|$| \()", s)}
    same(nums(said["State"]), tally(rows, "state", STATES), "§7's counts by state")
    same(nums(said["Severity"]), tally(rows, "severity", SEVERITIES), "§7's counts by severity")
    same(nums(said["Disposition"]), {("none" if k == NONE else k): v for k, v in counted.items()},
         "§7's counts by disposition")
    same(said["Stale (S-4)"], f"{G13_STALE}, graded behind G12's commit", "§7's stale count")
    behind = {c: stale(rows, c[2]) for c in (G12_CUT, G13_CUT)}
    same(sum(behind[G12_CUT][r["checked_at"]] for r in rows), G13_STALE, "the rows graded behind G12's commit")
    same(sum(behind[G13_CUT][r["checked_at"]] for r in rows), len(rows), "the rows graded behind G13's own commit")
    # §7: the High and Medium-High rows neither applied nor declined (C-3)
    for sev in SERIOUS:
        m = re.search(rf"- \*\*{sev}, (\d+)\.\*\* Carried by item 122: (.+?)\. Undecided: (.+?)\.(?= |$)", flat)
        need(m, G13, f"§7's list of {sev} rows has another form: re-read it, and amend {who}")
        listed = [re.findall(r"FL-\d{4}", x) for x in m.groups()[1:]]
        mine = [r["id"] for r in rows if r["severity"] == sev and eff[r["id"]] not in ("applied", "declined")]
        same(listed, [[i for i in mine if eff[i] == "carried"], [i for i in mine if not eff[i]]], f"§7's {sev} rows")
        same(int(m.group(1)), len(mine), f"§7's number of {sev} rows")
    return g


def stale(rows, cut_commit):
    """{checked_at: graded behind the cut} over the rows' commits, by the lint's test (S-4)."""
    return {c: not contains(cut_commit, c) for c in sorted({r["checked_at"] for r in rows})}


# ---------------------------------------------------------------------------------------------- passes
_RESULT = re.compile(r"applied, (\d+) applied, (\d+) declined, (\d+) carried")
_DISPOSED = re.compile(r"(\d{4}\.\d\d\.\d\d), pass (\S+), (.*)")


def passes(rows):
    """Every directory under findings/passes at the pin, in order, with what its four files and the ledger say."""
    p = M.pin()
    names = sorted({f.split("/")[2] for f in p.files if f.startswith(PASSES + "/")})
    need(names, PASSES, "holds no pass at the pin")
    by_pass = collections.defaultdict(list)
    for r in rows:
        m = _DISPOSED.fullmatch(r["disposed"])
        if m:
            by_pass[m.group(2)].append((r, m.group(1), m.group(3)))
    need(set(by_pass) <= set(names), LEDGER, f"`disposed` names a pass with no directory: "
                                             f"{sorted(set(by_pass) - set(names))}")
    out = []
    for name in names:
        d = f"{PASSES}/{name}"
        files = sorted(f.split("/")[3] for f in p.files if f.startswith(d + "/"))
        info = {}
        for ln in read(f"{d}/pass.txt").strip().split("\n"):
            k, _, v = ln.partition(": ")
            info[k] = v
        need(set(info) == {"ledger_commit", "presenter_sha256", "selection_sha256", "presentation_sha256", "result"},
             f"{d}/pass.txt", "is not four digests' lines and a result")
        m = _RESULT.fullmatch(info["result"])
        need(m, f"{d}/pass.txt", f"its result line is {info['result']!r}")
        result = dict(zip(DISPOSITIONS, map(int, m.groups())))
        sel = read(f"{d}/selection.txt")
        need(sha16(sel) == info["selection_sha256"][:16], f"{d}/selection.txt", "is not the selection pass.txt names")
        need(sha16(read(f"{d}/presentation.md")) == info["presentation_sha256"][:16], f"{d}/presentation.md",
             "is not the presentation pass.txt names")
        by = [ln[4:] for ln in sel.split("\n") if ln.startswith("by: ")]
        flt = [ln[8:] for ln in sel.split("\n") if ln.startswith("filter: ")]
        need(len(by) == 1 and len(flt) == 1, f"{d}/selection.txt", "has not one `by:` and one `filter:` line")
        sheet = read(f"{d}/sheet.tsv").split("\n")
        chan = [ln[len("# channel: "):] for ln in sheet if ln.startswith("# channel: ")]
        shown = [ln[len("# presentation: "):] for ln in sheet if ln.startswith("# presentation: ")]
        need(len(chan) == 1, f"{d}/sheet.tsv", "has not one channel line")
        need(shown == [info["presentation_sha256"]], f"{d}/sheet.tsv", "does not carry the presentation's digest")
        lines = [ln.split("\t") for ln in sheet if ln and not ln.startswith("#")]
        offered = [ln for ln in lines if len(ln) > 3 and ln[1].startswith("group:")]
        mine = by_pass.get(name, [])
        written = tally([r for r, _, _ in mine], "disposition", DISPOSITIONS)
        # the diagram's own reading of PL-3: the rows that name the pass are the decisions its result line counts
        need(written == result, d, f"its result line counts {result} and the ledger's rows that name it are "
                                   f"{written}: "
                                   f"re-read the pass and ADR-0079 PL-3")
        need(len({dt for _, dt, _ in mine}) == 1 and len({ch for _, _, ch in mine}) == 1, d,
             "its rows' `disposed` cells give more than one date or channel")
        out.append({
            "name": name, "dir": d, "files": files, "commit": info["ledger_commit"],
            "presenter": info["presenter_sha256"][:16], "result": result, "decided": sum(result.values()),
            "by": by[0], "filter": flt[0],
            "groups": sum(1 for ln in sel.split("\n") if ln.startswith("# ")),
            "selected": sum(1 for ln in sel.split("\n") if re.fullmatch(r"FL-\d{4}", ln.strip())),
            "channel": chan[0], "disposed_date": mine[0][1], "disposed_channel": mine[0][2],
            "ids": [r["id"] for r, _, _ in mine],
            "group_lines": len(offered), "group_filled": sum(1 for ln in offered if ln[3]),
        })
    return out


# ---------------------------------------------------------------------------------------------- layout helpers
def row_cards(c, x, y, w, gap, specs, size=14, widths=None):
    """A row of cards of equal height, measured over every card with every keyword it is drawn with.
    specs: (title, body, accent, kwargs). widths: fractions of the row, else equal. Returns the height."""
    n = len(specs)
    free = w - (n - 1) * gap
    ws = [free * f for f in widths] if widths else [free / n] * n
    h = max(c.card(0, 0, cw, t, b, draw=False, size=size, **k) for cw, (t, b, _, k) in zip(ws, specs))
    cx = x
    for cw, (t, b, acc, k) in zip(ws, specs):
        c.card(cx, y, cw, t, b, accent=acc, h=h, size=size, **k)
        cx += cw + gap
    return h


def stack(c, x, y, w, specs, gap=16, size=14):
    """Cards one under another. specs: (title, body, accent, kwargs). Returns the bottom."""
    for t, b, acc, k in specs:
        y += c.card(x, y, w, t, b, accent=acc, size=size, **k) + gap
    return y - gap


def band(c, x, y, title, accent="ink", status=None, extra=""):
    c.text(x, y + 22, title, 22, accent, bold=True)
    if status:
        px = x + text_width(title, 22, True) + 20
        if isinstance(status, tuple):
            c.pill(px, y + 4, status[0], status[1], 11.5, dash=status[2])
        else:
            c.status(px, y + 4, status, extra)
    return y + 54


def status_strip(c, x0, x1, y, items):
    """items: (label, key, extra). key is a lib STATUS key, or (label, accent, dash) for a pill the library lacks."""
    c.text(x0, y + 15, "Status", 15, "faint", bold=True)
    px0 = x0 + 80
    px = px0
    for lab, key, extra in items:
        lw = text_width(lab, 13.5, True) + 8
        if isinstance(key, tuple):
            plab, acc, dash = key
            pw = text_width(plab, 11.5, True) + 18
        else:
            pw = text_width(STATUS[key][0] + (f" · {extra}" if extra else ""), 11.5, True) + 18
        if px + lw + pw > x1:
            px = px0
            y += 34
        c.text(px, y + 15, lab, 13.5, "ink", bold=True)
        px += lw
        if isinstance(key, tuple):
            px += c.pill(px, y, plab, acc, 11.5, dash=dash) + 26
        else:
            px += c.status(px, y, key, extra) + 26
    return y + 42


def bar(c, x, y, w, parts, h=34, label=None, lw=0):
    """One stacked bar: parts are (name, count, accent), drawn in proportion over width w. A segment wide enough
    carries its count; every count is in the key drawn with `key`. `label` is set to the left in a gutter of lw."""
    total = sum(n for _, n, _ in parts)
    if label:
        c.text(x, y + h / 2 + 5, label, 13.5, "ink")
    bx, bw = x + lw, w - lw
    cx = bx
    for name, n, acc in parts:
        if not n:
            continue
        sw = bw * n / total
        hollow = name == NONE
        c.rect(cx, y, sw, h, acc, rx=0, sw=1.2, fill_token=None if hollow else acc)
        s = str(n)
        if text_width(s, 13.5, True) + 10 < sw:
            c.text(cx + sw / 2, y + h / 2 + 5, s, 13.5, acc if hollow else "bg", anchor="middle", bold=True)
        cx += sw
    return h


def key(c, x, y, parts, title, maxw=None):
    """The key of a bar: every part with its count, zero included."""
    return c.legend(x, y, [("box", acc, f"{name} {n}") for name, n, acc in parts], title=title, maxw=maxw)


def history_rows(rel, text):
    """A record's History table as (tag, the row's bold lead or its first sentence, source, state)."""
    body = text.split("\n## History\n", 1)
    need(len(body) == 2, rel, "has no History section")
    out = []
    for ln in body[1].split("\n"):
        if not ln.startswith("| ") or ln.startswith("| Tag") or ln.startswith("|---"):
            continue
        cells = [x.strip() for x in ln.strip().strip("|").split(" | ")]
        need(len(cells) == 5, rel, f"a History row has {len(cells)} cells: {ln[:60]!r}")
        m = re.match(r"\*\*(.+?)\*\*", cells[2])
        lead = m.group(1) if m else cells[2].split(". ", 1)[0] + "."
        out.append((cells[0], cells[1], lead, cells[3], cells[4]))
    return out


# ------------------------------------------------------------------------------------------------------------------
# The 35 rows entered with pull requests #110, #178, #179 and #180, all merged on 2026.12.16: H12 and H13 both draw
# them, so what is expected of them is recorded once, here. Each entry: first, last, the date its rows give, how many
# documents, and the README's words for it; then its spans, one for each document: first, last, source, the
# identifiers, the kinds, the severities, and the commit the rows are graded at.
_TRL = "derived/topak-technology-readiness-reading-2026.11.27.md"
_TOGAF = "derived/topak-togaf-mapping-2026.11.27.md"
_MEDICARE = "derived/topak-medicare-scenario-norms-hierarchy-observability-2026.12.16.md"
_WORLD = "derived/topak-world-effects-and-pushback-reading-2026.12.16.md"
_HUMAN = "derived/topak-human-coordination-article-reading-2026.12.16.md"
ENTRIES_1216 = [
    {"rows": (1013, 1017), "entered": "2026.12.09", "pr": 110,
     "readme": "**FL-1013 to FL-1017**, entered 2026.12.09, are five of the eight leads of two derived documents of "
               f"2026.11.27: L-1 to L-3 of `{_TRL}`, and L-3 and L-4 of `{_TOGAF}`.",
     "spans": [(1013, 1015, _TRL, ["L-1", "L-2", "L-3"], ["finding", "question", "finding"], ["ungraded"] * 3,
                "7165f0a"),
               (1016, 1017, _TOGAF, ["L-3", "L-4"], ["question", "finding"], ["ungraded"] * 2, "2e07739")]},
    {"rows": (1018, 1033), "entered": "2026.12.16", "pr": 178,
     "readme": f"**FL-1018 to FL-1033**, entered 2026.12.16, are from `{_MEDICARE}`, which reads the OpenAI and "
               "Medicare scenario entry of the same date against the norm records, the ranking of norms and "
               "observability: its findings MD-1 to MD-9 and the seven items of its §6.",
     "spans": [(1018, 1033, _MEDICARE,
                [f"MD-{i}" for i in range(1, 10)] + [f"§6 suggested entry {i}" for i in range(1, 8)],
                ["finding"] * 9 + ["suggested entry"] * 7,
                ["Medium", "Medium", "Medium-High", "Medium", "Medium", "Medium", "Medium-High", "Medium", "Low"]
                + ["ungraded"] * 7, "4effcc3")]},
    {"rows": (1034, 1039), "entered": "2026.12.16", "pr": 179,
     "readme": f"**FL-1034 to FL-1039**, entered 2026.12.16, are WV-1 to WV-6 of `{_WORLD}`: what reading the records, "
               "the command-chain overlay and the norm hierarchy for the world outside the deployment found that no "
               "record says.",
     "spans": [(1034, 1039, _WORLD, [f"WV-{i}" for i in range(1, 7)], ["finding"] * 6, ["ungraded"] * 6, "56c8ce2")]},
    {"rows": (1040, 1047), "entered": "2026.12.16", "pr": 180,
     "readme": f"**FL-1040 to FL-1047**, entered 2026.12.16, are the eight suggested entries of §7 of `{_HUMAN}`, none "
               "made: what one article on coordination among people and among agents would have the corpus state, "
               "measure or weigh.",
     "spans": [(1040, 1047, _HUMAN, [f"§7 suggested entry {i}" for i in range(1, 9)], ["suggested entry"] * 8,
                ["ungraded"] * 8, "2c49ca5")]},
]


def check_entries_1216(rows, who):
    """Compare ENTRIES_1216 with the ledger and findings/README.md at the pin. `who` is the diagram that asks."""
    flat = re.sub(r"\s+", " ", read(README))
    for e in ENTRIES_1216:
        a, b = e["rows"]
        name = f"{fl(a)} to {fl(b)}"
        need(re.sub(r"\s+", " ", e["readme"]) in flat, README,
             f"its paragraph on {name} is not the one {who} quotes: re-read it, and amend ENTRIES_1216")
        need([i for s in e["spans"] for i in range(s[0], s[1] + 1)] == list(range(a, b + 1)), "ENTRIES_1216",
             f"the spans of {name} do not cover it")
        for s in e["spans"]:
            got = [(r["source"], r["source_id"], r["kind"], r["severity"], r["entered"], r["checked_at"][:7], r["state"],
                    r["carrier"], r["proposed"], r["disposition"], r["disposed"], r["ref"], r["same_as"])
                   for r in span(rows, s[0], s[1])]
            want = [(s[2], i, k, v, e["entered"], s[6], "open", "none", "", "", "", "", "")
                    for i, k, v in zip(*s[3:6])]
            need(got == want, LEDGER, f"{fl(s[0])} to {fl(s[1])}: the file gives {got!r} and {who} expects {want!r}. "
                                      "Re-read the rows, and amend ENTRIES_1216")
