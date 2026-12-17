"""H13 — What moved in the findings ledger from the day it was seeded to Genesis Checkpoint G13, the first cut that measures it
(ADR-0078 and ADR-0079, both Accepted in Batch 42). The ledger reached `main` on 2026.11.29, after G12 (2026.11.16), so G12's
tree holds none and G13 has no earlier cut to be compared with. The diagram shows everything that moved between the seed
and G13: two instructions in session, each pass under `findings/passes/` in order, the rows entered, the regrades and
the running totals; what ADR-0078 §7 asks of a checkpoint against what G13 carries, clause by clause; and the period
after G13, in which nothing has moved at the pin.

Read at build time: the ledger at the pin and at the commit it reached `main` at, every pass directory at the pin, and
the ledger at each pass's own commit. Each is compared with the literals below, in both directions.

Drawn 2026.12.02 at `1f9bdc0`, and brought the same day to the pin `532ea06`, where the ledger holds 41 more rows,
entered on 2026.12.02 after the last pass (`ENTRIES`, `BATCH_CELLS`): rows entered, and no pass. They are the last
line of the running totals. One of them, DF-40 of its source, states the damage to pass `2026.11.30-3`.

Brought on 2026.12.06 to the pin `2b4530a`, where the ledger holds one more row, FL-0984, entered in session with no
document and after the last pass (`IN_SESSION`): a third entry, and the new last line of the running totals.

Brought on 2026.12.08 to the pin `31a657c`, where the ledger holds eight more rows, FL-0985 to FL-0992, entered in
session building and measuring the scripted cell Observer, after the last pass (`SESSION_1208`): a fourth entry, and
the new last line of the running totals.

Brought on 2026.12.09 to the pin `854616d`, where the ledger holds six more rows, FL-0993 to FL-0998, entered in
session building the Reader's facts and running the Reader rehearsal, after the last pass (`SESSION_1209`): a fifth
entry, and the new last line of the running totals.

Brought on 2026.12.11 to the pin `a784a81`, where the ledger holds four more rows, FL-0999 to FL-1002, PT-1 to PT-4 of
`derived/topak-power-of-ten-reading-2026.12.11.md`, entered after the last pass (`BATCH_1211`): a sixth entry, and
the new last line of the running totals.

Brought the same day to the pin `2ee6e65`, where the ledger holds six more rows, FL-1003 to FL-1008, L-1 to L-6 of
`derived/topak-poc-containers-before-kubernetes-2026.11.26.md`, entered after the last pass (`BATCH_1211B`): a seventh
entry, and the new last line of the running totals.

Brought on 2026.12.13 to the pin `60de43e`, where the ledger holds three more rows, entered after the last pass:
FL-1009 and FL-1010, AO-1 and AO-2 of `derived/topak-obligations-and-norms-sketch-2026.12.13.md` (`BATCH_1213`), and
FL-1011, NH-1 of `derived/topak-norm-hierarchy-and-labellers-2026.12.13.md` (`BATCH_1213B`): an eighth and a ninth
entry, and the new last line of the running totals.

Amended 2026.12.14, with the family's pin, for Batch 42. No row and no pass moved. ADR-0078 (at its R11) and ADR-0079
(at its R5) are Accepted (genesis), and ADR-0029 A5 is ratified and applied: the subtitle, the status strip, the
bands and the cards on what the next cut owes say so. Every disposition and every pass drawn here was made before
either record was ratified. §7 now binds the next cut. The footer carries lib.AMENDED_1214B.

Brought on 2026.12.15 to the pin `7cd68c8`, where the ledger holds one more row, entered after the last pass: FL-1012,
found in a session (`SESSION_1215`), a tenth entry and the new last line of the running totals. The footer carries
lib.AMENDED_1215B.

Brought on 2026.12.16 to the pin `717d78b`, where the ledger holds 35 more rows, entered after the last pass: FL-1013 to
FL-1047, from five derived documents, on `main` with pull requests #110, #178, #179 and #180 (`findings.ENTRIES_1216`):
an eleventh to a fourteenth entry, and the new last line of the running totals. The first of them gives 2026.12.09 as its
date, when its branch entered it, and stands after the row of 2026.12.15 because entries are in the order of the rows.
The footer carries lib.AMENDED_1216.

Amended 2026.12.16 against Genesis Checkpoint G13 (`618ef9c`), at the pin `18dbbcb`. The ledger and its passes are the same
bytes at the cut and at the pin. The frame had been from G12 to a cut that was owed; it is now from the seed to G13, with
the period after it empty. The band on what the next cut owed is replaced by one that reads §7's C-1 to C-5 against G13
(`findings.at_g13`, `G13_QUOTES`, `SECTION_7`). It had said that the stale count would be taken against G13's own commit:
G13 takes it against G12's, and says so. The footer carries lib.AMENDED_G13."""
import re

import findings as F
from lib import AMENDED_G13, Canvas, STATE_G13_LEDGER, linked, poster_link

ID, SLUG = "H13", "findings-ledger-moves"

W = 3600
S = 14
ADR78, ADR79 = "decisions/ADR-0078.md", "decisions/ADR-0079.md"
G12 = "checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md"

# ---------------------------------------------------------------------------------------------- what is expected
CUT, PREV = F.G13_CUT, F.G12_CUT
# the ledger as it reached main: ADR-0078 §11, "On `main` since `ee92b93`", and §11's digest for 938 rows
SEEDED = ("ee92b93", "2026.11.29", 938, "30ba0f44906dc756")
SEED_ROWS, LATER_ROWS = 829, 109
SEED_STATES = {"open": 805, "partly addressed": 58, "appears addressed": 51, "superseded": 7, "cannot tell": 17}
PIN_ROWS, PIN_DIGEST = 1047, "7182490031c86440"
PIN_STATES = {"open": 879, "partly addressed": 56, "appears addressed": 88, "superseded": 7, "cannot tell": 17}
PIN_DISP = {"applied": 87, "declined": 25, "carried": 162, F.NONE: 773}
PIN_COUNTED = {"applied": 87, "declined": 25, "carried": 168, F.NONE: 767}
STALE = F.G13_STALE          # graded behind G12's commit, the count G13 states; behind G13's own, every row
SERIOUS_OWED = 25
# dispositions written before the presenter existed (ADR-0079 Context and §7 BF-1): the `disposed` cell, kind, rows
SESSION = [('2026.11.29, the custodian\'s instruction in session: "accept all carried"', "carried", 115),
           ('2026.11.29, the custodian\'s instruction in session: "accept all declined"', "declined", 22)]
# each pass: name, the date its rows' `disposed` gives, the commit it presented, rows selected, group headings,
# applied, declined, carried, the sheet's channel line, the presenter's digest, group lines offered and filled,
# the rows of the ledger at the commit presented, and how many of them had no disposition there, rows regraded
PASSES = [
    ("2026.11.29-1", "2026.11.29", "ab88424", 52, 3, 52, 0, 0, "custodian", "92425d73d81e9632", 1, 0, 938, 801, 1),
    ("2026.11.30-1", "2026.11.30", "b53c13a", 44, 3, 0, 0, 7, "custodian", "713bb1236263c7f3", 1, 0, 938, 749, 0),
    ("2026.11.30-2", "2026.11.30", "409e31c", 2, 1, 0, 2, 0, "custodian", "713bb1236263c7f3", 0, 0, 938, 742, 0),
    ("2026.11.30-3", "2026.11.30", "3f673b4", 19, 7, 19, 0, 0, 'heckpoint G12")', "713bb1236263c7f3", 7, 7, 938, 742,
     19),
    ("2026.12.01-1", "2026.12.01", "b08090c", 3, 2, 2, 0, 1, "custodian", "713bb1236263c7f3", 1, 0, 938, 721, 2),
    ("2026.12.01-2", "2026.12.01", "f5687e6", 12, 3, 12, 0, 0, "custodian", "713bb1236263c7f3", 3, 0, 938, 718, 12),
    ("2026.12.01-3", "2026.12.01", "a52eda0", 35, 3, 0, 1, 34, "custodian", "713bb1236263c7f3", 2, 0, 938, 706, 0),
    ("2026.12.02-1", "2026.12.02", "14b857c", 4, 3, 2, 0, 1, "custodian", "713bb1236263c7f3", 1, 0, 942, 675, 0),
    ("2026.12.02-2", "2026.12.02", "02f9750", 8, 3, 0, 0, 4, "custodian", "713bb1236263c7f3", 0, 0, 942, 672, 0),
]
DAMAGED = "2026.11.30-3"     # the pass whose channel line is not a channel (reported as a finding)
# rows entered since the ledger reached main, in order: first, last, date, how (findings/README.md, "Rows after the
# seed", its last three paragraphs)
ENTRIES = [(939, 942, "2026.12.01", "by hand"),
           (943, 983, "2026.12.02", "from one derived document"),
           (984, 984, "2026.12.06", "in session, with no document"),
           (985, 992, "2026.12.08", "in session, with no document"),
           (993, 998, "2026.12.09", "in session, with no document"),
           (999, 1002, "2026.12.11", "from one derived document"),
           (1003, 1008, "2026.12.11", "from one derived document"),
           (1009, 1010, "2026.12.13", "from one derived document"),
           (1011, 1011, "2026.12.13", "from one derived document"),
           (1012, 1012, "2026.12.15", "in a session, with no document"),
           (1013, 1017, "2026.12.09", "from two derived documents"),
           (1018, 1033, "2026.12.16", "from one derived document"),
           (1034, 1039, "2026.12.16", "from one derived document"),
           (1040, 1047, "2026.12.16", "from one derived document")]
ENTERED = ENTRIES[0]
ENTERED_ALL = 109
# the entries no pass has presented a ledger holding: they close the running totals, after the last pass
AFTER_LAST_PASS = [ENTRIES[1], ENTRIES[2], ENTRIES[3], ENTRIES[4], ENTRIES[5], ENTRIES[6], ENTRIES[7], ENTRIES[8],
                   ENTRIES[9], ENTRIES[10], ENTRIES[11], ENTRIES[12], ENTRIES[13]]
# the row found in session on 2026.12.06: its source and source_id, the commit it is graded at, how it stands (kind,
# severity, state, carrier, disposition, disposed, ref, same_as), and the README's lead for it
IN_SESSION = ("session 2026.12.06", "line 1", "28a6b03")
IN_SESSION_CELLS = ("exposure", "ungraded", "open", "none", "", "", "", "")
IN_SESSION_README = ("**FL-0984**, entered 2026.12.06, is a finding made in session, with no document: a bundle "
                     "entrypoint of the form `allow if not refused` fails open when its rules package is absent.")
# the rows found in session on 2026.12.08: their source, the commit they are graded at, how many stand in each state
# (none has a disposition), and the README's lead for them
SESSION_1208 = ("session 2026.12.08", "c60e431", {"open": 7, "appears addressed": 1})
SESSION_1208_README = ("**FL-0985 to FL-0992**, entered 2026.12.08, are findings made in session, with no document: "
                       "what building and measuring the scripted cell Observer of ADR-0039 §8 found in the reference, "
                       "its read path and its transports.")
# the rows found in session on 2026.12.09, as for 2026.12.08
SESSION_1209 = ("session 2026.12.09", "1f32ea6", {"open": 6})
SESSION_1209_README = ("**FL-0993 to FL-0998**, entered 2026.12.09, are findings made in session, with no document: "
                       "what building the Reader's facts of ADR-0037 §9 and running the Reader rehearsal at rung 1 "
                       "found in the reference, its models, the occupant's run and an earlier plan.")
ENTERED_NOW = [("FL-0939", "appears addressed", "applied"), ("FL-0940", "appears addressed", "applied"),
               ("FL-0941", "open", ""), ("FL-0942", "partly addressed", "carried")]
# the rows of 2026.12.02: their source, its first and last identifier, the commit they are graded at, and how every
# one of them stands: kind, severity, state, carrier, proposed, disposition, disposed, ref, same_as
BATCH = ("derived/topak-diagram-batch-findings-2026.12.02.md", "DF-1", "DF-41", "f972e5c")
BATCH_CELLS = ("finding", "ungraded", "open", "none", "", "", "", "", "")
BATCH_README = ("**FL-0943 to FL-0983**, entered 2026.12.02, are DF-1 to DF-41 of "
                "`derived/topak-diagram-batch-findings-2026.12.02.md`: what drawing and amending twenty-five "
                "diagrams that day found in the records, the modules and the ledger. `tools/findings-rows.py "
                "--rows` built them from the document, and each is graded as its source states it, at the commit "
                "that added the document, and by no second reader.")
# the rows of 2026.12.11, as for 2026.12.02: their source, its first and last identifier, the commit they are graded
# at; every one of them stands as BATCH_CELLS says
BATCH_1211 = ("derived/topak-power-of-ten-reading-2026.12.11.md", "PT-1", "PT-4", "1ebd2e6")
BATCH_1211_README = ("**FL-0999 to FL-1002**, entered 2026.12.11, are PT-1 to PT-4 of "
                     "`derived/topak-power-of-ten-reading-2026.12.11.md`: what reading the reference against the "
                     "ten rules of Holzmann's \"Power of Ten\" found in its lints, a discarded proposal, the panics "
                     "inside `apply` and the trace writer. `tools/findings-rows.py --rows` built them from the "
                     "document, and each is graded as its source states it, at the commit that added the document, "
                     "and by no second reader.")
# six more rows of 2026.12.11, from a third such document: its source, its first and last identifier, the commit they
# are graded at, which is the last that changed the document; every one of them stands as BATCH_CELLS says
BATCH_1211B = ("derived/topak-poc-containers-before-kubernetes-2026.11.26.md", "L-1", "L-6", "57278a3")
BATCH_1211B_README = ("**FL-1003 to FL-1008**, entered 2026.12.11, are L-1 to L-6 of "
                      "`derived/topak-poc-containers-before-kubernetes-2026.11.26.md`: what building and running the "
                      "compose cluster on 2026.11.26 left as leads, on the register's evidence row, the images the "
                      "host-mode files name, what the node log and `status` say after a crash and during a "
                      "partition, and the one code change a Kubernetes stage would need. `tools/findings-rows.py "
                      "--rows` built them from the document, and each is graded as its source states it, at the last "
                      "commit that changed the document, and by no second reader.")
# the row found in a session on 2026.12.15: as for 2026.12.06 above, and the README's lead
SESSION_1215 = ("session 2026.12.15", "line 1", "c1d59c5")
SESSION_1215_CELLS = ("finding", "ungraded", "open", "ADR-0046 A4 and ADR-0045 A7 (both pending)", "", "", "", "")
SESSION_1215_README = ("**FL-1012**, entered 2026.12.15, was found in a session, so the row is its statement: the "
                       "pinned prover has a third unsound case, a `CASE` with two true guards, which no record in force "
                       "names.")
# three rows of 2026.12.13, from a fourth and a fifth such document: each one's source, its first and last identifier,
# and the commit its rows are graded at, which added the document; every one of them stands as BATCH_CELLS says
BATCH_1213 = ("derived/topak-obligations-and-norms-sketch-2026.12.13.md", "AO-1", "AO-2", "29bddf1")
BATCH_1213_README = ("**FL-1009 to FL-1010**, entered 2026.12.13, are AO-1 and AO-2 of "
                     "`derived/topak-obligations-and-norms-sketch-2026.12.13.md`: that the alignment-practice reading "
                     "of the same date omits the closest outside work on enforcement, and that nothing restricts the "
                     "built-ins a bundle may call. `tools/findings-rows.py --rows` built them from the document, and "
                     "each is graded as its source states it, at the commit that added the document, and by no "
                     "second reader.")
BATCH_1213B = ("derived/topak-norm-hierarchy-and-labellers-2026.12.13.md", "NH-1", "NH-1", "2447848")
BATCH_1213B_README = ("**FL-1011**, entered 2026.12.13, is NH-1 of "
                      "`derived/topak-norm-hierarchy-and-labellers-2026.12.13.md`: that the obligations sketch of the "
                      "same date puts a fold in the mechanism and does not weigh the two places the corpus speaks to "
                      "that. `tools/findings-rows.py --rows` built it from the document, and it is graded as its "
                      "source states it, at the commit that added the document, and by no second reader.")
# the item of the 2026.12.02 document that states the damaged pass, and how its row's statement begins
DAMAGE_STATED = ("DF-40", "Pass `2026.11.30-3` is damaged as committed. `findings/passes/2026.11.30-3/sheet.tsv` has "
                          "the channel line `# channel: heckpoint G12\")`, and several `ref` cells are cut short or "
                          "run together.")
# cells that differ, column by column, between the ledger as it reached main and the ledger at the pin
CHANGED = {"id": 0, "entered": 0, "source": 0, "source_id": 0, "kind": 0, "severity": 0, "statement": 0, "against": 0,
           "state": 34, "checked_at": 34, "evidence": 34, "carrier": 8,
           "proposed": 277, "disposition": 271, "disposed": 271, "ref": 271, "same_as": 0, "note": 37}
# regrades: (state as seeded, state now): rows; and the commits they are now graded at
REGRADES = {("open", "appears addressed"): 31, ("partly addressed", "appears addressed"): 3}
REGRADED_AT = {"25515b5": 19, "ba7fefd": 12, "8a21243": 2, "02f3715": 1}
REGRADED_SEED, REGRADED_LATER = 33, ["FL-0931"]
QUOTES_78 = {
    "since": "⟨R8⟩ On `main` since `ee92b93`.",       # §11; the Status note that said so was replaced at Batch 42
    "c1": "**C-1.** The checkpoint's manifest measures the ledger. `tools/cut-manifest.sh` measures every file that "
          "`manifests/EXCLUDE` does not list, and the ledger is not added to that list.",
    "c2": "**C-2.** The checkpoint's open list states the ledger's digest at the cut, and its counts: by state, by "
          "disposition, by severity, and the number of rows that are stale under S-4.",
    "c3": "**C-3.** It lists by identifier every row graded High or Medium-High that is neither applied nor "
          "declined.",
    "c4": "**C-4.** The open list is still written at each cut, at the size of a checkpoint. It no longer carries a "
          "review's findings as one item, as G12's item 121 does.",
    "c5": "the findings ledger's digest, the number of rows carried, and the number not dispositioned.",
    "gap": "Nothing compares the counts a checkpoint states with the ledger at its commit, and the cut "
           "procedure does "
           "not know the ledger.",
    "l9": "When a cut closes an item, the rows it carried fail until they are dispositioned again.",
}
QUOTES_79 = {
    "bf1": "**The dispositions already written stand**",
    "regrade": "**Regrading has no mechanism.** CK-5 refuses an open row for `applied`, and a regrade is still "
               "made by "
               "hand.",
}
# what G13 says, beside the counts findings.at_g13 compares
G13_QUOTES = {
    "121": "| 121 | **The self review of 2026.11.11** | **Moved to the findings ledger**, where each finding has a row "
           "(below) |",
    "122": "| 122 | **The scenario inventory's findings, SF-1 to SF-26** | Each has a row, and all twenty-six are "
           "carried. **This item stays as their named carrier** |",
    "128": "796 rows were graded at `bbda621` (2026.11.10), before G12, and not since",
    "129": "Four are carried, three of those in part, and four are undecided for want of a carrier, which this item is",
    "c4": "**A checkpoint's open list no longer carries a review's findings as one item** (ADR-0078 §7 C-4). Items 121 "
          "and 122 are restated for that in §7.",
    "c1": "ADR-0078 §7 C-1 requires the ledger to be measured",
    "not_review": "**The ledger is not a review**, and an empty disposition is not a judgment.",
    "a25": "The nine disposition passes under `findings/passes/` are the custodian's decisions on the drafter's own "
           "findings, and do not count under A2.1",
    "same_as": "six of the rows are named the same as another, and counted under it",
    "114": "the required-checks ruleset is disabled",
}
DISCHARGED = [24, 109, 120]       # the open-list items G13 discharges, whole or but for a part
# the self review's own groupings (its §4): how many, the readers' findings they name, and what it says of them
REVIEW = "derived/topak-critical-review-2026.11.11.md"
REVIEW_QUOTES = ["gathers them into 22 findings at the size a disposition is made at, CR-40 to CR-61.",
                 "312 of the 485 are named by a CR"]
GROUPINGS, NAMED = 22, 312
NO_ROW = {"CR-60": [], "CR-61": ["FL-0753"]}      # the two that rest on counts: the rows of what they name
SCHELLING = (882, 889, 4)          # G13 item 129's rows, and how many of them are carried
README_CUTS = ("is the first cut that measures the findings ledger, and whose genesis debt ledger carries its counts "
               "(ADR-0078 §7, ADR-0029 A5)")
ITEM_121 = ("| 121 | **The self review of 2026.11.11, not dispositioned.** CR-40 to CR-61; 108 open items its "
            "register "
            "finds carried by no list")
ITEM_122 = "| 122 | **The scenario inventory's findings, SF-1 to SF-26.**"
A5_PENDING = ("**Pending:** A5, drafted 2026.11.28, with ADR-0078: §7's debt ledger gains a line for the findings "
              "ledger, ratified 2026.12.14 (Batch 42) and applied inline ⟨B42⟩.")       # how it reads once applied

BUILT = ("Built, on main since ee92b93", "teal", None)
CUTDONE = ("Cut 2026.12.16 · the state of record", "blue", None)


def _fold(s):
    return re.sub(r"\s+", " ", s)


def _expect(got, want, what, rel=F.LEDGER):
    F.need(got == want, rel, f"{what}: the file gives {got!r} and H13 expects {want!r}. Re-read it, and amend H13")


# ---------------------------------------------------------------------------------------------- build-time reads
def read_all():
    d = {}
    rows, digest = F.ledger()
    d["rows"] = rows
    eff = F.effective(rows)
    _expect((len(rows), digest[:16]), (PIN_ROWS, PIN_DIGEST), "the ledger at the pin")
    _expect(F.tally(rows, "state", F.STATES), PIN_STATES, "rows by state at the pin")
    _expect(F.dispositions(rows), PIN_DISP, "rows by disposition at the pin, as written")
    _expect(F.dispositions(rows, eff), PIN_COUNTED, "rows by disposition at the pin, as the lint counts them")
    # the latest cut is G13, G12 holds no ledger, G13's counts are the ledger's, and nothing has moved since G13
    g13 = _fold(F.at_g13(rows, "H13"))
    for k, q in G13_QUOTES.items():
        F.need(_fold(q) in g13, F.G13, f"no longer says ({k}): {q[:70]!r}. Re-read it, and amend H13")
    cut_full = F.full(PREV[2])
    _expect(sum(1 for r in rows if r["severity"] in F.SERIOUS and eff[r["id"]] not in ("applied", "declined")),
            SERIOUS_OWED, "the High and Medium-High rows neither applied nor declined")
    # the ledger as it reached main
    seed_commit = F.full(SEEDED[0])
    F.need(F.contains(cut_full, seed_commit) and F.contains(seed_commit, F.full(CUT[2])), SEEDED[0],
           "is not between G12 and G13")
    _expect(F.commit_date(seed_commit), SEEDED[1], "the date of the commit the ledger reached main at", SEEDED[0])
    seeded = F.ledger_at(seed_commit)
    _expect((len(seeded), F.sha16(F.at(seed_commit, F.LEDGER))), SEEDED[2:], "the ledger as it reached main")
    _expect(SEED_ROWS + LATER_ROWS, SEEDED[2], "the seed and the rows after it", "H13's literals")
    _expect(F.dispositions(seeded)[F.NONE], SEEDED[2], "the rows with no disposition when the ledger reached main")
    _expect(F.tally(seeded, "state", F.STATES), SEED_STATES, "rows by state when the ledger reached main")
    _expect({r["checked_at"][:7] for r in seeded[:SEED_ROWS]}, {"bbda621"}, "the commit the seed was graded at")
    was = {r["id"]: r for r in seeded}
    _expect({col: sum(1 for r in rows if r["id"] in was and r[col] != was[r["id"]][col]) for col in F.COLUMNS},
            CHANGED, "the cells that changed since the ledger reached main")
    regraded = [r for r in rows if r["id"] in was and r["checked_at"] != was[r["id"]]["checked_at"]]
    moves, at = {}, {}
    for r in regraded:
        k = (was[r["id"]]["state"], r["state"])
        moves[k] = moves.get(k, 0) + 1
        at[r["checked_at"][:7]] = at.get(r["checked_at"][:7], 0) + 1
    _expect(moves, REGRADES, "the regrades, by state before and after")
    _expect(at, REGRADED_AT, "the commits the regraded rows are graded at")
    _expect({r["id"] for r in rows if r["id"] in was and r["state"] != was[r["id"]]["state"]},
            {r["id"] for r in regraded}, "the rows whose state changed are the rows regraded")
    _expect(sum(1 for r in regraded if r["id"] <= F.fl(SEED_ROWS)), REGRADED_SEED, "the seeded rows regraded")
    _expect([r["id"] for r in regraded if r["id"] > F.fl(SEED_ROWS)], REGRADED_LATER, "the later rows regraded")
    F.need(all(r["disposition"] == "applied" for r in regraded), F.LEDGER,
           "a regraded row is not applied: re-read the regrades, and amend H13's sentence that every one is")
    d["regraded_dates"] = {c: F.commit_date(F.full(c)) for c in REGRADED_AT}
    regraded_ids = {r["id"] for r in regraded}
    # the rows entered since
    new = [r for r in rows if r["id"] not in was]
    _expect(ENTRIES[0][0], SEEDED[2] + 1, "the first row entered since", "H13's literals")
    _expect([r["id"] for r in new], [F.fl(i) for a_, b_, _, _ in ENTRIES for i in range(a_, b_ + 1)],
            "the rows entered since")
    _expect(len(new), ENTERED_ALL, "the number of rows entered since")
    for a_, b_, date, _ in ENTRIES:
        _expect({r["entered"] for r in F.span(rows, a_, b_)}, {date},
                f"the date {F.fl(a_)} to {F.fl(b_)} were entered")
    _expect([(r["id"], r["state"], r["disposition"]) for r in F.span(rows, *ENTERED[:2])], ENTERED_NOW,
            "how the rows entered on 2026.12.01 stand")
    batch = d["batch"] = F.span(rows, *ENTRIES[1][:2])
    _expect({r["source"] for r in batch}, {BATCH[0]}, "the source of the rows entered on 2026.12.02")
    _expect([r["source_id"] for r in batch], [f"DF-{i}" for i in range(1, len(batch) + 1)],
            "the identifiers of the rows entered on 2026.12.02")
    _expect((batch[0]["source_id"], batch[-1]["source_id"]), BATCH[1:3], "the first and last of them")
    _expect({r["checked_at"][:7] for r in batch}, {BATCH[3]}, "the commit they are graded at")
    _expect({tuple(r[k] for k in ("kind", "severity", "state", "carrier", "proposed", "disposition", "disposed",
                                  "ref", "same_as")) for r in batch}, {BATCH_CELLS},
            "how the rows entered on 2026.12.02 stand")
    F.need(_fold(BATCH_README) in _fold(F.read(F.README)), F.README,
           "its paragraph on the rows entered on 2026.12.02 is not the one H13 quotes: re-read it, and amend H13")
    one = d["in_session"] = F.span(rows, *ENTRIES[2][:2])
    _expect([(r["source"], r["source_id"], r["checked_at"][:7]) for r in one], [IN_SESSION],
            f"the source of {F.fl(ENTRIES[2][0])} and the commit it is graded at")
    _expect([tuple(r[k] for k in ("kind", "severity", "state", "carrier", "disposition", "disposed", "ref", "same_as"))
             for r in one], [IN_SESSION_CELLS], f"how {F.fl(ENTRIES[2][0])} stands")
    F.need(bool(one) and bool(one[0]["proposed"]), F.LEDGER, f"{F.fl(ENTRIES[2][0])} has no proposal: amend H13")
    F.need(_fold(IN_SESSION_README) in _fold(F.read(F.README)), F.README,
           f"its paragraph on {F.fl(ENTRIES[2][0])} is not the one H13 quotes: re-read it, and amend H13")
    s8 = d["session_1208"] = F.span(rows, *ENTRIES[3][:2])
    _expect({(r["source"], r["checked_at"][:7]) for r in s8}, {SESSION_1208[:2]},
            f"the source of {F.fl(ENTRIES[3][0])} to {F.fl(ENTRIES[3][1])} and the commit they are graded at")
    _expect(F.tally(s8, "state", [k for k in F.STATES if any(r["state"] == k for r in s8)]), SESSION_1208[2],
            "how the rows entered on 2026.12.08 stand")
    F.need(all(not r["disposition"] for r in s8), F.LEDGER, "a row entered on 2026.12.08 has a disposition: amend H13")
    F.need(_fold(SESSION_1208_README) in _fold(F.read(F.README)), F.README,
           "its paragraph on the rows entered on 2026.12.08 is not the one H13 quotes: re-read it, and amend H13")
    s9 = d["session_1209"] = F.span(rows, *ENTRIES[4][:2])
    _expect({(r["source"], r["checked_at"][:7]) for r in s9}, {SESSION_1209[:2]},
            f"the source of {F.fl(ENTRIES[4][0])} to {F.fl(ENTRIES[4][1])} and the commit they are graded at")
    _expect(F.tally(s9, "state", [k for k in F.STATES if any(r["state"] == k for r in s9)]), SESSION_1209[2],
            "how the rows entered on 2026.12.09 stand")
    F.need(all(not r["disposition"] for r in s9), F.LEDGER, "a row entered on 2026.12.09 has a disposition: amend H13")
    F.need(_fold(SESSION_1209_README) in _fold(F.read(F.README)), F.README,
           "its paragraph on the rows entered on 2026.12.09 is not the one H13 quotes: re-read it, and amend H13")
    b11 = d["batch_1211"] = F.span(rows, *ENTRIES[5][:2])
    _expect({r["source"] for r in b11}, {BATCH_1211[0]}, "the source of the rows entered on 2026.12.11")
    _expect([r["source_id"] for r in b11], [f"PT-{i}" for i in range(1, len(b11) + 1)],
            "the identifiers of the rows entered on 2026.12.11")
    _expect((b11[0]["source_id"], b11[-1]["source_id"]), BATCH_1211[1:3], "the first and last of them")
    _expect({r["checked_at"][:7] for r in b11}, {BATCH_1211[3]}, "the commit they are graded at")
    _expect({tuple(r[k] for k in ("kind", "severity", "state", "carrier", "proposed", "disposition", "disposed",
                                  "ref", "same_as")) for r in b11}, {BATCH_CELLS},
            "how the rows entered on 2026.12.11 stand")
    F.need(_fold(BATCH_1211_README) in _fold(F.read(F.README)), F.README,
           "its paragraph on the rows entered on 2026.12.11 is not the one H13 quotes: re-read it, and amend H13")
    b11b = d["batch_1211b"] = F.span(rows, *ENTRIES[6][:2])
    _expect({r["source"] for r in b11b}, {BATCH_1211B[0]}, "the source of the second entry of 2026.12.11")
    _expect([r["source_id"] for r in b11b], [f"L-{i}" for i in range(1, len(b11b) + 1)],
            "the identifiers of the second entry of 2026.12.11")
    _expect((b11b[0]["source_id"], b11b[-1]["source_id"]), BATCH_1211B[1:3], "the first and last of them")
    _expect({r["checked_at"][:7] for r in b11b}, {BATCH_1211B[3]}, "the commit they are graded at")
    _expect({tuple(r[k] for k in ("kind", "severity", "state", "carrier", "proposed", "disposition", "disposed",
                                  "ref", "same_as")) for r in b11b}, {BATCH_CELLS},
            "how the rows of the second entry of 2026.12.11 stand")
    F.need(_fold(BATCH_1211B_README) in _fold(F.read(F.README)), F.README,
           "its paragraph on FL-1003 to FL-1008 is not the one H13 quotes: re-read it, and amend H13")
    for key, entry, bt, para, what in (("batch_1213", ENTRIES[7], BATCH_1213, BATCH_1213_README, "first"),
                                       ("batch_1213b", ENTRIES[8], BATCH_1213B, BATCH_1213B_README, "second")):
        got = d[key] = F.span(rows, *entry[:2])
        _expect({r["source"] for r in got}, {bt[0]}, f"the source of the {what} entry of 2026.12.13")
        stem = bt[1].rsplit("-", 1)[0]
        _expect([r["source_id"] for r in got], [f"{stem}-{i}" for i in range(1, len(got) + 1)],
                f"the identifiers of the {what} entry of 2026.12.13")
        _expect((got[0]["source_id"], got[-1]["source_id"]), bt[1:3], "the first and last of them")
        _expect({r["checked_at"][:7] for r in got}, {bt[3]}, "the commit they are graded at")
        _expect({tuple(r[k] for k in ("kind", "severity", "state", "carrier", "proposed", "disposition", "disposed",
                                      "ref", "same_as")) for r in got}, {BATCH_CELLS},
                f"how the rows of the {what} entry of 2026.12.13 stand")
        F.need(_fold(para) in _fold(F.read(F.README)), F.README,
               f"its paragraph on {F.fl(entry[0])} to {F.fl(entry[1])} is not the one H13 quotes: re-read it, and "
               "amend H13")
    s15 = d["session_1215"] = F.span(rows, *ENTRIES[9][:2])
    _expect([(r["source"], r["source_id"], r["checked_at"][:7]) for r in s15], [SESSION_1215],
            f"the source of {F.fl(ENTRIES[9][0])} and the commit it is graded at")
    _expect([tuple(r[k] for k in ("kind", "severity", "state", "carrier", "disposition", "disposed", "ref", "same_as"))
             for r in s15], [SESSION_1215_CELLS], f"how {F.fl(ENTRIES[9][0])} stands")
    F.need(bool(s15) and bool(s15[0]["proposed"]), F.LEDGER, f"{F.fl(ENTRIES[9][0])} has no proposal: amend H13")
    F.need(_fold(SESSION_1215_README) in _fold(F.read(F.README)), F.README,
           f"its paragraph on {F.fl(ENTRIES[9][0])} is not the one H13 quotes: re-read it, and amend H13")
    F.check_entries_1216(rows, "H13")
    _expect([e["rows"] + (e["entered"],) for e in F.ENTRIES_1216], [e[:3] for e in ENTRIES[10:]],
            "the entries of the pull requests of 2026.12.16", "H13's literals")
    stated = [r for r in batch if r["source_id"] == DAMAGE_STATED[0]]
    F.need(len(stated) == 1 and stated[0]["statement"].startswith(DAMAGE_STATED[1]), F.LEDGER,
           f"the row for {DAMAGE_STATED[0]} of {BATCH[0]} no longer states the damaged pass as H13 quotes it: "
           "re-read it, and amend H13")
    # the dispositions made in session
    for cell, kind, k in SESSION:
        got = [r for r in rows if r["disposed"] == cell]
        _expect((len(got), {r["disposition"] for r in got}), (k, {kind}), f"the rows disposed {cell!r}")
    # the passes
    ps = F.passes(rows)
    got = []
    for p in ps:
        _expect(p["files"], F.PASS_FILES, "the files of the pass", p["dir"])
        there = F.ledger_at(p["commit"])
        got.append((p["name"], p["disposed_date"], p["commit"][:7], p["selected"],
                    p["groups"], p["result"]["applied"],
                    p["result"]["declined"], p["result"]["carried"], p["channel"], p["presenter"], p["group_lines"],
                    p["group_filled"], len(there), F.dispositions(there)[F.NONE],
                    sum(1 for i in p["ids"] if i in regraded_ids)))
        _expect(p["channel"], p["disposed_channel"], "the channel its rows' `disposed` cells give", p["dir"])
    _expect(got, PASSES, "the passes, in order", F.PASSES)
    d["passes"] = ps
    _expect(sum(x[14] for x in PASSES), len(regraded), "the regraded rows, pass by pass", "H13's literals")
    by_route = {k: sum(x[5 + i] for x in PASSES) for i, k in enumerate(F.DISPOSITIONS)}
    for _, kind, k in SESSION:
        by_route[kind] += k
    _expect(by_route, {k: PIN_DISP[k] for k in F.DISPOSITIONS},
            "the session's instructions and the passes together, against the ledger at the pin", "H13's literals")
    F.need(all(r["disposed"] in {s[0] for s in SESSION} or F._DISPOSED.fullmatch(r["disposed"])
               for r in rows if r["disposition"]), F.LEDGER,
           "a disposition names neither a pass nor one of the two instructions in session: re-read it, and amend H13")
    # G13 §7 against the rows: the review's groupings, the items it discharges, the carrier it names
    review = _fold(F.read(REVIEW))
    for q in REVIEW_QUOTES:
        F.need(_fold(q) in review, REVIEW, f"no longer says {q[:70]!r}. Re-read it, and amend H13")
    groups = {}
    for m in re.finditer(r"^\| (CR-(\d+)) \| .* \| ([^|]*) \|$", F.read(REVIEW), re.M):
        if 40 <= int(m.group(2)) <= 61:
            groups[m.group(1)] = [x.strip() for x in m.group(3).split(",") if x.strip()]
    _expect(len(groups), GROUPINGS, "the groupings of its §4", REVIEW)
    F.need(not any(r["source_id"] in groups for r in rows), F.LEDGER,
           "now has a row for one of CR-40 to CR-61: amend H13's reading of G13 item 121")
    found = {r["source_id"]: r for r in rows[340:825]}
    named = {x for v in groups.values() for x in v}
    F.need(named <= set(found), F.LEDGER, "has no row for a finding a grouping names: amend H13's reading of item 121")
    _expect(len(named), NAMED, "the readers' findings the groupings name", REVIEW)
    _expect({k: [found[x]["id"] for x in groups[k]] for k in NO_ROW}, NO_ROW, "the rows of what CR-60 and CR-61 name")
    F.need(found["K1-7"]["severity"] == "Low-Medium", F.LEDGER, "FL-0753 has another severity: amend H13")
    F.need("| CR-61 | **The recursion, re-graded: the corpus can now be extended faster than it can be kept true** | High |"
           in F.read(REVIEW) and "| CR-40 |" in F.read(REVIEW), REVIEW, "grades CR-61 otherwise: amend H13")
    gone = [int(m.group(1)) for m in re.finditer(r"^\| (\d+) \| .*\| \*\*Discharged\*\*[^|]*\|$", F.read(F.G13), re.M)]
    _expect(gone, DISCHARGED, "the items G13 discharges", F.G13)
    for r in rows:
        if r["disposition"] == "carried":
            cited = {int(n) for part in re.findall(r"items? ([\d, and]+)", r["carrier"]) for n in re.findall(r"\d+", part)}
            F.need(not cited & set(gone), F.LEDGER, f"{r['id']} is carried by an item G13 discharges: amend H13")
    F.need(not any("G13" in r["carrier"] for r in rows), F.LEDGER, "a carrier names G13: amend H13")
    sch = F.span(rows, *SCHELLING[:2])
    _expect((sum(r["disposition"] == "carried" for r in sch), {r["carrier"] for r in sch if not r["disposition"]}),
            (SCHELLING[2], {"none"}), "the rows of G13 item 129")
    # the cut's rule and its tools
    excl = [ln for ln in F.read("manifests/EXCLUDE").split("\n") if ln.strip() and not ln.startswith("#")]
    F.need(not any(re.search(pat, F.LEDGER) for pat in excl), "manifests/EXCLUDE",
           "now excludes the ledger from a manifest: re-read ADR-0078 §7 C-1, and amend H13")
    a78, a79 = _fold(F.read(ADR78)), _fold(F.read(ADR79))
    for k, q in QUOTES_78.items():
        F.need(_fold(q) in a78, ADR78, f"no longer says ({k}): {q[:70]!r}. Re-read it, and amend H13")
    for k, q in QUOTES_79.items():
        F.need(_fold(q) in a79, ADR79, f"no longer says ({k}): {q[:70]!r}. Re-read it, and amend H13")
    g12 = F.read(G12)
    F.need(ITEM_121 in g12 and ITEM_122 in g12, G12, "items 121 and 122 are not as H13 quotes them")
    F.need(A5_PENDING in _fold(F.read("decisions/ADR-0029.md")), "decisions/ADR-0029.md",
           "its Pending line no longer says A5 is ratified in Batch 42 and applied: amend H13")
    F.need("findings" not in F.read("tools/cut-manifest.sh"), "tools/cut-manifest.sh",
           "now names the findings ledger: re-read it, and amend H13's statement that it does not")
    F.need(_fold(README_CUTS) in _fold(F.read("checkpoints/README.md")), "checkpoints/README.md",
           "no longer says of G13 what H13 quotes: amend H13")
    return d


def _disp(a, dd, cc, n):
    return [("applied", a, "green"), ("declined", dd, "grey"), ("carried", cc, "red"),
            (F.NONE, n - a - dd - cc, "violet")]


# ---------------------------------------------------------------------------------------------- the diagram
def build():
    D = read_all()
    ps = D["passes"]
    h12 = poster_link("H12")
    h12_serious = poster_link("H12", "serious")
    h14 = poster_link("H14")
    decided = sum(PIN_DISP[k] for k in F.DISPOSITIONS)
    by_pass = sum(x[5] + x[6] + x[7] for x in PASSES)
    in_session = sum(k for _, _, k in SESSION)
    nreg = sum(REGRADES.values())
    after_dates = list(dict.fromkeys(date for _, _, date, _ in AFTER_LAST_PASS))   # entries share 2026.12.11, and 2026.12.13
    c = Canvas(ID, f"What moved in the findings ledger from its seeding to Genesis Checkpoint G13: two instructions in "
               f"session and {len(PASSES)} passes wrote {decided} dispositions, {ENTERED_ALL} rows were entered and "
               f"{nreg} regraded. G13 is the first checkpoint that measures the ledger, and nothing has moved since",
               f"**One period, and it is closed.** The ledger reached `main` on {SEEDED[1]} at `{SEEDED[0]}`, with "
               f"{SEEDED[2]} rows and no disposition, after G12 ({PREV[1]}, `{PREV[2]}`), whose tree holds none. **G13 "
               f"({CUT[1]}, `{CUT[2]}`) is the first cut that measures it** (ADR-0078 §7), so it states counts and has no "
               "earlier ones to set them against. The period after G13 starts with nothing moved: the ledger and its "
               "passes at the pin are the bytes G13 measured. ADR-0078 (the ledger) and "
               "ADR-0079 (how a disposition is made) are both **Accepted** since Batch 42 (2026.12.14), "
               "after the last pass drawn here: every disposition counted here was made "
               "before either was in force, and stands (ADR-0078 §6 D-1); each is the drafter's own until a reader who is not the author "
               "has read the finding (ADR-0078 §6 D-7). A disposition is the custodian's alone; `appears "
               "addressed` is "
               "a state, which a regrade writes, and not a disposition; a carried row is still owed. The passes, the "
               "ledger at G13 and at the pin, the ledger as it reached `main` and the ledger at each pass's own commit are read "
               "at build and compared with what this diagram expects. What the ledger holds now is "
               + linked(h12, "H12") + "; the loop a pass follows is " + linked(h14, "H14") + ".",
               W, "ADR-0078 R11 (Accepted, Batch 42): Status line, §5 S-3, S-4, §6 D-1, D-4, D-7, §7 C-1 to C-5, §8 L-9, "
                  "§9 Z-4, "
               "§11, Consequences, Open obligations, Annex A; ADR-0079 R5 (Accepted, Batch 42): Context, §4 DS-4, DS-5, "
               "§5 CK-5, "
               "§6 PL-1 to PL-4, §7 BF-1, NM-1, §8, Open obligations; findings/README.md (\"Dispositioning rows: a "
               "pass\", \"The seed\", \"Rows after the seed\"); G12 §7 items 121 and 122; G13 §3, §4, §5, §7 (items "
               "114, 121, 122, 128, 129 and the ledger's counts), §8 and §9; ADR-0029 A5; "
               "derived/topak-critical-review-2026.11.11.md §4 (CR-40 to CR-61). "
               "Read at build and compared with the literals in this diagram's source: findings/ledger.tsv at "
               "the pin, "
               f"at `{SEEDED[0]}` and at each pass's `ledger_commit`; every file of every directory under "
               "findings/passes/ at the pin (pass.txt, selection.txt, sheet.tsv, presentation.md by its digest); "
               "manifests/index.tsv (the latest checkpoint), the trees at G12 (no ledger) and at G13 (the pin's ledger and "
               "passes), G13's figures and lists, its manifest's line for the ledger, manifests/EXCLUDE and "
               "tools/cut-manifest.sh (it does not name the ledger). The comparison of the ledger at two commits and "
               "the running totals are the diagram's own computation; no record or checkpoint makes them. The verdicts of "
               "the last band are the diagram's reading.",
               state=STATE_G13_LEDGER)
    c.note = AMENDED_G13
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y

    y = F.status_strip(c, X0, X1, y, [
        ("ADR-0078 (the ledger)", "accepted", "Batch 42, 2026.12.14 · R11"),
        ("ADR-0079 (the pass)", "accepted", "Batch 42, 2026.12.14 · R5"),
        ("G13, the first cut to measure the ledger", CUTDONE, ""),
        ("G12, the cut before it", ("Superseded as the state of record · holds no ledger", "grey", None), ""),
        ("the ledger, its lint and the presenter", BUILT, ""),
        (f"{len(PASSES)} passes under `findings/passes/`", ("Applied, and on main", "teal", None), ""),
        ("every disposition", ("made before the rule was in force", "amber", "6 4"), ""),
        ("ADR-0029 A5 (the debt ledger's line)", ("Ratified and applied, Batch 42", "blue", None), ""),
        ("a comparison with an earlier cut", ("None is possible: G13 is the first", "grey", None), ""),
        ("moved since G13, at the pin", ("Nothing", "grey", None), ""),
    ])
    y += 10

    # ================================================================== the picture: from G12 to G13, and after
    y = F.band(c, X0, y, "From the seed to G13, and after it: two instructions in session, nine passes, the rows "
               "entered, the cut, and nothing since", status="accepted", extra="both records, since Batch 42")
    gap = 56
    n5 = 6
    cw = (WW - (n5 - 1) * gap) / n5
    xs = [X0 + i * (cw + gap) for i in range(n5)]
    top = [
        (f"G12 · {PREV[1]} · `{PREV[2]}` · before the ledger", "grey", {}, [
            "**No ledger.** `findings/ledger.tsv` is not in the tree at this commit, and no file under `findings/` "
            "is.",
            "**The open list carries the review as one line** (item 121): \"The self review of 2026.11.11, not "
            "dispositioned.\" Item 122 carries SF-1 to SF-26 the same way.",
            "**It was the state of record until G13**, which supersedes it.",
        ]),
        (f"The ledger reaches `main` · {SEEDED[1]} · `{SEEDED[0]}`", "teal", {}, [
            f"**{SEEDED[2]} rows, none with a disposition** (`{SEEDED[3]}`, the digest ADR-0078 §11 cites): the seed "
            f"of {SEED_ROWS} rows from the self review of 2026.11.11, each graded at `bbda621`, and "
            f"{LATER_ROWS} rows "
            "from the derived documents dated after it.",
            "**By state then**: " + " · ".join(f"{k} {v}" for k, v in SEED_STATES.items()) + ".",
            "**\"The seed is stale on arrival\"** (ADR-0078, Consequences): nothing was regraded by seeding.",
        ]),
        (f"Two instructions in session · {SESSION[0][0][:10]}", "brown", {}, [
            f"**\"accept all carried\": {SESSION[0][2]} rows carried. \"accept all declined\": {SESSION[1][2]} rows "
            "declined.** The custodian's words; the assistant wrote the cells (ADR-0079, Context).",
            "**Made before there was a presenter**, and the reason ADR-0079 was drafted: \"The decisions were three "
            "words each, given in the session.\"",
            "**\"The dispositions already written stand\"** (ADR-0079 §7 BF-1 ⟨Q3⟩). \"Their "
            "`disposed` cells "
            "say they were instructions in session, which is what they were. They are not presented again.\"",
        ]),
        (f"Nine passes · {PASSES[0][1]} to {PASSES[-1][1]}", "teal", {}, [
            f"**{by_pass} decisions on the custodian's sheets**: "
            f"{sum(x[5] for x in PASSES)} applied, {sum(x[6] for x in PASSES)} declined, "
            f"{sum(x[7] for x in PASSES)} carried. Each pass presented a selection the assistant made, at a commit; "
            "the custodian filled the sheet; the presenter checked and wrote (" + linked(h14, "H14") + ").",
            f"**{nreg} rows were regraded first**, from open or partly addressed to appears addressed, each then "
            "applied at a pass. A regrade changes a state and is no disposition.",
            f"**{ENTERED_ALL} rows were entered**: " + "; ".join(
                f"{b_ - a_ + 1} on {date}, {how}" for a_, b_, date, how in ENTRIES) + ". The "
            f"{sum(b_ - a_ + 1 for a_, b_, _, _ in AFTER_LAST_PASS)} of " + ", ".join(after_dates[:-1])
            + " and " + after_dates[-1] + " came after the last pass, and no pass has presented "
            "them.",
        ]),
        (f"G13 · {CUT[1]} · `{CUT[2]}` · the first cut that measures it", "blue",
         {"status": "accepted", "status_extra": "the state of record"}, [
            f"**{PIN_ROWS} rows** (`{PIN_DIGEST}`): {PIN_DISP['applied']} applied, {PIN_DISP['declined']} declined, "
            f"{PIN_DISP['carried']} carried and still owed, {PIN_DISP[F.NONE]} with no disposition, as the cells are "
            f"written. G13 states {PIN_COUNTED['carried']} and {PIN_COUNTED[F.NONE]}: it counts the six rows with a "
            "`same_as` under the row they name (§4, §7).",
            "**By state**: " + " · ".join(f"{k} {v}" for k, v in PIN_STATES.items()) + ".",
            f"**{STALE} rows are graded behind G12's commit** (§7, \"Stale\"), and all {SERIOUS_OWED} High and "
            "Medium-High rows are neither applied nor declined (" + linked(h12, "H12") + ").",
        ]),
        ("After G13 · to the pin", "grey", {"dash": "6 4"}, [
            "**Nothing has moved.** The ledger at the pin is the file G13 measures, byte for byte, and "
            "`findings/` holds the same files (read at build).",
            "**No pass has been made since 2026.12.02**, so none has been made under ADR-0078 and ADR-0079 in force "
            "(2026.12.14).",
            "**What moves next is the next cut's to compare with G13**: the first comparison of two cuts there can be.",
        ]),
    ]
    th = max(c.card(0, 0, cw, t, b, draw=False, size=S, **k) for t, _, k, b in top)
    for x, (t, a, k, b) in zip(xs, top):
        c.card(x, y, cw, t, b, accent=a, size=S, h=th, **k)
    ay = y + 28
    for i in range(n5 - 1):
        c.arrow([(xs[i] + cw, ay), (xs[i + 1], ay)], "grey", sw=2.6)
    y += th + 50

    # ---- the nine passes, in order
    ry = y + 40
    pg = 22
    pw = (WW - 48 - 8 * pg) / 9
    cards = []
    for p, x in zip(ps, PASSES):
        r = p["result"]
        body = [
            f"**{p['decided']} decided of {p['selected']} shown**: " +
            (", ".join(f"{r[k]} {k}" for k in F.DISPOSITIONS if r[k]) or "none"),
            f"**Presented at** `{p['commit'][:7]}`, where the ledger had {x[12]} rows, {x[13]} of them with no "
            "disposition",
            f"**Channel line**: `{p['channel']}`",
        ]
        if x[14]:
            body.append(f"**{x[14]} of its rows had been regraded** to appears addressed, as CK-5 requires for "
                        "`applied`")
        if p["group_filled"]:
            body.append(f"**{p['group_filled']} group lines filled** (ADR-0079 DS-4): the only pass decided by "
                        "group")
        if p["selected"] > p["decided"]:
            body.append(f"**{p['selected'] - p['decided']} shown and not decided** (DS-3: an empty line decides "
                        "nothing)")
        if p["name"] == DAMAGED:
            body.append("[[red|The channel line is not a channel]]: the sheet's refs and this line were damaged, "
                        "and the 19 rows' `disposed` and `ref` cells carry the damage (the diagram's reading)")
        cards.append((f"`{p['name']}`", body, "red" if p["name"] == DAMAGED else "teal"))
    ph = max(c.card(0, 0, pw, t, b, draw=False, size=13.5) for t, b, _ in cards)
    for i, (t, b, acc) in enumerate(cards):
        px = X0 + 24 + i * (pw + pg)
        c.card(px, ry, pw, t, b, accent=acc, size=13.5, h=ph, tint=acc != "red", dash="6 4" if acc == "red" else None,
               anchor=f"pass-{ps[i]['name']}")
        if i:
            c.arrow([(px - pg, ry + 24), (px, ry + 24)], "teal", sw=2.2)
    c.region(X0, ry - 34, WW, ph + 58, f"The {len(PASSES)} passes under `findings/passes/`, in order · each applied, "
             "none refused · every decision the custodian's, on a sheet", "teal", dash=None)
    y = ry + ph + 24 + 30
    y += c.legend(X0, y, [
        ("box", "blue", "a checkpoint that measures the ledger"),
        ("box", "teal", "the ledger and the passes, as built"),
        ("box", "brown", "the custodian's decision, outside a pass"),
        ("box", "green", "applied"), ("box", "grey", "declined"), ("box", "red", "carried: still owed"),
        ("box", "violet", "no disposition"),
        ("box", "amber", "pending, or met in part"),
        ("box", "red", "not built, or damaged", "2 3"),
    ]) + 50

    # ================================================================== the running totals
    y = F.band(c, X0, y, "The running totals: the ledger's rows by disposition after each move, as the cells are "
               "written", status=BUILT)
    y += c.para(X0, y, WW, "Each bar is the whole ledger after the move named at its left, to one scale; the figures "
                "at its right are applied · declined · carried · no disposition. The last bar is G13's and the pin's. The totals are built up from the "
                "ledger as it reached `main`, the two instructions and each pass's result line, in the order of the "
                "dates in `disposed` and of the passes' names, and the last has to equal the ledger at G13 and at the pin. The "
                "rows entered on 2026.12.01 are placed before the first pass that presented a ledger holding them; "
                "the rows entered on 2026.12.02, 2026.12.06, 2026.12.08, 2026.12.09, 2026.12.11, 2026.12.13, 2026.12.15 and 2026.12.16 are placed last, since no pass "
                "has presented a ledger "
                "holding them. "
                "Entering rows is no pass and decides nothing: the bar grows by rows with no disposition. "
                "A carried row stays in the red: it is decided and still owed.", 14, "muted") + 12
    moves = [("the ledger reaches `main`, " + SEEDED[1], 0, 0, 0, SEEDED[2])]
    a = dd = cc = 0
    n = SEEDED[2]
    for cell, kind, k in SESSION:
        cc += k if kind == "carried" else 0
        dd += k if kind == "declined" else 0
        moves.append((f"instruction in session: \"accept all {kind}\", {k} rows", a, dd, cc, n))
    queue = list(ENTRIES)
    for x in PASSES:
        while n < x[12]:
            F.need(queue, "H13's literals", f"pass {x[0]} presented a ledger of {x[12]} rows and ENTRIES does not "
                                            "reach it: re-read the ledger at that commit")
            a_, b_, date, how = queue.pop(0)
            n += b_ - a_ + 1
            moves.append((f"{b_ - a_ + 1} row{'s' * (b_ > a_)} entered, {date}, {how}", a, dd, cc, n))
        _expect(n, x[12], f"the rows of the ledger pass {x[0]} presented", "H13's literals")
        a, dd, cc = a + x[5], dd + x[6], cc + x[7]
        what = ", ".join(f"{v} {k}" for k, v in zip(F.DISPOSITIONS, x[5:8]) if v)
        moves.append((f"pass `{x[0]}`: {what}", a, dd, cc, n))
    _expect(queue, AFTER_LAST_PASS, "the entries no pass has presented", "H13's literals")
    for a_, b_, date, how in queue:
        n += b_ - a_ + 1
        moves.append((f"{b_ - a_ + 1} row{'s' * (b_ > a_)} entered, {date}, {how}: no pass since", a, dd, cc, n))
    moves.append((f"**G13 measures the ledger, {CUT[1]}: no row moved, and none since**", a, dd, cc, n))
    _expect({"applied": a, "declined": dd, "carried": cc, F.NONE: n - a - dd - cc}, PIN_DISP,
            "the running totals' last line", "H13's literals")
    _expect(n, PIN_ROWS, "the running totals' rows", "H13's literals")
    lab_w, num_w = 560, 330
    bw = WW - lab_w - num_w
    for i, (lab, a_, d_, c_, n_) in enumerate(moves):
        c.text(X0, y + 23, lab, 13.5, "ink")
        F.bar(c, X0 + lab_w, y, bw * n_ / PIN_ROWS, _disp(a_, d_, c_, n_), h=34)
        c.text(X0 + lab_w + bw + 20, y + 23, f"**{a_} · {d_} · {c_} · {n_ - a_ - d_ - c_}**  of {n_}", 13.5, "ink")
        y += 44
    y += 4
    y += F.key(c, X0 + lab_w, y, _disp(a, dd, cc, n), "at G13, and at the pin", maxw=bw) + 10
    y += c.para(X0, y, WW, f"**{decided} rows have a disposition and {PIN_DISP[F.NONE]} have none.** Of the "
                           f"{decided}, "
                f"{PIN_DISP['carried']} are carried: named debt, counted at every cut, and not taken off what "
                f"is owed. "
                f"G13 and the lint's `--counts` count the 6 rows with a `same_as` under the row they name, which gives "
                f"carried {PIN_COUNTED['carried']} and not dispositioned {PIN_COUNTED[F.NONE]}. Passes "
                "`2026.11.30-2` and `2026.11.30-3` were both presented at commits whose ledger had 742 undecided "
                "rows: neither presentation held the other's decisions.", 14, "muted") + 50

    # ================================================================== the passes, whole
    y = F.band(c, X0, y, "Each pass in order: what its four files and the ledger say of it (`findings/passes/`; "
               "ADR-0079 §6 PL-1 to PL-3)", status="accepted", extra="ADR-0079 · the passes were applied before Batch 42")
    trows = []
    a = dd = cc = 0
    for cell, kind, k in SESSION:
        cc += k if kind == "carried" else 0
        dd += k if kind == "declined" else 0
        trows.append({"cells": ["in session", cell[:10], "—", "The assistant chose the rows, by rules of its "
                                                            "own, and "
                                "proposed a disposition for 192 of the 938 rows (ADR-0079, Context). No selection "
                                "file, no presentation, no sheet", "—", "—", str(k),
                                "0" if kind != "applied" else str(k), str(k) if kind == "declined" else "0",
                                str(k) if kind == "carried" else "0", "—",
                                f"`{cell[12:]}`", "—", f"{a} · {dd} · {cc}"], "accent": "brown"})
    for p, x in zip(ps, PASSES):
        a, dd, cc = a + x[5], dd + x[6], cc + x[7]
        trows.append({"cells": [
            f"`{p['name']}`", p["disposed_date"], f"`{p['commit'][:7]}` · {x[12]} rows",
            f"**by:** {p['by']}. **filter:** {p['filter']}", str(p["groups"]), str(p["selected"]),
            str(p["decided"]), str(x[5]), str(x[6]), str(x[7]), str(x[14]) if x[14] else "0",
            f"`{p['channel']}`" + (" [[red|damaged]]" if p["name"] == DAMAGED else ""),
            f"`{p['presenter']}`", f"{a} · {dd} · {cc}"],
            "accent": "red" if p["name"] == DAMAGED else None})
    trows.append(["**all**", "", "", f"**{len(PASSES)} passes and two instructions**", "",
                  f"**{sum(x[3] for x in PASSES)}**", f"**{decided}**", f"**{PIN_DISP['applied']}**",
                  f"**{PIN_DISP['declined']}**", f"**{PIN_DISP['carried']}**", f"**{nreg}**", "", "",
                  f"**{a} · {dd} · {cc}**"])
    fixed = [150, 110, 190, 0, 80, 80, 90, 90, 90, 90, 100, 230, 210, 190]
    fixed[3] = WW - sum(fixed)
    heads = ["Pass", "Date in `disposed`", "Presented at · the ledger there",
             "The selection, in its maker's words (`selection.txt`: `by:` and `filter:`)", "Group headings",
             "Rows shown", "Rows decided", "Applied", "Declined", "Carried", "Regraded first",
             "Channel line (`sheet.tsv`)", "Presenter (`pass.txt`)", "Running: applied · declined · carried"]
    y += c.table(X0, y, [(h, w, {"bold": True}) if i == 0 else (h, w) for i, (h, w) in enumerate(zip(heads, fixed))],
                 trows, size=13.5, accent="teal", anchor="passes") + 16
    y += F.row_cards(c, X0, y, WW, 26, [
        ("How this table is checked at build", [
            "**A pass's result line against the ledger**: the rows whose `disposed` names a pass are counted by "
            "disposition, and have to equal the `result:` line of its `pass.txt`. This is the diagram's own reading "
            "of ADR-0079 PL-3, which `tools/findings-present.py check` holds in `checks`.",
            "**The files**: every pass directory holds `pass.txt`, `presentation.md`, `selection.txt` and "
            "`sheet.tsv`, and none holds a `refused.txt`. The selection and the presentation are the digests "
            "`pass.txt` names, and the sheet carries the presentation's digest (CK-2's binding, re-read).",
            "**Rows decided** is the result line. It is not counted from the sheet's lines, because one sheet's "
            "lines are damaged.",
        ], "teal", {}),
        ("The selection is the assistant's; the decision is not (ADR-0079 §2, §4)", [
            "**Every selection is `by: assistant`.** \"The assistant is a model choosing what the custodian sees\" "
            "(SE-5). The filter column is the assistant's text, shown under its name (SE-3), and no cell of a row.",
            "**A row shown and not decided stays as it is** (DS-3). " +
            f"{sum(x[3] for x in PASSES) - by_pass} of the {sum(x[3] for x in PASSES)} rows shown were left "
            "undecided at the pass that showed them; a row can be shown again at a later pass.",
            "**The presenter cannot tell whose hand filled a sheet** (DS-5). The channel line is what the sheet "
            "states, and the commit that carries the pass is the only signed act.",
        ], "brown", {}),
        (f"Pass `{DAMAGED}`: a damaged sheet (the diagram's reading, reported as a finding)", [
            "**Its channel line reads** `" + ps[3]["channel"] + "`, **the tail of some other text and not a "
            "channel**; the same words are in the `disposed` cell of each of its 19 rows.",
            "**Several of its group lines' `ref` cells are cut short or run together**, and the ledger's `ref` cells "
            "for those rows carry the same text. The lint and the presenter's check read form and pass.",
            "**It is the only pass decided by group line**: 7 group lines, 19 rows. The decisions themselves agree "
            "with the result line. Nothing is corrected here: a pass directory is not edited once it is on `main` "
            "(PL-4), and \"A wrong decision is changed by a later pass\".",
            f"**A row of the ledger now states it**: {DAMAGE_STATED[0]} of `{BATCH[0]}`, entered 2026.12.02, open "
            "and with no disposition. It adds that `tools/findings-lint.py` and `tools/findings-present.py check` "
            "\"both pass it\".",
        ], "red", {"tint": False, "dash": "6 4"}),
    ], size=S) + 60

    # ================================================================== regrades, rows entered, cells changed
    y = F.band(c, X0, y, f"The regrades, the rows entered, and every cell that differs between `{SEEDED[0]}` and "
               "G13", status=BUILT)
    g = 40
    w3 = (WW - 2 * g) / 3
    c.text(X0, y + 16, f"**{nreg} regrades**: a state rewritten at a later commit (ADR-0078 §5 S-2)", 15, "ink")
    rrows = []
    for cm, k in REGRADED_AT.items():
        which = [x[0] for p, x in zip(ps, PASSES)
                 if any(r["checked_at"].startswith(cm) for r in D["rows"] if r["id"] in set(p["ids"]))]
        rrows.append([f"`{cm}`", D["regraded_dates"][cm], str(k), ", ".join(f"`{w_}`" for w_ in which)])
    t1 = c.table(X0, y + 32, [("Now graded at", 150, {"bold": True}), ("Its date", 120), ("Rows", 70),
                              ("Applied at pass", w3 - 340)], rrows, size=S, accent="teal")
    b1 = y + 32 + t1 + 14
    b1 += c.card(X0, b1, w3, "What a regrade is, and is not", [
        "**From → to**: " + "; ".join(f"{a_} → {b_}: {k}" for (a_, b_), k in REGRADES.items()) +
        f". {REGRADED_SEED} are seeded rows, first graded at `bbda621`; one is {REGRADED_LATER[0]}.",
        f"**Every one of the {nreg} was then applied.** CK-5 refuses `applied` on an open row: \"An open row is "
        "regraded first, with its evidence, and the presenter does not regrade\" (ADR-0079 §5).",
        "**`appears addressed` is a state, not a disposition** (ADR-0078 §5 S-3): \"nobody but the drafter has said "
        "so\". The regrade is the checker's; the disposition that followed is the custodian's.",
        "**\"Regrading has no mechanism\"** (ADR-0079, Open obligations): \"a regrade is still made by hand.\" "
        f"No other row's state has changed, and {STALE} rows are graded behind G12's commit, as G13 states.",
    ], accent="teal", size=S, tint=False)
    x2 = X0 + w3 + g
    c.text(x2, y + 16,
           f"**Cells that differ, column by column** (the diagram's comparison of two commits)", 15, "ink")
    crow = []
    for part, cols, acc in [("Found", F.FOUND, "blue"), ("State", F.STATE, "teal"),
                            ("Disposition", F.DISPOSITION, "brown"), ("—", F.FREE, "grey")]:
        for col in cols:
            k = CHANGED[col]
            crow.append({"cells": [part, f"`{col}`", str(k) if k else "0 · unchanged"],
                         "accent": acc if k else None})
    t2 = c.table(x2, y + 32, [("Part", 150, {"bold": True}), ("Column", 220), ("Rows whose cell differs", w3 - 370)],
                 crow, size=S, accent="grey")
    b2 = y + 32 + t2 + 14
    b2 += c.para(x2, b2, w3, f"Over the {SEEDED[2]} rows that were in the ledger at `{SEEDED[0]}`. **No Found cell "
                 "has changed**, which is what L-1 refuses at every change. `proposed` moved on "
                 f"{CHANGED['proposed']} rows: proposals are anyone's, and decide nothing. `carrier` moved on "
                 f"{CHANGED['carrier']} rows, since a row is carried only with a carrier that is not `none`.",
                 13.5, "muted")
    x3 = X0 + 2 * (w3 + g)
    batch = D["batch"]
    c.text(x3, y + 16, f"**Rows entered since**: {ENTERED_ALL}, in {len(ENTRIES)} entries, "
           f"{F.fl(ENTRIES[0][0])} to {F.fl(ENTRIES[-1][1])}", 15, "ink")
    by_id = {r["id"]: r for r in D["rows"]}
    erows = [{"group": f"{F.fl(ENTERED[0])} to {F.fl(ENTERED[1])} · {ENTERED[1] - ENTERED[0] + 1} rows · entered "
                       f"{ENTERED[2]} · {ENTERED[3]}", "accent": "brown"}]
    for i, st, dp in ENTERED_NOW:
        r = by_id[i]
        erows.append([i, r["statement"], f"{st} at `{r['checked_at'][:7]}`", dp or "none"])
    erows.append({"group": f"{F.fl(ENTRIES[1][0])} to {F.fl(ENTRIES[1][1])} · {len(batch)} rows · entered "
                           f"{ENTRIES[1][2]} · {ENTRIES[1][3]}", "accent": "teal"})
    erows.append([f"{len(batch)} rows", f"{BATCH[1]} to {BATCH[2]} of `{BATCH[0]}`: \"what drawing and amending "
                  "twenty-five diagrams that day found in the records, the modules and the ledger\"",
                  f"every one {BATCH_CELLS[2]} at `{BATCH[3]}`", "none"])
    one = D["in_session"]
    erows.append({"group": f"{F.fl(ENTRIES[2][0])} · {len(one)} row · entered {ENTRIES[2][2]} · {ENTRIES[2][3]}",
                  "accent": "brown"})
    for r in one:
        erows.append([r["id"], r["statement"], f"{r['state']} at `{r['checked_at'][:7]}`",
                      r["disposition"] or "none"])
    s8 = D["session_1208"]
    erows.append({"group": f"{F.fl(ENTRIES[3][0])} to {F.fl(ENTRIES[3][1])} · {len(s8)} rows · entered "
                           f"{ENTRIES[3][2]} · {ENTRIES[3][3]}", "accent": "brown"})
    erows.append([f"{len(s8)} rows", f"`{SESSION_1208[0]}`: \"what building and measuring the scripted cell Observer "
                  "of ADR-0039 §8 found in the reference, its read path and its transports\"",
                  ", ".join(f"{v} {k}" for k, v in SESSION_1208[2].items()) + f" at `{SESSION_1208[1]}`", "none"])
    s9 = D["session_1209"]
    erows.append({"group": f"{F.fl(ENTRIES[4][0])} to {F.fl(ENTRIES[4][1])} · {len(s9)} rows · entered "
                           f"{ENTRIES[4][2]} · {ENTRIES[4][3]}", "accent": "brown"})
    erows.append([f"{len(s9)} rows", f"`{SESSION_1209[0]}`: \"what building the Reader's facts of ADR-0037 §9 and "
                  "running the Reader rehearsal at rung 1 found in the reference, its models, the occupant's run and an "
                  "earlier plan\"",
                  ", ".join(f"{v} {k}" for k, v in SESSION_1209[2].items()) + f" at `{SESSION_1209[1]}`", "none"])
    b11 = D["batch_1211"]
    erows.append({"group": f"{F.fl(ENTRIES[5][0])} to {F.fl(ENTRIES[5][1])} · {len(b11)} rows · entered "
                           f"{ENTRIES[5][2]} · {ENTRIES[5][3]}", "accent": "teal"})
    erows.append([f"{len(b11)} rows", f"{BATCH_1211[1]} to {BATCH_1211[2]} of `{BATCH_1211[0]}`: \"what reading the "
                  "reference against the ten rules of Holzmann's \"Power of Ten\" found in its lints, a discarded "
                  "proposal, the panics inside `apply` and the trace writer\"",
                  f"every one {BATCH_CELLS[2]} at `{BATCH_1211[3]}`", "none"])
    b11b = D["batch_1211b"]
    erows.append({"group": f"{F.fl(ENTRIES[6][0])} to {F.fl(ENTRIES[6][1])} · {len(b11b)} rows · entered "
                           f"{ENTRIES[6][2]} · {ENTRIES[6][3]}", "accent": "teal"})
    erows.append([f"{len(b11b)} rows", f"{BATCH_1211B[1]} to {BATCH_1211B[2]} of `{BATCH_1211B[0]}`: \"what "
                  "building and running the compose cluster on 2026.11.26 left as leads\"",
                  f"every one {BATCH_CELLS[2]} at `{BATCH_1211B[3]}`", "none"])
    b13, b13b = D["batch_1213"], D["batch_1213b"]
    erows.append({"group": f"{F.fl(ENTRIES[7][0])} to {F.fl(ENTRIES[7][1])} · {len(b13)} rows · entered "
                           f"{ENTRIES[7][2]} · {ENTRIES[7][3]}", "accent": "teal"})
    erows.append([f"{len(b13)} rows", f"{BATCH_1213[1]} and {BATCH_1213[2]} of `{BATCH_1213[0]}`: \"that the "
                  "alignment-practice reading of the same date omits the closest outside work on enforcement, and "
                  "that nothing restricts the built-ins a bundle may call\"",
                  f"every one {BATCH_CELLS[2]} at `{BATCH_1213[3]}`", "none"])
    erows.append({"group": f"{F.fl(ENTRIES[8][0])} · {len(b13b)} row · entered "
                           f"{ENTRIES[8][2]} · {ENTRIES[8][3]}", "accent": "teal"})
    erows.append([f"{len(b13b)} row", f"{BATCH_1213B[1]} of `{BATCH_1213B[0]}`: \"that the obligations sketch of "
                  "the same date puts a fold in the mechanism and does not weigh the two places the corpus speaks to "
                  "that\"", f"{BATCH_CELLS[2]} at `{BATCH_1213B[3]}`", "none"])
    s15 = D["session_1215"]
    erows.append({"group": f"{F.fl(ENTRIES[9][0])} · {len(s15)} row · entered {ENTRIES[9][2]} · {ENTRIES[9][3]}",
                  "accent": "brown"})
    for r in s15:
        erows.append([r["id"], r["statement"], f"{r['state']} at `{r['checked_at'][:7]}`",
                      r["disposition"] or "none"])
    said = {110: "five of the eight leads of two derived documents of 2026.11.27",
            178: "MD-1 to MD-9 and the seven items of §6 of", 179: "WV-1 to WV-6 of",
            180: "the eight suggested entries of §7 of"}
    for e, (a_, b_, date, how) in zip(F.ENTRIES_1216, ENTRIES[10:]):
        erows.append({"group": f"{F.fl(a_)} to {F.fl(b_)} · {b_ - a_ + 1} rows · entered {date} · {how}",
                      "accent": "teal"})
        erows.append([f"{b_ - a_ + 1} rows", said[e["pr"]] + (": " if e["pr"] == 110 else " ")
                      + ", ".join(f"`{s[2]}`" for s in e["spans"]),
                      "every one open at " + " or ".join(f"`{s[6]}`" for s in e["spans"]), "none"])
    t3 = c.table(x3, y + 32, [("Row", 100, {"bold": True}), ("Statement, in the source's words", w3 - 480),
                              ("State", 220), ("Disposition", 160)], erows, size=S, accent="grey")
    b3 = y + 32 + t3 + 14
    b3 += c.card(x3, b3, w3, f"The {len(ENTRIES)} entries since the ledger reached `main`", [
        f"**{F.fl(ENTERED[0])} to {F.fl(ENTERED[1])}** are \"four points from the two readings of the AI-control "
        "literature by an outside model\", \"entered by hand, at the custodian's instruction, and chosen by the "
        "assistant\" (`findings/README.md`). Three of the four have since been decided at a pass.",
        f"**{F.fl(ENTRIES[1][0])} to {F.fl(ENTRIES[1][1])}** are one row for each item of the document, "
        f"{BATCH[1]} to {BATCH[2]}: \"`tools/findings-rows.py --rows` built them from the document, and each is "
        "graded as its source states it, at the commit that added the document, and by no second reader\". Every "
        f"one is kind `{BATCH_CELLS[0]}`, `{BATCH_CELLS[1]}`, `{BATCH_CELLS[2]}`, with carrier `{BATCH_CELLS[3]}`, "
        "no proposal and no disposition: **rows entered, and no pass**.",
        f"**{F.fl(ENTRIES[2][0])}** is \"a finding made in session, with no document\" (`findings/README.md`): "
        f"source `{IN_SESSION[0]}`, kind `{IN_SESSION_CELLS[0]}`, `{IN_SESSION_CELLS[2]}` at `{IN_SESSION[2]}`, "
        "with a proposal by the assistant and no disposition. Also **entered, and no pass**.",
        f"**{F.fl(ENTRIES[3][0])} to {F.fl(ENTRIES[3][1])}** are findings made in session likewise, source "
        f"`{SESSION_1208[0]}`, graded at `{SESSION_1208[1]}` and with no disposition. One is graded appears addressed, "
        "since the session fixed it; it is still undecided. Also **entered, and no pass**.",
        f"**{F.fl(ENTRIES[4][0])} to {F.fl(ENTRIES[4][1])}** likewise, source `{SESSION_1209[0]}`, all open at "
        f"`{SESSION_1209[1]}` and with no disposition. Also **entered, and no pass**.",
        f"**{F.fl(ENTRIES[5][0])} to {F.fl(ENTRIES[5][1])}** are one row for each item of a second such document, "
        f"{BATCH_1211[1]} to {BATCH_1211[2]}, built the same way and graded at `{BATCH_1211[3]}`, the commit that "
        f"added it: every one `{BATCH_CELLS[2]}`, with no proposal and no disposition. Also **entered, and no "
        "pass**.",
        f"**{F.fl(ENTRIES[6][0])} to {F.fl(ENTRIES[6][1])}** are one row for each item of a third, "
        f"{BATCH_1211B[1]} to {BATCH_1211B[2]} of a document of 2026.11.26, built the same way and graded at "
        f"`{BATCH_1211B[3]}`, the last commit that changed it: every one `{BATCH_CELLS[2]}`, with no proposal and "
        "no disposition. They \"were entered then, at the custodian's instruction\", when the check refused the "
        "document's pull request. Also **entered, and no pass**.",
        f"**{F.fl(ENTRIES[7][0])} to {F.fl(ENTRIES[8][1])}** are one row for each item of a fourth and a fifth, "
        f"{BATCH_1213[1]} and {BATCH_1213[2]} of one document of 2026.12.13 and {BATCH_1213B[1]} of another, built "
        f"the same way and graded at `{BATCH_1213[3]}` and `{BATCH_1213B[3]}`, the commits that added them: every "
        f"one `{BATCH_CELLS[2]}`, with no proposal and no disposition. The README says of each entry that the "
        "assistant made it \"with the document, unasked\". Also **entered, and no pass**.",
        f"**{F.fl(ENTRIES[9][0])}** was found in a session, with no document: source `{SESSION_1215[0]}`, kind "
        f"`{SESSION_1215_CELLS[0]}`, `{SESSION_1215_CELLS[2]}` at `{SESSION_1215[2]}`, carried by ADR-0046 A4 and "
        "ADR-0045 A7, [[amber|both pending]], with a proposal by the assistant and no disposition. Also **entered, and "
        "no pass**.",
        f"**{F.fl(ENTRIES[10][0])} to {F.fl(ENTRIES[13][1])}** came to `main` on 2026.12.16 with pull requests #110, #178, "
        "#179 and #180: 35 rows of five documents, every one `open`, with carrier `none`, no proposal and no disposition. "
        "Before the merges all four began at FL-1013; three were renumbered. FL-1013 to FL-1017 were entered "
        "on their branch on 2026.12.09. MD-3 and MD-7, FL-1020 and FL-1024, are graded Medium-High, and are on the list G13 §7 "
        "gives under C-3. Also **entered, and no pass**.",
        f"**{F.fl(SEED_ROWS + 1)} to {F.fl(SEEDED[2])}**, the {LATER_ROWS} rows from the derived documents dated "
        f"after 2026.11.11, were entered on {SEEDED[1]}, the day of the seed, and were already in the ledger at "
        f"`{SEEDED[0]}` (" + linked(poster_link("H12", "by-source"), "H12, by source") + ").",
        "**An identifier is final when its row is merged to `main`** (ADR-0078 §3 I-3), and no row is ever removed.",
    ], accent="grey", size=S, tint=False)
    y = max(b1, b2, b3) + 60

    # ================================================================== §7 against G13
    y = F.band(c, X0, y, "What ADR-0078 §7 asks of a checkpoint, against what G13 carries: C-1 to C-5, each read from "
               "both files", status="accepted", extra="§7 binds since Batch 42 · G13 is the first cut under it")
    met, part = "[[green|Met]]", "[[amber|Met in part]]"
    cols = [("Clause", 90, {"bold": True}), ("What it asks (ADR-0078 §7, quoted)", 800),
            ("What G13 carries, and where", 900), ("Read against the ledger, at build", 900),
            ("The diagram's reading", WW - 2690)]
    cnt = lambda d_: " · ".join(f"{k} {v}" for k, v in d_.items())
    y += c.table(X0, y, cols, [
        {"cells": ["C-1", "\"" + QUOTES_78["c1"][9:] + "\"",
                   f"**§9**: `findings/` is \"a new area\" of {F.G13_FILES} entries: \"the ledger, its README, the list of "
                   "what was not entered, and nine passes. " + G13_QUOTES["c1"] + "\".",
                   f"`manifests/{CUT[0]}` has the ledger at `{PIN_DIGEST}`, its digest, and {F.G13_FILES} entries under "
                   "`findings/`. No line of `manifests/EXCLUDE` matches it.", met], "accent": "green"},
        {"cells": ["C-2", "\"" + QUOTES_78["c2"][9:] + "\"",
                   f"**§7**, after the open list: digest `{PIN_DIGEST}`, {PIN_ROWS:,} rows. State: {cnt(PIN_STATES)}. "
                   f"Disposition: applied {PIN_COUNTED['applied']} · declined {PIN_COUNTED['declined']} · carried "
                   f"{PIN_COUNTED['carried']} · none {PIN_COUNTED[F.NONE]}. Severity, six values (" + linked(h12, "H12")
                   + f"). Stale: \"{STALE}, graded behind G12's commit\".",
                   f"Every figure equals the ledger's, counted the lint's way. **Stale depends on the cut it is read "
                   f"against**: {STALE} behind G12 (`{PREV[2]}`), and all {PIN_ROWS:,} behind G13 (`{CUT[2]}`), which is what "
                   "the lint's test gives once `manifests/index.tsv` names G13, since no row can be graded at a cut not yet "
                   "made.",
                   met + ". S-4 says \"the latest checkpoint's commit\" and not which cut that is at a cut. G13 took the "
                   "one before it, and names it."], "accent": "green"},
        {"cells": ["C-3", "\"" + QUOTES_78["c3"][9:] + "\"",
                   f"**§7**: \"Twenty-five rows graded High or Medium-High are neither applied nor declined\", by "
                   "identifier: High 11 (10 carried by item 122, 1 undecided) and Medium-High 14 (1 carried, 13 "
                   "undecided).",
                   f"The {SERIOUS_OWED} identifiers are the ledger's, and so is which are carried (" +
                   linked(h12_serious, "H12, the list") + "). They are every High and Medium-High row it holds.",
                   met + ". It can list only rows: the review's own grouping CR-61, graded High, is not one (below)."],
         "accent": "green"},
        {"cells": ["C-4", "\"" + QUOTES_78["c4"][9:] + "\"",
                   "**§5** states the rule: \"Items 121 and 122 are restated for that in §7.\" **Item 121**: \"Moved to the "
                   "findings ledger, where each finding has a row\". **Item 122**: \"Each has a row, and all twenty-six are "
                   "carried. This item stays as their named carrier\".",
                   f"The readers' 485 confirmed findings have their rows, under the annex's identifiers. **The review's own "
                   f"{GROUPINGS} findings, CR-40 to CR-61, have none.** SF-1 to SF-26 each have one, carried on item 122.",
                   part + ". Item 121 no longer stands for the findings, but its \"each finding has a row\" is wider "
                   "than the ledger."], "accent": "amber"},
        {"cells": ["C-5", "\"**The genesis debt ledger gains a line**\": \"" + QUOTES_78["c5"] + "\" ADR-0029 A5, "
                   "ratified and applied in Batch 42",
                   f"**§4**, \"the first cut to carry this line\": the digest in full, **{PIN_COUNTED['carried']}** rows "
                   f"carried as named debt, **{PIN_COUNTED[F.NONE]}** with no disposition, of {PIN_ROWS:,}.",
                   "The three are the ledger's. The line is beside A2.5's, whose two fields are still **None**.", met],
         "accent": "green"},
    ], size=S, accent="blue", anchor="section-7") + 22
    y += F.row_cards(c, X0, y, WW, 24, [
        ("Where an item of G13 says more than the ledger holds", [
            f"**Item 121, \"each finding has a row\".** The self review of 2026.11.11 gathers its readers' findings \"into "
            f"22 findings at the size a disposition is made at, CR-40 to CR-61\". None of the {GROUPINGS} is a row. The "
            f"{NAMED} readers' findings they name all are.",
            "**Two of them rest on counts and not on those findings**, so their substance is in no row: CR-60 (252 earlier "
            "findings open, 108 on no list) names none, and CR-61 (the recursion, re-graded: High) names one, FL-0753, "
            "graded Low-Medium.",
            f"**Item 129 says it is the carrier** of four of the eight suggested entries FL-0882 to FL-0889. Their "
            "`carrier` cells say `none`: no row names an item of G13, and only a later change to the ledger can.",
        ], "amber", {}),
        ("What the cut did to the carried rows (ADR-0078 §8 L-9)", [
            "**\"" + QUOTES_78["l9"] + "\"** G13 discharges items "
            + ", ".join(map(str, DISCHARGED[:-1])) + f" and {DISCHARGED[-1]}. No carried row names any of them (read at "
            "build), so no disposition was undone.",
            "**Item 122 stays open as a carrier** of 26 rows, SF-1 to SF-26, though each has a row of its own: L-9 needs "
            "the item to be there and open.",
        ], "teal", {"tint": False}),
        ("What nothing does yet (ADR-0078, Open obligations ⟨R8⟩)", [
            "**\"" + QUOTES_78["gap"] + "\"** Still so at the pin: `tools/cut-manifest.sh` does not name it. This diagram "
            "compares G13's counts with the ledger when it is built; the lint and the passes' check do not.",
            "**The lint does not bind a merge**: \"" + G13_QUOTES["114"] + "\" (G13 item 114).",
            "**A Batch that applies a finding does not set its row**, and **\"Regrading has no mechanism\"**. "
            f"{G13_QUOTES['128'].replace('`bbda621`', '`bbda621`')} (G13 item 128).",
        ], "red", {"tint": False, "status": "notbuilt"}),
        ("What measuring the ledger does not say (G13 §4, §8)", [
            "**\"" + G13_QUOTES["not_review"].replace("**", "") + "\"**",
            "**The A2.5 line is unmoved**: \"" + G13_QUOTES["a25"] + "\".",
            "**Every disposition is still the drafter's own** (ADR-0078 §6 D-7), and all of them were made before either "
            "record was in force.",
        ], "grey", {"tint": False}),
    ], size=S)
    c.ymax = max(c.ymax, y)
    return c
