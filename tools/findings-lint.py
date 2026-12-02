#!/usr/bin/env python3
"""Check the form of the findings ledger, findings/ledger.tsv (ADR-0078 §8, Proposed).

    tools/findings-lint.py [--base REF] [--counts]    lint; with --counts, also print a cut's counts (§7)
    tools/findings-lint.py --selftest                 break a small ledger each way, and show each one refused

  L-1  against REF: no row removed, no identifier changed, no Found column of a row on REF changed
  L-2  identifiers unique and in order, FL-0001 onward with no gap; kind, severity, state and disposition take only
       the values ADR-0078 names
  L-3  `source` is a path in the tree or `session` and a date; `checked_at` is a commit of the repository
  L-4  a disposition has `disposed` and `ref`; `carried` has a carrier that is not `none`; `applied` has a state of
       appears addressed or superseded
  L-5  `same_as` names an earlier row that has no `same_as` of its own, and a row with one has no disposition
  L-6  `applied`: `ref` names a commit of the repository or a Batch, and `checked_at` contains each commit it names
  L-7  against REF: a disposition that changed, or was taken back, leaves `was <the old one>` in `note`
  L-8  no two rows have the same `source` and `source_id`
  L-9  `carried`: the carrier names an open-list item, a record or a row of the gaps register, and each one it names
       is there and open: the item is in a checkpoint's open list and the latest cut to state it does not close it;
       the record's file exists, and an amendment named as `(pending)` is still Pending in its History; the gaps row
       exists
  form the header is the eighteen columns, every row has eighteen cells, and no Found or State cell is empty

This reads form. It cannot tell that every finding in a new document has a row (tools/findings-rows.py --check
covers the findings a document identifies), that a disposition is the custodian's, that a state is right, or that
the change `applied` names does answer the finding (ADR-0078 §8, "Not checked"). Without --base, or when REF has no
ledger, L-1 and L-7 have nothing to compare and say so. Exit 1 on a failure, 2 on a usage error.

--counts prints the ledger's digest and its rows by state, by disposition and by severity, the rows whose
`checked_at` is behind the latest checkpoint in manifests/index.tsv (S-4), and every High or Medium-High row that is
neither applied nor declined (C-3). A row with a `same_as` is counted under the disposition of the row it names.
"""
import collections
import glob
import hashlib
import os
import re
import subprocess
import sys

LEDGER = "findings/ledger.tsv"
COLUMNS = ["id", "entered", "source", "source_id", "kind", "severity", "statement", "against",
           "state", "checked_at", "evidence", "carrier",
           "proposed", "disposition", "disposed", "ref", "same_as", "note"]
FOUND, STATE = COLUMNS[:8], COLUMNS[8:12]
KINDS = {"finding", "gap", "exposure", "stale sentence", "suggested entry", "question"}
SEVERITIES = ["High", "Medium-High", "Medium", "Low-Medium", "Low", "ungraded"]
STATES = ["open", "partly addressed", "appears addressed", "superseded", "cannot tell"]
DISPOSITIONS = ["applied", "declined", "carried"]
SESSION = re.compile(r"session 20\d\d\.\d\d\.\d\d$")
DATE = re.compile(r"20\d\d\.\d\d\.\d\d$")
HEX = re.compile(r"\b[0-9a-f]{7,40}\b")
BATCH = re.compile(r"\bBatch \d+\b")
ITEMS = re.compile(r"\bG\d+ (?:open list )?items? (\d+(?:(?:, and | and |, )\d+)*)")
RECORD = re.compile(r"\bADR-(\d{4})(?: ([AE]\d+) \(pending\))?")
GAPS = re.compile(r"\bGAPS(?:-AND-ASSUMPTIONS\.md)? (?:rows? )?([AGI]\d+(?:(?:, and | and |, )[AGI]\d+)*)")
CLOSED = re.compile(r"\**\s*(Closed|Discharged|Done|Withdrawn)\b", re.I)


def parse(text):
    """Rows of a ledger's text, and what is wrong with its shape."""
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    bad = []
    if not lines or lines[0].split("\t") != COLUMNS:
        return [], [("form", "-", "the header is not the eighteen columns of ADR-0078 §4")]
    rows = []
    for n, line in enumerate(lines[1:], 2):
        cells = line.split("\t")
        if len(cells) != len(COLUMNS):
            bad.append(("form", f"line {n}", f"{len(cells)} cells, not {len(COLUMNS)}"))
            continue
        rows.append(dict(zip(COLUMNS, cells)))
    return rows, bad


def carrier_faults(carrier, world):
    """What is wrong with a carried row's carrier: it names nothing that can carry, or something that is not there."""
    items = [int(n) for m in ITEMS.finditer(carrier) for n in re.findall(r"\d+", m.group(1))]
    records = RECORD.findall(carrier)
    gaps = [g for m in GAPS.finditer(carrier) for g in re.findall(r"[AGI]\d+", m.group(1))]
    if not (items or records or gaps):
        return ["carried, and the carrier names no open-list item, record or row of the gaps register"]
    out = []
    for n in items:
        cut, status = world.item(n)
        if status is None:
            out.append(f"carried by open-list item {n}, which no checkpoint's open list has")
        elif CLOSED.match(status):
            out.append(f"carried by open-list item {n}, which {cut} gives as {status[:40].strip()!r}")
    for adr, tag in records:
        if not world.record(adr):
            out.append(f"carried by ADR-{adr}, which is not a record in decisions/")
        elif tag and world.pending(adr, tag) is not True:
            out.append(f"carried by ADR-{adr} {tag} as pending, and that record's History does not give it as Pending")
    for g in gaps:
        if not world.gaps(g):
            out.append(f"carried by {g} of the gaps register, which has no such row")
    return out


def lint(text, base_text, world):
    """Every failure as (rule, row, message). base_text is None when there is no base to compare."""
    rows, fails = parse(text)
    by_id, pairs = {}, {}
    for n, r in enumerate(rows, 1):
        i = r["id"]
        say = lambda rule, msg: fails.append((rule, i, msg))  # noqa: E731
        if not re.match(r"FL-\d{4}$", i):
            say("L-2", "the identifier is not FL- and four digits")
        elif i in by_id:
            say("L-2", "the identifier is used twice")
        elif i != f"FL-{n:04d}":
            say("L-2", f"out of order or after a gap: row {n} should be FL-{n:04d}")
        by_id.setdefault(i, r)
        first = pairs.setdefault((r["source"], r["source_id"]), i)
        if first != i:
            say("L-8", f"the same `source` and `source_id` as {first}")
        for c in FOUND + STATE:
            if not r[c].strip():
                say("form", f"`{c}` is empty")
        if not DATE.match(r["entered"]):
            say("form", f"`entered` is not a date as 20YY.MM.DD: {r['entered']!r}")
        for c, allowed in (("kind", KINDS), ("severity", SEVERITIES), ("state", STATES),
                           ("disposition", [""] + DISPOSITIONS)):
            if r[c] not in allowed:
                say("L-2", f"`{c}` is {r[c]!r}, which ADR-0078 does not name")
        if not (SESSION.match(r["source"]) or world.exists(r["source"])):
            say("L-3", f"`source` is neither a path in the tree nor a session date: {r['source']}")
        graded = bool(r["checked_at"].strip()) and world.is_commit(r["checked_at"])
        if r["checked_at"].strip() and not graded:
            say("L-3", f"`checked_at` is not a commit of the repository: {r['checked_at']}")
        if r["disposition"]:
            for c in ("disposed", "ref"):
                if not r[c].strip():
                    say("L-4", f"{r['disposition']} with no `{c}`")
        if r["disposition"] == "carried":
            if r["carrier"].strip() == "none":
                say("L-4", "carried, and the carrier is `none`: a carried finding is named debt")
            else:
                for fault in carrier_faults(r["carrier"], world):
                    say("L-9", fault)
        if r["disposition"] == "applied":
            if r["state"] not in ("appears addressed", "superseded"):
                say("L-4", f"applied, and the state is {r['state']!r}")
            commits = [c for c in HEX.findall(r["ref"]) if world.is_commit(c)]
            if r["ref"].strip() and not commits and not BATCH.search(r["ref"]):
                say("L-6", "applied, and `ref` names neither a commit of the repository nor a Batch")
            for c in commits:
                if graded and not world.contains(c, r["checked_at"]):
                    say("L-6", f"applied by {c[:12]}, which the commit in `checked_at` does not contain")
    for r in rows:
        if not r["same_as"]:
            continue
        say = lambda msg: fails.append(("L-5", r["id"], msg))  # noqa: E731
        target = by_id.get(r["same_as"])
        if target is None:
            say(f"`same_as` names {r['same_as']}, which is not a row")
        elif target["same_as"]:
            say(f"`same_as` names {r['same_as']}, which has a `same_as` of its own")
        elif not r["same_as"] < r["id"]:
            say(f"`same_as` names {r['same_as']}, which is not an earlier row")
        if r["disposition"]:
            say("a row with a `same_as` has a disposition; it is written on the row it names")
    if base_text is not None:
        base, base_bad = parse(base_text)
        if base_bad:
            fails.append(("L-1", "-", "the ledger on the base does not parse, so nothing is compared"))
        for b in base:
            h = by_id.get(b["id"])
            if h is None:
                fails.append(("L-1", b["id"], "on the base and not here: a row is never removed or renumbered"))
                continue
            moved = [c for c in FOUND if h[c] != b[c]]
            if moved:
                fails.append(("L-1", b["id"], "Found columns changed since the base: " + ", ".join(moved)))
            was = b["disposition"]
            if was and h["disposition"] != was and f"was {was}" not in h["note"]:
                fails.append(("L-7", b["id"], f"the disposition was {was!r} on the base and is {h['disposition']!r} "
                                              f"here, and `note` does not say `was {was}`"))
    return rows, fails


def git(top, *args):
    return subprocess.run(["git", "-C", top, *args], capture_output=True, text=True)


class Tree:
    """What the lint asks of the repository: paths, commits, the checkpoints' open lists, records, the gaps register."""

    def __init__(self, top):
        self.top, self._commit, self._contains, self._lists, self._gaps = top, {}, {}, None, None

    def exists(self, path):
        return os.path.exists(os.path.join(self.top, path))

    def is_commit(self, c):
        if c not in self._commit:
            self._commit[c] = (bool(re.match(r"[0-9a-f]{7,40}$", c))
                               and git(self.top, "cat-file", "-e", c + "^{commit}").returncode == 0)
        return self._commit[c]

    def contains(self, ancestor, descendant):
        key = (ancestor, descendant)
        if key not in self._contains:
            self._contains[key] = git(self.top, "merge-base", "--is-ancestor", ancestor, descendant).returncode == 0
        return self._contains[key]

    def lists(self):
        """Each checkpoint's open list: {cut number: {item number: what the cut says of it}}."""
        if self._lists is None:
            self._lists = {}
            for path in glob.glob(os.path.join(self.top, "checkpoints/topak-genesis-checkpoint-G*-*.md")):
                cut = int(re.search(r"checkpoint-G(\d+)-", path).group(1))
                rows, mode = {}, None
                for line in open(path, encoding="utf-8"):
                    if line.startswith("| # | Item | At "):
                        mode = "status"
                    elif line.startswith("| # | Item | Where"):
                        mode = "new"
                    elif not line.startswith("|"):
                        mode = None
                    elif mode:
                        m = re.match(r"\| (\d+) \| .*\| ([^|]*) \|\s*$", line)
                        if m:
                            rows[int(m.group(1))] = "a new item" if mode == "new" else m.group(2).strip()
                self._lists[cut] = rows
        return self._lists

    def item(self, n):
        """(the cut, what it says) for the latest cut to state item n, following `As at G<k>`; (None, None) if none."""
        lists = self.lists()
        for cut in sorted(lists, reverse=True):
            if n in lists[cut]:
                status = lists[cut][n]
                for _ in range(len(lists)):
                    m = re.match(r"\**As at G(\d+)\b", status)
                    if not m or n not in lists.get(int(m.group(1)), {}):
                        break
                    cut, status = int(m.group(1)), lists[int(m.group(1))][n]
                return f"G{cut}", status
        return None, None

    def record(self, adr):
        return self.exists(f"decisions/ADR-{adr}.md")

    def pending(self, adr, tag):
        """True if the record's History row for the tag says Pending, False if it says otherwise, None if no row."""
        for line in open(os.path.join(self.top, f"decisions/ADR-{adr}.md"), encoding="utf-8"):
            if line.startswith(f"| {tag} |"):
                return "Pending" in line.rstrip().rstrip("|").rsplit("|", 1)[-1]
        return None

    def gaps(self, ident):
        if self._gaps is None:
            path = os.path.join(self.top, "mechanism/GAPS-AND-ASSUMPTIONS.md")
            text = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
            self._gaps = set(re.findall(r"^\| \*{0,2}([AGI]\d+)\*{0,2} \|", text, re.M))
        return ident in self._gaps


def effective(rows):
    by_id = {r["id"]: r for r in rows}
    return {r["id"]: (by_id.get(r["same_as"], r) if r["same_as"] else r)["disposition"] for r in rows}


def counts(top, rows, text):
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    eff = effective(rows)
    out = [f"findings/ledger.tsv {digest[:16]} ({digest})", f"rows: {len(rows)}"]
    tally = collections.Counter(r["state"] for r in rows)
    out.append("by state: " + " · ".join(f"{s} {tally[s]}" for s in STATES))
    tally = collections.Counter(eff[r["id"]] or "not dispositioned" for r in rows)
    out.append("by disposition: " + " · ".join(f"{d} {tally[d]}" for d in DISPOSITIONS + ["not dispositioned"])
               + f" (rows with a same_as, counted under the row they name: {sum(1 for r in rows if r['same_as'])})")
    tally = collections.Counter(r["severity"] for r in rows)
    out.append("by severity: " + " · ".join(f"{s} {tally[s]}" for s in SEVERITIES))
    cut = None
    index = os.path.join(top, "manifests/index.tsv")
    if os.path.exists(index):
        for line in open(index, encoding="utf-8"):
            cells = line.rstrip("\n").split("\t")
            if len(cells) > 3 and cells[1] == "checkpoint":
                cut = (cells[0], cells[3])
    if cut:
        behind = {}
        for c in {r["checked_at"] for r in rows}:
            behind[c] = git(top, "merge-base", "--is-ancestor", cut[1], c).returncode != 0
        out.append(f"stale (S-4), graded behind {cut[0]} at {cut[1]}: {sum(behind[r['checked_at']] for r in rows)}")
    else:
        out.append("stale (S-4): no checkpoint in manifests/index.tsv to compare with")
    owed = [r["id"] for r in rows if r["severity"] in ("High", "Medium-High") and eff[r["id"]] not in
            ("applied", "declined")]
    out.append(f"High or Medium-High, neither applied nor declined (C-3): {len(owed)}"
               + (": " + " ".join(owed) if owed else ""))
    return "\n".join(out)


def selftest():
    old, new, later = "1" * 40, "a" * 40, "b" * 40   # three commits, in that order; rows are graded at `new`
    blank = dict.fromkeys(COLUMNS, "")

    class Fake:
        order = [old, new, later]
        exists = staticmethod(lambda p: p == "derived/a-review.md")
        is_commit = staticmethod(lambda c: c in (old, new, later))
        contains = classmethod(lambda cls, a, d: cls.order.index(a) <= cls.order.index(d))
        item = staticmethod(lambda n: {121: ("G12", "a new item"), 5: ("G10", "**Closed** (A9)")}.get(n, (None, None)))
        record = staticmethod(lambda adr: adr in ("0001", "0002"))
        pending = staticmethod(lambda adr, tag: {("0001", "A2"): False, ("0002", "A1"): True}.get((adr, tag)))
        gaps = staticmethod(lambda g: g == "G1")

    def row(n, **kw):
        r = dict(blank, id=f"FL-{n:04d}", entered="2026.11.29", source="derived/a-review.md", source_id=f"X-{n}",
                 kind="finding", severity="Low", statement=f"statement {n}", against="decisions/ADR-0001.md:1",
                 state="open", checked_at=new, evidence="decisions/ADR-0001.md:1", carrier="none")
        r.update(kw)
        return r

    def text(rows):
        return "\n".join(["\t".join(COLUMNS)] + ["\t".join(r[c] for c in COLUMNS) for r in rows]) + "\n"

    def fixture():
        return [row(1),
                row(2, state="appears addressed", disposition="applied", disposed="2026.11.29, in session",
                    ref=f"commit {old}"),
                row(3, carrier="G12 item 121", disposition="carried", disposed="2026.11.29, in session",
                    ref="the self review's backlog"),
                row(4, disposition="declined", disposed="2026.11.29, in session", ref="not true of the tree"),
                row(5, same_as="FL-0001"),
                row(6, source="session 2026.11.29")]

    def run(rows, base=None):
        fails = lint(text(rows), text(base if base is not None else fixture()), Fake)[1]
        return sorted({f[0] for f in fails}), fails

    def edit(n, **kw):
        rows = fixture()
        rows[n - 1].update(kw)
        return rows

    refused = [
        ("L-1", "a row is removed", fixture()[:5]),
        ("L-1", "a Found column of a row on the base is changed", edit(3, statement="another statement")),
        ("L-1", "a row is renumbered", edit(6, id="FL-0007")),
        ("L-2", "an identifier is used twice", edit(6, id="FL-0005")),
        ("L-2", "a kind the record does not name", fixture() + [row(7, kind="bug")]),
        ("L-2", "a severity the record does not name", fixture() + [row(7, severity="Critical")]),
        ("L-2", "a state the record does not name", edit(1, state="closed")),
        ("L-2", "a disposition the record does not name", edit(1, disposition="wontfix", disposed="x", ref="x")),
        ("L-3", "a source that is not in the tree", fixture() + [row(7, source="derived/no-such-file.md")]),
        ("L-3", "a checked_at that is not a commit", edit(1, checked_at="0" * 40)),
        ("L-4", "a disposition with no disposed", edit(4, disposed="")),
        ("L-4", "a disposition with no ref", edit(4, ref="")),
        ("L-4", "carried with the carrier none", edit(3, carrier="none")),
        ("L-4", "applied with the state open", edit(2, state="open")),
        ("L-5", "a same_as that names no row", edit(5, same_as="FL-0099")),
        ("L-5", "a same_as that names a row with its own", fixture() + [row(7, same_as="FL-0005")]),
        ("L-5", "a same_as that names a later row", edit(1, same_as="FL-0003")),
        ("L-5", "a disposition on a row with a same_as", edit(5, disposition="declined", disposed="x", ref="x")),
        ("L-6", "applied with a ref that names no commit and no Batch", edit(2, ref="as discussed")),
        ("L-6", "applied by a commit that checked_at does not contain", edit(2, ref=f"commit {later}")),
        ("L-7", "a disposition changed with nothing in note", edit(4, disposition="carried", carrier="G12 item 121")),
        ("L-7", "a disposition taken back with nothing in note", edit(4, disposition="", disposed="", ref="")),
        ("L-8", "a second row for the same source and source_id", fixture() + [row(7, source_id="X-1")]),
        ("L-9", "carried by a carrier that names nothing that can carry", edit(3, carrier="the custodian's own list")),
        ("L-9", "carried by an open-list item a later cut closed", edit(3, carrier="G12 item 5")),
        ("L-9", "carried by an open-list item no checkpoint has", edit(3, carrier="G12 item 999")),
        ("L-9", "carried by a record that does not exist", edit(3, carrier="ADR-9999 open obligations")),
        ("L-9", "carried by an amendment that is no longer pending", edit(3, carrier="ADR-0001 A2 (pending)")),
        ("L-9", "carried by a gaps row that does not exist", edit(3, carrier="GAPS G99")),
        ("form", "an empty Found cell", fixture() + [row(7, statement="")]),
    ]
    accepted = [
        ("the ledger as it is", fixture()),
        ("a new row is added", fixture() + [row(7)]),
        ("a state is regraded", edit(1, state="partly addressed", evidence="decisions/ADR-0001.md:9")),
        ("a disposition is written, applied by a Batch", edit(1, state="superseded", disposition="applied",
                                                             disposed="x", ref="Batch 41, ADR-0001 E2")),
        ("a disposition is changed, and note keeps the old one", edit(4, disposition="carried", carrier="G12 item 121",
                                                                     note="was declined: not true of the tree")),
        ("carried by a record's obligations and a gaps row", edit(3, carrier="ADR-0001 open obligations; GAPS G1")),
        ("carried by an amendment that is pending", edit(3, carrier="ADR-0002 A1 (pending)")),
        ("a ledger with no base", None),
    ]
    ok = True
    for rule, what, rows in refused:
        rules, fails = run(rows)
        good = rule in rules
        ok &= good
        shown = next((f"{f[1]}: {f[2]}" for f in fails if f[0] == rule), "NOT REFUSED")
        print(f"{'refused ' if good else 'ACCEPTED'}  {rule}  {what}  ->  {shown}")
    for what, rows in accepted:
        fails = lint(text(fixture()), None, Fake)[1] if rows is None else run(rows)[1]
        ok &= not fails
        print(f"{'passed  ' if not fails else 'REFUSED '}  -    {what}" + ("" if not fails else f"  ->  {fails[0]}"))
    print(f"selftest: {len(refused)} changes that break a rule, {len(accepted)} that break none: "
          + ("each as expected" if ok else "NOT as expected"))
    return 0 if ok else 1


def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        return selftest()
    base = None
    if "--base" in args:
        k = args.index("--base")
        if k + 1 >= len(args):
            print(__doc__)
            return 2
        base = args[k + 1]
        del args[k:k + 2]
    want_counts = "--counts" in args
    if [a for a in args if a != "--counts"]:
        print(__doc__)
        return 2
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    path = os.path.join(top, LEDGER)
    if not os.path.exists(path):
        print(f"findings-lint: no {LEDGER}")
        return 1
    text = open(path, encoding="utf-8").read()
    base_text, compared = None, "no base given: L-1 and L-7 have nothing to compare"
    if base:
        shown = git(top, "show", f"{base}:{LEDGER}")
        if shown.returncode == 0:
            base_text, compared = shown.stdout, f"L-1 and L-7 against {base[:12]}"
        else:
            compared = f"no ledger at {base[:12]}: L-1 and L-7 have nothing to compare"
    rows, fails = lint(text, base_text, Tree(top))
    for rule, where, msg in fails:
        print(f"  FAIL {rule} {where}: {msg}")
    print(f"findings-lint: {len(rows)} rows, {len(fails)} failure(s); {compared}")
    if want_counts:
        print(counts(top, rows, text))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
