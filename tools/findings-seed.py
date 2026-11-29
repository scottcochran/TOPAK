#!/usr/bin/env python3
"""Build the seed of the findings ledger from the annex of the 2026.11.11 self review (ADR-0078 §9, Proposed).

    tools/findings-seed.py            print the seed, tab-separated, to stdout
    tools/findings-seed.py --check    rebuild it and compare with findings/ledger.tsv

Reads three files of derived/topak-self-review-annex-2026.11.11/, each at a fixed digest, and writes one row for:

  Z-1  every row of register.tsv's Part I whose kind is not `open obligation` or `pending amendment`;
  Z-2  every finding of findings.tsv that a verifier confirmed, with or without a correction;
  Z-7  each of the four sentences of the register's §5 item 11 (ITEM_11 below, checked against the register's text).

Part II of the register, one row for each derived document as a document, is not seeded (the custodian's answer to
Q4, 2026.11.29): such a row describes a document. What Part II found is what item 11 says, and Z-7 enters that.

Every row has the state the annex gives it at the review's pin, that commit as `checked_at`, and no disposition.
Nothing is regraded and nothing is merged by judgement. `same_as` is set only for the three groups of the register's
§5 item 9 that have rows here (GROUPS below, by source and identifier), which the register calls the same item.

seeds-scored.tsv records which known defects the readers found again. Those links are written in `note` on both
rows and merge nothing: a finding scored `found` is often wider or narrower than the earlier row, one defect is
found by up to six findings, and one finding is named under up to three defects. A merge is a reader's to make.

What the annex has and the ledger has no column for goes in `note`: the basis, the source line, where the fix
belongs, a verifier's correction, and what the annex said beside "nowhere".

--check compares the Found columns of the rebuilt rows with the ledger's first rows, which a later edit may not
change; the State and Disposition columns are the ledger's to move. Exit 1 on a difference or a digest that moved.
"""
import collections
import hashlib
import os
import re
import subprocess
import sys

ANNEX = "derived/topak-self-review-annex-2026.11.11"
INPUTS = {
    "register.tsv": "2dd6937a20de9bb62a4c65ab198dac6d431eaa360ad588bad63e7c82f24c27d5",
    "findings.tsv": "9eb79da9d99ab479c9a8914c69639eb9c943a215bf61c35bc041ca260ec6f193",
    "seeds-scored.tsv": "2c7b552e6f818c3d8cbee22766f8c666723425822aceb1d0fbf8e0640fdb1605",
}
PIN = "bbda6211a32a026f076ed4611c858b68b4cd5c7b"  # the review's pin, `bbda621`
ENTERED = "2026.11.29"
COLUMNS = ["id", "entered", "source", "source_id", "kind", "severity", "statement", "against",
           "state", "checked_at", "evidence", "carrier",
           "proposed", "disposition", "disposed", "ref", "same_as", "note"]
FOUND = COLUMNS[:8]
NOT_COPIED = ("open obligation", "pending amendment")  # W-3: what a record states of itself
# The register's §5 item 9: the first of each group is the earliest row and is the primary. Its fourth group
# (binding-table rows) is seven records' obligations and G11 item 90, none of which is seeded under W-3.
R16, R25, R02 = ("derived/topak-critical-review-2026.09.16.md", "derived/topak-critical-review-2026.09.25.md",
                 "derived/topak-critical-review-2026.10.02.md")
GROUPS = [
    [(R16, "CR-5"), (R25, "CR-21"), (R02, "CR-28"), (R02, "§8 item 1")],
    [(R16, "CR-1"), (R02, "CR-27"), (R02, "§8 item 2")],
    [(R02, "CR-36"), (R02, "§8 item 7")],
]
EXPECT = {"register": 340, "findings": 485}
REGISTER = "derived/topak-open-findings-register-2026.11.11.md"
REGISTER_SHA = "65e92932a0e1f2ae5bd438f72f76123de821e4df04a351ee87967db78c4a3199"
ITEM_11_LINE = 1384
ITEM_11 = [  # (the sentence, in the register's words; what it is against)
    ("Fourteen of forty-six derived documents are measured by no manifest, among them the three that the living "
     "documents treat as current (the 10.09 alignment, the 10.09 residual-risk statement, the 11.05 feature list).",
     "derived/; manifests/"),
    ('Seven files the index calls "never revised" carry later content commits.', "derived/README.md; derived/"),
    ("Twelve have no title, date or basis line.", "derived/"),
    ("topak-assessment-2026.10.03.md has never had an index row, though G10 and G11 measure it.",
     "derived/README.md; derived/topak-assessment-2026.10.03.md"),
]


def root():
    return subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                          check=True).stdout.strip()


def table(path, digest):
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != digest:
        sys.exit(f"findings-seed: {path} is {got[:16]}, not {digest[:16]}; the seed is defined at that digest")
    lines = data.decode("utf-8").split("\n")
    if lines[-1] == "":
        lines.pop()
    head = lines[0].split("\t")
    rows = []
    for n, line in enumerate(lines[1:], 2):
        cells = line.split("\t")  # the annex's tables are not quoted: a leading quote is the text's own
        if len(cells) != len(head):
            sys.exit(f"findings-seed: {path}:{n} has {len(cells)} cells, not {len(head)}")
        rows.append(dict(zip(head, cells)))
    return rows


def carrier(value):
    """The annex's words for where an item is carried: `none` when it says nowhere, none or no."""
    v = value.strip()
    m = re.match(r"(nowhere|none|no)\b", v, re.I)
    if not m:
        return v, ""
    return "none", ("" if m.end() == len(v) else f"the annex on its carrier: {v}")


def join(*parts):
    return "; ".join(p for p in parts if p)


def build(top):
    annex = os.path.join(top, ANNEX)
    reg = table(os.path.join(annex, "register.tsv"), INPUTS["register.tsv"])
    fin = table(os.path.join(annex, "findings.tsv"), INPUTS["findings.tsv"])
    seeds = table(os.path.join(annex, "seeds-scored.tsv"), INPUTS["seeds-scored.tsv"])

    rows, notes = [], collections.defaultdict(list)
    by_source, by_finding = {}, {}

    def add(row):
        row["id"] = f"FL-{len(rows) + 1:04d}"
        row["entered"] = ENTERED
        row["checked_at"] = PIN
        for c in ("proposed", "disposition", "disposed", "ref", "same_as"):
            row[c] = ""
        rows.append(row)
        return row["id"]

    for r in reg:
        if r["part"] != "I" or r["kind"] in NOT_COPIED:
            continue
        car, extra = carrier(r["carried_by"])
        i = add({"source": r["source_file"], "source_id": r["source_id"], "kind": r["kind"], "severity": "ungraded",
                 "statement": r["statement"], "against": r["against"], "state": r["status_at_pin"],
                 "evidence": r["evidence"], "carrier": car})
        notes[i].append(join(f"basis: {r['basis']}", f"source line {r['source_line']}", extra))
        by_source[(r["source_file"], r["source_id"])] = i
    n_reg = len(rows)

    for f in fin:
        if not f["verdict"].startswith("confirmed"):
            continue  # W-5: dropped at verification
        car, extra = carrier(f["listed_by_the_corpus"])
        i = add({"source": f"{ANNEX}/findings/{f['reader']}.md", "source_id": f["id"], "kind": "finding",
                 "severity": f["severity_final"], "statement": f["title"], "against": f["against"], "state": "open",
                 "evidence": f"the lines under against; the verifier's verdict: {f['verdict']}", "carrier": car})
        notes[i].append(join(f"basis: {f['basis']}", f"fix belongs in: {f['fix_belongs_in']}",
                             "the verifier's correction is what stands (see source)"
                             if f["verdict"] == "confirmed with correction" else "", extra))
        by_finding[f["id"]] = i
    if (n_reg, len(rows) - n_reg) != (EXPECT["register"], EXPECT["findings"]):
        sys.exit(f"findings-seed: {n_reg} register rows and {len(rows) - n_reg} findings, not {EXPECT}")

    data = open(os.path.join(top, REGISTER), "rb").read()
    if hashlib.sha256(data).hexdigest() != REGISTER_SHA:
        sys.exit(f"findings-seed: {REGISTER} has moved from {REGISTER_SHA[:16]}")
    prose = re.sub(r"\s+", " ", data.decode("utf-8").replace("**", "").replace("`", ""))
    for n, (sentence, against) in enumerate(ITEM_11, 1):
        if sentence not in prose:
            sys.exit(f"findings-seed: sentence {n} of item 11 is not the register's words")
        i = add({"source": REGISTER, "source_id": f"§5 item 11, sentence {n}", "kind": "finding",
                 "severity": "ungraded", "statement": sentence, "against": against, "state": "open",
                 "evidence": "Part II of the register, graded document by document at the pin "
                             f"({ANNEX}/register.tsv, the rows of part II)", "carrier": "none"})
        notes[i].append(f"source line {ITEM_11_LINE}; entered in place of Part II's 47 rows, which are not seeded")

    index = {r["id"]: r for r in rows}
    for group in GROUPS:
        ids = [by_source[k] for k in group]  # a KeyError here means the register moved
        for i in ids[1:]:
            index[i]["same_as"] = ids[0]

    # seeds-scored.tsv: `source` is the register row's file name and identifier, `finding_ids` the readers' findings.
    short = {(os.path.basename(k[0]), k[1]): v for k, v in by_source.items()}
    for s in seeds:
        m = re.match(r"(\S+)\s+(.*)$", s["source"])
        target = short.get((m.group(1), m.group(2))) if m else None
        ids = [by_finding[x.strip()] for x in s["finding_ids"].split(",") if x.strip()]
        if not (target and ids):
            continue  # not found again, or the defect's own row is an obligation and is not seeded
        notes[target].append(f"the 2026.11.11 readers ({s['seed_id']}, {s['result']}): {', '.join(ids)}")
        for i in ids:
            notes[i].append(f"bears on {target} ({s['seed_id']}, {s['result']})")

    for r in rows:
        r["note"] = join(*notes[r["id"]])
        for c in COLUMNS:
            if "\t" in r[c] or "\n" in r[c] or "\r" in r[c]:
                sys.exit(f"findings-seed: {r['id']} {c} holds a tab or a line break")
    return rows


def main():
    top = root()
    rows = build(top)
    if "--check" not in sys.argv[1:]:
        sys.stdout.write("\t".join(COLUMNS) + "\n")
        for r in rows:
            sys.stdout.write("\t".join(r[c] for c in COLUMNS) + "\n")
        return 0
    lines = open(os.path.join(top, "findings/ledger.tsv"), encoding="utf-8").read().split("\n")
    head = lines[0].split("\t")
    ledger = [dict(zip(head, ln.split("\t"))) for ln in lines[1:len(rows) + 1]]
    bad = [f"{r['id']} {c}" for r, l in zip(rows, ledger) for c in FOUND if r[c] != l.get(c)]
    if head != COLUMNS or len(ledger) != len(rows) or bad:
        print(f"findings-seed: the ledger's first {len(rows)} rows are not the seed: "
              + (", ".join(bad[:8]) or "shape"))
        return 1
    print(f"findings-seed: the ledger's first {len(rows)} rows are the seed, by their Found columns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
