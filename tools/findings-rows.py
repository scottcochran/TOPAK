#!/usr/bin/env python3
"""Rows of the findings ledger for a document that states findings (ADR-0078 §9 Z-6, Proposed).

    tools/findings-rows.py --check            every item of a later derived document has a row, or a reason it has none
    tools/findings-rows.py --rows PATH ...    print the rows for a document's items, to append to findings/ledger.tsv

An item is what Z-6's rule takes from a document, read from its text by form:

  - a finding the document gives its own identifier (`SF-4`, `BD-2`): a heading `### SF-4. ...`, a bold lead
    `**BD-2. ...**` at the start of a paragraph, a bullet `- **L-1.** ...`, or a table row `| S-1 | ... |`. A
    series is the document's own when its numbers, across the document, are one unbroken run (`SF-1` to `SF-26`,
    or `CR-40` to `CR-61`); a lone identifier counts only as number 1. So a table that cites other documents'
    findings (`CR-2`, `CR-17`), a standard's clauses or records is not read as minting them;
  - each item of a section headed "Suggested entries, none made": a numbered item, a bullet or a table row.

--check does two things, and exits 1 if either fails.

  Coverage. For every tracked Markdown file under derived/ whose path carries a date after 2026.11.11, each item is
  a row of the ledger, by `source` and `source_id`, or a line of findings/not-entered.tsv, which gives the reason.
  A finding a document states only in prose has no form to read, and is not covered (ADR-0078 §8, "Not checked").

  Rebuild. For the documents in BUILT, each at a fixed digest, the Found columns of every row are the ones this
  script builds from the text. Those rows were entered on 2026.11.29 from the same rules; a row entered by hand for
  another document is held to coverage only, since its statement may quote the source another way.

--rows prints rows with the next free identifiers, today's date, the state `open` as the source states it, the last
commit that changed the source as `checked_at`, and no carrier. The state, the carrier and the note are the
enterer's to correct before the rows are appended. Nothing is written to the ledger by this script.
"""
import datetime
import hashlib
import os
import re
import subprocess
import sys

LEDGER = "findings/ledger.tsv"
NOT_ENTERED = "findings/not-entered.tsv"
AFTER = "2026.11.11"
COLUMNS = ["id", "entered", "source", "source_id", "kind", "severity", "statement", "against",
           "state", "checked_at", "evidence", "carrier",
           "proposed", "disposition", "disposed", "ref", "same_as", "note"]
FOUND = ["source", "source_id", "kind", "severity", "statement", "against"]
SEVERITIES = ("High", "Medium-High", "Medium", "Low-Medium", "Low")
BUILT = {  # the documents whose rows this script built, each at the digest it was read at; entered 2026.11.29
    "derived/scenarios-2026.11.12/FINDINGS_TOPAK.md": "a591f324fc36d5d4",
    "derived/topak-schelling-points-2026.11.13.md": "c93ba9a01bf95d54",
    "derived/topak-boundaries-sequence-assessment-2026.11.14.md": "9493afd51762d64a",
    "derived/topak-sici-assessment-2026.11.16.md": "91d281608c23aae7",
    "derived/topak-adr-skills-comparison-2026.11.18.md": "bbe7205a5f0b4bc6",
    "derived/topak-shortest-path-to-poc-2026.11.26.md": "650464cadab8c1b1",
}
ID = r"[A-Z]{1,3}-\d+"
HEADING = re.compile(rf"### ({ID})\. (.+)$")
LEAD = re.compile(rf"\*\*({ID})\. ")
BULLET = re.compile(rf"- \*\*({ID})\.\*\* ")
ROW = re.compile(rf"\| ({ID}) \|")
SECTION = re.compile(r"#+ (\d+)\. Suggested entries, none made\s*$")
CITED = re.compile(r"ADR-\d{4}(?: (?:§|A)[\w.]+)?|G1[12] item \d+|`((?:decisions|spec|floor|policies|mechanism|slm"
                   r"|derived|checkpoints|narrative|tools|\.github|\.claude)/[^`\s]+"
                   r"|[\w.-]+\.(?:md|py|sh|rs|tla|json|yml))`")
NAMED = re.compile(rf"\b({ID})\b")


def clean(s):
    return re.sub(r"\s+", " ", s.replace("**", "")).strip()


def cited(text):
    seen = []
    for m in CITED.finditer(text):
        v = m.group(0).strip("`").rstrip(".")
        if v not in seen:
            seen.append(v)
    return "; ".join(seen[:8]) if seen else "the corpus at large (the item names no place)"


def expand(text):
    """`SK-4 to SK-7` as the four identifiers it means."""
    return re.sub(r"\b([A-Z]{1,3})-(\d+) to \1-(\d+)",
                  lambda m: ", ".join(f"{m.group(1)}-{k}" for k in range(int(m.group(2)), int(m.group(3)) + 1)), text)


def strip_id(s):
    return re.sub(rf"^(?:\d+\. |- )?(?:{ID}\. )?", "", s)


class Doc:
    def __init__(self, path, text):
        self.path, self.lines = path, text.split("\n")

    def lead(self, n):
        text, k = self.lines[n - 1], n
        while text.count("**") < 2:
            text += " " + self.lines[k].strip()
            k += 1
        return clean(re.search(r"\*\*(.+?)\*\*", text).group(1))

    def para(self, n):
        """The item that starts at line n: to a blank line, a nested list, the next item, a heading or a table."""
        out = [self.lines[n - 1]]
        for line in self.lines[n:]:
            if not line.strip() or re.match(r"\s*([-*]|\d+\.) ", line) or line.startswith(("#", "|")):
                break
            out.append(line.strip())
        return clean(" ".join(out)), " ".join(out)

    def section(self, n):
        out = []
        for line in self.lines[n:]:
            if line.startswith("#"):
                break
            out.append(line)
        return " ".join(out)

    def extend(self, n, first):
        """The lead and the sentences after it in its paragraph, while the whole stays within 320 characters."""
        whole = self.para(n)[0]
        whole = whole[whole.index(first):]
        out = first
        for s in re.split(r"(?<=[.?!\"”]) (?=[A-Z`\"“«])", whole[len(first):].strip()):
            if not s or len(out) + 1 + len(s) > 320:
                break
            out += " " + s
        return out

    def severity(self, ident):
        """The grade a table of the document gives the identifier, when one cell of its row is a grade."""
        for line in self.lines:
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if re.fullmatch(rf"\[?{re.escape(ident)}\]?(\(#[^)]*\))?", cells[0]):
                grades = [c for c in cells if c in SEVERITIES]
                if len(grades) == 1:
                    return grades[0]
        return "ungraded"

    def items(self):
        out, sec, count, head = [], None, 0, None

        def add(sid, n, kind, statement, against, names=""):
            out.append({"source": self.path, "source_id": sid, "kind": kind, "statement": statement,
                        "against": against, "line": n, "names": names,
                        "severity": self.severity(sid) if kind == "finding" else "ungraded"})

        def entry(n, statement, against, text):
            nonlocal count
            count += 1
            ids = sorted(set(NAMED.findall(expand(text))), key=lambda x: (x.split("-")[0], int(x.split("-")[1])))
            add(f"§{sec} suggested entry {count}", n, "suggested entry", statement, against, ", ".join(ids))

        for n, line in enumerate(self.lines, 1):
            if line.startswith("#"):
                m = SECTION.match(line)
                sec, count, head = (m.group(1) if m else None), 0, None
                m = HEADING.match(line)
                if m:
                    add(m.group(1), n, "finding", clean(m.group(2)), cited(self.section(n)))
                continue
            if sec:
                if line.startswith("|"):
                    cells = [c.strip() for c in line.strip().strip("|").split("|")]
                    if head is None:
                        head = cells
                    elif not set("".join(cells)) <= set("-: "):
                        named = cells[3] if len(cells) > 3 else ""
                        entry(n, clean(f"{cells[0]} ({cells[1]}): {cells[2]}"), clean(cells[0]), named)
                elif re.match(r"(\d+\.|-) ", line):
                    s, text = self.para(n)
                    entry(n, strip_id(s), cited(text), text)
                continue
            m = LEAD.match(line)
            if m:
                s = self.lead(n)
                add(m.group(1), n, "finding", strip_id(self.extend(n, s)), cited(self.para(n)[1]))
                continue
            m = BULLET.match(line)
            if m:
                s, text = self.para(n)
                add(m.group(1), n, "finding", re.sub(rf"^- {ID}\. ", "", s), cited(text))
                continue
            m = ROW.match(line)
            if m:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                rest = cells[2] if len(cells) > 2 else ""
                add(m.group(1), n, "finding", clean(cells[1]), cited(rest + " " + cells[1]))
        series = {}
        for it in out:
            if it["kind"] == "finding":
                prefix, number = it["source_id"].rsplit("-", 1)
                series.setdefault(prefix, set()).add(int(number))
        own = {p for p, nums in series.items()
               if max(nums) - min(nums) + 1 == len(nums) and (len(nums) > 1 or nums == {1})}
        return [it for it in out if it["kind"] != "finding" or it["source_id"].rsplit("-", 1)[0] in own]


def git(top, *args):
    return subprocess.run(["git", "-C", top, *args], capture_output=True, text=True).stdout


def read_tsv(path, head):
    lines = open(path, encoding="utf-8").read().split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if not lines or lines[0].split("\t") != head:
        sys.exit(f"findings-rows: {path} does not start with the columns {head}")
    return [dict(zip(head, ln.split("\t"))) for ln in lines[1:]]


def later(path):
    m = re.search(r"20\d\d\.\d\d\.\d\d", path)
    return bool(m) and m.group(0) > AFTER


def check(top):
    rows = read_tsv(os.path.join(top, LEDGER), COLUMNS)
    by_pair = {(r["source"], r["source_id"]): r for r in rows}
    reasons = read_tsv(os.path.join(top, NOT_ENTERED), ["source", "source_id", "reason"])
    skip = {(r["source"], r["source_id"]) for r in reasons}
    bad = [f"{NOT_ENTERED}: {r['source']} is not in the tree" for r in reasons
           if not os.path.exists(os.path.join(top, r["source"]))]
    bad += [f"{NOT_ENTERED}: {r['source']} {r['source_id']} has no reason" for r in reasons if not r["reason"].strip()]
    docs = [p for p in git(top, "ls-files", "derived").split("\n") if p.endswith(".md") and later(p)]
    n_items = n_rows = 0
    for path in docs:
        data = open(os.path.join(top, path), "rb").read()
        doc = Doc(path, data.decode("utf-8"))
        built = path in BUILT
        if built and BUILT[path] and hashlib.sha256(data).hexdigest()[:16] != BUILT[path]:
            bad.append(f"{path} has moved from {BUILT[path]}; its rows were built at that digest")
        flat = clean(" ".join(doc.lines))
        for it in doc.items():
            n_items += 1
            pair = (path, it["source_id"])
            if pair in skip or (path, "*") in skip:
                continue
            row = by_pair.get(pair)
            if row is None:
                bad.append(f"{path}:{it['line']} {it['source_id']} has no row and no line in {NOT_ENTERED}")
                continue
            n_rows += 1
            if built:
                moved = [c for c in FOUND if row[c] != it[c]]
                if moved:
                    bad.append(f"{row['id']} is not what {path}:{it['line']} builds: " + ", ".join(moved))
                probe = it["statement"].split("): ", 1)[-1]
                if probe not in flat:
                    bad.append(f"{row['id']}: its statement is not the source's words")
    for line in bad:
        print("  FAIL " + line)
    print(f"findings-rows: {len(docs)} later documents, {n_items} items, {n_rows} with a row, "
          f"{len(reasons)} line(s) of reasons, {len(bad)} failure(s)")
    return 1 if bad else 0


def emit(top, paths):
    rows = read_tsv(os.path.join(top, LEDGER), COLUMNS)
    nxt = len(rows) + 1
    today = datetime.date.today().strftime("%Y.%m.%d")
    made, ids = [], {}
    for path in paths:
        doc = Doc(path, open(os.path.join(top, path), encoding="utf-8").read())
        commit = git(top, "log", "-1", "--format=%H", "--", path).strip()
        for it in doc.items():
            it.update(id=f"FL-{nxt:04d}", entered=today, state="open", checked_at=commit, carrier="none",
                      evidence=f"the source's own statement, at line {it['line']}; not graded by a second reader")
            ids.setdefault(it["source_id"], it["id"])
            made.append(it)
            nxt += 1
    for it in made:
        named = ", ".join(f"{x} ({ids[x]})" if x in ids else x for x in it["names"].split(", ") if x)
        it["note"] = f"source line {it['line']}" + (f"; the source names {named}" if named else "")
        sys.stdout.write("\t".join(it.get(c, "") for c in COLUMNS) + "\n")
    return 0


def main():
    args = sys.argv[1:]
    top = git(".", "rev-parse", "--show-toplevel").strip()
    if args == ["--check"]:
        return check(top)
    if len(args) >= 2 and args[0] == "--rows":
        return emit(top, args[1:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
