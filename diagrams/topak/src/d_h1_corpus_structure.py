"""H1 — Corpus structure: the repository's layers, their precedence, how a change flows through them, and what
measures each one.

Amended 2026.11.17 against G12 and Batch 40 (the footer then; lib.AMENDED_G12).

Amended 2026.12.02, after G12 and before the next cut, because the tree gained a directory and three root documents
the diagram did not show: a row of cards below Layer 4 for `findings/` (`ledger.tsv`, `not-entered.tsv`, `passes/`
and `README.md`; built to ADR-0078, which is Proposed), `AI_SAFETY_README.md`, `AI_ALIGNMENT_README.md` and
`FUNDING.md`, and the root files the diagram had never drawn; and two rows in section 4's layout table. Nothing
else is changed: every statement of G12 stands as drawn. What the new parts say is compared with the files at the
pin when the diagram is built (`_check`).

Brought the same day from `1f9bdc0` to the pin `532ea06`, where the ledger holds 41 more rows, from a seventh later
derived document (`LEDGER`, `LEDGER_PARTS`, `LATER_SOURCES`). The commit the new parts name is the pin's, read from
`lib.PIN_LINKS`.

Brought on 2026.12.06 to the pin `2b4530a`, where the ledger holds one more row, FL-0984, found in session with no
document (`IN_SESSION`, a fourth part of `LEDGER_PARTS`).

Amended 2026.12.04, with the family's pin, because the tree gained a directory at its top level: `editor/`, a
prototype editor for workflow files, a first slice of what ADR-0082 (Proposed) describes. It gets a card in the row
below Layer 4 and a row in section 4's layout table, both from `editor/README.md`. Nothing else is changed, and the
ledger's counts are the ones read on 2026.12.02, compared again at this pin.

Amended 2026.12.07, with the family's pin, because the root `README.md` gained a row for `findings/` in its layout
table and a section of commands for the ledger's tools. The `findings/` row of section 4 said `README.md` had no
row for it; it now says the row is there since that day (`README_FINDINGS_ROW`, compared in `_check`). Nothing else
is changed: `README.md` still names none of the three root documents and has no row for `editor/`.

Brought on 2026.12.08 to the pin `31a657c`, where the ledger holds eight more rows, FL-0985 to FL-0992, found in
session building the scripted cell Observer (`IN_SESSION` now spans FL-0984 to FL-0992, two sessions). Nothing else
is changed.

Brought on 2026.12.09 to the pin `854616d`, where the ledger holds six more rows, FL-0993 to FL-0998, found in session
building the Reader's facts (`IN_SESSION` now spans FL-0984 to FL-0998, three sessions). Nothing else is changed.

Brought on 2026.12.11 to the pin `a784a81`, where the ledger holds four more rows, FL-0999 to FL-1002, from one more
later derived document (`LEDGER_PARTS`' later documents are now 154 rows of eight, `LATER_SOURCES`). Nothing else is
changed.

Brought the same day to the pin `2ee6e65`, where the ledger holds six more rows, FL-1003 to FL-1008, from another
(`LEDGER_PARTS`' later documents are now 160 rows of nine). The pin also takes in pull requests #76 and #111 and the
compose cluster of #105, none of which adds a top-level name. Nothing else is changed.

Brought on 2026.12.13 to the pin `60de43e`, where the ledger holds three more rows, FL-1009 to FL-1011, from two more
(`LEDGER_PARTS`' later documents are now 163 rows of eleven). The pin also takes in pull request #166, which adds no
top-level name. Nothing else is changed.

Amended 2026.12.14, with the family's pin, for Batch 42, which ratified ADR-0078 and ADR-0079 and, with them,
ADR-0029 A5: the `findings/` card, the `findings/` row of section 4, the region's label and the sources say that both
records are Accepted and that A5 is applied, and quote `findings/README.md` as it reads since the batch. No count of
the ledger moved. The footer carries lib.AMENDED_1214B. Nothing else is changed.

Brought on 2026.12.15 to the pin `7cd68c8`, where the ledger holds one more row, FL-1012, found in a session
(`IN_SESSION` now names two spans, and four sessions). The card's sentence on the passes, which still called ADR-0079
Proposed, says Accepted, as the rest of the diagram has since Batch 42. The footer carries lib.AMENDED_1215B.

Brought on 2026.12.16 to the pin `717d78b`, where the ledger holds 35 more rows, FL-1013 to FL-1047, from five more
later derived documents (`LEDGER_PARTS`' later documents are now 198 rows of sixteen), and `findings/not-entered.tsv`
three more lines. The pin also takes in pull request #181, which adds no top-level name. The footer carries
lib.AMENDED_1216. Nothing else is changed.

Amended 2026.12.16 against Genesis Checkpoint G13 and Theory of Operation revision 17, at the pin `18dbbcb`. G13 is the
first cut that measures `findings/` and `editor/`, and the first whose `manifests/EXCLUDE` names the three position
papers. The two directories keep their cards beside the layers, since neither is a record nor evidence a layer holds, and
the cards, section 4's rows and the note below them say what measures each. The chain gains G13 and revision 17; the
layer cards, section 3, every count of section 4, the manifest, status and tool tables and the two cards at the foot are
read again at G13. New in `_check`: the manifest table against `manifests/index.tsv`, the counts of `SHA256SUMS-G13` by
area (`G13_AREAS`), the module and workflow counts, and the sentences of G13 the numbers come from (`QUOTES`). The footer
carries lib.AMENDED_G13.

Amended 2026.12.17, with the family's pin, now `adba111`, for the fifth packaged skill, `checking-code-against-tla-specs`
(pull request #195), and its place in the root `README.md`. The card and section 4's row for `skills/` say five, and that
G13 measured the four it had (133 entries). New in `_check`: the skills at the pin (`SKILLS`), and `README.md` naming
each. The footer carries lib.AMENDED_1217. Nothing else is changed.

Amended 2027.01.01, with the family's pin, now `6c6b7de`, because `FUNDING.md` changed (pull request #207): its date
line is 2027.01.01, and its "As of" line still says none and adds that two applications for TOPAK have been submitted.
The card for `FUNDING.md` quotes both lines as they now read (`QUOTES`, compared in `_check`). What the file lists is
not drawn, as before. The footer carries lib.AMENDED_0101. Nothing else is changed."""
import re

import lib
import modules as M
import sources
from lib import Canvas, wrap, render_line, text_width

ID, SLUG = "H1", "corpus-structure"

# ------------------------------------------------------------------------------------------------------------------
# What the 2026.12.02 amendment expects the tree at the pin to say, compared both ways in _check(). A build that
# stops here names what to re-read; change a value only after reading it.
# the top level of the tree: what sections 1 and 4 drew before the amendment, and what the amendment adds
TOP_DRAWN_G12 = (".github", "README.md", "REVIEWERS_GUIDE_README.md", "checkpoints", "decisions", "derived",
                 "diagrams", "floor", "manifests", "mechanism", "narrative", "policies", "process", "skills", "slm",
                 "spec", "tools")
TOP_ADDED_SINCE = ("AI_ALIGNMENT_README.md", "AI_SAFETY_README.md", "FUNDING.md", "editor",      # not at lib.PIN_G12;
                   "findings")                                                               # `editor` 2026.12.04
TOP_NEVER_DRAWN = (".claude", ".gitignore", "ADOPTERS_GUIDE_README.md", "CODEOWNERS", "LICENSE", "LICENSE-DOCS",
                   "NOTICE", "SECURITY.md")                                                    # at lib.PIN_G12 too
# the row of README.md's layout table for `findings/`, since 2026.12.07; the names above it still has no word of
README_FINDINGS_ROW = ("| [`findings/`](findings/) | The findings ledger, the reasons for items not entered, and the "
                       "disposition passes ([README](findings/README.md)) |")
# the packaged skills, each named in README.md's row for `skills/`; the last came after G13, with SKILL_FILES_SINCE_G13 files
SKILLS = ("auditing-claims-against-evidence", "generating-corpus-diagrams", "writing-lean-encodings-and-proofs",
          "writing-tla-specs-and-proofs", "checking-code-against-tla-specs")
SKILL_FILES_SINCE_G13 = 33
README_NAMES_NONE_OF = ("AI_ALIGNMENT_README.md", "AI_SAFETY_README.md", "FUNDING.md", "editor")
FINDINGS_TOP = ("README.md", "ledger.tsv", "not-entered.tsv", "passes")
PASS_FILES = ("pass.txt", "presentation.md", "selection.txt", "sheet.tsv")
PASSES = ("2026.11.29-1", "2026.11.30-1", "2026.11.30-2", "2026.11.30-3", "2026.12.01-1", "2026.12.01-2",
          "2026.12.01-3", "2026.12.02-1", "2026.12.02-2")
LEDGER = {"rows": 1047, "first": "FL-0001", "last": "FL-1047", "applied": 87, "declined": 25, "carried": 162,
          "undecided": 773}
LEDGER_PARTS = {"seed": 829, "later documents": 198, "by hand": 4, "in session": 16}     # findings/README.md: the seed; rows after it
# the rows entered by hand, and their sources; every other row after the seed is from a later derived document
BY_HAND = ("FL-0939", "FL-0942", ("derived/topak-ai-control-reading-qwen-3.8-reasoning-2026.12.01.md",
                                  "derived/topak-ai-control-reading-qwen-3.8-reasoning-agentic-2026.12.01.md"))
LATER_SOURCES = 16     # six listed in the README's table, one each of five later paragraphs (2026.12.02, two of 2026.12.11,
#                        two of 2026.12.13), and five of the four paragraphs of 2026.12.16 (the first names two)
# the rows found in session, with no document (findings/README.md, "What gets a row"), and their source
IN_SESSION = ((("FL-0984", "FL-0998"), ("FL-1012", "FL-1012")),
              ("session 2026.12.06", "session 2026.12.08", "session 2026.12.09", "session 2026.12.15"))
NOT_ENTERED = 9                                                          # lines under the header
# sentences drawn in quotation marks, each to be found in its file (bold marks and line breaks aside)
QUOTES = {
    "findings/README.md": (
        "the one list of findings made against this repository: what was found, how each finding stands, and what "
        "the custodian decided about it",
        "ratified in Batch 42 (2026.12.14) and in force",
        "The dispositions written before that date were made under a rule that was not yet in force, and they stand",
        "it decides nothing about the design, and a row changes no record",
        "lists the items that are deliberately not rows, each with its reason",
        "A pass directory is not edited once it is on `main`",
        "They read form.",
        "The first 829 rows are the self review of 2026.11.11",
        "FL-0830 to FL-0938",
        "FL-0939 to FL-0942",
        "FL-0943 to FL-0983, entered 2026.12.02, are DF-1 to DF-41 of "
        "`derived/topak-diagram-batch-findings-2026.12.02.md`",
    ),
    "AI_SAFETY_README.md": (
        "# TOPAK — AI Safety Position",
        "2026.11.28, revised 2026.12.02 · DRAFT · a statement of position, not a record: it decides nothing, and "
        "where it and the records disagree, the records win",
        "The position is the custodian's to hold.",
    ),
    "AI_ALIGNMENT_README.md": (
        "# TOPAK — What it assumes about alignment, and where alignment work meets it",
        "2026.12.01 · DRAFT · a statement of position, not a record",
        "This paper is a companion to the [AI Safety Position](AI_SAFETY_README.md)",
        "TOPAK neither assumes alignment nor provides it.",
    ),
    "FUNDING.md": (
        "2027.01.01 · DRAFT · a statement of fact kept current by the custodian, not a record: it decides nothing",
        "This file lists every source of funding for TOPAK.",
        "As of 2027.01.01: none. TOPAK is self-funded by the custodian. Two applications for it have been submitted.",
    ),
    "ADOPTERS_GUIDE_README.md": (
        "WORK IN PROGRESS. FOR REVIEW AND GUIDANCE ONLY.",
        "2026.10.09 · DRAFT · written against Genesis Checkpoint G11",
    ),
    "editor/README.md": (
        "A prototype, not part of the reference and not a decision.",
        "It opens and saves `workflow.json` of kind `dag` or `mesh`, draws it, and runs the reference's own parse "
        "and load check on it in the page.",
        "It drafts and decides nothing",
        "Nothing here is ratified, nothing here runs in a plane, and nothing the mechanism does depends on it.",
        "`.github/workflows/editor.yml` runs the same commands when a change touches `editor/` or "
        "`mechanism/crates/topak-core`.",
    ),
    "SECURITY.md": ("# Security Policy", "Nothing here is deployable."),
    "NOTICE": ("This repository is dual-licensed by content type.",),
    "decisions/ADR-0078.md": ("### 4. A row has three parts, each with its own writer",
                              "### 7. Every checkpoint measures the ledger and states its counts"),
}
EXCLUDE_ROOT = ("^(LICENSE|LICENSE-DOCS|NOTICE|README\\.md|REVIEWERS_GUIDE_README\\.md|ADOPTERS_GUIDE_README\\.md|"
                "AI_SAFETY_README\\.md|AI_ALIGNMENT_README\\.md|FUNDING\\.md|SECURITY\\.md|CODEOWNERS|\\.gitignore)$")           # manifests/EXCLUDE, its first line
# what G13 measures, by area: the entries of manifests/SHA256SUMS-G13, as G13 §9 states them
G13 = "checkpoints/topak-genesis-checkpoint-G13-2026.12.16.md"
G13_AREAS = {"decisions": 85, "checkpoints": 14, "narrative": 12, "derived": 446, "spec": 381, "floor": 170,
             "process": 6, "manifests": 24, "tools": 72, "skills": 133, "findings": 39, "editor": 41}
G13_MEASURED_SINCE = ("editor", "findings")                              # of TOP_ADDED_SINCE; EXCLUDE names the others
MODULES = {"modules": 46, "proofs": 39}                                  # spec/*.tla at the pin: not proof modules, and *_proof.tla
WORKFLOWS = ("checks", "diagrams", "editor", "frozen-files", "pages", "release", "results", "sources")
REF_CUTS = 23                                                            # rows of kind `reference` in manifests/index.tsv
QUOTES[G13] = (
    "85 record files, numbered to 0086; nine added since G12.",
    "Twenty-eight amendments are pending, up from sixteen.",
    "Twenty-six depend on a Proposed record.",
    "39 proof modules, 18,015 obligations, every one proved, 36 certified",
    "Sixteen of the thirty-nine proof modules are of Proposed records, or of a draft no record carries.",
    "| Accepted (genesis) | 20 |", "| Accepted (genesis) · confirmation required | 27 | As at G12 |", "| Proposed | 34 |",
    "| Rows carried as named debt | 168 |", "| Rows with no disposition | 767, of 1,047 |",
    "No file under `floor/` or `policies/` changed.",
    "`SHA256SUMS-G13` · 1,423 entries",
    "`SHA256SUMS-REF-2026.12.16` fails two entries at today's tree, and should",
    "`SHA256SUMS-G12` fails forty-one entries at today's tree, by construction",
    "`mechanism/README.md` says 185 tests, and there are 189.",
    "ADR-0069 still calls ADR-0078 Proposed",
    "twenty-four modules under records have no rows in the binding table",
    "Five entries have no row in `derived/README.md`",
)
QUOTES["checkpoints/README.md"] = (
    "Current state of record: [Genesis Checkpoint G13]",
    "the manifest measures `findings/`, as ADR-0078 requires, and `editor/`, at the custodian's decision",
)
QUOTES["decisions/ADR-0046.md"] = ("The defects are not reported upstream yet",)
QUOTES["README.md"] = ("The build pinned has two known unsound cases",)
QUOTES["mechanism/README.md"] = ("# 185 tests (2026.12.09)",)
QUOTES["decisions/README.md"] = ("| Record | Title | Status at G13 | Superseded by |",)
QUOTES["narrative/theory-of-operation.md"] = ("revision 17 · narrative only · cut from Genesis Checkpoint G13",)
QUOTES["narrative/architecture-description.md"] = ("revision 5 · DRAFT",)
FINDINGS_TOOLS = ("findings-lint.py", "findings-present.py", "findings-rows.py", "findings-seed.py",
                  "findings-sheet.py")


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


def _check():
    """Compare what the 2026.12.02 amendment draws with the tree at the pin."""
    pin = M.pin()
    top = {f.split("/")[0] for f in pin.files}
    _need(top == set(TOP_DRAWN_G12) | set(TOP_ADDED_SINCE) | set(TOP_NEVER_DRAWN),
          f"the top level at the pin is {sorted(top)}: `git ls-tree --name-only` and compare with the three lists")
    old = {f.split("/")[0] for f in sources.at(lib.PIN_G12).files}
    _need(top - old == set(TOP_ADDED_SINCE) and not old - top,
          f"the top level gained {sorted(top - old)} and lost {sorted(old - top)} since lib.PIN_G12")
    fnd = sorted(f for f in pin.files if f.startswith("findings/"))
    _need({f.split("/")[1] for f in fnd} == set(FINDINGS_TOP), "findings/ holds other than FINDINGS_TOP")
    passes = {}
    for f in fnd:
        parts = f.split("/")
        if parts[1] == "passes":
            _need(len(parts) == 4, f"{f}: not a file of a pass directory")
            passes.setdefault(parts[2], []).append(parts[3])
    _need(tuple(sorted(passes)) == PASSES, f"findings/passes/ holds {sorted(passes)}")
    for k, v in passes.items():
        _need(tuple(sorted(v)) == PASS_FILES, f"findings/passes/{k} holds {sorted(v)}")
    rows = [ln.split("\t") for ln in M.text("findings/ledger.tsv").split("\n") if ln]
    head, rows = rows[0], rows[1:]
    _need(head[0] == "id" and head[13] == "disposition" and len(head) == 18, "findings/ledger.tsv: the header moved")
    disp = [r[13] for r in rows]
    got = {"rows": len(rows), "first": rows[0][0], "last": rows[-1][0], "applied": disp.count("applied"),
           "declined": disp.count("declined"), "carried": disp.count("carried"), "undecided": disp.count("")}
    _need(got == LEDGER, f"findings/ledger.tsv counts {got}, recorded {LEDGER}")
    _need(sum(LEDGER_PARTS.values()) == LEDGER["rows"], "LEDGER_PARTS does not add up to the ledger's rows")
    after = rows[LEDGER_PARTS["seed"]:]
    hand = [r for r in after if BY_HAND[0] <= r[0] <= BY_HAND[1]]
    sess = [r for r in after if any(a <= r[0] <= b for a, b in IN_SESSION[0])]
    later = [r for r in after if not BY_HAND[0] <= r[0] <= BY_HAND[1] and r not in sess]
    parts = {"seed": LEDGER_PARTS["seed"], "later documents": len(later), "by hand": len(hand),
             "in session": len(sess)}
    _need(parts == LEDGER_PARTS, f"findings/ledger.tsv: its rows fall into {parts}, recorded {LEDGER_PARTS}")
    _need({r[2] for r in hand} == set(BY_HAND[2]),
          "findings/ledger.tsv: the sources of the rows entered by hand moved")
    _need({r[2] for r in sess} == set(IN_SESSION[1]),
          "findings/ledger.tsv: the source of the rows found in session moved")
    srcs = sorted({r[2] for r in later})
    _need(len(srcs) == LATER_SOURCES and all(x.startswith("derived/") for x in srcs),
          f"findings/ledger.tsv: the rows after the seed that are not by hand are from {srcs}, recorded "
          f"{LATER_SOURCES} derived documents")
    ne = [ln for ln in M.text("findings/not-entered.tsv").split("\n") if ln]
    _need(ne[0].split("\t") == ["source", "source_id", "reason"] and len(ne) - 1 == NOT_ENTERED,
          f"findings/not-entered.tsv has {len(ne) - 1} lines under its header, recorded {NOT_ENTERED}")
    for rel, quotes in QUOTES.items():
        flat = re.sub(r"\s+", " ", M.text(rel).replace("**", ""))
        for q in quotes:
            _need(q in flat, f"{rel} no longer says {q!r}")
    _need(M.text("manifests/EXCLUDE").split("\n")[0] == EXCLUDE_ROOT, "manifests/EXCLUDE: its first line moved")
    ex = M.text("manifests/EXCLUDE")
    for name in TOP_ADDED_SINCE:
        _need((name.split(".")[0] in ex) == (name not in G13_MEASURED_SINCE), f"manifests/EXCLUDE and {name}")
    g13 = [ln.split("  ", 1)[1] for ln in M.text("manifests/SHA256SUMS-G13").split("\n") if ln]
    areas = {}
    for f in g13:
        areas[f.split("/")[0]] = areas.get(f.split("/")[0], 0) + 1
    _need(areas == G13_AREAS, f"SHA256SUMS-G13 holds {areas}, recorded {G13_AREAS}")
    tla = [f for f in pin.files if re.fullmatch(r"spec/\w+\.tla", f)]
    proofs = [f for f in tla if f.endswith("_proof.tla")]
    _need({"modules": len(tla) - len(proofs), "proofs": len(proofs)} == MODULES,
          f"spec/ holds {len(tla) - len(proofs)} modules and {len(proofs)} proof modules, recorded {MODULES}")
    wf = tuple(sorted(f[18:-4] for f in pin.files if f.startswith(".github/workflows/")))
    _need(wf == WORKFLOWS, f".github/workflows/ holds {wf}")
    _need(len([f for f in pin.files if f.startswith("decisions/ADR-")]) == G13_AREAS["decisions"], "decisions/: count")
    g12 = M.text("manifests/SHA256SUMS-G12")
    for name in TOP_ADDED_SINCE:
        _need(f"  {name}" not in g12, f"SHA256SUMS-G12 measures {name}")
    readme = M.text("README.md")
    _need(set(README_NAMES_NONE_OF) | {"findings"} == set(TOP_ADDED_SINCE), "README_NAMES_NONE_OF: not TOP_ADDED_SINCE")
    for name in README_NAMES_NONE_OF:
        _need(name not in readme, f"README.md now names {name}: re-read it, and the rows of the layout table")
    _need(readme.count(README_FINDINGS_ROW + "\n") == 1, "README.md: its layout row for findings/ moved")
    here = {f.split("/")[1] for f in M.pin().files if f.startswith("skills/")}
    _need(here == set(SKILLS), f"skills/ holds {sorted(here)}, not SKILLS")
    for name in SKILLS:
        _need(f"(skills/{name}/README.md)" in readme, f"README.md's row for skills/ does not name {name}")
    n5 = sum(f.startswith(f"skills/{SKILLS[-1]}/") for f in M.pin().files)
    _need(n5 == SKILL_FILES_SINCE_G13, f"skills/{SKILLS[-1]} holds {n5} files")
    _need(tuple(sorted(f[6:] for f in pin.files if f.startswith("tools/findings-"))) == FINDINGS_TOOLS,
          "tools/findings-*: other than FINDINGS_TOOLS")
    chk = M.text(".github/workflows/checks.yml")
    for t in FINDINGS_TOOLS[:4]:
        _need(f"tools/{t} " in chk, f".github/workflows/checks.yml does not run tools/{t}")
    _need(f"tools/{FINDINGS_TOOLS[4]}" not in chk, "checks.yml now runs the sheet tool")
    a78 = M.text("decisions/ADR-0078.md")
    _need(re.search(r"^\*\*Status:\*\* Accepted \(genesis\) · 2026\.12\.14 ⟨B42⟩$", a78, re.M), "ADR-0078: Status line")
    _need(re.search(r"^\*\*Status:\*\* Accepted \(genesis\) · 2026\.12\.14 ⟨B42⟩$", M.text("decisions/ADR-0079.md"), re.M),
          "ADR-0079: Status line")
    _need("**Pending:** A5, drafted 2026.11.28, with ADR-0078: §7's debt ledger gains a line for the findings ledger, "
          "ratified 2026.12.14 (Batch 42) and applied inline ⟨B42⟩." in M.text("decisions/ADR-0029.md"),
          "ADR-0029: Pending line")
    _need(len(M.text("CODEOWNERS").strip().split("\n")) == 1, "CODEOWNERS is no longer one line")
    _need(re.search(r"^\*\*Status:\*\* Proposed · 2026\.12\.04$", M.text("decisions/ADR-0082.md"), re.M),
          "ADR-0082: Status line")
    _need(".github/workflows/editor.yml" in pin.files, ".github/workflows/editor.yml is not tracked at the pin")


def _check_index(idx):
    """Compare the manifest table (name, kind, cut, commit, entries, verified) with manifests/index.tsv."""
    rows = [ln.split("\t") for ln in M.text("manifests/index.tsv").split("\n") if ln][1:]
    want = [(r[0], r[1], r[2][5:], r[3], r[4], r[5]) for r in rows]
    got = [("SHA256SUMS" + r[0].strip("`").replace("SHA256SUMS", ""), r[1], r[2], r[3].strip("`").replace("—", "-"),
            r[4], r[5].replace("—", "-")) for r in idx]
    _need(got == want, f"the manifest table and manifests/index.tsv differ: {sorted(set(got) ^ set(want))}")
    _need(sum(r[1] == "reference" for r in rows) == REF_CUTS, "manifests/index.tsv: REF_CUTS")


def build():
    _check()
    c = Canvas(ID, "The corpus: layers, precedence, and how a change moves through them",
               "TOPAK is a design corpus in its genesis phase. The checkpoint is the state of record and wins over the "
               "narrative; records are immutable after ratification except by typed History rows; the narrative and "
               "the glossary are cut with each checkpoint; derived analyses are dated and frozen; specifications, the "
               "floor, the reference and the rehearsal are evidence; manifests measure every cut at the commit it "
               "measured, and the reference pins what it follows.",
               3200,
               "README.md; checkpoints/README.md; narrative/README.md; decisions/README.md; derived/README.md; "
               "manifests/README.md, manifests/index.tsv, manifests/EXCLUDE; process/README.md; spec/README.md; "
               "floor/README.md, floor/proposed/README.md; mechanism/README.md, mechanism/corpus-pins.sha256; slm/README.md; "
               "tools/check-refs.py; the headers of checkpoints G1–G13; G9 §9; G10 header, §1, §5, §9; G11 header, §1, "
               "§1.1, §1.2, §2.2, §2.9, §3, §5, §6, §7 (items 12, 14, 73, 76, 86, 90, 91, 98, 99, 100), §9; G12 header, §1, "
               "§1.1, §1.2, §2.2, §2.3, §2.6, §2.9, §3, §5, §6, §7 (items 12, 14, 76, 90, 99, 100, 103, 104, 109, 113, "
               "114, 120), §8, §9; G13 header, §1, §1.1, §1.2, §2.2, §2.3, §2.6, §2.9, §3, §4, §5, §6, §7 (items 12, 14, 76, "
               "90, 91, 98, 99, 103, 104, 113, 114, 123, 127, 130), §8, §9; ADR-0029 A4, A5; ADR-0030 A3; ADR-0033 A9–A23, "
               "R14, B40, B41 and B43 History and the Pending line; ADR-0037 B41; ADR-0046 A1, A3, A4 (pending); narrative/glossary.md and narrative/architecture-description.md headers; "
               "git log 44ff854 … 18dbbcb; git tags G10 to G13, ToO-rev14 to ToO-rev17, glossary-2026.10.05, "
               "glossary-2026.10.09, glossary-2026.11.16, REF-2026.10.05 … f, REF-2026.10.08, REF-2026.10.09, "
               "REF-2026.11.16, REF-2026.11.16b, REF-2026.12.08, -09, -16; ToO rev 17 header and Appendix M; ADR-0053 (B36) "
               "§4, §6; tools/LEAN-PIN, TLA-PIN, TLAPS-PIN, OPA-PIN, TLA-KIT-PIN, opa, check-proofs.sh, findings-*.py; "
               "spec/lean/README.md, mechanism/lean/README.md, floor/lean/README.md; the tree at " + lib.PIN_LINKS[:7] + ": "
               "spec/*.tla, tools/, skills/, .github/workflows/, .github/rulesets/README.md; checkpoints/README.md; "
               "shasum -c of SHA256SUMS-G11, -G12, -G13 and -REF-2026.11.16 to -REF-2026.12.16 at 18dbbcb; the tree's top "
               "level at " + lib.PIN_LINKS[:7] + " and at "
               "4cbb883; findings/README.md, findings/ledger.tsv, findings/not-entered.tsv, findings/passes/; "
               "ADR-0078 and ADR-0079 (both Accepted, Batch 42), each Status line, and ADR-0078 §4, §7; ADR-0029 Pending line (A5); "
               "AI_SAFETY_README.md, AI_ALIGNMENT_README.md, FUNDING.md, ADOPTERS_GUIDE_README.md, SECURITY.md and "
               "NOTICE, their first lines; CODEOWNERS; manifests/EXCLUDE; manifests/SHA256SUMS-G12; "
               "manifests/SHA256SUMS-G13; .github/workflows/checks.yml; editor/README.md; ADR-0082 (Proposed) Status line")
    c.note = lib.AMENDED_0101
    X0, X1 = c.x0, c.x1
    W = X1 - X0
    y = c.y

    # ================================================================ 1. precedence
    y += c.heading(X0, y, "1 · Precedence: who wins, who explains, who is evidence, who measures", size=22)
    y += 16
    G = 30

    def row(y, items, region_label, region_acc, pad=26, size=14, rdash=None):
        n = len(items)
        cw = (W - 2 * pad - G * (n - 1)) / n
        h = max(c.card(0, 0, cw, t, b, accent=a, draw=False, size=size, status=s, status_extra=se)
                for t, b, a, s, se in items)
        top = y
        yy = y + 36
        xs = []
        for i, (t, b, a, s, se) in enumerate(items):
            x = X0 + pad + i * (cw + G)
            c.card(x, yy, cw, t, b, accent=a, h=h, size=size, status=s, status_extra=se)
            xs.append((x, cw))
        bottom = yy + h + 22
        c.region(X0, top, W, bottom - top, region_label, region_acc, dash=rdash, sw=2, size=15)
        return bottom, yy, h, xs

    b1, cy1, ch1, xs1 = row(y, [
        ("`checkpoints/`: the state of record", [
            "**Current: Genesis Checkpoint G13** (2026.12.16, tag `G13`). Each checkpoint is **one cut, never "
            "revised**: what each record says, what was ratified and by whom, what is owed, what is open, and the "
            "manifest that measures it. G13 is the first that **measures the findings ledger** and carries its counts as "
            "debt, and the first at which **an Observer in the reference reads what it watches** (G13 header).",
            "Where the narrative and the checkpoint disagree, **the checkpoint wins**. G13 names ToO revision 16 as "
            "standing, not revised at G13, and behind it on four batches (40 to 43), the reference's read path and "
            "scripted Observer, the findings ledger, the prover's third unsound case and seven Proposed records (items "
            "14, 123); revision 17 is cut against G13 afterwards.",
            "`checkpoints/README.md` names G13, lists errata to frozen checkpoints, and holds the 2026.09.30 layout map, "
            "the one place stale paths resolve.",
        ], "blue", None, ""),
    ], "Layer 1 · state of record", "blue")
    y = b1 + 60

    b2, cy2, ch2, xs2 = row(y, [
        ("`decisions/`: the records", [
            "ADR-0001 onward, one file each, numbered in the order settled; **85 files**, to ADR-0086, ADR-0014 "
            "reserved; nine added since G12, of which ADR-0078 and ADR-0079 are accepted and seven Proposed (G13 §1.1). "
            "**Twenty-eight amendments are pending**: twenty-six on a Proposed record, and ADR-0046 A4 and ADR-0045 A7 "
            "on an expert review.",
            "**Never edited after ratification** except by a typed History row: an amendment, an erratum, a revision "
            "before ratification, a dependent entry, or a withdrawal (ADR-0026 W1).",
            "[[blue|Provisional]] since Batch 34: ratified, in force, subject to redesign, saying what it lacked "
            "(ADR-0029 A4): ADR-0050, ADR-0052 and four amendments that depend on them; as at G12 (G13 §1.2).",
            "`decisions/README.md` gives status at G13 and is a convenience; the checkpoint is the state of record.",
        ], "blue", "accepted", "C1–C4 marked"),
        ("`narrative/`: the living layer", [
            "`theory-of-operation.md`, the head: **revision 17** (2026.12.16, tag `ToO-rev17`), cut against G13; "
            "**revision 16**, against G12, stands at G13 and is what G13's manifest measures. A revision is an edit, a "
            "Changes appendix, a commit and a tag.",
            "`glossary.md`, revised in place and tagged `glossary-<date>`; 2026.12.16 against G13 (tag `glossary-2026.12.16`).",
            "`architecture-description.md`: **a draft**, revision 5 against G13, untagged; an arc42 index over the "
            "records that decides nothing. G10 to G13 measure revisions 1 to 4 (`narrative/README.md`).",
            "`revisions/`: a **closed archive** of the dated revisions before the cut (09.10 to rev 9).",
        ], "violet", None, ""),
        ("`derived/`: dated, frozen", [
            "One-shot analyses, reviews and assessments. **A derived document is never revised; a new one is "
            "written.** 446 entries in G13's manifest: G12's 287, thirty-one dated documents and 128 files in nine "
            "directories (G13 §9). Five entries have no row in `derived/README.md` (G13 item 12).",
            "Ten accepted records cite files here by path in their provenance notes, so names do not change.",
            "The 09.17 and 09.26 glossaries stay here, frozen, because records cite them.",
        ], "grey", None, ""),
    ], "Layer 2 · the decisions, and what explains them", "blue", rdash="10 6")
    y = b2 + 60

    b3, cy3, ch3, xs3 = row(y, [
        ("`spec/`", ["TLA+ modules **checked** in TLC at small constants, with run scripts and dated results: "
                     "**forty-six** that are not proof modules, `Paxos` and `PaxosTrace` among them (checked, not "
                     "proved; ADR-0033 A20); **thirty-nine** `*_proof.tla` modules, 18,015 obligations **proved**, "
                     "**thirty-six certified**, sixteen of the thirty-nine under Proposed records or none (G13 §2.9, "
                     "§8; `proof-certification.md`); `lean/`, fifteen of them **proved in Lean** too, unchanged (§2.9). "
                     "Cited modules are frozen; a successor takes `_A1`; liveness is an extension, `_live`.",
                     "`theorem-premise-binding.md` (DRAFT): no rows for twenty-four modules (G13 item 90)."],
         "teal", None, ""),
        ("`floor/`", ["The genesis floor in Cedar, DRAFT, the text the stages are built from. `floor/proposed/`: "
                      "four gated stages; the floor in force is `emergency` (28 policies, 107 cases); the reference "
                      "links `workflow` (30, 123), which is Proposed and not in force. No file under `floor/` changed "
                      "since G12 (G13 §2.2).", "Ratified when the bootstrap reviewer finds it fit. Values are "
                      "placeholders."],
         "violet", "genprov", "ADR-0030 A3"),
        ("`policies/`", ["Rego bundle-tier policies and tests (the bundle entrypoint is `policies/bundle.rego`).",
                         "Measured with `mechanism/` by the reference manifests; no file changed since G12 "
                         "(G13 §2.2)."],
         "teal", None, ""),
        ("`mechanism/`", ["Rust reference implementation of the admit path and the consensus log. **A reference, not a "
                          "deployment**; evidence, not the verified object (ADR-0033). Rebuilt in five stages on "
                          "2026.10.05, built to two Proposed records on 2026.10.08. Since G12: a **scripted cell Observer** that reads "
                          "its cell's rounds through the mechanism, by fixed rules and not a model (A21); the Reader's "
                          "facts (A22); a bound on each Run tool call, and the reference in containers (A23). Measured "
                          "at this cut by A23 (`72fbdda`), ratified in Batch 43; **189 tests** (G13 §1, §3).",
                          "Read `GAPS-AND-ASSUMPTIONS.md` first: **not a corpus record**."], "teal", "built", ""),
        ("`slm/`", ["Small-model pre-training and the ADR-0035 §8 lineage rehearsal. **Not a corpus record.**",
                    "Proves the pipeline and the rule's mechanics, not the guarantee. A compiled occupant runs at "
                    "rung 1 on DEV rules, with a Reader beside it since 2026.12.09, a run ADR-0037 B41 cites; no manifest "
                    "measures either (G13 §2.3, §9)."],
         "amber", None, ""),
    ], "Layer 3 · evidence", "teal", size=13.5)
    y = b3 + 60

    b4, cy4, ch4, xs4 = row(y, [
        ("`manifests/`", ["`SHA256SUMS-*`, each cut at one commit. **Verify a manifest against the tree it measured**, "
                          "not today's: `index.tsv` names the commit. Checkpoint, reference, rehearsal, historical "
                          "kinds (table in §4).", "`EXCLUDE` states the cut rule once."], "grey", None, ""),
        ("`tools/`", ["`verify-manifest.sh --all`, `check-refs.py`, `cut-manifest.sh`; `tlc`, `tlc-workers`, "
                      "`tlapm`, `opa`; the installers; `lean-report.sh`, `lean-sync.sh`; the pins and the CI scripts; "
                      "the five `findings-*.py`.", "Measured deliberately: `tla2tools.jar` "
                      "(T-0045-29), `tools/cpc/` (T-0045-14), the five pin files, the CI scripts, the `opa` wrapper and "
                      "the findings tools (G13 §9: 72). The other wrappers and the installers are excluded; the prover, "
                      "the OPA binary and the Lean toolchain are not tracked."],
         "grey", None, ""),
        ("`process/`", ["One-time logs of the genesis cleanup, 2026.09.15 to 09.17: the freeze, the recovery, the "
                        "fold, the normalization, two narrative logs.", "**Nothing is added here after the cut.**"],
         "grey", None, ""),
        ("`skills/` and `.github/`", ["`skills/`: five project skills packaged as plugins (TLA+ specifications and "
                                      "proofs, Lean encodings and proofs, auditing claims against evidence, generating "
                                      "these diagrams, and since 2026.12.17 checking code against TLA+ specifications); "
                                      "**133 entries** at G13, for the first four (G13 §9); `.claude/` stays "
                                      "excluded.", "`.github/`: eight workflows (`checks`, `frozen-files`, `results`, "
                                      "`sources`, `editor`, and `diagrams`, `release` and `pages` for the diagrams), "
                                      "`scripts/frozen-files.py`, five rulesets, `CONTRIBUTING.md`, on "
                                      "[[amber|ADR-0069 §10.2, Proposed]]; excluded. **CI gates nothing** (G13 §8)."],
         "grey", None, ""),
        ("`diagrams/`", ["Diagrams and their generators, this one among them.", "Excluded from every checkpoint "
                         "manifest (`EXCLUDE`: `^diagrams/`). Drawn from the records; not one. Whether to measure "
                         "them is G13 item 76, open. The family is 85, regenerated in CI at a pinned commit and "
                         "released by tag, `diagrams-v<n>` (G13 §5)."], "grey", None, ""),
    ], "Layer 4 · integrity, tooling and history", "grey", rdash="10 6", size=13.5)
    y = b4 + 30

    # arrows between layers, with labels
    def down(x, ya, yb, acc, label, dash=None, lpos=0.5):
        c.arrow([(x, ya), (x, yb)], acc, dash=dash, label=label, lpos=0.36, sw=2.2)
    cx_ = X0 + W / 2
    down(X0 + W * 0.18, b1 + 2, b1 + 60 + 34, "blue", "states each record's status; wins on conflict")
    down(X0 + W * 0.5, b1 + 2, b1 + 60 + 34, "violet", "narrative cut from the checkpoint", "7 5")
    down(X0 + W * 0.82, b1 + 2, b1 + 60 + 34, "grey", "measured by its manifest")
    down(X0 + W * 0.18, b2 + 2, b2 + 60 + 34, "teal", "records cite modules and runs by digest")
    down(X0 + W * 0.5, b2 + 2, b2 + 60 + 34, "teal", "`corpus-pins.sha256`: the reference pins records")
    down(X0 + W * 0.82, b2 + 2, b2 + 60 + 34, "grey", "ADR-0033 addenda cite REF manifests")
    down(X0 + W * 0.18, b3 + 2, b3 + 60 + 34, "grey", "measured by checkpoint, REF and SLM manifests")
    down(X0 + W * 0.82, b3 + 2, b3 + 60 + 34, "grey", "`check-refs.py` checks every cited path")
    y += 30
    y = beside_the_layers(c, X0, y, W) + 50

    # ================================================================ 2. checkpoint chain and narrative revisions
    y += c.heading(X0, y, "2 · The checkpoint chain G1 → G13, and the narrative beside it", size=22)
    y += 10
    dates = ["09.10", "09.11", "09.12", "09.15", "09.23", "09.25", "09.28", "09.29", "09.30", "10.01", "10.02",
             "10.02b", "10.05", "10.09", "11.16", "12.16"]
    tg = 22
    cw = (W - tg * (len(dates) - 1)) / len(dates)
    step = cw + tg
    pos = {d: X0 + cw / 2 + i * step for i, d in enumerate(dates)}
    cps = [
        ("G1", "09.15", "cleanup step 5; supersedes corpus manifest v1", "49", "29 at `8fdbe97` (pre-git)"),
        ("G2", "09.23", "narrative: rev 6", "64", "60 at `8fdbe97` (pre-git)"),
        ("G3", "09.25", "narrative: rev 6, rev 7 owed", "86", "86 at `27ea3ff`"),
        ("G4", "09.28", "narrative: rev 8, cut with it", "108", "108 at `7542730`"),
        ("G5", "09.29", "narrative: rev 9, cut with it", "130", "130 at `64e5413`"),
        ("G6", "09.30", "narrative: rev 10, cut with it; cut before the reorganization", "159",
         "159 at `5244aab`; first with the TLC jar"),
        ("G7", "10.01", "rev 10 stands, not revised at G7; first cut under the new layout", "336",
         "336 at `97d1b81`; measures `tools/cpc/`"),
        ("G8", "10.02", "rev 11 stands, not revised at G8; first with proofs and a prover row (ADR-0046)", "372",
         "372 at `1151832`"),
        ("G9", "10.02b", "rev 12 stands, not revised at G9; first with a lease above rung 0 at the reference", "392",
         "392 at `97a61e8`"),
        ("G10", "10.05", "rev 13 stands, not revised at G10; first with a provisional record and a "
         "genesis-provisional floor", "499", "499 at `029a31b`"),
        ("G11", "10.09", "rev 14 stands, not revised at G11; first with two deductive methods and a known defect in a "
         "trust root", "604", "604 at `ce8f460`"),
        ("G12", "11.16", "rev 15 stands, not revised at G12; first with the prover's cases reported upstream, and "
         "with proof modules under Proposed records only; `skills/` measured", "1100", "1100 at `0a1bc8d`"),
        ("G13", "12.16", "rev 16 stands, not revised at G13; first to measure the findings ledger and state its counts; "
         "`findings/` and `editor/` measured", "1423", "1423 at `618ef9c`"),
    ]
    # axis, below the tallest checkpoint card
    hs = max(c.card(0, 0, cw, f"{nm} · 2026.{dd[:5]}", [nt, f"`SHA256SUMS-{nm}`: {nn} entries; verifies {vv}"],
                    size=13, tsize=15, bullets=False, draw=False) for nm, dd, nt, nn, vv in cps)
    ay = y + hs + 40
    c.line(X0 + 20, ay, X1 - 20, ay, "muted", 2)
    for d in dates:
        c.line(pos[d], ay - 6, pos[d], ay + 6, "muted", 2)
        c.text(pos[d], ay + 26, "2026." + d[:5], 13, "muted", anchor="middle", bold=True)
    prev = None
    for name, d, note, n, ver in cps:
        x = pos[d] - cw / 2
        x = max(X0, min(x, X1 - cw))
        acc = "blue"
        h = c.card(x, y, cw, f"{name} · 2026.{d[:5]}", [note, f"`SHA256SUMS-{name}`: {n} entries; verifies {ver}"],
                   accent=acc, size=13, tsize=15, bullets=False, tint=(name == "G13"), draw=False)
        c.card(x, y, cw, f"{name} · 2026.{d[:5]}", [note, f"`SHA256SUMS-{name}`: {n} entries; verifies {ver}"],
               accent=acc, size=13, tsize=15, bullets=False, tint=(name == "G13"), h=hs)
        c.line(pos[d], y + hs, pos[d], ay - 8, "blue", 2, dash="3 3")
        if prev:
            c.arrow([(prev + 2, y + 26), (x - 3, y + 26)], "blue", sw=2)
        prev = x + cw
    c.card(X0, y, 3 * cw + 2 * tg, "Before G1", [
        "The first cut of all is the v1 corpus manifest (2026.09.15). Until G1 the Theory of Operation carried the "
        "state of record itself: G1 superseded manifest v1 in full and, as state of record, the 09.15 ToO rev 4's "
        "ledger, ADR log, open list, genesis plan and next steps; rev 4 stayed in force as narrative (G1 header).",
    ], accent="grey", size=13.5, bullets=False, h=hs, dash="6 4")
    c.pill(X1 - 4, y - 32, "G13: current state of record", "blue", 12.5, solid=True, anchor="end")
    # narrative revisions below the axis
    ny = ay + 52
    revs = [("09.10", "ToO 2026.09.10"), ("09.11", "ToO 09.11"), ("09.12", "ToO 09.12"),
            ("09.15", "ToO 09.15 and rev 5"), ("09.23", "rev 6"), ("09.25", "rev 7"), ("09.28", "rev 8"),
            ("09.29", "rev 9"), ("09.30", "rev 10 (the head's bytes at the cut; tag `ToO-rev10`)"),
            ("10.01", "**rev 11**: the first revision made as an edit; cut from G7 (tag `ToO-rev11`)"),
            ("10.02", "**rev 12**, against G8 (G8 item 72; tag `ToO-rev12`): MAP 2.3 struck; the words proved and "
                      "checked"),
            ("10.02b", "**rev 13**, against G9 (tag `ToO-rev13`): leases above rung 0; measured by G10"),
            ("10.05", "**rev 14**, against G10 (tag `ToO-rev14`): labels, operators, break-glass; measured by G11"),
            ("10.09", "**rev 15**, against G11 (tag `ToO-rev15`): workflows, liveness, Lean; measured by G12"),
            ("11.16", "**rev 16**, against G12 (tag `ToO-rev16`): Batches 38, 39; the upstream report; `Workflow` and "
                      "`Mesh` proved; measured by G13"),
            ("12.16", "**rev 17**, the head, against G13 (tag `ToO-rev17`): Batches 40 to 43; an Observer that reads; the "
                      "ledger; the third unsound case; seven Proposed records (Appendix M)")]
    heads = ("09.30", "10.01", "10.02", "10.02b", "10.05", "10.09", "11.16", "12.16")
    hr = max(c.card(0, 0, cw, None, [lab + ("" if d in heads else " · `narrative/revisions/`")], size=13,
                    bullets=False, draw=False) for d, lab in revs)
    for d, lab in revs:
        x = pos[d] - cw / 2
        x = max(X0, min(x, X1 - cw))
        head = d in heads
        c.line(pos[d], ay + 34, pos[d], ny, "violet", 1.6, dash="3 3")
        c.card(x, ny, cw, None, [lab + ("" if head else " · `narrative/revisions/`")], accent="violet",
               size=13, bullets=False, tint=head, h=hr, dash=None if head else "6 4")
    c.text(X0, ny + hr + 32, "Narrative revisions (violet): the nine dated files before the cut sit in `narrative/revisions/`, "
           "byte-identical moves, six of them from before git; revisions 7 to 17 are tagged `ToO-rev7` … `ToO-rev17`.",
           14, "muted")
    y = ny + hr + 62

    # ================================================================ 3. how a change flows
    y += c.heading(X0, y, "3 · How a change moves through the corpus", size=22)
    y += 12
    steps = [
        ("1 · Draft", ["A record is drafted and revised **in place** while Proposed: History rows R1, R2 …, each "
                       "\"Applied — Proposed record, revised in place\".", "Status: Proposed (ADR-0035, 0036, 0051, 0054 to "
                       "0077, 0080 to 0086; ADR-0022 §6; G13 §1.1)."], "amber", "proposed", ""),
        ("2 · Ratify, in a batch", ["The genesis custodian ratifies under ADR-0029 §2, in numbered batches (G9: "
                                    "Batch 26; G10: Batches 27–35, on two days; G11: 36 and 37; G12: 38 and 39; "
                                    "G13: 40 to 43).", "Accepted (genesis); a "
                                    "confirmation-required marker C1–C4 when the first post-bootstrap quorum must review "
                                    "it (ADR-0029 §4); **provisional** when it did not meet its own ratification "
                                    "condition and says what it lacked (A4)."],
         "blue", "accepted", "C1–C4 · or provisional"),
        ("3 · After ratification", ["Only typed History rows: an **amendment** (A1 …), an **erratum** (E1 …), or a "
                                    "**dependent entry** (B22 …) when another record's ratification touches it.",
                                    "A dependent amendment is drafted to be applied as marked, beside the text it "
                                    "changes (G10 §5); twenty-eight are pending at G13, twenty-six of them on "
                                    "Proposed records. A pending amendment may be **withdrawn** "
                                    "(ADR-0026 W1)."], "blue", None, ""),
        ("4 · Checkpoint cut", ["Gn supersedes Gn−1 as the state of record: ratifications, ledger, open list. "
                                "`tools/cut-manifest.sh` cuts `SHA256SUMS-Gn` under `EXCLUDE`; `index.tsv` gains a "
                                "row naming the commit; a tag `Gn`. From G13 its §4 states the findings ledger's digest "
                                "and two counts ([[blue|ADR-0029 A5, B42]])."], "blue", None, ""),
        ("5 · Narrative revision", ["The ToO is edited against the checkpoint, with a \"Changes from revision N\" "
                                    "appendix, a commit and a tag `ToO-revN`; the glossary is revised in place. Until "
                                    "then the checkpoint wins (G13 item 123 owes rev 17 against G13; cut 2026.12.16)."], "violet", None, ""),
        ("6 · Re-pin", ["`mechanism/corpus-pins.sha256`: the drift test fails when a pinned record moves; review, bring "
                        "the code into line or register the divergence, then replace the pin line.",
                        "An ADR-0033 addendum cites the new `SHA256SUMS-REF-<date>`."], "teal", "built", ""),
    ]
    n = len(steps)
    gap = 46
    sw_ = (W - gap * (n - 1)) / n
    hh = max(c.card(0, 0, sw_, t, b, accent=a, status=s, status_extra=se, draw=False, size=14, bullets=False)
             for t, b, a, s, se in steps)
    for i, (t, b, a, s, se) in enumerate(steps):
        x = X0 + i * (sw_ + gap)
        c.card(x, y, sw_, t, b, accent=a, status=s, status_extra=se, h=hh, size=14, bullets=False)
        if i < n - 1:
            c.arrow([(x + sw_ + 2, y + 34), (x + sw_ + gap - 3, y + 34)], "grey", sw=2.2)
    y += hh + 20
    y += c.para(X0, y, W, "Example, G10 (2026.10.04–05): ADR-0005 ratified alone in Batch 27 (`44ff854`) → "
                "Batches 28 to 31, among them ADR-0033 A7 ratified ahead of ADR-0036 and the Run profile (`9b3cecd`, "
                "`efd83b9`) → the reference rebuilt in five stages to records then Proposed, each with an ADR-0033 "
                "addendum and a manifest, `SHA256SUMS-REF-2026.10.05` to `-05e` (`7764e52`, `c15026d`, `c7de2ba`, "
                "`9c57221`, `7d8c7db`); A9 accepted alone in Batch 32 → Batch 33, the race (`65185ed`) → Batch 34, five "
                "records, two provisional, and twenty-six dependent amendments applied as marked (`075b2e7`) → Batch 35 "
                "(`e4b174e`) → G10 cut, `SHA256SUMS-G10`, 499 entries (`029a31b`) → ToO revision 14, the glossary, the "
                "architecture description's revision 2, the reviewer's guide and G10's index row (`bd26b97`). "
                "`SHA256SUMS-G9` fails at G10's tree, by construction. **G11** (2026.10.06–09): ADR-0053 alone in Batch "
                "36 (`15ae7f1`) → the prover's two unsound cases in Batch 37 (`848aed5`) → two Proposed records built at "
                "the reference, `SHA256SUMS-REF-2026.10.08` and `-09` → G11 cut, 604 entries (`ce8f460`) → its index "
                "row → ToO revision 15, the glossary, the architecture description's revision 3 and the reviewer's guide "
                "(`a77d226`). **G12** (2026.11.02–16): ADR-0024 E1 alone in Batch 38 (`d4eeb0d`) → the upstream report, "
                "ADR-0046 A3 and ADR-0045 A4, in Batch 39 (`7719a2c`) → the reference measured, `SHA256SUMS-REF-2026.11.16` "
                "at `d1b72db`, and A19 made to stand alone (R14, `f4e75f9`) → G12 cut, 1,100 entries (`0a1bc8d`) → its "
                "index row (`0bb0292`) → ToO revision 16, the glossary, the architecture description's revision 4 and the "
                "reviewer's guide (`6038475`). **G13** (2026.11.17 to 12.16): `Paxos.tla` and `PaxosTrace.tla` pinned by the "
                "reference (pull request #68, `36269bc`), then A19 and A20 in Batch 40 (`1988f93`) → the read path, the "
                "scripted Observer and the Reader's facts, `SHA256SUMS-REF-2026.12.08` and `-09` (`c60e431`, `1f32ea6`), "
                "A21, A22 and ADR-0037 A7 in Batch 41 (`e2d171e`) → ADR-0078, ADR-0079 and ADR-0029 A5 in Batch 42 "
                "(`042f700`) → `SHA256SUMS-REF-2026.12.16` at `72fbdda`, and A23 alone in Batch 43 (`b9f971f`) → G13 cut, "
                "1,423 entries (`618ef9c`) → its index row (`7800e3b`) → ToO revision 17 (`09c20ac`) → the glossary, the "
                "architecture description's revision 5 and the reviewer's guide (`18dbbcb`).",
                14.5, "ink") + 40

    # ================================================================ 4. tables
    y += c.heading(X0, y, "4 · The layout, and what measures each part", size=22)
    lay = [
        ["`decisions/`", "Architecture decision records, ADR-0001 onward ([index](decisions/README.md))",
         "Immutable after ratification but for typed History rows", "checkpoint manifest: 85 records"],
        ["`checkpoints/`", "Genesis checkpoints, the state of record; the layout map from the 2026.09.30 cut",
         "One cut each, never revised", "checkpoint manifest: 14 (v1 and G1–G13)"],
        ["`narrative/`", "The living layer: the ToO and the glossary, cut with each checkpoint; the architecture "
         "description, a draft; the closed archive of earlier revisions", "Head edited per revision and tagged; "
         "`revisions/` closed", "checkpoint manifest: 12"],
        ["`spec/`", "TLA+ modules (forty-six that are not proof modules) and "
         "thirty-nine proof modules, run scripts, generators and checkers, the binding table, the method and "
         "certification notes, dated TLC, proof and certified-proof results, trace results, the proof scans, the deadlock "
         "audits, `defects/`, the specification graph and `modules.tsv`; since 2026.10.05 `lean/`, sixteen modules "
         "re-encoded in Lean ([[blue|ADR-0053, B36]])",
         "Cited modules and proof modules frozen (successors `_A1`); results never change; `Mechanism.tla` pinned, "
         "not frozen; Lean re-encodings frozen with their modules on ADR-0053's ratification; `Paxos` and "
         "`PaxosTrace` frozen from G13; a module cited only by Proposed or pending text freezes at its ratification (G13 "
         "§3)",
         "checkpoint manifest: 381, `lean/`'s 38 among them"],
        ["`floor/`", "The genesis policy floor in Cedar, with tests and gates, and four proposed stages under "
         "`proposed/`, the fourth since 2026.10.08; since 2026.10.05 `lean/`, the floors in Cedar's Lean model "
         "([[blue|ADR-0053, B36]])", "Genesis text DRAFT; the floor in force genesis-provisional (ADR-0030 A3); dated gate runs "
         "never change", "checkpoint manifest: 170 (`lean/`'s 20 among them), as at G12"],
        ["`policies/`", "Rego bundle-tier policies and tests", "Reference material", "`SHA256SUMS-REF-<date>`"],
        ["`mechanism/`", "Rust reference implementation of the admit path and the consensus log; since 2026.10.05 `lean/`, "
         "`admit.rs` and `clock.rs` and the floor wrapper transcribed and proved in Lean, the decision a step of "
         "`FloorComposition` ([[blue|ADR-0053, B36]])", "Evidence, not the verified "
         "object; pins what it follows; the Lean transcriptions are pinned to the Rust by digest, not frozen, and "
         "stale at G13 (item 103)", "`SHA256SUMS-REF-<date>` (twenty-three cuts)"],
        ["`slm/`", "Small-model pre-training and the ADR-0035 lineage rehearsal; the rung-1 occupant of 2026.11.11 and its "
         "Reader of 2026.12.09",
         "Not a corpus record", "`SHA256SUMS-SLM-2026.09.28`, which predates both (G13 §9)"],
        ["`derived/`", "Dated, frozen analyses, reviews and assessments; directories among them, nine of them since G12",
         "Never revised; a new one is written", "checkpoint manifest: 446"],
        ["`manifests/`", "Digest manifests for checkpoint, reference and rehearsal cuts, with an index", "A manifest is "
         "verified at the commit it measured", "G13 measures 24: the twenty-three REF manifests and the SLM manifest; not "
         "`index.tsv`, not the checkpoint manifests"],
        ["`process/`", "The genesis cleanup's process logs", "Closed: nothing added after the cut",
         "checkpoint manifest: 6"],
        ["`tools/`", "The TLC jar and wrappers, the TLAPS wrapper, the installers, and the manifest and reference "
         "checkers; since 2026.10.05 `LEAN-PIN`, `install-lean.sh`, `lean-report.sh` and `lean-sync.sh` "
         "([[blue|ADR-0053, B36]]); since 2026.11.16 `TLA-PIN`, `check-pins.sh` and the CI scripts "
         "([[amber|ADR-0069 §10.2, Proposed]]); since G12 `OPA-PIN` and `opa`, `TLA-KIT-PIN` and `check-proofs.sh` "
         "([[amber|ADR-0077, Proposed]]), and the five `findings-*.py` ([[blue|ADR-0078, ADR-0079, B42]])", "Wrappers "
         "and installers excluded, but for `opa`; the prover, the OPA binary and the Lean toolchain not tracked",
         "checkpoint manifest: 72 (the jar, the 53 files of `tools/cpc/`, five pin files, seven CI scripts, `opa`, the five "
         "findings tools)"],
        ["`skills/`", "Five project skills packaged as plugins: TLA+ specifications and proofs, Lean encodings and "
         "proofs, auditing claims against evidence, generating the corpus's diagrams (2026.11.09 to 11.11), and "
         "checking code against TLA+ specifications (2026.12.17)",
         "Not records; the skills under `.claude/` stay excluded",
         "checkpoint manifest: 133, first measured at G12 at the custodian's decision of 2026.11.16 (G12 §9); the fifth "
         f"skill's {SKILL_FILES_SINCE_G13} files came after G13"],
        ["`.github/`", "Eight workflows (`checks`, `diagrams`, `editor`, `frozen-files`, `pages`, `release`, `results`, "
         "`sources`), `scripts/frozen-files.py`, five rulesets and `CONTRIBUTING.md`, on [[amber|ADR-0069 §10.2, "
         "Proposed]]", "`checks`, `frozen-files`, `results` and `diagrams` pass on `main` at `536a60f`; `sources` has never "
         "run; the required-checks ruleset is disabled; CI gates nothing (G13 §3, §8, items 113, 114)",
         "excluded (`EXCLUDE`: `^\\.github/`)"],
        ["`diagrams/`", "Diagrams and their generators", "Derived from the records", "excluded (G13 item 76)"],
        # added 2026.12.02; README.md's layout table has a row for the first since 2026.12.07, and none for the others
        {"cells": ["`findings/`", "The findings ledger, `ledger.tsv`; `not-entered.tsv`; `passes/`, one directory "
                   "for each disposition pass; `README.md` (from `findings/README.md`; `README.md` has a row for "
                   "it since 2026.12.07: \"The findings ledger, the reasons for items not entered, and the "
                   "disposition passes\")", "A living file, not a record; its rule is [[blue|ADR-0078]] and its dispositions are made as "
                   "[[blue|ADR-0079]], both Accepted in Batch 42 (2026.12.14)",
                   "checkpoint manifest: 39, **a new area at G13**; ADR-0078 §7 requires the ledger to be measured"], "accent": "amber"},
        {"cells": ["`AI_SAFETY_README.md`, `AI_ALIGNMENT_README.md`, `FUNDING.md`", "Two statements of position and "
                   "a statement of fact, at the root (from each file's first lines: `README.md` names none of "
                   "them)", "Each a DRAFT and not a record: it decides nothing",
                   "excluded (`EXCLUDE` names them from G13 on)"], "accent": "grey"},
        # added 2026.12.04
        {"cells": ["`editor/`", "A prototype editor for workflow files: a page that draws a `workflow.json` and "
                   "runs the reference's own parse and load check on it (from `editor/README.md`: `README.md` has "
                   "no row for it)", "\"A prototype, not part of the reference and not a decision\"; a first "
                   "slice of what [[amber|ADR-0082, Proposed]], describes",
                   "checkpoint manifest: 41, **a new area at G13**, at the custodian's decision (`checkpoints/README.md`)"],
         "accent": "amber"},
    ]
    for r in lay:
        if isinstance(r, list):
            r[1] = r[1].replace(" ([index](decisions/README.md))", "")
    wl = W * 0.58
    ty = y
    h1 = c.table(X0, ty, [("Path (README.md)", 190), ("Contents (README.md)", wl * 0.40), ("Rule", wl * 0.30),
                          ("Measured by (G13 §9; EXCLUDE)", wl - 190 - wl * 0.70)], lay, size=13.5, accent="blue")
    idx = [
        ["`SHA256SUMS`", "historical", "09.15", "—", "60", "—", "pre-layout flat paths; the record of its cut"],
        ["`-G1`", "checkpoint", "09.15", "`8fdbe97`", "49", "29", "pre-git; the nearest tree"],
        ["`-G2`", "checkpoint", "09.23", "`8fdbe97`", "64", "60", "pre-git; four records changed 09.23–09.25"],
        ["`-G3`", "checkpoint", "09.25", "`27ea3ff`", "86", "86", ""],
        ["`-G4`", "checkpoint", "09.28", "`7542730`", "108", "108", ""],
        ["`-G5`", "checkpoint", "09.29", "`64e5413`", "130", "130", ""],
        ["`-G6`", "checkpoint", "09.30", "`5244aab`", "159", "159", "first with `tools/tla2tools.jar`; pre-cut paths"],
        ["`-REF-2026.09.24`", "reference", "09.24", "`4fd9677`", "59", "59", "ADR-0033 §7"],
        ["`-REF-2026.09.25`", "reference", "09.25", "`453801c`", "61", "61", "ADR-0033 §7 R13"],
        ["`-REF-2026.09.28`", "reference", "09.28", "`5b25245`", "61", "61", "ADR-0033 A1"],
        ["`-REF-2026.09.29`", "reference", "09.29", "`7f74c0b`", "62", "62", "ADR-0033 A2"],
        ["`-REF-2026.09.29b`", "reference", "09.29", "`1e6c0c4`", "65", "64", "A3; pin file moved after the cut"],
        ["`-REF-2026.09.30`", "reference", "09.30", "`fb40db1`", "65", "65", "ADR-0033 A4"],
        ["`-REF-2026.09.30b`", "reference", "09.30", "`8cf9bd1`", "66", "66", "A5; the pin moved in the next commit"],
        ["`-SLM-2026.09.28`", "rehearsal", "09.28", "`7542730`", "40", "40", "ADR-0035 §8"],
        ["`-REF-2026.10.01`", "reference", "10.01", "`dacbb0c`", "66", "66", "A6; the pin moves in the next commit"],
        ["`-G7`", "checkpoint", "10.01", "`97d1b81`", "336", "336", "first cut under the new layout; measures `tools/cpc`"],
        ["`-G8`", "checkpoint", "10.02", "`1151832`", "372", "372", "first with a prover in the trusted base "
         "(T-0045-31); `tools/tlapm` excluded"],
        ["`-REF-2026.10.02`", "reference", "10.02", "`c536e21`", "82", "82", "ADR-0033 A7 (B29): the launcher"],
        ["`-REF-2026.10.02b`", "reference", "10.02", "`c534a42`", "84", "84", "ADR-0033 A8 (B31): Run's tools"],
        ["`-G9`", "checkpoint", "10.02", "`97a61e8`", "392", "392", "first with a lease above rung 0 at the "
         "reference (rung 1; rung 3 SIMULATED)"],
        ["`-REF-2026.10.05`", "reference", "10.05", "`7764e52`", "86", "86", "ADR-0033 A9 (B32): target from the "
         "entry; genesis floor"],
        ["`-REF-2026.10.05b`", "reference", "10.05", "`c15026d`", "87", "87", "A10 (B34): labels; the `labels` stage"],
        ["`-REF-2026.10.05c`", "reference", "10.05", "`c7de2ba`", "89", "89", "A11 (B34): operators; the `control` "
         "stage"],
        ["`-REF-2026.10.05d`", "reference", "10.05", "`9c57221`", "90", "90", "A12 (B34): the emergency seating; the "
         "`emergency` stage"],
        ["`-REF-2026.10.05e`", "reference", "10.05", "`7d8c7db`", "90", "90", "A13 (B33): the race; A14 (B34): trace "
         "validation"],
        ["`-REF-2026.10.05f`", "reference", "10.05", "`075b2e7`", "90", "90", "A15 (B35): the two issued lists"],
        ["`-G10`", "checkpoint", "10.05", "`029a31b`", "499", "499", "first with a provisional record and a "
         "genesis-provisional floor; `REVIEWERS_GUIDE_README.md` excluded"],
        ["`-REF-2026.10.08`", "reference", "10.08", "`11aaf6a`", "116", "116", "A16 ([[amber|pending]]): workflows; "
         "the `workflow` stage; first to hold `mechanism/lean`"],
        ["`-REF-2026.10.09`", "reference", "10.09", "`749d54f`", "116", "116", "A17 ([[amber|pending]]): `denials` "
         "dropped"],
        ["`-G11`", "checkpoint", "10.09", "`ce8f460`", "604", "604", "first with two deductive methods; the Lean "
         "scripts excluded"],
        ["`-REF-2026.11.16`", "reference", "11.16", "`d1b72db`", "116", "116", "A19 (B40): the reference measured for "
         "G12; `wasmtime` 48.0.8, a test's race fixed, ADR-0054 and ADR-0055 re-pinned"],
        ["`-G12`", "checkpoint", "11.16", "`0a1bc8d`", "1100", "1100", "first with the prover's cases reported "
         "upstream, and with proof modules under Proposed records only; `skills/` measured"],
        ["`-REF-2026.11.16b`", "reference", "11.16", "`36269bc`", "116", "116", "A20 (B40): after pull request #68, "
         "`Paxos.tla` and `PaxosTrace.tla` pinned; seven entries changed from `-11.16`"],
        ["`-REF-2026.12.08`", "reference", "12.08", "`c60e431`", "125", "125", "A21 (B41): the read path and the "
         "scripted cell Observer, with its measurements"],
        ["`-REF-2026.12.09`", "reference", "12.09", "`1f32ea6`", "125", "125", "A22 (B41): the Reader's facts; "
         "twenty-two entries changed from `-12.08`"],
        ["`-REF-2026.12.16`", "reference", "12.16", "`72fbdda`", "129", "129", "A23 (B43): a Run tool call bounded; the "
         "reference in containers; four entries added, eight changed"],
        ["`-G13`", "checkpoint", "12.16", "`618ef9c`", "1423", "1423", "first to measure the findings ledger; `findings/` "
         "and `editor/` measured, the three position papers excluded"],
    ]
    _check_index(idx)
    wr = W - wl - 40
    h2 = c.table(X0 + wl + 40, ty, [("Manifest (`index.tsv`)", wr * 0.21), ("Kind", wr * 0.12), ("Cut", wr * 0.07),
                                    ("Commit", wr * 0.11), ("Entries", wr * 0.08), ("Verify", wr * 0.08),
                                    ("Note", wr * 0.33)], idx, size=13, accent="grey")
    ty0, ty = ty, ty + h1 + 30

    # status, layout map, tools
    ha = c.table(X0, ty, [("Record status at G13 (§1.1)", wl * 0.30), ("Count", wl * 0.08),
                          ("Records", wl * 0.62)], [
        ["Accepted (genesis)", "20", "G12's eighteen: 0001, 0002, 0004, 0007, 0010, 0012, 0016, 0017, 0018, 0019, "
         "0020, 0022 (in part: §6 Proposed), 0024, 0025, 0026, 0027, 0032, 0033; and **0078, 0079** (B42)"],
        ["Accepted (genesis) · confirmation required", "27", "As at G12: 0003 (A2 only), 0005, 0006, 0009, 0013, 0015, "
         "0021, 0023, 0028, 0029 (A2, A4 only), 0030, 0031 (C2 for A1 only), 0034, 0037, 0038, 0039, 0040, 0041, 0042, "
         "0043, 0044, 0045, 0046 (**A3 is C4**, inside a record already marked), 0047, 0048, 0049, 0053 (C4, for "
         "`refines(Seats)` only)"],
        {"cells": ["Accepted (genesis) · **provisional** (confirmation required)", "2", "**0050, 0052**"],
         "accent": "blue"},
        {"cells": ["Proposed", "34", "0035, 0036, 0051, 0054 to 0077, and **0080 to 0086**; and ADR-0022 §6"],
         "accent": "amber"},
        ["Superseded", "1", "0008, by 0038"],
        ["Tombstone", "1", "0011"],
        ["Reserved, no file", "1", "0014"],
        {"cells": ["Pending amendments", "28", "On ADR-0054, twelve: 0015 A1, 0024 A4, 0031 A4, 0033 A16 (also on "
                   "ADR-0055) and A17, 0037 A5, 0039 A3, 0040 A2, 0041 A4, 0042 A3, 0043 A3, 0047 A1. On ADR-0057, three: "
                   "0033 A18, 0045 A5, 0053 A1. On ADR-0080, **five**: 0003 A4, 0038 A1, 0039 A4, 0043 A4, 0045 A6. On "
                   "ADR-0081, **six**: 0016 A3, 0017 A1, 0024 A5, 0037 A6, 0038 A2, 0039 A5. On an expert review, **two**: "
                   "0046 A4, and 0045 A7, dependent on it. None withdrawn since G12"],
         "accent": "amber"},
        ["Provisional amendments", "4", "0024 A3, 0025 A3, 0026 A2 (bootstrap set); 0029 A3"],
    ], size=13.5, accent="blue")
    y = max(ty + ha, ty0 + h2) + 40
    w3 = (W - 30) / 2
    ty = y
    hb = c.table(X0, ty, [("Was (before 2026.09.30)", w3 * 0.5), ("Is now", w3 * 0.5)], [
        ["`SHA256SUMS*` at the root (fifteen files)", "`manifests/<same name>`"],
        ["the six process logs (FOLD-LOG, FREEZE-AND-BATCH-A, two NARRATIVE-LOGs, NORMALIZATION-LOG, "
         "RECOVERY-REGISTRY)", "`process/<same name>`"],
        ["`tlc`, `tlc-workers`, `install-tla.sh`", "`tools/<same name>`; the wrappers find the jar beside them"],
        ["`checkpoints/topak-theory-of-operation-2026.09.30-rev10.md`", "`narrative/theory-of-operation.md` (the head)"],
        ["the nine earlier ToO files in `checkpoints/`", "`narrative/revisions/<same name>`"],
        ["`derived/topak-glossary-2026.09.29.md`", "`narrative/glossary.md` (the head)"],
        ["`derived/topak-rung-DAG-2016.09.27.md`", "`…-2026.09.27.md` (a year typo)"],
        ["`derived/topak-gaps-prioritization-2026-09-28.md`", "`…-2026.09.28.md` (the dated-name convention)"],
    ], size=13, accent="grey")
    hc = c.table(X0 + w3 + 30, ty, [("Tool (`tools/`)", w3 * 0.36), ("What it does", w3 * 0.64)], [
        ["`verify-manifest.sh --all`", "Reads `index.tsv` and checks every manifest at its commit; "
         "`verify-manifest.sh SHA256SUMS-G6 5244aab` checks one"],
        ["`check-refs.py`", "Walks every tracked `.md`; checks each backticked root-relative path exists; flags dates "
         "not `20YY.MM.DD`. Run at every cut. Does not read the binding table"],
        ["`cut-manifest.sh`", "Cuts a manifest under the rule `manifests/EXCLUDE` states once"],
        ["`tlc`, `tlc-workers`", "Wrap TLC over the tracked `tla2tools.jar`; each module has a `*-run.sh` in `spec/`"],
        ["`tlapm`", "Wraps the TLA+ Proof System; `spec/proof-results.sh` runs it per proof module (excluded from the "
         "manifest, G8 §5). `spec/proof-sync.sh` exits 0 at G13 (§2.9)"],
        ["`install-tlaps.sh`", "Installs the pinned prover, `tlapm` 1.6.0-pre at `7824dab`, beside the wrapper "
         "(1.9 GB, not tracked; T-0045-31)"],
        ["`install-tla.sh`", "Downloads a jar; run it only to reinstall the pinned digest (T-0045-29)"],
        ["`install-ethos.sh`", "Builds the pinned proof checker `ethos` 8dc85c4 (binary not tracked)"],
        ["`tla2tools.jar`, `cpc/`", "Measured: the TLC jar (since G6) and the CPC rule signature (from G7)"],
        ["`TLAPS-PIN`", "The pinned prover; the wrapper refuses another binary (G10 item 73). Measured from G10. "
         "The build it names, `7824dab`, has three known unsound cases: two in ADR-0046 A2, and a third in A4, "
         "[[amber|pending]] an expert review and in no record in force (G13 §2.6, item 127). The pin has not moved, and "
         "now carries the binary's full digest. Upstream has closed the first and the third; the second is open (read "
         "2026.12.16)"],
        ["`LEAN-PIN`, `install-lean.sh`", "The Lean toolchain's pin (T-0045-37), measured from G11; the installer "
         "through elan (not tracked)"],
        ["`lean-sync.sh`, `lean-report.sh`", "Hold the Lean results to the tree and the pin; excluded from the "
         "manifest. `lean-sync.sh` exits 1 at G13 for `mechanism/lean`, as at G12, ratcheted in CI (item 103)"],
        ["`TLA-PIN`, `check-pins.sh`", "The TLC jar, v1.7.4, pinned by digest as the prover and Lean are, and checked "
         "on every push; on ADR-0069 §10.2, Proposed. Measured from G12 (§2.6, §5)"],
        ["`OPA-PIN`, `opa`, `install-opa.sh`", "OPA v1.11.1, the newest release found to rebuild the tracked bundle byte "
         "for byte, and the wrapper that refuses another binary. The pin and the wrapper are measured from G13; the "
         "installer is excluded (G13 §2.6, §9)"],
        ["`TLA-KIT-PIN`, `check-proofs.sh`", "The image CI runs the TLA+ checks in, tla-kit v0.4.0, and the script that "
         "reruns every proof module and compares its outcome with the committed one; on ADR-0077, Proposed. The image's "
         "prover is `ff40755`, not the pinned one: a pass corroborates and certifies nothing (G13 §2.6, §2.9)"],
        ["`findings-lint.py`, `findings-seed.py`, `findings-rows.py`, `findings-present.py`, `findings-sheet.py`",
         "The ledger's form; its seed rebuilt; a row for every later document's items; a pass presented, applied and "
         "checked; a pass's sheet filled in the terminal (ADR-0078, ADR-0079). The first four run strict in the `checks` "
         "workflow (G13 §5). Measured from G13"],
        ["`check-results.sh`, `compare-results.py`, `check-sources.sh`, `ci-plan.sh`, `ratchet.py`",
         "CI scripts (G12 §3), on ADR-0069 §10.2, Proposed; a check with findings that predate CI is "
         "ratcheted, failing only on what a change adds (G12 §5). Measured from G12"],
    ], size=13, accent="grey")
    y = ty + max(hb, hc) + 40

    w2 = (W - 30) / 2
    fail_title = ("Two kinds of manifest failure that are correct (counts at 18dbbcb are the diagram's own, "
                  "shasum -c on 2026.12.16)")
    fail_body = [
        "**The tree moved on.** `SHA256SUMS-G12` fails forty-one entries at G13's tree by construction (eighteen records, "
        "the three narrative files, six files of the TLA+ skill, eleven under `spec/`, three under `tools/`) and verifies "
        "1,100 of 1,100 at `0a1bc8d` (G13 §9); forty-one at `18dbbcb` too, and `SHA256SUMS-G11` twenty-nine. "
        "`SHA256SUMS-G13` fails three at `18dbbcb`, the three narrative files revised against it, and verifies 1,423 of "
        "1,423 at `618ef9c`.",
        "**The pin file moved after the cut.** `SHA256SUMS-REF-2026.12.16` fails two entries at G13's tree, the pin file, "
        "which moved with A23 and its ratification, and the register, whose header names G13 (§9); the same two at "
        "`18dbbcb`; 129 of 129 at `72fbdda`. The older ones fail more at `18dbbcb`, for the changes A20 to A23 list: "
        "`-12.09` eight, `-12.08` twenty-seven, `-11.16b` thirty-four, `-11.16` thirty-eight.",
        "Frozen records that cite pre-move paths are not edited: their digests are pinned. Two such citations are "
        "knowingly left stale and resolve through the layout map.",
    ]
    ptr_title = "Pointers still behind the state of record"
    ptr_body = [
        "G13's header names revision 16 as the standing narrative; revision 17 is written against G13 afterwards (items "
        "14, 123). The tags item 123 owed are made: `G13`, and `REF-2026.11.16b`, `REF-2026.12.08`, `REF-2026.12.09` and "
        "`REF-2026.12.16`; so is `ToO-rev17`.",
        "`README.md` still says the pinned prover has two known unsound cases, where G13 names a third (item 127). "
        "`mechanism/README.md` says 185 tests, and there are 189 (item 130). ADR-0069 still calls ADR-0078 Proposed (item "
        "113).",
        "As at G12 (items 91, 98, 104; an item G13 does not list stands as it was): the floor stages open with a comment "
        "that is wrong, \"not what the reference follows\"; `floor/README.md` says the reference links the `labels` stage, "
        "where it links `workflow` (G13 §2.2), and that `T_persona` is not yet read, where it is (ADR-0033 A6); two policy "
        "comments call ADR-0049 Proposed; ADR-0046 §3 keeps A2's sentence that "
        "the first two cases \"are not reported upstream yet\", which A3 (B39) overtook (G12 cites it as §8).",
    ]
    hh = max(c.card(0, 0, w2, fail_title, fail_body, accent="grey", size=14, draw=False),
             c.card(0, 0, w2, ptr_title, ptr_body, accent="amber", size=14, draw=False))
    c.card(X0, y, w2, fail_title, fail_body, accent="grey", size=14, h=hh)
    c.card(X0 + w2 + 30, y, w2, ptr_title, ptr_body, accent="amber", size=14, h=hh)
    return c


def beside_the_layers(c, X0, y, W):
    """What the tree's top level holds that the four layers above do not show: the findings ledger, the prototype editor
    and the root documents. Returns the row's bottom."""
    n = LEDGER
    LATER_NAMED = {16: "sixteen"}[LATER_SOURCES]
    items = [
        (0.31, "`findings/`: the findings ledger", [
            "`findings/ledger.tsv`: \"the one list of findings made against this repository: what was found, how "
            "each finding stands, and what the custodian decided about it\". One row a finding, in three parts, each "
            f"with its own writer: Found, State, Disposition (ADR-0078 §4). **{n['rows']} rows** at "
            f"`{lib.PIN_LINKS[:7]}`, "
            f"`{n['first']}` to `{n['last']}`: a seed of {LEDGER_PARTS['seed']} from the self review of 2026.11.11, "
            f"{LEDGER_PARTS['later documents']} from {LATER_NAMED} later derived documents, "
            f"{LEDGER_PARTS['by hand']} entered by hand, {LEDGER_PARTS['in session']} found in session with no "
            "document.",
            "`findings/not-entered.tsv`: \"lists the items that are deliberately not rows, each with its reason\"; "
            f"{NOT_ENTERED} lines.",
            "`findings/passes/`: a directory for each pass at which rows were dispositioned through "
            "`tools/findings-present.py`, as [[blue|ADR-0079]] has it: `presentation.md`, `sheet.tsv`, "
            "the selection and `pass.txt`. \"A pass directory is not edited once it is on `main`\". "
            f"**{len(PASSES)} passes**, 2026.11.29 to 2026.12.02; by the diagram's count of the `disposition` "
            f"column, {n['applied']} rows applied, {n['declined']} declined, {n['carried']} carried and "
            f"{n['undecided']} undecided, as the cells are written: six rows defer to another row (`same_as`) and have "
            f"none of their own, and the lint counts those under the row they name (H12).",
            "`findings/README.md`: what gets a row, the columns, who writes what, a pass, adding a row, the checks "
            "and the seed. Four scripts under `tools/` run in the `checks` workflow; \"They read form.\"",
            "**A living file, not a record**: \"it decides nothing about the design, and a row changes no record\". "
            "Its rule is ADR-0078, \"**ratified in Batch 42 (2026.12.14) and in force**\". \"The dispositions "
            "written before that date were made under a rule that was not yet in force, and they stand\". ADR-0029 "
            "A5, a line for it in §7's debt ledger, is [[blue|ratified and applied]] in the same batch. ADR-0078 §7 "
            "has every checkpoint measure it; G13 is the first (39 entries) and states its counts with the six under "
            "the rows they name: 168 carried as named debt, 767 with no disposition (G13 §4). Drawn in full on H12, "
            "H13 and H14.",
        ], "amber", "accepted", "ADR-0078 · Batch 42, 2026.12.14"),
        (0.15, "`editor/`: a prototype editor", [
            "`editor/README.md`: \"A prototype, not part of the reference and not a decision.\" \"It opens and "
            "saves `workflow.json` of kind `dag` or `mesh`, draws it, and runs the reference's own parse and load "
            "check on it in the page.\" \"It drafts and decides nothing\".",
            "A first slice of what [[amber|ADR-0082, Proposed]], describes: \"Nothing here is ratified, nothing "
            "here runs in a plane, and nothing the mechanism does depends on it.\"",
            "Added 2026.12.04. \"`.github/workflows/editor.yml` runs the same commands when a change touches "
            "`editor/` or `mechanism/crates/topak-core`.\" Measured first at G13, 41 entries, at the "
            "custodian's decision (`checkpoints/README.md`).",
        ], "amber", "proposed", "ADR-0082 · a first slice"),
        (0.13, "`AI_SAFETY_README.md`", [
            "\"AI Safety Position\": 2026.11.28, revised 2026.12.02 · DRAFT · \"a statement of position, not a "
            "record: it decides nothing, and where it and the records disagree, the records win\".",
            "Drafted by the assistant, edited by the custodian: \"The position is the custodian's to hold.\"",
        ], "grey", None, ""),
        (0.13, "`AI_ALIGNMENT_README.md`", [
            "\"What it assumes about alignment, and where alignment work meets it\": 2026.12.01 · DRAFT · \"a "
            "statement of position, not a record\"; a companion to the AI Safety Position.",
            "§1: \"TOPAK neither assumes alignment nor provides it.\"",
        ], "grey", None, ""),
        (0.11, "`FUNDING.md`", [
            "2027.01.01 · DRAFT · \"a statement of fact kept current by the custodian, not a record: it decides "
            "nothing\". \"This file lists every source of funding for TOPAK.\"",
            "\"As of 2027.01.01: none. TOPAK is self-funded by the custodian. Two applications for it have been "
            "submitted.\"",
        ], "grey", None, ""),
        (0.17, "Other root files", [
            "`ADOPTERS_GUIDE_README.md`: 2026.10.09 · DRAFT, against G11; \"WORK IN PROGRESS. FOR REVIEW AND "
            "GUIDANCE ONLY.\"",
            "`SECURITY.md`: the security policy; \"Nothing here is deployable.\"",
            "`LICENSE` (Apache-2.0), `LICENSE-DOCS` (CC BY 4.0) and `NOTICE`: \"This repository is dual-licensed by "
            "content type.\"",
            "`CODEOWNERS`, one line; `.gitignore`; `.claude/`.",
            "In the tree at G12 too, and excluded from every checkpoint manifest (`manifests/EXCLUDE`), as "
            "`README.md` and `REVIEWERS_GUIDE_README.md` are.",
        ], "grey", None, ""),
    ]
    pad, G = 26, 30
    avail = W - 2 * pad - G * (len(items) - 1)
    ws = [avail * f for f, *_ in items]
    kw = [dict(accent=a, status=s, status_extra=se, size=13.5) for _, _, _, a, s, se in items]
    h = max(c.card(0, 0, w, t, b, draw=False, **k) for w, (_, t, b, *_), k in zip(ws, items, kw))
    top, yy, x = y, y + 36, X0 + pad
    for w, (_, t, b, *_), k in zip(ws, items, kw):
        c.card(x, yy, w, t, b, h=h, **k)
        x += w + G
    bottom = yy + h + 22
    c.region(X0, top, W, bottom - top, "Beside the layers · the findings ledger (ADR-0078, Accepted in Batch 42) and a "
             "prototype editor (ADR-0082, Proposed), measured first at G13 · root documents that are not records, excluded",
             "amber", dash="10 6", sw=2, size=15)
    ph = c.para(X0, bottom + 12, W, "New at the tree's top level since G12 (`4cbb883` against "
                f"`{lib.PIN_LINKS[:7]}`): `findings/`, `editor/`, `AI_SAFETY_README.md`, `AI_ALIGNMENT_README.md` and "
                "`FUNDING.md`. `SHA256SUMS-G13` is the first checkpoint manifest to measure the two directories; "
                "`manifests/EXCLUDE` names the three documents from this cut, as it names the guides beside them "
                "(G13 §9).",
                14, "muted")
    return bottom + 12 + ph
