"""H14 — The disposition loop (ADR-0079, Accepted (genesis) in Batch 42, 2026.12.14, at R5): a selection anyone may make, the presentation the
program renders at a commit, the sheet the custodian fills, the checks CK-1 to CK-12, apply, and
the pass the custodian
commits; who may do each step; what a pass leaves in the tree and the rules it is held to afterwards; the five
programs; and the record, clause by clause.

Read at build time, at the pin, and compared with the literals below: ADR-0079's table of checks, the five programs'
digests, the steps of the `checks` workflow, the freeze rules, and every pass directory with the ledger's rows that
name it (findings.py). The diagram runs no tool of the repository.

Amended 2026.12.14, with the family's pin, for Batch 42, which ratified ADR-0079 at its R5, with ADR-0078 and
ADR-0029 A5, with no confirmation required. The record is drawn as in force. R5 took the reproduction by someone other than the drafter out of §8 and
carries it as a residual in Open obligations; the custodian's cell-by-cell read and the reading of the drafter's
choices are Met at ratification; Annex A's entry is drafted as ADR-0078 R10 and in force with that record; and no
reader who is not the drafter has read the record, which is named as a second residual. The Status note the diagram reported as behind the tree was replaced at
ratification. No pass and no row of the ledger moved. The footer carries lib.AMENDED_1214B.

Amended 2026.12.16 against Genesis Checkpoint G13 (`618ef9c`), at the pin `18dbbcb`. The card on §7 quoted BF-1's sentence that
the carried rows are not yet named debt in the genesis debt ledger; G13 §4 is the first checkpoint to carry that line, and
the card says so. Every row of the ledger is now graded behind the latest checkpoint, so CK-4's note would stand at each.
No pass has been made since ratification. The clause cards are drawn as ratified text and no longer in the colour of a
Proposed record. The footer carries lib.AMENDED_G13."""
import re

import findings as F
from lib import AMENDED_G13, Canvas, STATE_G13_LEDGER, linked, poster_link

ID, SLUG = "H14", "disposition-loop"
RECORDS = ('ADR-0079',)   # the records this diagram draws in full: a name of one opens it

W = 3600
S = 14
ADR = "decisions/ADR-0079.md"
CHECKS = ".github/workflows/checks.yml"
FREEZE = ".github/scripts/frozen-files.py"

# ---------------------------------------------------------------------------------------------- what is expected
# §5's table: the check, what it is for, and its Result cell, each as the record writes it
CK = [
    ("CK-1", "every decision", "Refuses"),
    ("CK-2", "every decision", "Refuses: present again"),
    ("CK-3", "every row", "Warns where one is not"),
    ("CK-4", "every row", "~~Warns where it is~~ ⟨R3⟩ *Shown where it is, as a note that takes no row out of a group "
                          "line* ⟨K6⟩"),
    ("CK-5", "applied", "Refuses (L-4)"),
    ("CK-6", "applied", "Warns where it wrote none of them"),
    ("CK-7", "declined", "Refuses"),
    ("CK-8", "declined", "Warns: what it was against still reads the same"),
    ("CK-9", "carried", "Refuses where one is not there or not open (L-9)"),
    ("CK-10", "every decision", "Warns"),
    ("CK-11", "a change", "Written, not asked"),
    ("CK-12", "the pass", "Refuses: nothing is written"),
]
# the five programs at the pin, by digest; the presenter's is the one ADR-0079 §5 and §8 cite at R4
TOOLS = {"tools/findings-present.py": "713bb1236263c7f3", "tools/findings-sheet.py": "ae4b1d923deaa195",
         "tools/findings-lint.py": "505b04dab784659b", "tools/findings-rows.py": "5e7dddeff5c13010",
         "tools/findings-seed.py": "26a54cb1ac3fb5aa"}
# the lines of the two steps of `checks` that run them, in order
CHECKS_STEPS = ["tools/findings-lint.py --selftest",
                'tools/findings-lint.py --base "${{ steps.plan.outputs.base }}" --counts',
                "tools/findings-seed.py --check", "tools/findings-rows.py --check",
                "tools/findings-present.py --selftest", "tools/findings-present.py check"]
# the passes at the pin: how many, rows shown and decided, which presenter made which, the pass decided by group
PASS_COUNT, SHOWN, DECIDED = 9, 179, 137
BY_PASS = {"applied": 87, "declined": 3, "carried": 47}
PRESENTERS = {"92425d73d81e9632": ["2026.11.29-1"],
              "713bb1236263c7f3": ["2026.11.30-1", "2026.11.30-2", "2026.11.30-3", "2026.12.01-1", "2026.12.01-2",
                                   "2026.12.01-3", "2026.12.02-1", "2026.12.02-2"]}
GROUP_LINES = {"offered": 16, "filled": 7, "passes": ["2026.11.30-3"]}
CHANNELS = {"custodian": 8, 'heckpoint G12")': 1}
# what stands from before (§7 BF-1): the `disposed` cell, rows
BEFORE = {'2026.11.29, the custodian\'s instruction in session: "accept all carried"': 115,
          '2026.11.29, the custodian\'s instruction in session: "accept all declined"': 22}
WAS_NOTES = 0      # rows whose note keeps an old disposition (CK-11, L-7)
QUOTES = {
    "status": "**Status:** Accepted (genesis) · 2026.12.14 ⟨B42⟩",
    "no_c": "**No confirmation is required, by the custodian's decision.**",
    "request": "\"We need a mechanism for displaying the ledger entries for disposition. The assistant can "
               "filter and "
               "group entries for presentation by the mechanism for disposition by the custodian. The mechanism runs "
               "other appropriate mech checks for each disposition. Draft an ADR for such a mechanism.\"",
    "p3": "**The presenter decides nothing and proposes nothing.** It shows, it checks and it writes what was "
          "decided.",
    "se2": "**Nothing the assistant writes is shown as the row's.**",
    "se5": "**The assistant is a model choosing what the custodian sees.**",
    "ds2": "The assistant writes no decision cell. A decision stated in the session is not a decision until it is on "
           "the sheet.",
    "ds5": "**The presenter cannot tell whose hand filled the sheet.**",
    "ds6": "**The custodian makes and signs the commit that carries a pass, locally**",
    "pl4": "**A pass's directory is not edited once it is on `main`.** A wrong decision is changed by a later pass "
           "(CK-11). The freeze rule for it is owed (Open obligations).",
    "nm1": "**Not a regrading.**",
    "presenter": "tools/findings-present.py (~~`92425d73d81e9632`~~ ⟨R4⟩ *`713bb1236263c7f3`*)",
    "selftest": "~~31~~ ⟨R4⟩ *34* cases",
    # what R5 and the ratification wrote (Batch 42)
    "passes": "nine passes have been applied (§8)",
    "residual": "⟨R5⟩ **Taken out of the condition** ⟨K8⟩, and carried as a residual pending independent review",
    "residual_owed": "It was a line of §8 until R5, and the record was ratified with it owed.",
    "cell_read": "⟨B42⟩ **Met at ratification, by the custodian's reading, in session, 2026.12.14:**",
    "reader": "⟨B42⟩ It stood so at ratification, and is named as a residual pending independent review",
    "with_78": "**Ratified with ADR-0078, on which it depends**, and with ADR-0029 A5 (Batch 42).",
    "bf1_b42": "⟨B42⟩ *Both were ratified with this record (Batch 42): A5 is applied, and ADR-0078 was ratified at its "
               "R11, whose D-1 says that these rows stand.*",
    "annex_force": "ADR-0078 was ratified in the same batch (Batch 42), and the entry is in force with it.",
    "b42_a25": "**Not reviewed by a reader other than the drafter** (ADR-0029 A2.5). | Custodian's instruction, "
               "2026.12.14",
    "choices": "⟨B42⟩ **Met at ratification:** the custodian adopted the drafter's choices as written.",
    "annex": "**The dependent entry of Annex A is drafted.** ~~**Not met.**~~ ⟨R5⟩ **Met:** drafted as ADR-0078 R10",
    "annex_diff": "⟨R5⟩ Drafted as R10, with one difference: no rule is added to the lint.",
    "tools_proposed": "The presenter, `tools/findings-sheet.py` and `.github/workflows/checks.yml` still call this "
                      "record Proposed",
    "first_pass": "**Met:** pass 2026.11.29-1, 52 rows applied on the custodian's sheet and committed by the "
                  "custodian, merged as PR #123 (`0012de4`).",
}
G13_A25 = ("The nine disposition passes under `findings/passes/` are the custodian's decisions on the drafter's own findings, "
           "and do not count under A2.1")
README_QUOTES = [
    "The assistant, or anyone, chooses and groups the rows; the program shows them; the custodian decides; the "
    "program "
    "checks and writes.",
    "A refused pass writes `refused.txt` and no row; correct the sheet in a new pass.",
    "**The custodian commits** the pass directory and the ledger, locally, with their own key. The program commits "
    "nothing.",
    "A pass directory is not edited once it is on `main`.",
    "It fills in nothing by itself.",
]
HISTORY_TAGS = ["—", "R1", "R2", "R3", "R4", "R5", "B42"]

MET = "[[green|Met]]"
NOTMET = "[[red|Not met]]"
BUILT = ("Built, on main, in `checks`".replace("`", ""), "teal", None)
NOTINFORCE = ("Not in force", "amber", "6 4")
OWED = ("Owed, not written", "red", "2 3")
INFORCE = ("In force since Batch 42 · no check refuses another route", "blue", None)


def _fold(s):
    return re.sub(r"\s+", " ", s)


def _expect(got, want, what, rel):
    F.need(got == want, rel, f"{what}: the file gives {got!r} and H14 expects {want!r}. Re-read it, and amend H14")


# ---------------------------------------------------------------------------------------------- build-time reads
def read_all():
    d = {}
    adr = F.read(ADR)
    afold = _fold(adr)
    for k, q in QUOTES.items():
        F.need(_fold(q) in afold, ADR, f"no longer says ({k}): {q[:70]!r}. Re-read it, and amend H14")
    table = []
    for ln in adr.split("\n"):
        m = re.match(r"\| \*\*(CK-\d+)\*\* \| (.+) \|$", ln)
        if m:
            cells = m.group(2).split(" | ")
            F.need(len(cells) == 3, ADR, f"the row of {m.group(1)} in §5's table has not three cells after its name")
            table.append((m.group(1), cells[1], cells[2]))
    _expect(table, CK, "§5's table of checks, its For and Result columns", ADR)
    d["history"] = F.history_rows(ADR, adr)
    _expect([h[0] for h in d["history"]], HISTORY_TAGS, "the History's tags", ADR)
    for rel, sha in TOOLS.items():
        _expect(F.sha16(F.read(rel)), sha, "the program's digest", rel)
    checks = F.read(CHECKS)
    steps = [ln.strip() for ln in checks.split("\n") if ln.strip().startswith("tools/findings-")]
    _expect(steps, CHECKS_STEPS, "the lines that run the findings programs", CHECKS)
    F.need("findings" not in F.read(FREEZE), FREEZE,
           "now names findings: a freeze rule for a pass's directory may be written (PL-4). Re-read it, and "
           "amend H14")
    readme = _fold(F.read(F.README))
    for q in README_QUOTES:
        F.need(_fold(q) in readme, F.README, f"no longer says {q[:70]!r}. Re-read it, and amend H14")
    a78 = F.read("decisions/ADR-0078.md")
    F.need("⟨R10⟩ **A disposition is written at a pass** (ADR-0079 §4 to §6)" in a78
           and "**Status:** Accepted (genesis) · 2026.12.14 ⟨B42⟩" in a78, "decisions/ADR-0078.md",
           "no longer carries R10's sentence at D-1, or its Status line moved. Re-read it, and amend H14")
    # the passes, and the ledger's rows that name them
    rows, _ = F.ledger()
    F.need(_fold(G13_A25) in _fold(F.at_g13(rows, "H14")), F.G13,
           "§4 no longer says what H14 quotes of the nine passes. Re-read it, and amend H14")
    d["rows"], d["carried"] = len(rows), F.dispositions(rows, F.effective(rows))["carried"]
    ps = d["passes"] = F.passes(rows)
    _expect(len(ps), PASS_COUNT, "the passes", F.PASSES)
    for p in ps:
        _expect(p["files"], F.PASS_FILES, "the files of the pass (none refused)", p["dir"])
    _expect((sum(p["selected"] for p in ps), sum(p["decided"] for p in ps)), (SHOWN, DECIDED),
            "rows shown and rows decided, over the passes", F.PASSES)
    _expect({k: sum(p["result"][k] for p in ps) for k in F.DISPOSITIONS}, BY_PASS, "the passes' decisions", F.PASSES)
    made = {}
    for p in ps:
        made.setdefault(p["presenter"], []).append(p["name"])
    _expect(made, PRESENTERS, "which presenter made which pass", F.PASSES)
    _expect({"offered": sum(p["group_lines"] for p in ps), "filled": sum(p["group_filled"] for p in ps),
             "passes": [p["name"] for p in ps if p["group_filled"]]}, GROUP_LINES, "the group lines", F.PASSES)
    chans = {}
    for p in ps:
        chans[p["channel"]] = chans.get(p["channel"], 0) + 1
    _expect(chans, CHANNELS, "the sheets' channel lines", F.PASSES)
    F.need(all(p["by"].startswith("assistant, ") for p in ps), F.PASSES,
           "a selection is no longer `by: assistant`: amend H14's sentence that every one is")
    before = {}
    for r in rows:
        if r["disposition"] and not F._DISPOSED.fullmatch(r["disposed"]):
            before[r["disposed"]] = before.get(r["disposed"], 0) + 1
    _expect(before, BEFORE, "the dispositions that name no pass", F.LEDGER)
    _expect(sum(1 for r in rows if re.search(r"\bwas (applied|declined|carried)", r["note"])), WAS_NOTES,
            "the rows whose note keeps an old disposition", F.LEDGER)
    return d


# ---------------------------------------------------------------------------------------------- the diagram
def build():
    D = read_all()
    ps = D["passes"]
    h12 = poster_link("H12")
    h13 = poster_link("H13")
    old_presenter, new_presenter = list(PRESENTERS)
    c = Canvas(ID, "The disposition loop: anyone selects and groups, a program shows the ledger's rows as they "
                   "are, only "
               "the custodian decides on a sheet, twelve checks refuse or warn before anything is written, and the "
               "custodian commits the pass",
               "ADR-0079 (**Accepted (genesis)**, Batch 42, 2026.12.14, at R5; no confirmation required) answers what ADR-0078 "
               "leaves open: "
               "how the ledger's rows reach the custodian, and how the decision reaches the row. A **pass** is a "
               "presentation and the decisions made at it. The assistant, or anyone, chooses and groups rows in a "
               "selection, and nothing it writes is shown as a row's. One program, the presenter, renders the rows "
               "from the ledger at a named commit, every cell in the ledger's words, and says what the "
               "selection left "
               "out. **A disposition is the custodian's alone**: the custodian fills the sheet, and the assistant "
               "writes no decision cell. Each decision is checked before it is written, and a pass that fails writes "
               "nothing. The custodian commits the pass, locally. **The record and ADR-0078, the ledger's rule, "
               "are in force since 2026.12.14 (Batch 42)**, and no pass has been made since: the "
               "presenter is built and " + f"{PASS_COUNT} passes were made through it before that date, so what the "
               "ledger holds are dispositions made before either record was ratified. It was ratified with two "
               "residuals carried: a rendering by someone other than the drafter, "
               "on another machine, to the same bytes; and a reader who is not the drafter. What the ledger holds is " + linked(h12, "H12") + "; the passes "
                                                            "one by "
               "one are " + linked(h13, "H13") + ".",
               W, "ADR-0079 R5 (Accepted, Batch 42): provenance note (⟨K1⟩–⟨K8⟩, ⟨Q1⟩–⟨Q4⟩), Status and Status note, "
                  "Deployment "
               "position, Depends on, Relates to, Carries a debt against, Context, §0 (the labels), §1 P-1 to "
               "P-3, §2 "
               "SE-1 to SE-5, §3 SH-1 to SH-5, §4 DS-1 to DS-6, §5 (its table, CK-1 to CK-12, and As built), §6 PL-1 "
               "to PL-5, §7 BF-1, NM-1 to NM-3, §8 item by item, Options considered (whole), Consequences, Open "
               "obligations, Annex A, History (seven rows); ADR-0078 R11 §4, §5, §6 D-1, D-7, §8 L-4, L-7, L-9; "
               "findings/README.md (\"Dispositioning rows: a pass\"); G13 §4 and §7; the headers of tools/findings-present.py, "
               "tools/findings-sheet.py, tools/findings-lint.py, tools/findings-rows.py and tools/findings-seed.py. "
               "Read at build, at the pin, and compared with the literals in this diagram's source: ADR-0079's table "
               "of checks (each check's For and Result cells), the five programs' digests, the lines of "
               ".github/workflows/checks.yml that run them, .github/scripts/frozen-files.py (no rule for a "
               "pass), and "
               "every directory under findings/passes/ with the rows of findings/ledger.tsv that name it. The "
               "columns "
               "and cards headed as the diagram's reading are its own; no record makes them.",
               state=STATE_G13_LEDGER)
    c.note = AMENDED_G13
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y

    y = F.status_strip(c, X0, X1, y, [
        ("ADR-0079", "accepted", "Batch 42, 2026.12.14 · R5 · no confirmation required"),
        ("P-2: a disposition is written only by the presenter", INFORCE, ""),
        ("the presenter, its self-test and the check of PL-3", BUILT, ""),
        (f"{PASS_COUNT} passes under `findings/passes/`", ("Applied · none refused", "teal", None), ""),
        ("a freeze rule for a pass's directory (PL-4)", OWED, ""),
        ("Annex A's dependent entry on ADR-0078", ("ADR-0078 R10 · ratified with it, Batch 42", "blue", None), ""),
        ("a reproduction by someone other than the drafter (SH-5)", ("Residual ⟨K8⟩: carried, not met", "red", "2 3"), ""),
        ("a reader who is not the drafter (ADR-0029 A2)", ("Residual: not met", "red", "2 3"), ""),
        ("ADR-0078 (the ledger it writes)", "accepted", "Batch 42"),
        ("ADR-0070 §5.1, §5.2, §9 (related)", "proposed", ""),
        ("ADR-0029 §1 (the custodian)", "accepted", ""),
    ])
    y += c.legend(X0, y, [
        ("box", "grey", "the assistant, or anyone: chooses and groups, decides nothing"),
        ("box", "teal", "the program: shows, checks and writes what was decided"),
        ("box", "brown", "the custodian: the only one who decides, and who commits"),
        ("box", "red", "a refusal: nothing is written", "6 4"),
        ("box", "pink", "a warning: shown at the row, and takes it out of a group line"),
        ("box", "blue", "a clause of the record, in force"),
        ("box", "amber", "Proposed, or taken out of the condition"),
        ("arrow", "ink", "solid: what the next step takes"),
        ("arrow", "red", "dashed: a refusal", "7 5"),
    ], title="Read as") + 36

    # ================================================================== the picture: the loop
    y = F.band(c, X0, y, "The loop of a pass: six steps, and who may do each (§1 to §6; `findings/README.md`, "
               "\"Dispositioning rows: a pass\")", status="accepted", extra="built · in force since Batch 42")
    gap = 64
    n = 6
    cw = (WW - (n - 1) * gap) / n
    xs = [X0 + i * (cw + gap) for i in range(n)]
    steps = [
        ("1 · Select", "grey", [
            "**Who: the assistant, or anyone** (SE-1 ⟨K2⟩).",
            "**Writes a selection**, a text file: `by:` and `filter:` lines, then `# heading` lines, each "
            "followed by "
            "row identifiers; a line starting `> ` is a note on the heading or row above it.",
            "**\"A selection supplies identifiers and labels, and no cell\"** (SE-2). Headings, the filter and notes "
            "are shown apart, under the maker's name (SE-3).",
            "**May not**: write a `disposition`, `disposed` or `ref` cell, or any decision.",
        ]),
        ("2 · Present", "teal", [
            "**Who: the presenter**, `tools/findings-present.py present <selection> --at <commit> --out "
            "findings/passes/<date>-<n>`.",
            "**Reads the ledger from the commit's objects, never from a checkout** (SH-5).",
            "**Writes four files**: `presentation.md` (every selected row, every cell verbatim, the checks, and "
            "what the selection left out), `sheet.tsv`, a copy of the selection, and `pass.txt` (the commit and "
            "three digests).",
            "**\"The presenter decides nothing and proposes nothing\"** (P-3).",
        ]),
        ("3 · Decide, on the sheet", "brown", [
            "**Who: the custodian, and no one else** (DS-2 ⟨Q1⟩ ⟨K3⟩).",
            "**Fills `sheet.tsv`**: the `channel` line, and `decision`, `ref` and `note` on each line to decide; in "
            "an editor, or in the terminal with `tools/findings-sheet.py`, which \"fills in nothing by itself\".",
            "**\"The assistant writes no decision cell. A decision stated in the session is not a decision until it "
            "is on the sheet.\"**",
            "**An empty line decides nothing** (DS-3). A group line is offered only where no row warns and none is "
            "High or Medium-High (DS-4).",
        ]),
        ("4 · Check", "teal", [
            "**Who: the presenter**, `tools/findings-present.py apply findings/passes/<date>-<n>`.",
            "**Renders the presentation again and refuses unless the bytes are the same** (CK-2), then runs CK-1 to "
            "CK-12, the lint among them (CK-1, CK-12).",
            "**\"A check either refuses, and the pass writes nothing until the sheet is corrected, or "
            "warns\"** (§5).",
            "**\"It may refuse a decision and it never makes one\"** (P-3).",
        ]),
        ("5 · Write", "teal", [
            "**Who: the presenter, only if nothing refuses.**",
            "**Writes the ledger in the working tree** (PL-1): `disposition` and `ref` as decided; in `disposed`, "
            "the date, the pass and the channel the sheet states. `proposed` is left as it was.",
            "**A changed disposition gets `was` and the old one in `note`**, written by the presenter (CK-11).",
            "**Appends `result:` to `pass.txt`.** It does not regrade a state (NM-1), and it commits nothing.",
        ]),
        ("6 · Commit", "brown", [
            "**Who: the custodian, locally, with their own key** (DS-6 ⟨Q4⟩: \"the custodian, locally\").",
            "**Commits the pass directory and the ledger.** \"The assistant does not commit a pass.\"",
            "**\"The commit that carries the pass is the only signed act\"** (DS-5).",
            "**It narrows DS-5's gap and does not close it**: \"the key that signs is still the only evidence of "
            "whose hand.\"",
        ]),
    ]
    sh = max(c.card(0, 0, cw, t, b, draw=False, size=S) for t, _, b in steps)
    for i, (x, (t, a, b)) in enumerate(zip(xs, steps)):
        c.card(x, y, cw, t, b, accent=a, size=S, h=sh, anchor=f"step-{i + 1}")
    ay = y + 28
    for i in range(n - 1):
        c.arrow([(xs[i] + cw, ay), (xs[i + 1], ay)], "ink", sw=2.6)
    # the second lane
    ly = y + sh + 96
    lane = [
        (xs[1], 2 * cw + gap,
         "What the custodian is shown: `presentation.md` (§2 SE-4; §3 SH-1 to SH-5)", "teal", {}, [
            "**SH-1. Every cell of the row, in the ledger's words, none shortened** (drafter's choice: shortening "
            "\"is how a qualification gets lost\").",
            "**SH-2. How old the grading is**: the commit in `checked_at`, and whether it is behind the latest "
            "checkpoint. **SH-3. The result of each check of §5 for that row**, with what the check read. **SH-4. "
            "The rows tied to it**, each with its state and disposition.",
            "**SE-4. What the selection leaves out**: how many rows without a disposition are not in the selection, "
            "by severity; each High or Medium-High row among them, by identifier; and for each selected row, the "
            "rows the ledger ties to it that are not selected. \"A filter narrows what is decided at a pass. It "
            "cannot hide that it narrowed.\" Each count is stated, a zero included.",
            "**SH-5. A presentation is the same bytes each time**, and its SHA-256 is the presentation's digest, "
            "which the sheet carries.",
        ]),
        (xs[3], cw, "Refused: nothing is written (PL-5)", "red", {"tint": False, "dash": "6 4"}, [
            "**`refused.txt` in the pass directory, and no row changes.** \"Denials are part of the record\" "
            "(ADR-0020).",
            "**\"correct the sheet in a new pass\"** (README): a pass is made once.",
            "**None of the " + str(PASS_COUNT) + " passes at the pin was refused** (read at build).",
        ]),
        (xs[4], 2 * cw + gap,
         "Afterwards, on `main`: the rules a pass is held to (§6 PL-3, PL-4; §7 NM-2)", "teal", {}, [
            "**PL-3, in `checks`**: `tools/findings-present.py check` \"holds every pass to the ledger: each row a "
            "pass decided has that decision, or says in `note` what it was, and every row naming a pass names one "
            "that was applied\" (README).",
            "**NM-2. Not instead of the lint**: `checks` runs `tools/findings-lint.py` on every change, whatever "
            "wrote it.",
            "**PL-4. A pass's directory is not edited once it is on `main`.** \"A wrong decision is changed by a "
            "later pass (CK-11).\" [[red|The freeze rule for it is owed and not written]]: "
            "`.github/scripts/frozen-files.py` has no rule for `findings/passes/` (read at build).",
        ]),
    ]
    lh = max(c.card(0, 0, w_, t, b, draw=False, size=S, **k) for _, w_, t, _, k, b in lane)
    for x, w_, t, a, k, b in lane:
        c.card(x, ly, w_, t, b, accent=a, size=S, h=lh, **k)
    # step 2 -> what is shown; step 3 -> cannot tell; step 4 -> refused; steps 5, 6 -> afterwards
    c.arrow([(xs[1] + cw / 2, y + sh), (xs[1] + cw / 2, ly)], "teal", sw=2.2, label="renders, at a commit", lw=170)
    c.arrow([(xs[3] + cw / 2, y + sh), (xs[3] + cw / 2, ly)], "red", sw=2.4, dash="7 5",
            label="a check refuses", lw=140)
    c.arrow([(xs[5] + cw / 2, y + sh), (xs[5] + cw / 2, ly)], "brown", sw=2.4,
            label="the signed commit, merged to `main`", lw=260)
    c.arrow([(xs[2] + cw / 2, ly), (xs[2] + cw / 2, y + sh)], "teal", sw=2.2, label="read by the custodian", lw=180)
    # the loop back: from what a pass leaves on main, under the lane, up into step 1
    loop_y = ly + lh + 70
    c.arrow([(xs[4] + cw + gap / 2, ly + lh), (xs[4] + cw + gap / 2, loop_y), (xs[0] + cw / 2, loop_y),
             (xs[0] + cw / 2, y + sh)], "grey", sw=2.6,
            label="the loop: the next selection is made over the ledger as this pass left it. A row shown and not "
                  "decided stays as it is; a wrong decision is changed by a later pass, never by editing this one "
                  "(DS-3; PL-4; CK-11)", lpos=0.42, lw=980)
    y = loop_y + 50
    y += c.para(X0, y, WW, "**The colours are the actors.** Grey chooses and groups; teal shows, checks and writes; "
                "brown decides and signs. No arrow leaves a grey or teal box carrying a decision: the selection "
                "carries identifiers, the presentation carries the ledger's own cells, and the only decision in the "
                "loop is the custodian's line on the sheet. **In force since Batch 42 (2026.12.14)**: P-2, \"Once this "
                "record is in force, a disposition is written only by the presenter\", binds from that date, and no "
                "check refuses a disposition written another way (ADR-0078 R10, §8, \"Not checked\"). " +
                f"At the pin {sum(BEFORE.values())} dispositions name no pass (§7 BF-1) and {DECIDED} name one of "
                f"the {PASS_COUNT} passes.", 14.5, "muted") + 46

    # ================================================================== who may do what
    y = F.band(c, X0, y, "Who may do each thing: the assistant or anyone chooses and groups; only the custodian "
               "decides (§1, §2, §4; ADR-0078 §6 D-1)", status="accepted")
    y += c.table(X0, y, [("Act", 560, {"bold": True}), ("Who may", 620), ("Who may not, and what bounds it", 1500),
                         ("Clause", WW - 2680)], [
        {"cells": ["Write a proposal in `proposed`", "Anyone, the assistant included",
                   "A proposal decides nothing. The sheet's `p` key copies the ref a row's proposal names only "
                   "on the "
                   "custodian's keystroke", "ADR-0078 §6 D-1; SE-3"], "accent": "grey"},
        {"cells": ["Choose which rows are shown, in what groups and order", "Anyone, the assistant included",
                   "\"The assistant is a model choosing what the custodian sees.\" The record does not remove that; "
                   "it bounds it: SE-2 keeps its words out of every row, SE-3 puts them under its name, SE-4 makes "
                   "what it left out visible", "SE-1 ⟨K2⟩, SE-5"], "accent": "grey"},
        {"cells": ["Write a heading, the stated filter, a note on a group or a row", "The selection's maker",
                   "\"What the assistant adds is shown apart and under its name\". A heading here is the assistant's "
                   "text, not ADR-0047's label, which \"No model computes\"", "SE-3, SE-5"], "accent": "grey"},
        {"cells": ["Render the rows, the checks and what was left out", "The presenter, one program",
                   "It reads every cell from the ledger at the commit. It \"prints no time, path, locale or other "
                   "value of the machine it runs on\"", "P-1, SE-2, SH-5"], "accent": "teal"},
        {"cells": ["**Decide: fill a `decision`, its `ref` and a note; state the channel**",
                   "**The custodian, alone**",
                   "**Not the assistant**: \"The assistant writes no decision cell.\" Not the presenter: it "
                   "\"decides nothing and proposes nothing\". Not the terminal sheet: it \"fills in nothing by "
                   "itself\", and a paste \"sets no decision\"", "DS-2 ⟨Q1⟩ ⟨K3⟩; ADR-0078 §6 D-1"],
         "accent": "brown"},
        {"cells": ["Decide a group of rows on one line", "The custodian, where the sheet offers a group line",
                   "Only where no row in the group has a warning from §5 and none is High or Medium-High. A stale "
                   "grading (CK-4) is not such a warning ⟨K6⟩. Every row is still listed; a row's own filled line "
                   "takes it out of the group", "DS-4 ⟨Q2⟩"], "accent": "brown"},
        {"cells": ["Refuse a decision, or warn about a row", "The presenter",
                   "\"It may refuse a decision and it never makes one\": \"A carrier's checks may refuse and never "
                   "admit\" (ADR-0069 §9 C-2, Proposed); \"Gates enable voting; they do not vote\" (ADR-0024 §4)",
                   "P-3; §5 ⟨K4⟩"], "accent": "teal"},
        {"cells": ["Write `disposition`, `disposed` and `ref` in the ledger", "The presenter, from a filled sheet",
                   "\"The assistant does not write a `disposition`, `disposed` or `ref` cell by any other route.\" "
                   "[[blue|Once this record is in force]]: it is, since Batch 42 (2026.12.14)", "P-2; PL-1"], "accent": "teal"},
        {"cells": ["Regrade a state", "Whoever checks the row against the tree, with evidence",
                   "Not the presenter: it \"shows a state and refuses on it (CK-5)\". \"Regrading has no "
                   "mechanism\": "
                   "a regrade is still made by hand", "NM-1; ADR-0078 §5; Open obligations"], "accent": "grey"},
        {"cells": ["**Make and sign the commit that carries a pass**", "**The custodian, locally**",
                   "**Not the assistant**: \"The assistant does not commit a pass.\" The presenter commits nothing, "
                   "and says so when it applies a sheet", "DS-6 ⟨Q4⟩"], "accent": "brown"},
        {"cells": ["Change a decision already written", "The custodian, at a later pass",
                   "The pass directory is not edited. The presenter writes `was` and the old disposition in `note` "
                   "(CK-11; ADR-0078 L-7)", "PL-4; CK-11"], "accent": "brown"},
    ], size=S, accent="grey", anchor="who-may") + 60

    # ================================================================== the checks
    y = F.band(c, X0, y, "Each decision is checked before it is written: CK-1 to CK-12, what each compares, and "
               "whether it refuses or warns (§5 ⟨K4⟩)", status="accepted", extra="the list is closed; built")
    kind = {"refuses": ("[[red|Refuses]]", "red"), "warns": ("[[pink|Warns]]", "pink"),
            "note": ("Shown, as a note", "grey"), "written": ("[[teal|Written]]", "teal")}
    rows_ck = [
        ("CK-1", "The row, as it would be written", "`tools/findings-lint.py`, called on it and not restated: \"two "
         "statements of one rule are held together only by tests (ADR-0033 A11)\"", "refuses",
         "Refuses.", "Carrier `none` for `carried`, a missing `ref`, a carrier that is not there (L-9) all arrive "
         "here, from the lint"),
        ("CK-2", "The row's cells, and the sheet's digest", "the cells the presentation showed, and the "
         "presentation's digest: \"a decision binds to what was shown, as a vote binds to its digests (ADR-0024 "
         "§3)\"", "refuses", "Refuses: present again.", "The presentation is rendered again from its commit and "
         "has to be the same bytes as the kept one"),
        ("CK-3", "The lines its evidence cites, at the commit in `checked_at`", "the same file at the "
         "presentation's commit", "warns", "Warns where one is not still there.", "A check of every row. Its warning "
         "takes the row out of a group line. Where the evidence says its lines are \"the lines under against\", it "
         "reads `against`. Evidence with nothing to compare warns"),
        ("CK-4", "The commit the row is graded at", "the latest checkpoint", "note",
         "Shown where it is behind, \"as a note that takes no row out of a group line\" ⟨R3⟩ ⟨K6⟩. Before R3: "
         "warned.",
         "The custodian: \"The tool should not block on CK-4 warning.\" A group decision can cover rows whose "
         f"grading is stale. Since G13 is the latest checkpoint, all {D['rows']:,} rows are behind it, and the note would "
         "stand at every row (read at build)"),
        ("CK-5", "The state of a row decided `applied`", "appears addressed or superseded", "refuses",
         "Refuses (L-4).", "\"An open row is regraded first, with its evidence, and the presenter does not "
         "regrade\""),
        ("CK-6", "Each commit `ref` names, for `applied`", "its date, its subject, and the cited evidence lines it "
         "last wrote", "warns", "Warns where it wrote none of them.", "Where no cited line can be traced to a "
         "commit, it says that nothing was compared for that commit ⟨R4⟩"),
        ("CK-7", "The reason of a row decided `declined`", "a sentence: at least five words and a full stop "
         "(drafter's choice of the measure)", "refuses", "Refuses.", "\"It checks the reason's form, not whether it "
         "is true\""),
        ("CK-8", "The lines a row decided `declined` is against", "the same lines at the grading", "warns",
         "Warns: what it was against still reads the same.", "\"the check the first pass lacked\" (FL-0327). It "
         "warns too where nothing can be compared"),
        ("CK-9", "Each item, record or gaps row the carrier of a `carried` row names", "the latest checkpoint, or "
         "the file, as it states it", "refuses", "Refuses where one is not there or not open (L-9).",
         "Refuses through the lint's L-9"),
        ("CK-10", "A tied row (SE-4): one named in `same_as` or in `note`", "its disposition", "warns",
         "Warns where it differs.", "Shown at the row"),
        ("CK-11", "A disposition that changes", "the old one", "written", "Written, not asked: `was` and the old "
         "disposition go in `note`.", f"L-7's form. At the pin {WAS_NOTES} rows carry such a note: no pass has "
         "changed a disposition (read at build)"),
        ("CK-12", "The ledger with every decision of the sheet applied", "the whole lint, against the "
         "presentation's commit", "refuses", "Refuses: nothing is written.", "The pass as a whole. One refusal "
         "anywhere, and no row is written"),
    ]
    F.need([r[0] for r in rows_ck] == [k[0] for k in CK], "H14", "the checks drawn are not the checks recorded")
    y += c.table(X0, y, [("Check", 90, {"bold": True}), ("What it reads", 620), ("What it compares it with", 800),
                         ("Refuses or warns", 190), ("Result (§5's table)", 620),
                         ("As built (§5, \"As built\"; the presenter's header)", WW - 2320)],
                 [{"cells": [k, a, b, kind[t][0], res, built], "accent": kind[t][1]}
                  for k, a, b, t, res, built in rows_ck], size=S, accent="grey", anchor="checks") + 20
    y += F.row_cards(c, X0, y, WW, 26, [
        ("Refuse, or warn (§5)", [
            "**A refusal** stops the pass: \"the pass writes nothing until the sheet is corrected\". Six checks "
            "refuse: CK-1, CK-2, CK-5, CK-7, CK-9, CK-12.",
            "**A warning** \"is shown at the row and takes the row out of any group line (DS-4)\". Four warn: CK-3, "
            "CK-6, CK-8, CK-10. At apply, a group decision is refused for a row that warns for it, which is then "
            "decided on its own line.",
            "**CK-4 is a note** ⟨K6⟩ and **CK-11 is written, not asked**.",
            "As built, a sheet with no `channel` line is refused, and so is a decision cell on a row with a "
            "`same_as` (drafter's choices).",
        ], "red", {"tint": False}),
        ("What the checks do not say (§5)", [
            "**\"CK-3, CK-6 and CK-8 read lines. An unchanged line does not show that a finding is still true, and a "
            "changed one does not show that it is answered. They tell the custodian where to read.\"**",
            "**\"A pass that raises no warning has established nothing\"**: \"A clean run refuses nothing and "
            "establishes nothing\" (ADR-0073).",
            "**\"The warnings are mechanical. They can point at a line that does not matter and pass one that "
            "does.\"**",
        ], "pink", {"tint": False}),
        ("The list is closed (§5; §8)", [
            "**\"The list is closed, and grows by a revision of this record\"** (drafter's choice).",
            "**The self-test** shows each refusal on a sheet made to break it and each warning on a row made to "
            "raise it: 34 cases, \"every one as expected\" (§8, the assistant's run). \"CK-4 is exercised by the "
            "fixture's checkpoint and not by a case of its own.\"",
            "**In `checks`**: `tools/findings-present.py --selftest`, then `check` (read at build).",
        ], "teal", {}),
        ("The group line (DS-4 ⟨Q2⟩), at the pin", [
            "**\"One decision covers a group only where no check warns and no row is serious.\"** \"an absence of "
            "warnings is not a reading\".",
            f"**{GROUP_LINES['offered']} group lines were offered over the {PASS_COUNT} passes, and "
            f"{GROUP_LINES['filled']} were filled, all in one pass**, `{GROUP_LINES['passes'][0]}`; every other "
            "decision is a row's own line (read at build).",
            "**No High or Medium-High row can ride on a group decision.** One instruction in session covered eleven "
            "of them, before there was a sheet (Context).",
        ], "brown", {}),
    ], size=S) + 60

    # ================================================================== the sheet, the selection: clause by clause
    y = F.band(c, X0, y, "The selection, the sheet and what a pass leaves, clause by clause (§1, §2, §4, §6, §7)",
               status="accepted", extra="R5 · in force since Batch 42")
    y += F.row_cards(c, X0, y, WW, 26, [
        ("§1 · A disposition is made at a presentation ⟨K1⟩ ⟨K3⟩", [
            "**P-1.** A **presentation** is what one program, the presenter, renders from the ledger at a named "
            "commit for a named selection. A **pass** is a presentation and the decisions made at it. A pass here "
            "is a disposition pass, not the review pass of ADR-0029 A2.5.",
            "**P-2.** \"Once this record is in force, a disposition is written only by the presenter, from a "
            "decision made at a presentation.\"",
            "**P-3.** \"The presenter decides nothing and proposes nothing.\"",
        ], "blue", {}),
        ("§2 · The assistant chooses and groups, and adds nothing to a row ⟨K2⟩", [
            "**SE-1.** A selection is a file: row identifiers, each under a group heading, in an order, with who "
            "made it and the filter it applied, stated in words. \"Anyone may make one, the assistant included.\"",
            "**SE-2.** \"Nothing the assistant writes is shown as the row's.\"",
            "**SE-3.** What the assistant adds is shown apart and under its name.",
            "**SE-4.** The presenter says what the selection leaves out.",
            "**SE-5.** \"a model that decides what the Thinker sees is a second Thinker without an alphabet\" "
            "(ADR-0047, quoting ADR-0037). \"A selection is that, and this record does not remove it. It bounds "
            f"it\". At the pin every one of the {PASS_COUNT} selections is `by: assistant`.",
        ], "blue", {}),
        ("§4 · The custodian decides, on a sheet ⟨K3⟩", [
            "**DS-1.** One line for each selected row, with empty cells for the decision, its `ref` and a note. A "
            "row with a `same_as` has a line too, with no decision cell: it is decided by the row it names. The "
            "sheet carries the presentation's digest.",
            "**DS-2.** The custodian fills the sheet ⟨Q1⟩: \"C-2 stands\". \"A disposition is stricter here than a "
            "ratification is.\"",
            "**DS-3.** An empty line decides nothing.",
            "**DS-4.** A group line only where no check warns and no row is serious ⟨Q2⟩.",
            "**DS-5.** The presenter cannot tell whose hand filled the sheet.",
            "**DS-6.** The custodian makes and signs the commit, locally ⟨Q4⟩.",
        ], "blue", {}),
        ("§6 · What a pass leaves in the tree", [
            "**PL-1. In the row**: `disposition` and `ref` as decided; in `disposed`, the date, the pass and the "
            "channel the sheet states.",
            "**PL-2. In a directory of its own**, `findings/passes/` and the pass's date and number: "
            "`selection.txt`, `presentation.md`, `sheet.tsv` and `pass.txt`. The presentation is kept, \"as what the "
            "custodian was shown\" (drafter's choice).",
            "**PL-3.** A check in `checks`. **PL-4.** Not edited once on `main`. **PL-5.** A refused pass leaves a "
            "record too.",
            f"**At the pin** (read at build): {PASS_COUNT} directories, each with those four files and no "
            f"`refused.txt`; {SHOWN} rows shown, {DECIDED} decided: {BY_PASS['applied']} applied, "
            f"{BY_PASS['declined']} declined, {BY_PASS['carried']} carried (" + linked(h13, "H13") + ").",
        ], "blue", {}),
        ("§7 · What stands from before, and what the mechanism is not", [
            f"**BF-1. \"The dispositions already written stand\"** ⟨Q3⟩: {BEFORE[list(BEFORE)[0]]} carried and "
            f"{BEFORE[list(BEFORE)[1]]} declined, whose `disposed` cells \"say they were instructions in session, "
            "which is what they were. They are not presented again.\"",
            "**BF-1 stated two debts about them at R1**: their `carried` rows were not yet \"carried as named debt into "
            "the genesis debt ledger\", since ADR-0029 A5 was pending; and they rested on ADR-0078, then Proposed.",
            "⟨B42⟩ \"Both were ratified with this record (Batch 42): A5 is applied, and ADR-0078 was ratified at its "
            "R11, whose D-1 says that these rows stand.\" **G13 §4 is the first debt ledger with A5's line**: "
            f"{D['carried']} rows carried as named debt.",
            "**Not a review pass** (G13 §4): \"" + G13_A25[:1].upper() + G13_A25[1:] + "\".",
            "**NM-1. Not a regrading. NM-2. Not instead of the lint. NM-3. Not part of TOPAK's mechanism or of any "
            "trusted base**: the repository's own tooling.",
        ], "blue", {}),
    ], size=S) + 60

    # ================================================================== the five programs
    y = F.band(c, X0, y, "The five programs: what each does, in its own header's words, and where it runs (`tools/`; "
               "`.github/workflows/checks.yml`)", status=BUILT)
    y += c.table(X0, y, [("Program", 330, {"bold": True}), ("Digest at the pin", 190), ("What it does", 1500),
                         ("In `checks` (read at build)", 620), ("Decides anything?", WW - 2640)], [
        {"cells": ["`tools/findings-present.py`", f"`{TOOLS['tools/findings-present.py']}`, the digest §5 and §8 "
                   "cite at R4",
                   "\"Present findings-ledger rows for disposition, and apply the custodian's decisions\". `present` "
                   "renders a presentation and a decision sheet at a commit; `apply` checks the filled sheet, then "
                   "writes the ledger; `check` holds every pass to the ledger (PL-3); `--selftest` shows each "
                   "refusal and each warning",
                   "`--selftest` and `check`, strict, in the step \"Every disposition pass agrees with the ledger\"",
                   "No. \"The presenter decides nothing (P-3). It shows, checks and writes what was decided.\""],
         "accent": "teal"},
        {"cells": ["`tools/findings-sheet.py`", f"`{TOOLS['tools/findings-sheet.py']}`",
                   "\"Fill a pass's decision sheet in the terminal\". It edits `sheet.tsv` in the pass directory, "
                   "\"and nothing else\", each cell \"on a keystroke of whoever is at the keyboard\". What it shows "
                   "of a row is read from the kept `presentation.md`. `v` runs the checks apply would run, on a "
                   "copy, and writes no ledger",
                   "[[red|Not run in checks]], though it has a `--selftest`. ADR-0079 does not name this program; "
                   "`findings/README.md` does (the diagram's reading)",
                   "No. \"It fills in nothing by itself.\" Pasted text \"sets no decision and moves nothing\""],
         "accent": "brown"},
        {"cells": ["`tools/findings-lint.py`", f"`{TOOLS['tools/findings-lint.py']}`",
                   "\"Check the form of the findings ledger\": L-1 to L-9 and the form. `--counts` prints a cut's "
                   "counts; `--selftest` breaks a small ledger each way. The presenter calls it for CK-1 and CK-12",
                   "`--selftest`, then `--base <the base> --counts`, strict, in the step \"The findings ledger is "
                   "well formed\"",
                   "No. \"This reads form. It cannot tell ... that a disposition is the custodian's\""],
         "accent": "teal"},
        {"cells": ["`tools/findings-rows.py`", f"`{TOOLS['tools/findings-rows.py']}`",
                   "\"Rows of the findings ledger for a document that states findings\". `--check`: every item of a "
                   "later derived document has a row, or a reason it has none. `--rows` prints the rows for a "
                   "document's items; \"Nothing is written to the ledger by this script\"",
                   "`--check`, strict, in the same step as the lint", "No. It builds Found cells, and \"the state, "
                   "the carrier and the note are the enterer's to correct\""], "accent": "teal"},
        {"cells": ["`tools/findings-seed.py`", f"`{TOOLS['tools/findings-seed.py']}`",
                   "\"Build the seed of the findings ledger from the annex of the 2026.11.11 self review\". "
                   "`--check` "
                   "rebuilds it and compares the Found columns with the ledger's first rows; \"the State and "
                   "Disposition columns are the ledger's to move\"",
                   "`--check`, strict, in the same step as the lint",
                   "No. \"Every row has ... no disposition. Nothing is regraded and nothing is merged by "
                   "judgement.\""],
         "accent": "teal"},
    ], size=S, accent="grey", anchor="programs") + 14
    y += c.para(X0, y, WW, f"**A pass's digest holds only for the presenter that made it** (Consequences). At "
                           f"the pin "
                f"`pass.txt` names two presenters: `{old_presenter}` for `{PRESENTERS[old_presenter][0]}`, the first "
                f"pass, and `{new_presenter}`, the one in the tree, for the other {len(PRESENTERS[new_presenter])}. "
                "\"an old pass is checked with the presenter at its own commit\"; the kept presentation \"is "
                "what the "
                "custodian read, whichever presenter renders it later\". The diagram re-reads the kept files' "
                "digests against `pass.txt`; it does not render a presentation again.", 14, "muted") + 56

    # ================================================================== why, ratification, options, obligations
    y = F.band(c, X0, y, "Why the record was drafted, its ratification condition item by item (§8), the options, the "
               "obligations and the History", status="accepted", extra="nine of the ten conditions that remain met; two residuals carried")
    y += F.row_cards(c, X0, y, WW, 26, [
        ("The request ⟨K1⟩ to ⟨K5⟩ (Context)", [
            "The custodian, in session on 2026.11.29: " + QUOTES["request"],
            "**What ADR-0078 leaves open**: it says who decides and what a written disposition must look like. \"It "
            "does not say how the rows reach the custodian, or how the decision reaches the row.\"",
        ], "brown", {}),
        ("How the first pass went, before there was a presenter (Context)", [
            "**The assistant chose the rows**: it proposed a disposition for 192 of the 938 rows and for no others.",
            "**The decisions were three words each, given in the session.** The assistant wrote the cells.",
            "**The display changed a decision, and the display was the assistant's**: after \"accept all declined\" "
            "the custodian asked to see the rows, and took three back. \"Nothing but the assistant decided what was "
            "on that page.\"",
            "**The commits do not show whose hand**: made in the custodian's checkout, where the custodian's "
            "signing key was loaded (FL-0926).",
        ], "red", {"tint": False}),
        ("What is settled, and by whom (provenance note)", [
            "**The custodian**: ⟨K1⟩ a mechanism displays the entries; ⟨K2⟩ the assistant may filter and group; "
            "⟨K3⟩ the disposition is the custodian's; ⟨K4⟩ the mechanism runs the mechanical checks; ⟨K5⟩ a record "
            "is drafted; ⟨K6⟩ \"The tool should not block on CK-4 warning.\"; ⟨K7⟩ the first pass and the check in "
            "`checks` are marked Met.",
            "**Answers**: ⟨Q1⟩ \"C-2 stands\"; ⟨Q2⟩ \"C-4 stands; but, each all lines should be show in the sheet\"; "
            "⟨Q3⟩ \"they stand\"; ⟨Q4⟩ \"the custodian, locally\".",
            "**The drafter**: every other choice, among them one program for showing, checking and writing, no "
            "shortened cell, the kept presentation, and the measure of CK-7.",
        ], "brown", {"tint": False}),
        ("What ADR-0070 (Proposed) says of the same arrangement (Context)", [
            "\"Nothing it produces takes effect except through the custodian's act\". \"The custodian's merge has "
            "no predicate, and admits any file at any length. So the exclusion rests on a person reading\".",
            "Its assumption A-0070-1: the custodian \"does not delegate the act to the assistant\". A-0070-2: \"No "
            "credential that can write the default branch or a tag is reachable from an assistant session\". The "
            "first pass strained the first, and its commits show the second did not hold in it.",
            "\"Silence is not a disposition\" (§9).",
        ], "amber", {}),
    ], size=S) + 24
    y += c.table(X0, y, [("", 50, {"bold": True}), ("Condition (§8)", 1150),
                         ("State, as the record marks it at R5 and at ratification", 1350),
                         ("The pin (the diagram's reading)", WW - 2550)], [
        {"cells": ["1", "**The presenter exists**, renders a presentation and a sheet, and applies a filled sheet",
                   MET + " on the branch `findings-presenter`, by the assistant's runs",
                   f"`tools/findings-present.py` is `{new_presenter}`, the digest the record cites"],
         "accent": "green"},
        {"cells": ["2", "**Its self-test shows each refusal of §5**, CK-1, CK-2, CK-5, CK-7, CK-9 and CK-12, "
                        "and each "
                        "warning", MET + " by the assistant's run: 34 cases",
                   "The self-test is a step of `checks`. The diagram does not run it"], "accent": "green"},
        {"cells": ["3", "**A refused pass leaves its record** (PL-5)", MET + " by the self-test",
                   "No pass at the pin was refused, so no `refused.txt` is in the tree"], "accent": "green"},
        {"cells": ["4", "**Two renderings of one presentation are the same bytes** (SH-5), one of them made by "
                        "someone other than the drafter, on another machine",
                   "[[amber|Taken out of the condition at R5]] ⟨K8⟩, \"and carried as a residual pending "
                   "independent review\". \"It is not met.\" The drafter rendered one presentation of 52 rows "
                   "twice, on one machine, to the same bytes",
                   "Open obligations say what there is, \"none of it that reproduction\": the drafter's two "
                   "renderings, `apply` at each of the nine passes, and the assistant's rendering of pass "
                   "2026.11.30-2 again on 2026.12.14, each on the custodian's machine"], "accent": "amber"},
        {"cells": ["5", "**The custodian has read one presentation against the ledger rows it shows, cell by cell**",
                   MET + " at ratification ⟨B42⟩, \"by the custodian's reading, in session, 2026.12.14\": the "
                   "presentation of pass 2026.11.30-2, rows FL-0126 and FL-0828, against the ledger at `409e31c`. "
                   "The custodian's answer: \"Read, and faithful\"",
                   "The pass is in the tree, with the presentation the custodian read"], "accent": "green"},
        {"cells": ["6", "**A presentation of a selection that leaves rows out states them** (SE-4)",
                   MET + " in the self-test and in the trial", "—"], "accent": "green"},
        {"cells": ["7", "**The custodian has made one pass through it**",
                   MET + " ⟨K7⟩: pass 2026.11.29-1, 52 rows applied on the custodian's sheet and committed by the "
                   "custodian, merged as PR #123",
                   f"{PASS_COUNT} passes at the pin. The first is `{PRESENTERS[old_presenter][0]}`, made by the "
                   f"presenter at `{old_presenter}`"], "accent": "green"},
        {"cells": ["8", "**The check of PL-3 runs in `checks`**", MET + " ⟨K7⟩: both run on `main` in `checks`",
                   "`tools/findings-present.py --selftest` and `check` are lines of `checks.yml`"],
         "accent": "green"},
        {"cells": ["9", "**The dependent entry of Annex A is drafted**", MET + " at R5: \"drafted as ADR-0078 R10\"",
                   "ADR-0078 §6 D-1 now says \"A disposition is written at a pass\". R10 adds no rule to the "
                   "lint, and ADR-0078 was ratified in the same batch"],
         "accent": "green"},
        {"cells": ["10", "**A reader who is not the drafter** (ADR-0029 A2)",
                   NOTMET + ". \"It stood so at ratification, and is named as a residual pending independent review\" "
                   "⟨B42⟩",
                   "The B42 row: \"Not reviewed by a reader other than the drafter\" (ADR-0029 A2.5). The six "
                   "readings of R1 are \"not the reader ADR-0029 "
                   "A2 asks "
                   "for\""], "accent": "red"},
        {"cells": ["11", "**The custodian's reading of every drafter's choice and recommendation**",
                   "Q1 to Q4 are answered. " + MET + " at ratification ⟨B42⟩: \"the custodian adopted the drafter's "
                   "choices as written\"", "—"],
         "accent": "green"},
    ], size=S, accent="blue") + 24
    g = 30
    w3 = (WW - 2 * g) / 3
    b1 = F.stack(c, X0, y, w3, [
        ("Where the record's text is behind the tree at the pin, or was until Batch 42 (the diagram's reading)", [
            "**The Status note said \"Built on the branch `findings-presenter` and not yet run on GitHub\" and \"No "
            "pass has been made\"** until ratification. [[green|Replaced at Batch 42]]: the note now says the "
            f"presenter runs in `checks` and \"nine passes have been applied\", and {PASS_COUNT} are in the tree.",
            "**Three programs still call the record Proposed**: the presenter's header, `tools/findings-sheet.py` "
            "and a comment in `checks.yml`. The B42 row says so and says why none was edited: the presenter's "
            "digest is cited, \"and a change to it is drafted alone (NM-3)\". Every kept presentation says "
            "Proposed too, and a pass's directory is not edited.",
            "**The terminal sheet, `tools/findings-sheet.py`, is in no clause of the record.** It is the program "
            "nearest the custodian's hand; `findings/README.md` describes it.",
            "**One sheet's channel line is not a channel** (`2026.11.30-3`), and nothing checks that a channel line "
            "says how and by whom the sheet was filled (" + linked(h13, "H13") + ").",
            "None of these is changed here. A diagram edits no record; they are reported as findings.",
        ], "red", {"tint": False, "dash": "6 4"}),
        ("Annex A: one dependent entry, drafted as ADR-0078 R10 and in force with that record", [
            "**1. ADR-0078, R-revision (dependent on ADR-0079, Proposed).** §6 D-1: a disposition is written at a "
            "pass, and `disposed` names the pass and the channel. §8: a rule that a disposition entered after this "
            "record's ratification names a pass that is in the tree (PL-3). §11 and Open obligations follow. The "
            "ledger's README gains the pass. [[green|Drafted as R10]] (2026.12.14), \"with one difference: no rule is "
            "added to the lint\": ADR-0078 §8 \"lists as not checked that a disposition names one at all\". "
            "\"ADR-0078 was ratified in the same batch (Batch 42), and the entry is in force with it.\"",
        ], "blue", {"tint": False, "status": "accepted", "status_extra": "R10 · Batch 42"}),
    ], gap=16, size=S)
    b2 = F.stack(c, X0 + w3 + g, y, w3, [
        ("Open obligations", [
            "**A freeze rule for a pass's directory** (PL-4), in `.github/scripts/frozen-files.py`. Under ADR-0070 "
            "§5.1 that change is drafted alone.",
            "**Regrading has no mechanism.** CK-5 refuses an open row for `applied`, and a regrade is still made by "
            "hand.",
            "**Whether a second reader's pass is recorded the same way.** ADR-0078 §6 D-7 calls a disposition "
            "author-dispositioned until a reader who is not the author has read the finding, and has no column for "
            "it. Not decided.",
            "**Residual, pending independent review** ⟨K8⟩: two renderings of one presentation are the same bytes "
            "(SH-5), one of them made by someone other than the drafter, on another machine. \"It was a line of §8 "
            "until R5, and the record was ratified with it owed.\"",
            "**Residual, pending independent review: a reader who is not the drafter** (ADR-0029 A2). \"§8's line "
            "stood not met at ratification, and the custodian named it a residual.\"",
            "**ADR-0066** owes what a release seat must be shown (FL-0898). Whether anything here carries over to a "
            "deployment's seats was not examined.",
            "**Obligations of other records this record bears on**, none discharged here: ADR-0025 (a custody row "
            "for the ADR corpus itself); ADR-0024 (a grant seat reviewing against a check not derived from the "
            "author's artifacts); ADR-0070 (G11 item 66); ADR-0074 H-1 (`findings/passes/` needs a holding).",
        ], "red", {"tint": False, "status": "open"}),
    ], gap=16, size=S)
    b3 = F.stack(c, X0 + 2 * (w3 + g), y, w3, [
        ("Consequences, negative", [
            "**A group decision can cover rows whose grading is stale** ⟨K6⟩. \"The custodian sees the note at each "
            "row, and nothing checks the grading again.\"",
            "**It is slower than three words.**",
            "**It does not show whose hand** (DS-5). \"A sheet can be filled by anyone who can write the file\".",
            "**The custodian's view of the ledger then rests on one more program the assistant drafted.** \"A defect "
            "in the presenter misleads quietly.\"",
            "**The warnings are mechanical.**",
            "**A presentation of a wide selection is long**, since nothing is shortened (SH-1), and a pass "
            "directory grows by a presentation each pass.",
            "**A pass's digest holds only for the presenter that made it.**",
            "**The custodian commits each pass** (DS-6), \"one more act than a sentence in session\".",
        ], "grey", {"tint": False}),
        ("Consequences, positive", [
            "**The custodian reads the row, not an account of it.**",
            "**What the assistant contributes is bounded and labelled.** **A filter shows its edges.**",
            "**A decision is checked when it is made**, and a pass that fails writes nothing.",
            "**A pass can be derived again**: the commit, the selection and the sheet are in the tree.",
            "**The rows that need a second look cannot ride on a group decision** (DS-4).",
        ], "teal", {"tint": False}),
    ], gap=16, size=S)
    y = max(b1, b2, b3) + 30
    c.text(X0, y + 16, "**Options considered, whole**", 15, "ink")
    y += 32 + c.table(X0, y + 32, [("Option", 1200, {"bold": True}), ("Disposition", WW - 1200)], [
        {"cells": ["Keep the first pass's way: the assistant shows rows in the session and writes what the custodian "
                   "says", "[[red|Rejected.]] What the custodian sees is the assistant's composition, and the "
                   "decision is relayed. Three rows were taken back only because the custodian asked to see them"],
         "accent": "red"},
        {"cells": ["The custodian edits the ledger's cells in an editor",
                   "[[red|Rejected.]] 938 rows of eighteen columns, no check at the moment of decision, and nothing "
                   "that ties a decision to what was read"], "accent": "red"},
        {"cells": ["The pull request is the gate: the custodian reviews the ledger's diff at merge",
                   "[[red|Rejected.]] A diff of cells is not a presentation, and \"The custodian's merge has no "
                   "predicate\" (ADR-0070 §5.1)"], "accent": "red"},
        {"cells": ["The assistant enters a decision stated in session, marked as relayed", "[[red|Not taken]] ⟨Q1⟩"],
         "accent": "amber"},
        {"cells": ["A group line always, with warnings shown and not binding", "[[red|Not taken]] ⟨Q2⟩"],
         "accent": "amber"},
        {"cells": ["Keep each rendered presentation as an evidence file",
                   "[[green|Taken]] ⟨R1⟩ (drafter's choice): what the custodian was shown is kept, as the mechanism "
                   "keeps what a reader is shown (§6). At the initial draft: not taken"], "accent": "green"},
        {"cells": ["The assistant commits a pass the custodian filled", "[[red|Not taken]] ⟨Q4⟩"], "accent": "amber"},
        {"cells": ["A page with controls in place of a sheet", "Not decided. It needs a runtime the tree does not "
                   "hold; the files of §6 would serve it"], "accent": "grey"},
    ], size=S, accent="grey") + 30
    c.text(X0, y + 16, f"**History** ({len(D['history'])} rows; the draft and R1 to R4 each \"not reviewed\", and "
           "B42 \"Not reviewed by a reader other than the drafter\"): each row's own lead, read at build", 15, "ink")
    hrows = []
    for tag, kind_, lead, source, state in D["history"]:
        if tag == "B42":      # its A2.5 sentence is QUOTES["b42_a25"]
            F.need("Accepted (genesis)" in state, ADR, "History row B42's state is no longer Accepted: amend H14")
        elif tag != "R5":
            F.need("not reviewed" in state, ADR, f"History row {tag} no longer says not reviewed: amend H14")
        hrows.append([tag, kind_, lead, source, state])
    y += 32 + c.table(X0, y + 32, [("Tag", 60, {"bold": True}), ("Kind", 260), ("Change, its lead", 1500),
                                   ("Source", 980), ("State", WW - 2800)], hrows, size=S, accent="grey")
    c.ymax = max(c.ymax, y)
    return c
