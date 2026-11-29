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
  form the header is the eighteen columns, every row has eighteen cells, and no Found or State cell is empty

This reads form. It cannot tell that every finding in a new document has a row, that a disposition is the
custodian's, or that a state is right (ADR-0078 §8, "Not checked"). Without --base, or when REF has no ledger, L-1
has nothing to compare and says so. Exit 1 on a failure, 2 on a usage error.

--counts prints the ledger's digest and its rows by state, by disposition and by severity, the rows whose
`checked_at` is behind the latest checkpoint in manifests/index.tsv (S-4), and every High or Medium-High row that is
neither applied nor declined (C-3). A row with a `same_as` is counted under the disposition of the row it names.
"""
import collections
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


def lint(text, base_text, exists, is_commit):
    """Every failure as (rule, row, message). base_text is None when there is no base to compare."""
    rows, fails = parse(text)
    by_id = {}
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
        for c in FOUND + STATE:
            if not r[c].strip():
                say("form", f"`{c}` is empty")
        if not DATE.match(r["entered"]):
            say("form", f"`entered` is not a date as 20YY.MM.DD: {r['entered']!r}")
        for c, allowed in (("kind", KINDS), ("severity", SEVERITIES), ("state", STATES),
                           ("disposition", [""] + DISPOSITIONS)):
            if r[c] not in allowed:
                say("L-2", f"`{c}` is {r[c]!r}, which ADR-0078 does not name")
        if not (SESSION.match(r["source"]) or exists(r["source"])):
            say("L-3", f"`source` is neither a path in the tree nor a session date: {r['source']}")
        if r["checked_at"].strip() and not is_commit(r["checked_at"]):
            say("L-3", f"`checked_at` is not a commit of the repository: {r['checked_at']}")
        if r["disposition"]:
            for c in ("disposed", "ref"):
                if not r[c].strip():
                    say("L-4", f"{r['disposition']} with no `{c}`")
            if r["disposition"] == "carried" and r["carrier"].strip() == "none":
                say("L-4", "carried, and the carrier is `none`: a carried finding is named debt")
            if r["disposition"] == "applied" and r["state"] not in ("appears addressed", "superseded"):
                say("L-4", f"applied, and the state is {r['state']!r}")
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
    return rows, fails


def git(top, *args):
    return subprocess.run(["git", "-C", top, *args], capture_output=True, text=True)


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
    commit = "a" * 40
    blank = dict.fromkeys(COLUMNS, "")

    def row(n, **kw):
        r = dict(blank, id=f"FL-{n:04d}", entered="2026.11.29", source="derived/a-review.md", source_id=f"X-{n}",
                 kind="finding", severity="Low", statement=f"statement {n}", against="decisions/ADR-0001.md:1",
                 state="open", checked_at=commit, evidence="decisions/ADR-0001.md:1", carrier="none")
        r.update(kw)
        return r

    def text(rows):
        return "\n".join(["\t".join(COLUMNS)] + ["\t".join(r[c] for c in COLUMNS) for r in rows]) + "\n"

    def fixture():
        return [row(1),
                row(2, state="appears addressed", disposition="applied", disposed="2026.11.29, in session",
                    ref="commit 0123abc"),
                row(3, carrier="G12 item 121", disposition="carried", disposed="2026.11.29, in session",
                    ref="the self review's backlog"),
                row(4, disposition="declined", disposed="2026.11.29, in session", ref="not true of the tree"),
                row(5, same_as="FL-0001"),
                row(6, source="session 2026.11.29")]

    def run(rows, base=None):
        fails = lint(text(rows), text(base if base is not None else fixture()),
                     lambda p: p == "derived/a-review.md", lambda c: c == commit)[1]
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
        ("form", "an empty Found cell", fixture() + [row(7, statement="")]),
    ]
    accepted = [
        ("the ledger as it is", fixture()),
        ("a new row is added", fixture() + [row(7)]),
        ("a state is regraded", edit(1, state="partly addressed", evidence="decisions/ADR-0001.md:9")),
        ("a disposition is written", edit(1, state="superseded", disposition="applied", disposed="x", ref="x")),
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
        if rows is None:
            fails = lint(text(fixture()), None, lambda p: p == "derived/a-review.md", lambda c: c == commit)[1]
        else:
            fails = run(rows)[1]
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
    base_text, compared = None, "no base given: L-1 has nothing to compare"
    if base:
        shown = git(top, "show", f"{base}:{LEDGER}")
        if shown.returncode == 0:
            base_text, compared = shown.stdout, f"L-1 against {base[:12]}"
        else:
            compared = f"no ledger at {base[:12]}: L-1 has nothing to compare"
    seen = {}

    def is_commit(c):
        if c not in seen:
            seen[c] = (bool(re.match(r"[0-9a-f]{7,40}$", c))
                       and git(top, "cat-file", "-e", c + "^{commit}").returncode == 0)
        return seen[c]

    rows, fails = lint(text, base_text, lambda p: os.path.exists(os.path.join(top, p)), is_commit)
    for rule, where, msg in fails:
        print(f"  FAIL {rule} {where}: {msg}")
    print(f"findings-lint: {len(rows)} rows, {len(fails)} failure(s); {compared}")
    if want_counts:
        print(counts(top, rows, text))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
