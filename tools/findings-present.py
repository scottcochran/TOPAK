#!/usr/bin/env python3
"""Present findings-ledger rows for disposition, and apply the custodian's decisions (ADR-0079, Proposed).

    tools/findings-present.py present SELECTION --at COMMIT --out DIR    render a presentation and a decision sheet
    tools/findings-present.py apply DIR                                  check the filled sheet, then write the ledger
    tools/findings-present.py check                                      every pass agrees with the ledger (PL-3)
    tools/findings-present.py --selftest                                 each refusal and each warning, shown

A **selection** is a text file the assistant or anyone may write (SE-1):

    by: assistant, 2026.11.29
    filter: the rows proposed as applied whose evidence is unchanged
    # a group heading
    > a note on the group, under the selection's maker's name
    FL-0010
    > a note on that row
    FL-0012

`present` reads the ledger with git from COMMIT's objects, never from a checkout (SH-5), and writes into DIR:

    selection.txt      the selection, copied
    presentation.md    every selected row, every cell verbatim, with the checks of §5 and what was left out
    sheet.tsv          one line per selected row, and a group line where DS-4 offers one, for the custodian to fill
    pass.txt           the ledger commit, the presenter's digest, and the selection's and presentation's digests

The custodian fills `sheet.tsv` (DS-2): the `channel` header line, and on each line to decide, `decision`
(applied, declined or carried), `ref`, and optionally `note`. A line left empty decides nothing (DS-3). A line
whose decision cell is `-` belongs to a row with a `same_as`, and is decided by the row it names.

`apply` renders the presentation again and refuses unless it is the same bytes (CK-2), checks every decision
(CK-1 to CK-12), and writes the ledger in the working tree only if nothing refuses. A refusal writes `refused.txt`
in DIR and changes no row (PL-5). On success it appends the result to `pass.txt`. The custodian commits DIR and the
ledger, locally, with their own key (DS-6). The presenter commits nothing.

The presenter decides nothing (P-3). It shows, checks and writes what was decided.
"""
import atexit
import collections
import datetime
import hashlib
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = "findings/ledger.tsv"
PASSES = "findings/passes"
SERIOUS = ("High", "Medium-High")
CITE = re.compile(r"((?:decisions|spec|floor|policies|mechanism|slm|narrative|manifests|tools|diagrams|checkpoints"
                  r"|derived|findings)/[\w./-]*[\w-]|(?<![\w/])README\.md|REVIEWERS_GUIDE_README\.md"
                  r"|ADOPTERS_GUIDE_README\.md):(\d+)(?:-(\d+))?")
SHEET_COLUMNS = ["line", "id", "group", "decision", "ref", "note"]


def load_lint():
    spec = importlib.util.spec_from_file_location("findings_lint", os.path.join(HERE, "findings-lint.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FL = load_lint()


def sha256(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode("utf-8")).hexdigest()


def presenter_digest():
    with open(os.path.abspath(__file__), "rb") as f:
        return sha256(f.read())


class Repo:
    """Reads from git objects only, so the same commit gives the same bytes on any machine (SH-5)."""

    def __init__(self, top):
        self.top = top
        self._show, self._commit, self._contains, self._blame = {}, {}, {}, {}

    def git(self, *args):
        return subprocess.run(["git", "-C", self.top, *args], capture_output=True)

    def resolve(self, rev):
        p = self.git("rev-parse", "--verify", "--quiet", rev + "^{commit}")
        return p.stdout.decode().strip() if p.returncode == 0 else None

    def show(self, commit, path):
        key = (commit, path)
        if key not in self._show:
            p = self.git("show", f"{commit}:{path}")
            self._show[key] = p.stdout.decode("utf-8", "replace") if p.returncode == 0 else None
        return self._show[key]

    def lines(self, commit, path):
        text = self.show(commit, path)
        return None if text is None else text.split("\n")

    def is_commit(self, c):
        if c not in self._commit:
            self._commit[c] = bool(re.match(r"[0-9a-f]{7,40}$", c)) and self.git(
                "cat-file", "-e", c + "^{commit}").returncode == 0
        return self._commit[c]

    def contains(self, ancestor, descendant):
        key = (ancestor, descendant)
        if key not in self._contains:
            self._contains[key] = self.git("merge-base", "--is-ancestor", ancestor, descendant).returncode == 0
        return self._contains[key]

    def blame(self, commit, path, n):
        key = (commit, path, n)
        if key not in self._blame:
            p = self.git("blame", "-l", "-s", "-L", f"{n},{n}", commit, "--", path)
            out = p.stdout.decode().split()
            self._blame[key] = out[0].lstrip("^") if p.returncode == 0 and out else None
        return self._blame[key]

    def subject(self, c):
        p = self.git("log", "-1", "--format=%H|%cd|%s", "--date=format:%Y.%m.%d", c)
        full, date, subj = p.stdout.decode().strip().split("|", 2)
        return full, date, subj

    def latest_checkpoint(self, commit):
        text = self.show(commit, "manifests/index.tsv") or ""
        cut = None
        for line in text.split("\n"):
            cells = line.split("\t")
            if len(cells) > 3 and cells[1] == "checkpoint":
                cut = (cells[0], cells[3])
        return cut


_TREES = {}


def commit_tree(repo, commit):
    """The lint's view of the repository, as it is at `commit` and not in the working tree (SH-5): the files the
    carrier rule reads are taken from the commit's objects into a scratch directory, and commits are asked of the
    repository itself. The lint's own reading of them is used, not restated."""
    key = (repo.top, commit)
    if key not in _TREES:
        scratch = tempfile.mkdtemp(prefix="findings-present-tree-")
        atexit.register(shutil.rmtree, scratch, True)
        paths = [x for x in ("checkpoints", "decisions", "mechanism/GAPS-AND-ASSUMPTIONS.md")
                 if repo.git("cat-file", "-e", f"{commit}:{x}").returncode == 0]
        if paths:
            archive = repo.git("archive", "--format=tar", commit, *paths)
            subprocess.run(["tar", "-x", "-C", scratch], input=archive.stdout, check=True)

        class AtCommit(FL.Tree):
            def is_commit(self, c):
                return repo.is_commit(c)

            def contains(self, a, d):
                return repo.contains(a, d)

        _TREES[key] = AtCommit(scratch)
    return _TREES[key]


def parse_ledger(text):
    rows, bad = FL.parse(text)
    if bad:
        raise SystemExit("findings-present: the ledger does not parse: " + "; ".join(f"{b[1]} {b[2]}" for b in bad[:3]))
    return rows


def parse_selection(text):
    """{by, filter, groups: [(heading, note, [(id, note)])]}, or SystemExit with what is wrong."""
    sel = {"by": "", "filter": "", "groups": []}
    last = None
    for n, raw in enumerate(text.split("\n"), 1):
        line = raw.rstrip()
        if not line:
            continue
        if line.startswith("by:") and not sel["groups"]:
            sel["by"] = line[3:].strip()
        elif line.startswith("filter:") and not sel["groups"]:
            sel["filter"] = line[7:].strip()
        elif line.startswith("# "):
            sel["groups"].append([line[2:].strip(), "", []])
            last = sel["groups"][-1]
        elif line.startswith("> "):
            if last is None:
                raise SystemExit(f"findings-present: selection line {n}: a note with nothing before it")
            if isinstance(last, list):
                last[1] = (last[1] + " " + line[2:].strip()).strip()
            else:
                last["note"] = (last["note"] + " " + line[2:].strip()).strip()
        elif re.match(r"FL-\d{4}$", line):
            if not sel["groups"]:
                raise SystemExit(f"findings-present: selection line {n}: a row before any `# heading`")
            item = {"id": line, "note": ""}
            sel["groups"][-1][2].append(item)
            last = item
        else:
            raise SystemExit(f"findings-present: selection line {n} is not `by:`, `filter:`, `# heading`, "
                             f"`> note` or a row identifier: {line[:60]!r}")
    if not sel["by"] or not sel["filter"]:
        raise SystemExit("findings-present: a selection states `by:` and `filter:` before its first heading (SE-1)")
    ids = [i["id"] for g in sel["groups"] for i in g[2]]
    dup = [i for i, c in collections.Counter(ids).items() if c > 1]
    if dup:
        raise SystemExit(f"findings-present: the selection names {dup[0]} twice")
    return sel


# --------------------------------------------------------------------------------------------- the checks of §5

def cited(cell):
    return [(path.rstrip("."), int(a), int(b or a)) for path, a, b in CITE.findall(cell)]


def lines_unchanged(repo, cell, then, now):
    """(unchanged, changed, comparable): each cited line at `then` that is, or is not, still in its file at `now`."""
    same = moved = 0
    for path, a, b in cited(cell):
        old, new = repo.lines(then, path), repo.lines(now, path)
        if old is None:
            continue
        newset = set(x.strip() for x in new) if new else set()
        for k in range(a, b + 1):
            if k - 1 < len(old) and old[k - 1].strip():
                if old[k - 1].strip() in newset:
                    same += 1
                else:
                    moved += 1
    return same, moved, same + moved


def ck8(repo, row, now):
    """(warns, text): CK-8, for a decision to decline. It warns where what the row is against still reads the same,
    since a finding declined as overtaken whose text is still there was not overtaken (FL-0327). It warns too where
    nothing can be compared: a line that cannot be found does not count as a clean one (ADR-0076 AR-3)."""
    if not repo.is_commit(row["checked_at"]):
        return True, "`checked_at` is not a commit, so nothing can be compared"
    same, moved, n = lines_unchanged(repo, row["against"], row["checked_at"], now)
    if n == 0:
        return True, "`against` cites no line that can be compared; nothing was checked"
    if moved == 0:
        return True, f"what it is against still reads the same: all {n} line(s) unchanged since the grading"
    return False, f"{moved} of the {n} lines it is against have changed since the grading"


def row_checks(repo, row, now, cut):
    """The checks shown for a row, each as (label, text, warns, for). `for` is None for a check of every row whose
    warning takes the row out of a group line (CK-3); "note" for a check of every row that is shown and takes
    nothing out (CK-4, at the custodian's instruction); and otherwise the decision the check is for (CK-8 declined,
    CK-9 carried), which is enforced at apply, for the decision made."""
    out = []
    graded = row["checked_at"]
    if not repo.is_commit(graded):
        out.append(("CK-3", f"`checked_at` {graded[:12]} is not a commit, so no line can be compared", True, None))
    else:
        # Evidence that says its lines are the ones under `against` is read there (the review's findings say so).
        pointer = row["evidence"].startswith("the lines under against")
        cell, where = (row["against"], "under `against`, as the evidence says,") if pointer else (row["evidence"], "")
        where = (" " + where) if where else ""
        same, moved, n = lines_unchanged(repo, cell, graded, now)
        if n == 0:
            out.append(("CK-3", f"the evidence cites no line{where} that can be compared; nothing was checked",
                        True, None))
        elif moved:
            out.append(("CK-3", f"{moved} of the {n} lines the evidence cites{where} have changed since {graded[:12]}",
                        True, None))
        else:
            out.append(("CK-3", f"every line the evidence cites{where} ({n}) is unchanged at {now[:12]}", False, None))
    if cut is None:
        out.append(("CK-4", "no checkpoint in manifests/index.tsv to compare with", True, "note"))
    elif repo.is_commit(graded) and repo.contains(cut[1], graded):
        out.append(("CK-4", f"graded at or after {cut[0]} ({cut[1]})", False, "note"))
    else:
        out.append(("CK-4", f"graded behind {cut[0]} ({cut[1]}): the grading is older than the latest checkpoint",
                    True, "note"))
    warns, text = ck8(repo, row, now)
    out.append(("CK-8", text, warns, "declined"))
    if row["carrier"].strip() and row["carrier"].strip() != "none":
        faults = FL.carrier_faults(row["carrier"], commit_tree(repo, now))
        out.append(("CK-9", "the carrier is there and open" if not faults else "; ".join(faults), bool(faults),
                    "carried"))
    else:
        out.append(("CK-9", "the carrier is `none`, so the row cannot be carried as it stands", True, "carried"))
    return out


def ties(rows, row):
    """The rows the ledger ties to this one: its `same_as`, the rows that name it in theirs, the rows its note names."""
    out = set()
    if row["same_as"]:
        out.add(row["same_as"])
    out |= {r["id"] for r in rows if r["same_as"] == row["id"]}
    out |= set(re.findall(r"FL-\d{4}", row["note"]))
    out.discard(row["id"])
    return sorted(out)


# ------------------------------------------------------------------------------------------------ presenting

def effective(rows):
    return FL.effective(rows)


def render(repo, commit, selection_text, selection_name):
    """The presentation's bytes and the sheet's, from the ledger at `commit` and the selection. Deterministic."""
    text = repo.show(commit, LEDGER)
    if text is None:
        raise SystemExit(f"findings-present: no {LEDGER} at {commit[:12]}")
    rows = parse_ledger(text)
    by_id = {r["id"]: r for r in rows}
    sel = parse_selection(selection_text)
    chosen = [i["id"] for g in sel["groups"] for i in g[2]]
    for i in chosen:
        if i not in by_id:
            raise SystemExit(f"findings-present: the selection names {i}, which is not a row at {commit[:12]}")
    cut = repo.latest_checkpoint(commit)
    eff = effective(rows)
    out = []
    w = out.append
    w("# Findings ledger: a presentation for disposition")
    w("")
    w("Rendered by `tools/findings-present.py` (ADR-0079, Proposed). Every cell below is the ledger's, read from git"
      " at")
    w("the commit named. Nothing in this file was written by the selection's maker except what is marked as theirs.")
    w("")
    w(f"- **Ledger:** `{LEDGER}` at `{commit}` ({sha256(text)[:16]})")
    w(f"- **Presenter:** `tools/findings-present.py`, sha256 `{presenter_digest()}`")
    w(f"- **Selection:** `{selection_name}`, sha256 `{sha256(selection_text)}`")
    w(f"- **Latest checkpoint:** " + (f"{cut[0]} at `{cut[1]}`" if cut else "none in `manifests/index.tsv`"))
    w("")
    w("## The selection, in its maker's words")
    w("")
    w(f"- **By:** {sel['by']}")
    w(f"- **Filter:** {sel['filter']}")
    w(f"- **Rows selected:** {len(chosen)}, in {len(sel['groups'])} group(s)")
    w("")
    w("## What the selection leaves out (SE-4)")
    w("")
    shown_under = {r["id"] for r in rows if r["same_as"] in chosen}
    left = [r for r in rows if r["id"] not in chosen and r["id"] not in shown_under and not eff[r["id"]]]
    tally = collections.Counter(r["severity"] for r in left)
    w(f"- **Rows with no disposition that are not selected, nor shown under a selected row: {len(left)}.** "
      "By severity: "
      + " · ".join(f"{s} {tally[s]}" for s in FL.SEVERITIES) + ".")
    serious = [r["id"] for r in left if r["severity"] in SERIOUS]
    w(f"- **High or Medium-High among them: {len(serious)}.**" + (" " + ", ".join(serious) + "." if serious else ""))
    untied = sorted({t for i in chosen for t in ties(rows, by_id[i]) if t not in chosen})
    w(f"- **Rows tied to a selected row that are not selected: {len(untied)}.**"
      + (" " + ", ".join(untied) + "." if untied else ""))
    w("")
    sheet = []
    line_no = 0
    for gi, (heading, gnote, items) in enumerate(sel["groups"], 1):
        ids = [i["id"] for i in items]
        checks = {i: row_checks(repo, by_id[i], commit, cut) for i in ids}
        why = []
        warned = [i for i in ids if any(c[2] and c[3] is None for c in checks[i])]
        sev = [i for i in ids if by_id[i]["severity"] in SERIOUS]
        if warned:
            more = ", …" if len(warned) > 6 else ""
            why.append(f"{len(warned)} row(s) with a warning ({', '.join(warned[:6])}{more})")
        if sev:
            why.append(f"{len(sev)} row(s) graded High or Medium-High ({', '.join(sev)})")
        decided = [i for i in ids if eff[i] or by_id[i]["same_as"]]
        if decided:
            why.append(f"{len(decided)} row(s) already dispositioned or with a `same_as`")
        offered = not why
        w(f"## Group {gi}: {heading}")
        w("")
        w(f"*The heading is the selection maker's ({sel['by']}).*")
        if gnote:
            w("")
            w(f"> **Note by {sel['by']}:** {gnote}")
        w("")
        w(f"**Group line (DS-4):** " + ("offered. No row has a CK-3 warning, and none is High or Medium-High. A "
                                        "stale grading (CK-4) is shown and does not take a row out. A warning for "
                                        "the decision made takes a row out at apply."
                                        if offered else "not offered: " + "; ".join(why) + "."))
        w("")
        if offered:
            line_no += 1
            sheet.append([str(line_no), f"group:{gi}", str(gi), "", "", ""])
        for item in items:
            r = by_id[item["id"]]
            listed = [r] + [by_id[x] for x in sorted(by_id) if by_id[x]["same_as"] == r["id"] and x not in chosen]
            for k, row in enumerate(listed):
                w(f"### {row['id']}" + ("" if k == 0 else f" (its `same_as` names {r['id']}; shown, not selected)"))
                w("")
                if k == 0 and item["note"]:
                    w(f"> **Note by {sel['by']}:** {item['note']}")
                    w("")
                w("```text")
                for c in FL.COLUMNS:
                    w(f"{c}: {row[c]}")
                w("```")
                w("")
                for label, msg, warns, for_ in row_checks(repo, row, commit, cut):
                    flag = ("**stale.** " if for_ == "note" else "**warning.** ") if warns else ""
                    w(f"- {label}" + (f" (if {for_})" if for_ not in (None, "note") else "") + ": " + flag
                      + msg)
                tied = ties(rows, row)
                if tied:
                    w("- Tied rows: " + "; ".join(
                        f"{t} ({by_id[t]['state']}, {eff.get(t) or 'not dispositioned'}"
                        + (", selected" if t in chosen else ", not selected") + ")" for t in tied if t in by_id))
                w("")
                line_no += 1
                no_cell = bool(row["same_as"]) or bool(eff[row["id"]] and k > 0)
                sheet.append([str(line_no), row["id"], str(gi), "-" if row["same_as"] else "", "", ""])
    presentation = "\n".join(out).rstrip("\n") + "\n"
    digest = sha256(presentation)
    sheet_text = ("# presentation: " + digest + "\n"
                  "# channel: \n"
                  "# Fill `channel` (how and by whom this sheet was filled), then decision, ref and note on each line\n"
                  "# to decide. decision is applied, declined or carried; empty decides nothing;\n"
                  "# `-` is a same_as row.\n"
                  + "\t".join(SHEET_COLUMNS) + "\n" + "".join("\t".join(r) + "\n" for r in sheet))
    return presentation, sheet_text, digest


def cmd_present(top, selection, at, outdir):
    repo = Repo(top)
    commit = repo.resolve(at)
    if not commit:
        raise SystemExit(f"findings-present: {at} is not a commit")
    with open(selection, encoding="utf-8") as f:
        sel_text = f.read()
    presentation, sheet, digest = render(repo, commit, sel_text, "selection.txt")
    if os.path.exists(outdir) and os.listdir(outdir):
        raise SystemExit(f"findings-present: {outdir} is not empty; a pass directory is never reused (PL-4)")
    os.makedirs(outdir, exist_ok=True)
    for name, data in (("selection.txt", sel_text), ("presentation.md", presentation), ("sheet.tsv", sheet),
                       ("pass.txt", f"ledger_commit: {commit}\npresenter_sha256: {presenter_digest()}\n"
                                    f"selection_sha256: {sha256(sel_text)}\npresentation_sha256: {digest}\n")):
        with open(os.path.join(outdir, name), "w", encoding="utf-8") as f:
            f.write(data)
    print(f"findings-present: {outdir}: presentation {digest[:16]}, sheet with "
          f"{sheet.count(chr(10)) - 5} line(s). Fill sheet.tsv, then run `apply {outdir}`.")
    return 0


# ------------------------------------------------------------------------------------------------- applying

def read_kv(path):
    out = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if ":" in line:
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip()
    return out


def read_sheet(path):
    head, rows = {}, []
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    body = []
    for line in lines:
        if line.startswith("# ") and ":" in line and not body:
            k, v = line[2:].split(":", 1)
            if k.strip() in ("presentation", "channel"):
                head[k.strip()] = v.strip()
        elif line.startswith("#") or not line.strip():
            continue
        else:
            body.append(line)
    if not body or body[0].split("\t") != SHEET_COLUMNS:
        raise SystemExit(f"findings-present: {path}: the header is not {SHEET_COLUMNS}")
    for line in body[1:]:
        cells = line.split("\t")
        cells += [""] * (len(SHEET_COLUMNS) - len(cells))
        rows.append(dict(zip(SHEET_COLUMNS, [c.strip() for c in cells[:len(SHEET_COLUMNS)]])))
    return head, rows


def decide(top, outdir, today=None, write=True):
    """Every refusal and warning for a filled sheet, and the ledger text it would write. Writes nothing itself."""
    repo = Repo(top)
    meta = read_kv(os.path.join(outdir, "pass.txt"))
    commit = meta.get("ledger_commit", "")
    refusals, warnings = [], []
    with open(os.path.join(outdir, "selection.txt"), encoding="utf-8") as f:
        sel_text = f.read()
    with open(os.path.join(outdir, "presentation.md"), encoding="utf-8") as f:
        kept = f.read()
    head, lines = read_sheet(os.path.join(outdir, "sheet.tsv"))
    # CK-2: what was shown is what is decided on
    again, _, digest = render(repo, commit, sel_text, "selection.txt")
    if again != kept:
        refusals.append(("CK-2", "-", "the kept presentation is not what the presenter renders from its commit and "
                                      "selection now; present again"))
    if not (head.get("presentation") == digest == meta.get("presentation_sha256") == sha256(kept)):
        refusals.append(("CK-2", "-", "the sheet's presentation digest is not the presentation's; present again"))
    if not head.get("channel"):
        refusals.append(("sheet", "-", "the sheet's `channel` line is empty: say how and by whom it was filled (DS-5)"))
    then_rows = {r["id"]: r for r in parse_ledger(repo.show(commit, LEDGER) or "")}
    with open(os.path.join(top, LEDGER), encoding="utf-8") as f:
        now_text = f.read()
    now_rows = parse_ledger(now_text)
    by_id = {r["id"]: r for r in now_rows}
    sel = parse_selection(sel_text)
    chosen = {i["id"]: gi for gi, g in enumerate(sel["groups"], 1) for i in g[2]}
    group_lines = {l["id"][6:]: l for l in lines if l["id"].startswith("group:")}
    row_lines = {l["id"]: l for l in lines if not l["id"].startswith("group:")}
    cut = repo.latest_checkpoint(commit)
    for l in lines:
        if l["decision"] not in ("", "-", "applied", "declined", "carried"):
            refusals.append(("sheet", l["id"], f"the decision {l['decision']!r} is not applied, declined or carried"))
    for i, l in row_lines.items():
        if i not in then_rows:
            refusals.append(("sheet", i, "the sheet names a row the presentation did not show"))
            continue
        if then_rows[i]["same_as"] and l["decision"] not in ("", "-"):
            refusals.append(("sheet", i, f"has a `same_as`; it is decided by {then_rows[i]['same_as']}, not here"))
        if not then_rows[i]["same_as"] and l["decision"] == "-":
            refusals.append(("sheet", i, "`-` is for a row with a `same_as`"))
    # which decision each row gets
    plan = {}
    for i, l in row_lines.items():
        if i in then_rows and l["decision"] in ("applied", "declined", "carried"):
            plan[i] = (l["decision"], l["ref"], l["note"], "own line")
    for gi, l in group_lines.items():
        if l["decision"] not in ("applied", "declined", "carried"):
            continue
        for i, g in chosen.items():
            if str(g) == gi and i not in plan and not then_rows[i]["same_as"]:
                plan[i] = (l["decision"], l["ref"], l["note"], f"group line {gi}")
    # CK-2 for the rows decided: their cells are the ones shown
    for i in plan:
        if by_id.get(i) != then_rows.get(i):
            refusals.append(("CK-2", i, "the row has changed since the presentation; present again"))
    eff_now = FL.effective(now_rows)
    name = os.path.basename(os.path.normpath(outdir))
    today = today or datetime.date.today().strftime("%Y.%m.%d")
    new = [dict(r) for r in now_rows]
    nix = {r["id"]: r for r in new}
    for i, (d, ref, note, how) in sorted(plan.items()):
        r = nix[i]
        group = how.startswith("group")
        # CK-5: applied needs a state that says the change is there; the presenter does not regrade
        if d == "applied" and r["state"] not in ("appears addressed", "superseded"):
            refusals.append(("CK-5", i, f"applied, and the state is {r['state']!r}: regrade the row first"))
        # CK-7: a reason, in form
        if d == "declined" and (len(ref.split()) < 5 or not ref.rstrip().endswith(".")):
            refusals.append(("CK-7", i, "declined, and `ref` is not a sentence of five words or more ending in a "
                                        "full stop (this checks form only)"))
        # CK-6: the commit applied names, against the lines its evidence cites. Evidence that says its lines are the
        # ones under `against` is read there, as CK-3 reads it. Where no line can be traced, the warning says that
        # nothing was compared, and not that the commit is wrong; it still warns, since a line that cannot be found
        # does not count as a clean one (ADR-0076 AR-3).
        if d == "applied":
            commits = [c for c in FL.HEX.findall(ref) if repo.is_commit(c)]
            pointer = r["evidence"].startswith("the lines under against")
            wrote, traced = set(), 0
            if repo.is_commit(r["checked_at"]):
                for path, a, b in cited(r["against"] if pointer else r["evidence"]):
                    for k in range(a, b + 1):
                        c = repo.blame(r["checked_at"], path, k)
                        if c:
                            wrote.add(c)
                            traced += 1
            for c in commits:
                full, date, subj = repo.subject(c)
                if full in wrote:
                    continue
                if traced == 0:
                    why = (f"the evidence cites no line that could be traced to a commit, so nothing was compared "
                           f"for {full[:10]} ({date}, {subj[:50]})")
                else:
                    why = (f"{full[:10]} ({date}, {subj[:50]}) wrote none of the {traced} line(s) its evidence "
                           f"cites")
                warnings.append(("CK-6", i, why))
                if group:
                    refusals.append(("DS-4", i, "a warning (CK-6) takes the row out of its group line; decide "
                                                "it on its own line"))
        # CK-8, for declined: what it is against still reads the same
        if d == "declined":
            warns, text = ck8(repo, r, commit)
            if warns:
                warnings.append(("CK-8", i, text))
                if group:
                    refusals.append(("DS-4", i, "a warning (CK-8) takes the row out of its group line; decide it on "
                                                "its own line"))
        # CK-10: a tied row with another disposition
        for t in ties(now_rows, r):
            other = (plan.get(t) or (eff_now.get(t),))[0] or ""
            if t in nix and other and other != d:
                warnings.append(("CK-10", i, f"tied to {t}, whose disposition is {other}"))
                if group:
                    refusals.append(("DS-4", i, "a warning (CK-10) takes the row out of its group line; decide it on "
                                                "its own line"))
        # CK-11: a changed disposition keeps the old one
        old = r["disposition"]
        if old and old != d:
            r["note"] = (r["note"] + "; " if r["note"] else "") + f"was {old}: {r['ref']}"
        r["disposition"], r["ref"] = d, ref
        r["disposed"] = f"{today}, pass {name}, {head.get('channel', '')}"
        if note:
            r["note"] = (r["note"] + "; " if r["note"] else "") + f"pass {name}: {note}"
    text = "\n".join(["\t".join(FL.COLUMNS)] + ["\t".join(r[c] for c in FL.COLUMNS) for r in new]) + "\n"
    # CK-1 and CK-12: the lint, called and not restated, on every row and on the whole ledger, against the base
    _, fails = FL.lint(text, now_text, FL.Tree(top))
    for rule, where, msg in fails:
        refusals.append(("CK-1" if where in plan else "CK-12", where, f"{rule}: {msg}"))
    return refusals, warnings, plan, text


def cmd_apply(top, outdir):
    for f in ("pass.txt", "selection.txt", "presentation.md", "sheet.tsv"):
        if not os.path.exists(os.path.join(outdir, f)):
            raise SystemExit(f"findings-present: {outdir} has no {f}")
    done = "result:" in open(os.path.join(outdir, "pass.txt"), encoding="utf-8").read()
    if os.path.exists(os.path.join(outdir, "refused.txt")) or done:
        raise SystemExit(f"findings-present: {outdir} was already applied or refused; a pass is made once (PL-4)")
    refusals, warnings, plan, text = decide(top, outdir)
    for rule, where, msg in warnings:
        print(f"  warn {rule} {where}: {msg}")
    if refusals:
        with open(os.path.join(outdir, "refused.txt"), "w", encoding="utf-8") as f:
            f.write("refused: no row was written (ADR-0079 PL-5)\n")
            for rule, where, msg in refusals:
                f.write(f"{rule}\t{where}\t{msg}\n")
        for rule, where, msg in refusals:
            print(f"  REFUSED {rule} {where}: {msg}")
        with open(os.path.join(outdir, "pass.txt"), "a", encoding="utf-8") as f:
            f.write(f"result: refused, {len(refusals)} refusal(s), no row written\n")
        print(f"findings-present: refused; {len(refusals)} refusal(s) in {outdir}/refused.txt, and no row written. "
              f"Correct the sheet in a new pass.")
        return 1
    with open(os.path.join(top, LEDGER), "w", encoding="utf-8") as f:
        f.write(text)
    tally = collections.Counter(d for d, *_ in plan.values())
    with open(os.path.join(outdir, "pass.txt"), "a", encoding="utf-8") as f:
        f.write("result: applied, " + ", ".join(f"{tally[d]} {d}" for d in FL.DISPOSITIONS) + "\n")
    print(f"findings-present: applied {len(plan)} decision(s) to {LEDGER}: "
          + ", ".join(f"{tally[d]} {d}" for d in FL.DISPOSITIONS)
          + f". The custodian commits {outdir} and the ledger, locally (DS-6).")
    return 0


# --------------------------------------------------------------------------------------------- PL-3, in checks

def cmd_check(top):
    with open(os.path.join(top, LEDGER), encoding="utf-8") as f:
        rows = parse_ledger(f.read())
    by_id = {r["id"]: r for r in rows}
    bad = []
    root = os.path.join(top, PASSES)
    passes = sorted(os.listdir(root)) if os.path.isdir(root) else []
    known = {}
    for name in passes:
        d = os.path.join(top, PASSES, name)
        if not os.path.isdir(d):
            continue
        meta = read_kv(os.path.join(d, "pass.txt")) if os.path.exists(os.path.join(d, "pass.txt")) else {}
        result = meta.get("result", "")
        kept = os.path.join(d, "presentation.md")
        if os.path.exists(kept) and sha256(open(kept, "rb").read()) != meta.get("presentation_sha256"):
            bad.append(f"{name}: presentation.md is not the digest pass.txt gives")
        known[name] = result
        if not result.startswith("applied"):
            continue
        head, lines = read_sheet(os.path.join(d, "sheet.tsv"))
        sel = parse_selection(open(os.path.join(d, "selection.txt"), encoding="utf-8").read())
        chosen = {i["id"]: str(gi) for gi, g in enumerate(sel["groups"], 1) for i in g[2]}
        groups = {l["id"][6:]: l["decision"] for l in lines if l["id"].startswith("group:")}
        for l in lines:
            if l["id"].startswith("group:"):
                continue
            d_ = l["decision"] if l["decision"] in FL.DISPOSITIONS else (
                groups.get(chosen.get(l["id"], ""), "") if l["decision"] == "" else "")
            if d_ not in FL.DISPOSITIONS:
                continue
            r = by_id.get(l["id"])
            if r is None:
                bad.append(f"{name}: decided {l['id']}, which is not a row")
            elif f"pass {name}," in r["disposed"]:
                if r["disposition"] != d_:
                    bad.append(f"{name}: {l['id']} is {r['disposition']!r} and the sheet decided {d_!r}")
            elif f"was {d_}" not in r["note"]:
                bad.append(f"{name}: {l['id']} was decided {d_} and the row neither names the pass nor says it was")
    for r in rows:
        m = re.search(r"\bpass ([^,]+),", r["disposed"])
        if m and m.group(1) not in known:
            bad.append(f"{r['id']}: names pass {m.group(1)}, which is not in {PASSES}")
        elif m and not known[m.group(1)].startswith("applied"):
            bad.append(f"{r['id']}: names pass {m.group(1)}, which was refused")
    for line in bad:
        print("  FAIL " + line)
    print(f"findings-present check: {len(passes)} pass(es), {len(bad)} failure(s)")
    return 1 if bad else 0


# --------------------------------------------------------------------------------------------------- selftest

def selftest():
    tmp = tempfile.mkdtemp(prefix="findings-present-")
    top = os.path.join(tmp, "repo")
    os.makedirs(top)

    def git(*args):
        p = subprocess.run(["git", "-C", top, "-c", "user.name=selftest", "-c", "user.email=selftest@invalid",
                            "-c", "commit.gpgsign=false", *args], capture_output=True, text=True)
        if p.returncode:
            raise SystemExit("selftest: git " + " ".join(args) + ": " + p.stderr)
        return p.stdout.strip()

    def put(path, text):
        full = os.path.join(top, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def commit(msg):
        git("add", "-A")
        git("commit", "-q", "-m", msg)
        return git("rev-parse", "HEAD")

    git("init", "-q")
    put("README.md", "a file no row cites\n")
    cpre = commit("first")
    put("decisions/ADR-0001.md", "# ADR-0001\n\n## Open obligations\n\n- something owed\n")
    put("derived/a.md", "line one\nline two\nline three\n")
    put("narrative/b.md", "alpha\nbeta\ngamma\n")
    c0 = commit("sources")
    blank = dict.fromkeys(FL.COLUMNS, "")

    def row(n, **kw):
        r = dict(blank, id=f"FL-{n:04d}", entered="2026.11.29", source="derived/a.md", source_id=f"X-{n}",
                 kind="finding", severity="Low", statement=f"statement {n}", against="narrative/b.md:2",
                 state="open", checked_at=c0, evidence="derived/a.md:1", carrier="none")
        r.update(kw)
        return r

    def ledger(rows):
        return "\n".join(["\t".join(FL.COLUMNS)] + ["\t".join(r[c] for c in FL.COLUMNS) for r in rows]) + "\n"

    base_rows = [row(1, state="appears addressed"),
                 row(2),
                 row(3, carrier="ADR-0001 open obligations"),
                 row(4, severity="High"),
                 row(5, same_as="FL-0002"),
                 row(6, evidence="no line cited"),
                 row(7, note="see FL-0001")]
    put(LEDGER, ledger(base_rows))
    put("manifests/index.tsv", f"name\tkind\tcut\tcommit\nSHA256SUMS-G1\tcheckpoint\t2026.11.29\t{c0}\n")
    c1 = commit("ledger")
    repo_cwd = top
    ok = True
    results = []

    def fresh(sel_body, name):
        sel = os.path.join(tmp, name + ".txt")
        with open(sel, "w", encoding="utf-8") as f:
            f.write("by: selftest\nfilter: a fixture\n" + sel_body)
        out = os.path.join(top, PASSES, name)
        quiet(cmd_present, top, sel, c1, out)
        return out

    def quiet(fn, *a):
        stdout = sys.stdout
        sys.stdout = open(os.devnull, "w")
        try:
            return fn(*a)
        finally:
            sys.stdout.close()
            sys.stdout = stdout

    def fill(out, decisions, channel="the selftest, in an editor", digest=None):
        path = os.path.join(out, "sheet.tsv")
        text = open(path, encoding="utf-8").read()
        text = text.replace("# channel: \n", f"# channel: {channel}\n")
        if digest is not None:
            text = re.sub(r"# presentation: \w+", f"# presentation: {digest}", text)
        lines = text.split("\n")
        for k, line in enumerate(lines):
            cells = line.split("\t")
            if len(cells) == 6 and cells[1] in decisions:
                d, ref, note = decisions[cells[1]]
                cells[3:6] = [d, ref, note]
                lines[k] = "\t".join(cells)
        open(path, "w", encoding="utf-8").write("\n".join(lines))

    def expect(what, out, rule=None, warn=None, applies=None):
        nonlocal ok
        refusals, warnings, plan, text = decide(top, out, today="2026.11.29")
        got = sorted({r[0] for r in refusals})
        good = (rule in got) if rule else (not refusals)
        if warn:
            good &= warn in {w[0] for w in warnings}
        if applies is not None:
            good &= sorted(plan) == sorted(applies)
        ok &= good
        shown = next((f"{r[1]}: {r[2]}" for r in refusals if r[0] == rule), "") if rule else (
            next((f"{w[1]}: {w[2]}" for w in warnings if w[0] == warn), "") if warn else f"{len(plan)} decided")
        mark = "ok      " if good else "NOT OK  "
        results.append(f"{mark}  {(rule or warn or 'passes'):5}  {what}  ->  {shown[:110]}")

    # rendering is deterministic, and leaves out what it leaves out
    sel_a = "# applied candidates\nFL-0001\n# the rest\nFL-0002\nFL-0003\n"
    a = fresh(sel_a, "p-a")
    p1 = open(os.path.join(a, "presentation.md"), encoding="utf-8").read()
    p2, _, _ = render(Repo(top), c1, open(os.path.join(a, "selection.txt")).read(), "selection.txt")
    os.rename(os.path.join(top, "decisions/ADR-0001.md"), os.path.join(tmp, "moved.md"))
    _TREES.clear()
    p3, _, _ = render(Repo(top), c1, open(os.path.join(a, "selection.txt")).read(), "selection.txt")
    os.rename(os.path.join(tmp, "moved.md"), os.path.join(top, "decisions/ADR-0001.md"))
    same = p1 == p2 == p3
    left = "nor shown under a selected row: 3.**" in p1 and "High or Medium-High among them: 1.** FL-0004" in p1
    tied_shown = "### FL-0005 (its `same_as` names FL-0002" in p1
    ok &= same and left and tied_shown
    results.append(f"{'ok      ' if same else 'NOT OK  '}  SH-5   two renderings are the same bytes, and a third with "
                   f"the working tree changed")
    results.append(f"{'ok      ' if left else 'NOT OK  '}  SE-4   rows left out are counted, and the serious one named")
    results.append(f"{'ok      ' if tied_shown else 'NOT OK  '}  DS-1   a same_as row is shown under the row it names")
    # refusals
    fill(a, {"FL-0001": ("applied", f"commit {c0}", "")})
    expect("a decision with every check passed", a, applies=["FL-0001"])
    b = fresh(sel_a, "p-b"); fill(b, {"FL-0002": ("applied", f"commit {c0}", "")})
    expect("applied on an open row", b, rule="CK-5")
    c = fresh(sel_a, "p-c"); fill(c, {"FL-0002": ("declined", "no", "")})
    expect("declined with a reason that is not a sentence", c, rule="CK-7")
    d = fresh(sel_a, "p-d"); fill(d, {"FL-0002": ("carried", "debt", "")})
    expect("carried with the carrier none, from the lint", d, rule="CK-1")
    e2 = fresh(sel_a, "p-e2"); fill(e2, {"FL-0003": ("carried", "the debt ADR-0001 names.", "")})
    os.rename(os.path.join(top, "decisions/ADR-0001.md"), os.path.join(tmp, "ADR-0001.md"))
    expect("carried by a record that is no longer there, from the lint (L-9)", e2, rule="CK-1")
    os.rename(os.path.join(tmp, "ADR-0001.md"), os.path.join(top, "decisions/ADR-0001.md"))
    e = fresh(sel_a, "p-e"); fill(e, {"FL-0001": ("applied", "", "")})
    expect("applied with no ref, from the lint", e, rule="CK-1")
    f = fresh(sel_a, "p-f"); fill(f, {"FL-0002": ("declined", "Not true of the tree at all.", "")},
                                   digest="0" * 64)
    expect("a sheet bound to another presentation", f, rule="CK-2")
    g = fresh(sel_a, "p-g")
    with open(os.path.join(g, "presentation.md"), "a", encoding="utf-8") as fh:
        fh.write("an added line\n")
    fill(g, {"FL-0002": ("declined", "Not true of the tree at all.", "")})
    expect("a kept presentation that was edited", g, rule="CK-2")
    h = fresh(sel_a, "p-h"); fill(h, {"FL-0002": ("declined", "Not true of the tree at all.", "")}, channel="")
    expect("a sheet with no channel", h, rule="sheet")
    i_ = fresh(sel_a, "p-i"); fill(i_, {"FL-0005": ("declined", "Not true of the tree at all.", "")})
    expect("a decision on a same_as row", i_, rule="sheet")
    j = fresh(sel_a, "p-j"); fill(j, {"FL-0002": ("wontfix", "", "")})
    expect("a decision that is not one of the three", j, rule="sheet")
    # the ledger moved after the presentation
    k = fresh(sel_a, "p-k"); fill(k, {"FL-0002": ("declined", "Not true of the tree at all.", "")})
    moved = [dict(r) for r in base_rows]; moved[1]["statement"] = "changed after the presentation"
    put(LEDGER, ledger(moved))
    expect("a row that changed after it was shown", k, rule="CK-2")
    put(LEDGER, ledger(base_rows))
    # CK-12: the whole ledger fails the lint, though the decided rows pass
    l_ = fresh(sel_a, "p-l"); fill(l_, {"FL-0002": ("declined", "Not true of the tree at all.", "")})
    broken = [dict(r) for r in base_rows]; broken[3]["kind"] = "bug"
    put(LEDGER, ledger(broken))
    expect("the ledger as a whole fails the lint", l_, rule="CK-12")
    put(LEDGER, ledger(base_rows))
    # warnings
    put("narrative/b.md", "alpha\nBETA, rewritten\ngamma\n")
    c2 = commit("against moves")
    m = os.path.join(tmp, "m.txt")
    with open(m, "w", encoding="utf-8") as fh:
        fh.write("by: selftest\nfilter: a fixture\n# one\nFL-0002\n")
    out_m = os.path.join(top, PASSES, "p-m")
    quiet(cmd_present, top, m, c2, out_m)
    fill(out_m, {"FL-0002": ("declined", "Not true of the tree at all.", "")})
    expect("declined while what it is against has changed", out_m, applies=["FL-0002"])
    nowarn = not any(w[0] == "CK-8" for w in decide(top, out_m, today="2026.11.29")[1])
    pm = open(os.path.join(out_m, "presentation.md"), encoding="utf-8").read()
    ck3 = "CK-3: **warning.**" not in pm and "CK-8 (if declined): 1 of the 1 lines" in pm and nowarn
    ck3b = "FL-0006" not in pm
    n_ = fresh("# one\nFL-0006\n", "p-n")
    pn = open(os.path.join(n_, "presentation.md"), encoding="utf-8").read()
    nothing = "CK-3: **warning.** the evidence cites no line" in pn
    ok &= ck3 and nothing
    results.append(f"{'ok      ' if ck3 else 'NOT OK  '}  CK-8   a changed `against` line is shown for declined, and "
                   f"does not warn")
    s_ = fresh("# one\nFL-0002\n", "p-s"); fill(s_, {"FL-0002": ("declined", "Not true of the tree at all.", "")})
    expect("declined while what it is against still reads the same", s_, warn="CK-8")
    results.append(f"{'ok      ' if nothing else 'NOT OK  '}  CK-3   evidence with nothing to compare is a warning, "
                   f"not "
                   f"a pass")
    t_ = fresh("# tied\nFL-0001\nFL-0007\n", "p-t")
    fill(t_, {"FL-0001": ("applied", f"commit {c0}", ""), "FL-0007": ("declined", "Not true of the tree at all.", "")})
    expect("two tied rows decided two ways", t_, warn="CK-10")
    u = fresh("# one\nFL-0006\n", "p-u")
    fill(u, {"FL-0006": ("applied", f"commit {c0}", "")})
    nothing_compared = any(w_[0] == "CK-6" and "nothing was compared" in w_[2]
                           for w_ in decide(top, u, today="2026.11.29")[1])
    ok &= nothing_compared
    results.append(f"{'ok      ' if nothing_compared else 'NOT OK  '}  CK-6   evidence that cites no line: the "
                   f"warning says nothing was compared")
    shutil.rmtree(u)
    o = fresh("# one\nFL-0001\n", "p-o"); fill(o, {"FL-0001": ("applied", f"commit {cpre}", "")})
    expect("applied by a commit that wrote none of the cited lines", o, warn="CK-6")
    # group lines
    q = fresh("# low and plain\nFL-0002\nFL-0003\n", "p-q")
    sheet_q = open(os.path.join(q, "sheet.tsv"), encoding="utf-8").read()
    offered = "group:1" in sheet_q
    ok &= offered
    stale = row_checks(Repo(top), base_rows[1], c1, ("SHA256SUMS-G9", c1))
    st4 = [c for c in stale if c[0] == "CK-4"][0]
    st_ok = st4[2] and st4[3] == "note"
    ok &= st_ok
    results.append(f"{'ok      ' if st_ok else 'NOT OK  '}  CK-4   a stale grading is shown and takes no row out of a "
                   f"group line")
    pointed = row_checks(Repo(top), dict(base_rows[1], evidence="the lines under against; the verifier's verdict"),
                         c1, None)
    pt_ok = [c for c in pointed if c[0] == "CK-3"][0][2] is False
    ok &= pt_ok
    results.append(f"{'ok      ' if pt_ok else 'NOT OK  '}  CK-3   evidence that points at `against` is read there")
    fill(q, {"group:1": ("declined", "Not true of the tree at all.", ""),
             "FL-0003": ("carried", "the debt ADR-0001 names.", "")})
    expect("a group line to decline a row whose `against` still reads the same", q, rule="DS-4")
    qq = os.path.join(top, PASSES, "p-qq")
    with open(os.path.join(tmp, "qq.txt"), "w", encoding="utf-8") as fh:
        fh.write("by: selftest\nfilter: a fixture\n# low and plain\nFL-0002\nFL-0003\n")
    quiet(cmd_present, top, os.path.join(tmp, "qq.txt"), c2, qq)
    fill(qq, {"group:1": ("declined", "Not true of the tree at all.", ""),
              "FL-0003": ("carried", "the debt ADR-0001 names.", "")})
    expect("a group line decides its rows, and a filled row line takes its row out", qq,
           applies=["FL-0002", "FL-0003"])
    _, _, plan_q, _ = decide(top, qq, today="2026.11.29")
    split = plan_q.get("FL-0002", ("",))[0] == "declined" and plan_q.get("FL-0003", ("",))[0] == "carried"
    ok &= split
    results.append(f"{'ok      ' if split else 'NOT OK  '}  DS-4   the group's decision went to FL-0002 and the row's "
                   f"own line to FL-0003")
    r_ = fresh("# with a serious row\nFL-0002\nFL-0004\n", "p-r")
    not_offered = "group:1" not in open(os.path.join(r_, "sheet.tsv"), encoding="utf-8").read()
    ok &= not_offered
    results.append(f"{'ok      ' if not_offered else 'NOT OK  '}  DS-4   no group line where a row is High")
    results.append(f"{'ok      ' if offered else 'NOT OK  '}  DS-4   a group of plain rows, graded at the checkpoint, "
                   f"is offered a line")
    # applying for real: a refusal writes nothing, a pass writes rows and passes the check
    before = open(os.path.join(top, LEDGER), encoding="utf-8").read()
    quiet(cmd_apply, top, b)
    after = open(os.path.join(top, LEDGER), encoding="utf-8").read()
    refused = after == before and os.path.exists(os.path.join(b, "refused.txt"))
    ok &= refused
    results.append(f"{'ok      ' if refused else 'NOT OK  '}  PL-5   a refused pass writes no row and leaves its "
                   f"record")
    for x in [b, c, d, e, e2, f, g, h, i_, j, k, l_, out_m, n_, o, q, qq, r_, s_, t_]:
        shutil.rmtree(x)
    rc = quiet(cmd_apply, top, a)
    wrote = rc == 0 and "pass p-a, the selftest, in an editor" in open(os.path.join(top, LEDGER)).read()
    ok &= wrote
    results.append(f"{'ok      ' if wrote else 'NOT OK  '}  PL-1   an accepted sheet writes the row, naming the pass")
    checked = quiet(cmd_check, top) == 0
    ok &= checked
    results.append(f"{'ok      ' if checked else 'NOT OK  '}  PL-3   the ledger and the pass agree")
    rows_now = parse_ledger(open(os.path.join(top, LEDGER)).read())
    rows_now[0]["disposition"] = "declined"
    put(LEDGER, ledger(rows_now))
    caught = quiet(cmd_check, top) == 1
    ok &= caught
    results.append(f"{'ok      ' if caught else 'NOT OK  '}  PL-3   a row changed by hand after its pass is caught")
    shutil.rmtree(tmp)
    for line in results:
        print(line)
    print("selftest: " + ("each as expected" if ok else "NOT as expected"))
    return 0 if ok else 1


def main():
    args = sys.argv[1:]
    if args == ["--selftest"]:
        return selftest()
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    if len(args) == 6 and args[0] == "present" and args[2] == "--at" and args[4] == "--out":
        return cmd_present(top, args[1], args[3], args[5])
    if len(args) == 2 and args[0] == "apply":
        return cmd_apply(top, args[1])
    if args == ["check"]:
        return cmd_check(top)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
