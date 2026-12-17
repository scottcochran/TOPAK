"""H12 — The findings ledger at the pin (ADR-0078, Accepted (genesis) in Batch 42, 2026.12.14, at R11): what `findings/ledger.tsv` holds. Its
eighteen columns in three parts and who writes each; its rows by source, kind, severity, state and disposition; what
the lint holds a disposition to; the High and Medium-High rows that are neither applied nor declined; the rows graded
behind G12 and G13; `findings/not-entered.tsv`; and the record, clause by clause.

Every count is recomputed at build time from the ledger at the pin (findings.py) and compared with the literals below,
in both directions, so the diagram stops when the ledger moves. The diagram runs no tool of the repository.

Drawn 2026.12.02 at `1f9bdc0`, and brought the same day to the pin `532ea06`, where the ledger holds 41 more rows:
DF-1 to DF-41 of `derived/topak-diagram-batch-findings-2026.12.02.md`, a group of their own in the table by source
(`BATCH`), all open and with no disposition. Three of them state what this diagram already noted of ADR-0078's text
(`BATCH_STATES`).

Brought on 2026.12.06 to the pin `2b4530a`, where the ledger holds one more row, FL-0984, a finding made in session
with no document (`IN_SESSION`): a group of its own in the table by source.

Brought on 2026.12.08 to the pin `31a657c`, where the ledger holds eight more rows, FL-0985 to FL-0992, found in
session building and measuring the scripted cell Observer (`SESSION_1208`): a group of their own in the table by
source. One of them, FL-0990, is graded appears addressed and has no disposition, so the counts of `appears addressed`
and `applied` are no longer equal, and band 3's note says so.

Brought on 2026.12.09 to the pin `854616d`, where the ledger holds six more rows, FL-0993 to FL-0998, found in session
building the Reader's facts and running the Reader rehearsal (`SESSION_1209`): a group of their own in the table by
source. None has a proposal or a disposition.

Brought on 2026.12.11 to the pin `a784a81`, where the ledger holds four more rows, FL-0999 to FL-1002: PT-1 to PT-4 of
`derived/topak-power-of-ten-reading-2026.12.11.md`, a second later document listed by the README in a paragraph
(`BATCH_1211`), and a group of their own in the table by source. All are open, with no proposal and no disposition.

Brought the same day to the pin `2ee6e65`, where the ledger holds six more rows, FL-1003 to FL-1008: L-1 to L-6 of
`derived/topak-poc-containers-before-kubernetes-2026.11.26.md`, a third later document listed by the README in a
paragraph (`BATCH_1211B`), and a group of their own in the table by source. All are open, with no proposal and no
disposition; they are graded at the last commit that changed the document, which is not the one that added it.

Brought on 2026.12.13 to the pin `60de43e`, where the ledger holds three more rows: FL-1009 and FL-1010, AO-1 and AO-2
of `derived/topak-obligations-and-norms-sketch-2026.12.13.md`, and FL-1011, NH-1 of
`derived/topak-norm-hierarchy-and-labellers-2026.12.13.md`. They are a fourth and a fifth later document the README
lists in a paragraph each (`BATCH_1213`, `BATCH_1213B`), and a group each in the table by source. All are open, with no
proposal and no disposition, and are graded at the commit that added their document.

Amended 2026.12.14, with the family's pin, for Batch 42, which ratified ADR-0078 at its R11 with ADR-0079 and
ADR-0029 A5, no confirmation required. No row of the ledger moved. The diagram had drawn the ledger as a draft built to
a Proposed record; it now draws the rule as in force since that date, and every disposition in the ledger as written
before it. R10, the dependent entry ADR-0079's Annex A owed, says at §6 D-1 that a disposition is written at a pass
and marks a row dispositioned each way as Met; R11 marks the lint's run in `checks` Met and narrows the later
documents' line to Z-6's rule, carrying the rest as a residual; the reader's line is not met and is a second
residual. A5 is applied to ADR-0029 §7. Band 7 had reported the Status note and §11 as behind the ledger; it now says
what answered each, and that the rows which state them (DF-21, DF-22) are still open. `findings/README.md`'s first
paragraph changed with the batch (`README_FIRST`). The footer carries lib.AMENDED_1214B.

Brought on 2026.12.15 to the pin `7cd68c8`, where the ledger holds one more row, FL-1012, found in a session: the pinned
prover's third unsound case (`SESSION_1215`), a group of its own in the table by source. It is open, carried by ADR-0046
A4 and ADR-0045 A7, both pending, with a proposal by the assistant and no disposition. The footer carries
lib.AMENDED_1215B.

Brought on 2026.12.16 to the pin `717d78b`, where the ledger holds 35 more rows, FL-1013 to FL-1047, from five derived
documents (`findings.ENTRIES_1216`), four groups of their own in the table by source. All are open with no carrier, no
proposal and no disposition. MD-1 to MD-9 carry a severity, so the list of band 4 gains FL-1020 and FL-1024, and they
are the first on it that are not graded behind G12. `findings/not-entered.tsv` gained three lines, so it is no longer
at the digest ADR-0078 cites (`NOT_ENTERED_CITED`). The footer carries lib.AMENDED_1216.

Amended 2026.12.16 against Genesis Checkpoint G13 (`618ef9c`), at the pin `18dbbcb`, the first cut that measures the ledger. No
row moved: the ledger at the pin is the file G13 measures, and the figures G13 states are compared with it
(`findings.at_g13`). The diagram had said that no checkpoint had done what ADR-0078 §7 asks; it now says what G13 did and
leaves the clause-by-clause reading to H13. Stale depends on the cut: 869 rows are behind G12's commit, the count G13
states, and every row is behind G13's, so band 5 gives both. The clause cards are drawn as ratified text and no longer in
the colour of a Proposed record. The footer carries lib.AMENDED_G13."""
import re

import findings as F
from lib import AMENDED_G13, Canvas, STATE_G13_LEDGER, linked, poster_link

ID, SLUG = "H12", "findings-ledger"
RECORDS = ('ADR-0078',)   # the records this diagram draws in full: a name of one opens it

W = 3600
S = 14
ADR = "decisions/ADR-0078.md"

# ---------------------------------------------------------------------------------------------- what is expected
ROWS, DIGEST = 1047, "7182490031c86440"
ENTERED = {"2026.11.29": 938, "2026.12.01": 4, "2026.12.02": 41, "2026.12.06": 1, "2026.12.08": 8, "2026.12.09": 11,
           "2026.12.11": 10, "2026.12.13": 3, "2026.12.15": 1, "2026.12.16": 30}
# the seed (findings/README.md "The seed"; ADR-0078 §9 Z-1, Z-2, Z-7): first row, last row, what
SEED = [(1, 340, "Part I of `register.tsv`, every row but the open obligations and pending amendments"),
        (341, 825, "the 485 findings of `findings.tsv` that a verifier confirmed"),
        (826, 829, "the four sentences of the register's §5, item 11, about the derived documents as documents")]
PART1_BY_DIR = {"derived": 297, "mechanism": 19, "decisions": 12, "checkpoints": 12}
PART1_SOURCES, READER_FILES = 32, 14
ANNEX = "derived/topak-self-review-annex-2026.11.11"
REGISTER = "derived/topak-open-findings-register-2026.11.11.md"
# the rows after the seed, as findings/README.md's table lists them: first, last, source, what
LATER = [
    (830, 881, "derived/scenarios-2026.11.12/FINDINGS_TOPAK.md", "SF-1 to SF-26, and its 26 suggested entries"),
    (882, 889, "derived/topak-schelling-points-2026.11.13.md", "8 suggested entries"),
    (890, 902, "derived/topak-boundaries-sequence-assessment-2026.11.14.md", "BD-1 to BD-8, and 5 suggested entries"),
    (903, 920, "derived/topak-sici-assessment-2026.11.16.md", "SA-1 to SA-10, and 8 suggested entries"),
    (921, 931, "derived/topak-adr-skills-comparison-2026.11.18.md", "SK-1 to SK-7, and 4 suggested entries"),
    (932, 938, "derived/topak-shortest-path-to-poc-2026.11.26.md", "S-1 to S-3, and L-1 to L-4"),
]
BY_HAND = (939, 942, ["derived/topak-ai-control-reading-qwen-3.8-reasoning-2026.12.01.md",
                      "derived/topak-ai-control-reading-qwen-3.8-reasoning-agentic-2026.12.01.md"])
# the rows entered on 2026.12.02 (findings/README.md, its last paragraph): first, last, source, its first and last
# identifier; then how every one of them stands: kind, severity, state, carrier, proposed, disposition, same_as
BATCH = (943, 983, "derived/topak-diagram-batch-findings-2026.12.02.md", "DF-1", "DF-41")
BATCH_CELLS = ("finding", "ungraded", "open", "none", "", "", "")
BATCH_AT = "f972e5c"     # "the commit that added the document"
BATCH_README = ("**FL-0943 to FL-0983**, entered 2026.12.02, are DF-1 to DF-41 of "
                "`derived/topak-diagram-batch-findings-2026.12.02.md`: what drawing and amending twenty-five "
                "diagrams that day found in the records, the modules and the ledger. `tools/findings-rows.py "
                "--rows` built them from the document, and each is graded as its source states it, at the commit "
                "that added the document, and by no second reader. The document says of each item whether the "
                "assistant checked it.")
# the row found in session on 2026.12.06 (findings/README.md, its last paragraph): its number, source and source_id,
# how it stands (kind, severity, state, carrier, disposition, same_as), the commit it is graded at, and the README's lead
IN_SESSION = (984, "session 2026.12.06", "line 1")
IN_SESSION_CELLS = ("exposure", "ungraded", "open", "none", "", "")
IN_SESSION_AT = "28a6b03"
IN_SESSION_README = ("**FL-0984**, entered 2026.12.06, is a finding made in session, with no document: a bundle "
                     "entrypoint of the form `allow if not refused` fails open when its rules package is absent.")
# the rows found in session on 2026.12.08 (findings/README.md, its last paragraph): first, last, source; how each
# stands (kind, severity, state, carrier, disposition, same_as); those with a proposal; the commit they are graded at;
# the README's lead
SESSION_1208 = (985, 992, "session 2026.12.08")
SESSION_1208_CELLS = [("finding", "ungraded", "open", "GAPS I50; ADR-0039 open obligations", "", ""),
                      ("finding", "ungraded", "open", "GAPS I50", "", ""),
                      ("gap", "ungraded", "open", "GAPS I50", "", ""),
                      ("finding", "ungraded", "open", "GAPS I50", "", ""),
                      ("exposure", "ungraded", "open", "none", "", ""),
                      ("finding", "ungraded", "appears addressed", "none", "", ""),
                      ("finding", "ungraded", "open", "none", "", ""),
                      ("gap", "ungraded", "open", "none", "", "")]
SESSION_1208_PROPOSED = ["FL-0985", "FL-0990"]
SESSION_1208_AT = "c60e431"
SESSION_1208_README = ("**FL-0985 to FL-0992**, entered 2026.12.08, are findings made in session, with no document: "
                       "what building and measuring the scripted cell Observer of ADR-0039 §8 found in the reference, "
                       "its read path and its transports.")
# the rows found in session on 2026.12.09 (findings/README.md, its last paragraph), as for 2026.12.08
SESSION_1209 = (993, 998, "session 2026.12.09")
SESSION_1209_CELLS = [("gap", "ungraded", "open", "none", "", ""),
                      ("finding", "ungraded", "open", "none", "", ""),
                      ("exposure", "ungraded", "open", "GAPS I51", "", ""),
                      ("finding", "ungraded", "open", "none", "", ""),
                      ("finding", "ungraded", "open", "none", "", ""),
                      ("finding", "ungraded", "open", "derived/topak-reader-rehearsal-plan-2026.12.09.md §1", "", "")]
SESSION_1209_PROPOSED = []
SESSION_1209_AT = "1f32ea6"
SESSION_1209_README = ("**FL-0993 to FL-0998**, entered 2026.12.09, are findings made in session, with no document: "
                       "what building the Reader's facts of ADR-0037 §9 and running the Reader rehearsal at rung 1 "
                       "found in the reference, its models, the occupant's run and an earlier plan.")
# the rows entered on 2026.12.11 (findings/README.md, its last paragraph): one more later document, as for 2026.12.02
BATCH_1211 = (999, 1002, "derived/topak-power-of-ten-reading-2026.12.11.md", "PT-1", "PT-4")
BATCH_1211_CELLS = ("finding", "ungraded", "open", "none", "", "", "")
BATCH_1211_AT = "1ebd2e6"     # "the commit that added the document"
BATCH_1211_README = ("**FL-0999 to FL-1002**, entered 2026.12.11, are PT-1 to PT-4 of "
                     "`derived/topak-power-of-ten-reading-2026.12.11.md`: what reading the reference against the "
                     "ten rules of Holzmann's \"Power of Ten\" found in its lints, a discarded proposal, the panics "
                     "inside `apply` and the trace writer. `tools/findings-rows.py --rows` built them from the "
                     "document, and each is graded as its source states it, at the commit that added the document, "
                     "and by no second reader.")
# six more rows entered on 2026.12.11 (findings/README.md, its last paragraph): a third later document. The document
# is of 2026.11.26 and reached the ledger with its pull request (#105)
BATCH_1211B = (1003, 1008, "derived/topak-poc-containers-before-kubernetes-2026.11.26.md", "L-1", "L-6")
BATCH_1211B_AT = "57278a3"    # "the last commit that changed the document"
BATCH_1211B_ADDED = "56fe5fb"  # the commit that added it, one before
BATCH_1211B_README = ("**FL-1003 to FL-1008**, entered 2026.12.11, are L-1 to L-6 of "
                      "`derived/topak-poc-containers-before-kubernetes-2026.11.26.md`: what building and running the "
                      "compose cluster on 2026.11.26 left as leads, on the register's evidence row, the images the "
                      "host-mode files name, what the node log and `status` say after a crash and during a "
                      "partition, and the one code change a Kubernetes stage would need. `tools/findings-rows.py "
                      "--rows` built them from the document, and each is graded as its source states it, at the last "
                      "commit that changed the document, and by no second reader.")
# three rows entered on 2026.12.13 (findings/README.md, its last two paragraphs): a fourth and a fifth later document,
# written in one session and entered with them. Each is graded at the commit that added its document
BATCH_1213 = (1009, 1010, "derived/topak-obligations-and-norms-sketch-2026.12.13.md", "AO-1", "AO-2")
BATCH_1213_AT = "29bddf1"
BATCH_1213_README = ("**FL-1009 to FL-1010**, entered 2026.12.13, are AO-1 and AO-2 of "
                     "`derived/topak-obligations-and-norms-sketch-2026.12.13.md`: that the alignment-practice reading "
                     "of the same date omits the closest outside work on enforcement, and that nothing restricts the "
                     "built-ins a bundle may call. `tools/findings-rows.py --rows` built them from the document, and "
                     "each is graded as its source states it, at the commit that added the document, and by no "
                     "second reader.")
BATCH_1213B = (1011, 1011, "derived/topak-norm-hierarchy-and-labellers-2026.12.13.md", "NH-1", "NH-1")
BATCH_1213B_AT = "2447848"
BATCH_1213B_README = ("**FL-1011**, entered 2026.12.13, is NH-1 of "
                      "`derived/topak-norm-hierarchy-and-labellers-2026.12.13.md`: that the obligations sketch of the "
                      "same date puts a fold in the mechanism and does not weigh the two places the corpus speaks to "
                      "that. `tools/findings-rows.py --rows` built it from the document, and it is graded as its "
                      "source states it, at the commit that added the document, and by no second reader.")
# the row found in a session on 2026.12.15 (findings/README.md, its last paragraph), as for 2026.12.06
SESSION_1215 = (1012, "session 2026.12.15", "line 1")
SESSION_1215_CELLS = ("finding", "ungraded", "open", "ADR-0046 A4 and ADR-0045 A7 (both pending)", "", "")
SESSION_1215_AT = "c1d59c5"
SESSION_1215_README = ("**FL-1012**, entered 2026.12.15, was found in a session, so the row is its statement: the "
                       "pinned prover has a third unsound case, a `CASE` with two true guards, which no record in force "
                       "names.")
# the items of the 2026.12.02 document that state what band 7 notes of ADR-0078's text, and how each row's statement begins
BATCH_STATES = {"DF-21": "ADR-0078's Status note says \"No row has a disposition.\"",
                "DF-22": "ADR-0078 §11 marks \"The custodian has dispositioned at least one row each way\" as Not "
                         "met, and cites the ledger by the digest `30ba0f44906dc756`, 938 rows.",
                "DF-41": "`findings/README.md` says \"*Appears addressed* is not closed: only a disposition closes a "
                         "row.\""}
BY_KIND = {"finding": 710, "gap": 48, "exposure": 42, "stale sentence": 72, "suggested entry": 157, "question": 18}
BY_SEVERITY = {"High": 11, "Medium-High": 14, "Medium": 114, "Low-Medium": 192, "Low": 189, "ungraded": 527}
BY_STATE = {"open": 879, "partly addressed": 56, "appears addressed": 88, "superseded": 7, "cannot tell": 17}
BY_DISP = {"applied": 87, "declined": 25, "carried": 162, F.NONE: 773}            # the cells as written
BY_DISP_COUNTED = {"applied": 87, "declined": 25, "carried": 168, F.NONE: 767}    # as the lint's --counts counts
# rows by severity and by state against the disposition the lint counts: applied, declined, carried, none
SEV_X_DISP = {"High": [0, 0, 10, 1], "Medium-High": [0, 0, 1, 13], "Medium": [6, 0, 17, 91],
              "Low-Medium": [5, 0, 8, 179], "Low": [6, 1, 3, 179], "ungraded": [70, 24, 129, 304]}
STATE_X_DISP = {"open": [0, 3, 125, 751], "partly addressed": [0, 0, 43, 13], "appears addressed": [87, 0, 0, 1],
                "superseded": [0, 7, 0, 0], "cannot tell": [0, 15, 0, 2]}
# C-3: High or Medium-High, neither applied nor declined
SERIOUS_OWED = ["FL-0341", "FL-0382", "FL-0383", "FL-0439", "FL-0466", "FL-0596", "FL-0624", "FL-0625", "FL-0676",
                "FL-0677", "FL-0678", "FL-0718", "FL-0830", "FL-0831", "FL-0832", "FL-0833", "FL-0834", "FL-0835",
                "FL-0836", "FL-0837", "FL-0844", "FL-0851", "FL-0855", "FL-1020", "FL-1024"]
SERIOUS_NOT_BEHIND = ["FL-1020", "FL-1024"]      # those of them not graded behind G12's commit
SERIOUS_CARRIED = 11
# S-4: the latest checkpoint, the one before it, and the commits rows are graded at: rows, behind G12's commit (the count
# G13 states). Behind G13's commit is every row (findings.at_g13)
CUT, PREV = F.G13_CUT, F.G12_CUT
STALE = F.G13_STALE
GRADED = {"bbda621": (796, True), "d58070e": (52, True), "f972e5c": (41, False), "25515b5": (19, False),
          "5a77f97": (18, False), "a366bbc": (13, True), "ba7fefd": (12, False), "34e610c": (10, False),
          "2bf7cc5": (8, True), "d0d2bca": (7, False), "fb0998e": (3, False), "8a21243": (2, False),
          "02f3715": (1, False), "ad52395": (1, False), "28a6b03": (1, False), "c60e431": (8, False), "1f32ea6": (6, False),
          "1ebd2e6": (4, False), "57278a3": (6, False), "29bddf1": (2, False),
          "2447848": (1, False), "c1d59c5": (1, False), "7165f0a": (3, False), "2e07739": (2, False),
          "4effcc3": (16, False), "56c8ce2": (6, False), "2c49ca5": (8, False)}
READ_AGAINST = ("4effcc3", "56c8ce2")     # the commit a document was read against, not one that changed it
SEED_PIN = "bbda621"
SAME_AS = {"FL-0021": "FL-0005", "FL-0027": "FL-0001", "FL-0028": "FL-0005", "FL-0040": "FL-0005",
           "FL-0041": "FL-0001", "FL-0046": "FL-0036"}
CARRIER_NONE, CARRIER_NONE_UNDECIDED = 731, 680
PROPOSED, PROPOSED_UNDECIDED = 285, 11
NOT_ENTERED = (6, "derived/topak-adr-skills-comparison-2026.11.18.md", ["G-1", "G-2", "G-3", "G-4", "G-5", "G-6"],
               "a claim an outside answer made about the corpus, which the document corrects; not a finding against "
               "the tree")
# the three lines entered with pull request #110, whole
NOT_ENTERED_1216 = [
    ["derived/topak-technology-readiness-reading-2026.11.27.md", "L-4",
     "a stricter reading the document says it did not make; a limit of the document, not a finding against the tree"],
    ["derived/topak-togaf-mapping-2026.11.27.md", "L-1",
     "what the document did not confirm of an outside standard; a limit of the document, not a finding against the tree"],
    ["derived/topak-togaf-mapping-2026.11.27.md", "L-2",
     "what the document did not read; a limit of the document, not a finding against the tree"]]
# the file's digest at the pin, and the one ADR-0078 §8 and §9 cite, of the file when it held six lines
NOT_ENTERED_SHA, NOT_ENTERED_CITED = "800ff6663d465705", "28254f741444f7c0"
# the digests ADR-0078 cites (§9 Z-5, Z-6; §11), compared with the files at the pin
CITES = {"tools/findings-lint.py": "505b04dab784659b", "tools/findings-seed.py": "26a54cb1ac3fb5aa",
         "tools/findings-rows.py": "5e7dddeff5c13010"}
# sentences the diagram quotes, each required to be in its file (whitespace folded)
README_FIRST = ("`ledger.tsv` is the one list of findings made against this repository: what was found, how each "
                "finding stands, and what the custodian decided about it. The rule is ADR-0078, **ratified in "
                "Batch 42 (2026.12.14) and in force**. The dispositions written before that date were made under a "
                "rule that was not yet in force, and they stand (ADR-0078 §6 D-1).")
README_CLOSES = "*Appears addressed* is not closed: only a disposition closes a row."
ADR_QUOTES = {
    "status": "**Status:** Accepted (genesis) · 2026.12.14 ⟨B42⟩",
    "no_c": "**No confirmation is required, by the custodian's decision.**",
    "s3": "*Only a disposition takes a row off the undecided count, and a `carried` row is still owed (D-4). This "
          "record does not call a row closed.*",
    "d1": "**A disposition is the custodian's.** Anyone, the assistant included, may write a proposal in `proposed`.",
    "d7": "**A disposition here is the drafter's own.** Until a reader who is not the author has read the "
          "finding, an "
          "applied or declined row is author-dispositioned",
    # where the record's text was behind the ledger until R10 (reported as findings; the diagram edited nothing)
    "no_disposition": "rows have been dispositioned each way (§11)",
    "lint_run": "⟨R11⟩ **Met for L-6 to L-9 and the two checks:**",
    "z6": "⟨R11⟩ **The line is narrowed to Z-6's rule** ⟨K4⟩, under which it is met",
    "reader": "⟨B42⟩ It stood so at ratification, and is named as a residual pending independent review",
    "choices": "⟨B42⟩ **Met at ratification:** the custodian adopted the drafter's choices as written, R10's among them.",
    "a5": "⟨B42⟩ A5 is ratified and applied with this record.",
    "b42_a25": "**Not reviewed by a reader other than the drafter** (ADR-0029 A2.5). | Custodian's instruction, "
               "2026.12.14",
    "each_way": "**The custodian has dispositioned at least one row each way** (D-2, D-3, D-4), so that each form is "
                "exercised before the rule is in force. ~~**Not met.**~~ ⟨R10⟩ **Met:** 87 rows applied, 25 declined and 168 "
                "carried, by `tools/findings-lint.py --counts`",
    "d1_pass": "⟨R10⟩ **A disposition is written at a pass** (ADR-0079 §4 to §6)",
    "digest_938": "⟨R6⟩ `30ba0f44906dc756`), ~~872~~ ⟨R5⟩ *829* rows ⟨R6⟩ *of seed and 938 in all*",
}
G13_QUOTES = ["796 rows were graded at `bbda621` (2026.11.10), before G12, and not since",
              "**This item stays as their named carrier**",
              "ADR-0069 still calls ADR-0078 Proposed",
              "the required-checks ruleset is disabled",
              "the findings in later documents that its rule Z-6 leaves out, and a reader who is not the drafter"]
# ADR-0078's "Pointers on ratification" that the pin does not have: the contributing guide and the skill
POINTERS_OWED = [".github/CONTRIBUTING.md", ".claude/skills/ratifying-records/SKILL.md"]
A5_PENDING = ("**Pending:** A5, drafted 2026.11.28, with ADR-0078: §7's debt ledger gains a line for the findings "
              "ledger, ratified 2026.12.14 (Batch 42) and applied inline ⟨B42⟩.")       # how it reads once applied
HISTORY_TAGS = ["—", "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9", "R10", "R11", "B42"]

MET = "[[green|Met]]"
NOTMET = "[[red|Not met]]"
BUILT = ("Built, on main since ee92b93", "teal", None)
PENDING = ("Pending, not applied", "amber", "6 4")
NOTINFORCE = ("Not in force", "amber", "6 4")
NOTDONE = ("Not built", "red", "2 3")


def M_pin():
    return F.M.pin().commit


def _fold(s):
    return re.sub(r"\s+", " ", s)


def _expect(got, want, what, rel=F.LEDGER):
    F.need(got == want, rel, f"{what}: the file gives {got!r} and H12 expects {want!r}. Re-read it, and amend H12")


# ---------------------------------------------------------------------------------------------- build-time reads
def read_all():
    d = {}
    rows, digest = F.ledger()
    d["rows"], d["digest"] = rows, digest
    eff = d["eff"] = F.effective(rows)
    _expect(len(rows), ROWS, "the number of rows")
    _expect(digest[:16], DIGEST, "the ledger's digest")
    _expect(F.tally(rows, "entered", list(ENTERED)), ENTERED, "rows by date entered")
    _expect(F.tally(rows, "kind", F.KINDS), BY_KIND, "rows by kind")
    _expect(F.tally(rows, "severity", F.SEVERITIES), BY_SEVERITY, "rows by severity")
    _expect(F.tally(rows, "state", F.STATES), BY_STATE, "rows by state")
    _expect(F.dispositions(rows), BY_DISP, "rows by disposition, as written")
    _expect(F.dispositions(rows, eff), BY_DISP_COUNTED, "rows by disposition, as the lint counts them")
    order = F.DISPOSITIONS + [""]
    _expect({s: [sum(1 for r in rows if r["severity"] == s and eff[r["id"]] == x) for x in order]
             for s in F.SEVERITIES}, SEV_X_DISP, "severity against disposition")
    _expect({s: [sum(1 for r in rows if r["state"] == s and eff[r["id"]] == x) for x in order]
             for s in F.STATES}, STATE_X_DISP, "state against disposition")
    # the seed and the rows after it
    _expect(SEED[-1][1] + 1, LATER[0][0], "the seed's last row", ADR)
    part1 = F.span(rows, *SEED[0][:2])
    d["part1_dirs"] = F.tally(part1, lambda r: r["source"].split("/")[0], list(PART1_BY_DIR))
    _expect(d["part1_dirs"], PART1_BY_DIR, "Part I's rows by the directory of their source")
    _expect(len({r["source"] for r in part1}), PART1_SOURCES, "Part I's sources")
    readers = {r["source"] for r in F.span(rows, *SEED[1][:2])}
    F.need(all(s.startswith(ANNEX + "/findings/") for s in readers), F.LEDGER,
           "a row of FL-0341 to FL-0825 is not from the annex's findings directory")
    _expect(len(readers), READER_FILES, "the readers' files")
    _expect({r["source"] for r in F.span(rows, *SEED[2][:2])}, {REGISTER}, "the source of FL-0826 to FL-0829")
    readme = F.read(F.README)
    table = [(int(a), int(b), src, what) for a, b, src, what in
             re.findall(r"^\| FL-(\d{4}) to FL-(\d{4}) \| `([^`]+)` \| (.+?) \|$", readme, re.M)]
    _expect(table, LATER, "the table of rows after the seed", F.README)
    for a, b, src, _ in LATER:
        _expect({r["source"] for r in F.span(rows, a, b)}, {src}, f"the source of {F.fl(a)} to {F.fl(b)}")
    _expect({r["source"] for r in F.span(rows, *BY_HAND[:2])}, set(BY_HAND[2]), "the sources of the rows "
                                                            "entered by hand")
    F.need(f"**{F.fl(BY_HAND[0])} to {F.fl(BY_HAND[1])}**, entered 2026.12.01" in readme, F.README,
           "no longer lists the rows entered on 2026.12.01")
    # the rows entered on 2026.12.02: one more later document, listed by the README in a paragraph and not its table
    F.need(_fold(BATCH_README) in _fold(readme), F.README,
           "its paragraph on the rows entered on 2026.12.02 is not the one H12 quotes: re-read it, and amend H12")
    _expect(BY_HAND[1] + 1, BATCH[0], "the first row entered on 2026.12.02", F.README)
    batch = F.span(rows, *BATCH[:2])
    _expect({r["source"] for r in batch}, {BATCH[2]}, f"the source of {F.fl(BATCH[0])} to {F.fl(BATCH[1])}")
    _expect([r["source_id"] for r in batch], [f"DF-{i}" for i in range(1, len(batch) + 1)],
            "the identifiers of the rows entered on 2026.12.02")
    _expect((batch[0]["source_id"], batch[-1]["source_id"]), BATCH[3:], "the first and last of them")
    _expect({r["entered"] for r in batch}, {"2026.12.02"}, "the date they were entered")
    _expect({tuple(r[k] for k in ("kind", "severity", "state", "carrier", "proposed", "disposition", "same_as"))
             for r in batch}, {BATCH_CELLS}, "how the rows entered on 2026.12.02 stand")
    _expect({r["checked_at"][:7] for r in batch}, {BATCH_AT}, "the commit they are graded at")
    added = F._git("log", "--diff-filter=A", "--format=%H", M_pin(), "--", BATCH[2]).stdout.decode().split()
    _expect([a[:7] for a in added], [BATCH_AT], "the commit that added the document", BATCH[2])
    by_df = {r["source_id"]: r for r in batch}
    for k, lead in BATCH_STATES.items():
        F.need(by_df[k]["statement"].startswith(lead), F.LEDGER,
               f"the row for {k} of {BATCH[2]} no longer begins {lead[:50]!r}: re-read it, and amend H12's band 7")
    _expect(BATCH[1] + 1, IN_SESSION[0], "the row entered after them", F.README)
    one = F.span(rows, IN_SESSION[0], IN_SESSION[0])
    _expect([(r["source"], r["source_id"], r["entered"]) for r in one], [(IN_SESSION[1], IN_SESSION[2], "2026.12.06")],
            f"the source of {F.fl(IN_SESSION[0])}")
    _expect([tuple(r[k] for k in ("kind", "severity", "state", "carrier", "disposition", "same_as")) for r in one],
            [IN_SESSION_CELLS], f"how {F.fl(IN_SESSION[0])} stands")
    _expect([r["checked_at"][:7] for r in one], [IN_SESSION_AT], f"the commit {F.fl(IN_SESSION[0])} is graded at")
    F.need(bool(one) and bool(one[0]["proposed"]), F.LEDGER, f"{F.fl(IN_SESSION[0])} has no proposal: amend H12")
    F.need(_fold(IN_SESSION_README) in _fold(readme), F.README,
           f"its paragraph on {F.fl(IN_SESSION[0])} is not the one H12 quotes: re-read it, and amend H12")
    _expect(IN_SESSION[0] + 1, SESSION_1208[0], "the first row entered on 2026.12.08", F.README)
    s8 = F.span(rows, *SESSION_1208[:2])
    _expect({(r["source"], r["entered"]) for r in s8}, {(SESSION_1208[2], "2026.12.08")},
            f"the source of {F.fl(SESSION_1208[0])} to {F.fl(SESSION_1208[1])}")
    _expect([r["source_id"] for r in s8], [f"line {i}" for i in range(1, len(s8) + 1)],
            "the identifiers of the rows entered on 2026.12.08")
    _expect([tuple(r[k] for k in ("kind", "severity", "state", "carrier", "disposition", "same_as")) for r in s8],
            SESSION_1208_CELLS, "how the rows entered on 2026.12.08 stand")
    _expect([r["id"] for r in s8 if r["proposed"]], SESSION_1208_PROPOSED, "those of them with a proposal")
    _expect({r["checked_at"][:7] for r in s8}, {SESSION_1208_AT}, "the commit they are graded at")
    F.need(_fold(SESSION_1208_README) in _fold(readme), F.README,
           "its paragraph on the rows entered on 2026.12.08 is not the one H12 quotes: re-read it, and amend H12")
    F.need("FL-0990 was fixed in the same session" in _fold(readme), F.README,
           "no longer says FL-0990 was fixed in the same session: amend H12's band 3")
    _expect([r["id"] for r in rows if r["state"] == "appears addressed" and not eff[r["id"]]],
            [F.fl(SESSION_1208[0] + 5)], "the rows graded appears addressed with no disposition")
    _expect(SESSION_1208[1] + 1, SESSION_1209[0], "the first row entered on 2026.12.09", F.README)
    s9 = F.span(rows, *SESSION_1209[:2])
    _expect({(r["source"], r["entered"]) for r in s9}, {(SESSION_1209[2], "2026.12.09")},
            f"the source of {F.fl(SESSION_1209[0])} to {F.fl(SESSION_1209[1])}")
    _expect([r["source_id"] for r in s9], [f"line {i}" for i in range(1, len(s9) + 1)],
            "the identifiers of the rows entered on 2026.12.09")
    _expect([tuple(r[k] for k in ("kind", "severity", "state", "carrier", "disposition", "same_as")) for r in s9],
            SESSION_1209_CELLS, "how the rows entered on 2026.12.09 stand")
    _expect([r["id"] for r in s9 if r["proposed"]], SESSION_1209_PROPOSED, "those of them with a proposal")
    _expect({r["checked_at"][:7] for r in s9}, {SESSION_1209_AT}, "the commit they are graded at")
    F.need(_fold(SESSION_1209_README) in _fold(readme), F.README,
           "its paragraph on the rows entered on 2026.12.09 is not the one H12 quotes: re-read it, and amend H12")
    # the rows entered on 2026.12.11: a second later document the README lists in a paragraph, as BATCH is
    F.need(_fold(BATCH_1211_README) in _fold(readme), F.README,
           "its paragraph on the rows entered on 2026.12.11 is not the one H12 quotes: re-read it, and amend H12")
    _expect(SESSION_1209[1] + 1, BATCH_1211[0], "the first row entered on 2026.12.11", F.README)
    b11 = F.span(rows, *BATCH_1211[:2])
    _expect({(r["source"], r["entered"]) for r in b11}, {(BATCH_1211[2], "2026.12.11")},
            f"the source of {F.fl(BATCH_1211[0])} to {F.fl(BATCH_1211[1])}")
    _expect([r["source_id"] for r in b11], [f"PT-{i}" for i in range(1, len(b11) + 1)],
            "the identifiers of the rows entered on 2026.12.11")
    _expect((b11[0]["source_id"], b11[-1]["source_id"]), BATCH_1211[3:], "the first and last of them")
    _expect({tuple(r[k] for k in ("kind", "severity", "state", "carrier", "proposed", "disposition", "same_as"))
             for r in b11}, {BATCH_1211_CELLS}, "how the rows entered on 2026.12.11 stand")
    _expect({r["checked_at"][:7] for r in b11}, {BATCH_1211_AT}, "the commit they are graded at")
    added = F._git("log", "--diff-filter=A", "--format=%H", M_pin(), "--", BATCH_1211[2]).stdout.decode().split()
    _expect([a[:7] for a in added], [BATCH_1211_AT], "the commit that added the document", BATCH_1211[2])
    # six more rows entered on 2026.12.11: a third later document, graded at the last commit that changed it
    F.need(_fold(BATCH_1211B_README) in _fold(readme), F.README,
           "its paragraph on FL-1003 to FL-1008 is not the one H12 quotes: re-read it, and amend H12")
    _expect(BATCH_1211[1] + 1, BATCH_1211B[0], "the first row of the second entry of 2026.12.11", F.README)
    b11b = F.span(rows, *BATCH_1211B[:2])
    _expect({(r["source"], r["entered"]) for r in b11b}, {(BATCH_1211B[2], "2026.12.11")},
            f"the source of {F.fl(BATCH_1211B[0])} to {F.fl(BATCH_1211B[1])}")
    _expect([r["source_id"] for r in b11b], [f"L-{i}" for i in range(1, len(b11b) + 1)],
            "the identifiers of the second entry of 2026.12.11")
    _expect((b11b[0]["source_id"], b11b[-1]["source_id"]), BATCH_1211B[3:], "the first and last of them")
    _expect({tuple(r[k] for k in ("kind", "severity", "state", "carrier", "proposed", "disposition", "same_as"))
             for r in b11b}, {BATCH_1211_CELLS}, "how the rows of the second entry of 2026.12.11 stand")
    _expect({r["checked_at"][:7] for r in b11b}, {BATCH_1211B_AT}, "the commit they are graded at")
    last = F._git("log", "-1", "--format=%H", M_pin(), "--", BATCH_1211B[2]).stdout.decode().split()
    _expect([a[:7] for a in last], [BATCH_1211B_AT], "the last commit that changed the document", BATCH_1211B[2])
    added = F._git("log", "--diff-filter=A", "--format=%H", M_pin(), "--", BATCH_1211B[2]).stdout.decode().split()
    _expect([a[:7] for a in added], [BATCH_1211B_ADDED], "the commit that added the document", BATCH_1211B[2])
    # three rows entered on 2026.12.13: a fourth and a fifth later document, each graded at the commit that added it
    prev = BATCH_1211B
    for bt, at, para, what in ((BATCH_1213, BATCH_1213_AT, BATCH_1213_README, "the first entry of 2026.12.13"),
                               (BATCH_1213B, BATCH_1213B_AT, BATCH_1213B_README, "the second entry of 2026.12.13")):
        F.need(_fold(para) in _fold(readme), F.README,
               f"its paragraph on {F.fl(bt[0])} to {F.fl(bt[1])} is not the one H12 quotes: re-read it, and amend H12")
        _expect(prev[1] + 1, bt[0], f"the first row of {what}", F.README)
        got = F.span(rows, *bt[:2])
        _expect({(r["source"], r["entered"]) for r in got}, {(bt[2], "2026.12.13")},
                f"the source of {F.fl(bt[0])} to {F.fl(bt[1])}")
        stem = bt[3].rsplit("-", 1)[0]
        _expect([r["source_id"] for r in got], [f"{stem}-{i}" for i in range(1, len(got) + 1)],
                f"the identifiers of {what}")
        _expect((got[0]["source_id"], got[-1]["source_id"]), bt[3:], "the first and last of them")
        _expect({tuple(r[k] for k in ("kind", "severity", "state", "carrier", "proposed", "disposition", "same_as"))
                 for r in got}, {BATCH_1211_CELLS}, f"how the rows of {what} stand")
        _expect({r["checked_at"][:7] for r in got}, {at}, "the commit they are graded at")
        added = F._git("log", "--diff-filter=A", "--format=%H", M_pin(), "--", bt[2]).stdout.decode().split()
        _expect([a[:7] for a in added], [at], "the commit that added the document", bt[2])
        prev = bt
    # the row found in a session on 2026.12.15
    _expect(BATCH_1213B[1] + 1, SESSION_1215[0], "the row entered on 2026.12.15", F.README)
    s15 = F.span(rows, SESSION_1215[0], SESSION_1215[0])
    _expect([(r["source"], r["source_id"], r["entered"]) for r in s15], [(SESSION_1215[1], SESSION_1215[2], "2026.12.15")],
            f"the source of {F.fl(SESSION_1215[0])}")
    _expect([tuple(r[k] for k in ("kind", "severity", "state", "carrier", "disposition", "same_as")) for r in s15],
            [SESSION_1215_CELLS], f"how {F.fl(SESSION_1215[0])} stands")
    _expect([r["checked_at"][:7] for r in s15], [SESSION_1215_AT], f"the commit {F.fl(SESSION_1215[0])} is graded at")
    F.need(bool(s15) and bool(s15[0]["proposed"]), F.LEDGER, f"{F.fl(SESSION_1215[0])} has no proposal: amend H12")
    F.need(_fold(SESSION_1215_README) in _fold(readme), F.README,
           f"its paragraph on {F.fl(SESSION_1215[0])} is not the one H12 quotes: re-read it, and amend H12")
    # the rows of the four pull requests merged on 2026.12.16
    F.check_entries_1216(rows, "H12")
    _expect(SESSION_1215[0] + 1, F.ENTRIES_1216[0]["rows"][0], "the first row of the pull requests of 2026.12.16", F.README)
    _expect(F.ENTRIES_1216[-1]["rows"][1], ROWS, "the last row the README lists", F.README)
    # C-3 and S-4
    owed = [r["id"] for r in rows if r["severity"] in F.SERIOUS and eff[r["id"]] not in ("applied", "declined")]
    _expect(owed, SERIOUS_OWED, "the High and Medium-High rows neither applied nor declined (C-3)")
    _expect(sum(1 for i in owed if eff[i] == "carried"), SERIOUS_CARRIED, "those of them carried")
    _expect([r["id"] for r in rows if r["id"] in owed and not GRADED[r["checked_at"][:7]][1]], SERIOUS_NOT_BEHIND,
            "those of them not graded behind G12")
    g13 = _fold(F.at_g13(rows, "H12"))
    for q in G13_QUOTES:
        F.need(_fold(q) in g13, F.G13, f"no longer says {q[:70]!r}. Re-read it, and amend H12")
    for rel in POINTERS_OWED:
        F.need("ledger" not in F.read(rel) and "findings/" not in F.read(rel), rel,
               "now names the findings ledger: amend H12's line on the pointers owed")
    behind = F.stale(rows, PREV[2])
    graded = {}
    for r in rows:
        graded[r["checked_at"]] = graded.get(r["checked_at"], 0) + 1
    _expect({c[:7]: (n, behind[c]) for c, n in graded.items()}, GRADED, "the commits rows are graded at")
    _expect(sum(n for n, b in GRADED.values() if b), STALE, "the rows graded behind G12 (S-4)", "H12's literals")
    d["graded"] = sorted(graded.items(), key=lambda kv: (-kv[1], kv[0]))
    d["dates"] = {c: F.commit_date(c) for c in graded}
    d["seed_at"] = {c: sum(1 for r in rows[:SEED[-1][1]] if r["checked_at"] == c) for c in graded}
    # the rest
    _expect({r["id"]: r["same_as"] for r in rows if r["same_as"]}, SAME_AS, "the rows with a `same_as`")
    _expect(sum(r["carrier"] == "none" for r in rows), CARRIER_NONE, "the rows with carrier `none`")
    _expect(sum(r["carrier"] == "none" and not eff[r["id"]] for r in rows), CARRIER_NONE_UNDECIDED,
            "the rows with carrier `none` and no disposition")
    _expect(sum(bool(r["proposed"]) for r in rows), PROPOSED, "the rows with a proposal")
    _expect(sum(bool(r["proposed"]) and not eff[r["id"]] for r in rows), PROPOSED_UNDECIDED,
            "the rows with a proposal and no disposition")
    ne = [ln.split("\t") for ln in F.read(F.NOT_ENTERED).strip().split("\n")]
    _expect(ne[0], ["source", "source_id", "reason"], "the header", F.NOT_ENTERED)
    six = ne[1:NOT_ENTERED[0] + 1]
    _expect((len(six), six[0][0], [x[1] for x in six], six[0][2]), NOT_ENTERED, "its first six lines", F.NOT_ENTERED)
    _expect(ne[NOT_ENTERED[0] + 1:], NOT_ENTERED_1216, "its lines after them", F.NOT_ENTERED)
    _expect(F.sha16(F.read(F.NOT_ENTERED)), NOT_ENTERED_SHA, "its digest", F.NOT_ENTERED)
    F.need(NOT_ENTERED_CITED in F.read(ADR), ADR, "no longer cites not-entered.tsv at the digest H12 gives: amend H12")
    F.need(len({(x[0], x[2]) for x in six}) == 1, F.NOT_ENTERED, "its first six lines no longer share one source and reason")
    for rel, sha in CITES.items():
        _expect(F.sha16(F.read(rel)), sha, "the digest ADR-0078 cites", rel)
    # the columns, as the README's table states them, and the sentences quoted
    cols = re.findall(r"^\| (?:\*\*\w+\*\* )?\| `(\w+)` \| (.+?) \|$", readme, re.M)
    _expect([c for c, _ in cols], F.COLUMNS, "the table of columns", F.README)
    d["holds"] = dict(cols)
    folded = _fold(readme)
    F.need(_fold(README_FIRST) in folded, F.README, "its first paragraph is not the one H12 quotes")
    F.need(README_CLOSES in folded, F.README, "no longer says that only a disposition closes a row: amend H12's note")
    adr = F.read(ADR)
    afold = _fold(adr)
    for k, q in ADR_QUOTES.items():
        F.need(_fold(q) in afold, ADR, f"no longer says ({k}): {q[:70]!r}. Re-read it, and amend H12")
    a29 = _fold(F.read("decisions/ADR-0029.md"))
    F.need(A5_PENDING in a29, "decisions/ADR-0029.md", "its Pending line no longer says A5 is ratified in Batch 42 and "
                                                       "applied: "
                                                        "re-read it and ADR-0078 §7 C-5, and amend H12")
    d["history"] = F.history_rows(ADR, adr)
    _expect([h[0] for h in d["history"]], HISTORY_TAGS, "the History's tags", ADR)
    for col in F.COLUMNS:
        F.need(f"`{col}`" in adr, ADR, f"§4 no longer names the column {col}")
    return d


def _parts(counts, accents):
    return [(k, n, accents[k]) for k, n in counts.items()]


def _matrix(c, x, y, w, title, first, table, accents, rows_total):
    """A table of counts against the disposition the lint counts. Returns its height."""
    cw = (w - 300) / 5
    cols = [(first, 300, {"bold": True})] + [(t, cw) for t in ["applied", "declined", "carried, still owed",
                                                              "not dispositioned", "rows"]]
    body = []
    for k, cells in table.items():
        body.append({"cells": [k] + [str(n) if n else "·" for n in cells] + [f"**{sum(cells)}**"],
                     "accent": accents[k]})
    tot = [sum(v[i] for v in table.values()) for i in range(4)]
    body.append(["all rows"] + [f"**{n}**" for n in tot] + [f"**{rows_total}**"])
    c.text(x, y + 16, title, 15, "ink", bold=True)
    return 30 + c.table(x, y + 30, cols, body, size=S, accent="grey")


# ---------------------------------------------------------------------------------------------- the diagram
def build():
    D = read_all()
    rows, eff = D["rows"], D["eff"]
    n = len(rows)
    cut_name, cut_date, cut_commit = CUT
    h13 = poster_link("H13")
    h13_sec = poster_link("H13", "section-7") or h13
    h14 = poster_link("H14")
    c = Canvas(ID, f"The findings ledger at the pin: {n} rows of eighteen columns in three parts. "
                   f"{BY_DISP['applied']} "
               f"applied, {BY_DISP['declined']} declined, {BY_DISP['carried']} carried and still owed, "
               f"{BY_DISP[F.NONE]} with no disposition, each decided before the rule was ratified on 2026.12.14",
               "ADR-0078 (**Accepted (genesis)**, Batch 42, 2026.12.14, at R11; no confirmation required) keeps the corpus's findings "
               "in one "
               "living file, `findings/ledger.tsv`: a finding stated in a frozen file, or made with no "
               "document, gets a "
               "row under an identifier of its own. A row has three parts with three writers. **Found** is "
               "written once "
               "by whoever enters the row. **State** is graded at a named commit by whoever checks the row "
               "against the "
               "tree. **Disposition** is the custodian's alone: applied, declined or carried, and a carried row is "
               "still owed. `appears addressed` is a state and not a disposition. **The record is in force since Batch 42**; the "
               "ledger was built to it as a draft, and what it holds are dispositions made before the rule was in "
               "force, which stand (§6 D-1); "
               "each is also the drafter's own until a reader who is not the author has read the finding (§6 D-7). "
               f"This diagram reads the ledger at its pin, `{DIGEST}`, recomputes every count and compares it with "
               f"what it expects, so it stops when the ledger moves. **Genesis Checkpoint G13 ({CUT[1]}, `{CUT[2]}`) is the first "
               "cut that measures the ledger**, at these bytes: no row has moved since. What moved before it, and what G13 "
               "carries of what §7 asks, is "
               + linked(h13, "H13") + "; how a disposition is made is " + linked(h14, "H14") + ".",
               W, "ADR-0078 R11 (Accepted, Batch 42): provenance note (⟨K1⟩–⟨K4⟩, ⟨Q1⟩–⟨Q4⟩), Status and Status note, "
                  "Depends on, "
               "Relates to, Carries a debt against, Context, §1 F-1 to F-4, §2 W-1 to W-5, §3 I-1 to I-4, §4 (its "
               "table), §5 S-1 to S-4, §6 D-1 to D-8, §7 C-1 to C-5, §8 L-1 to L-9 with As built and Not checked, §9 "
               "Z-1 to Z-7, §10 N-1 to N-5, §11 item by item, Options considered (whole), Consequences, Open "
               "obligations, Annex A, History (thirteen rows); findings/README.md (whole); ADR-0029 Pending line "
               "(A5); G13 §1.2, §4, §7 (items 113, 114, 122, 128 and the ledger's counts). Read "
               "at build, at the pin, and compared with the literals in this diagram's source: findings/ledger.tsv "
               "(every row and cell), findings/not-entered.tsv, findings/README.md (its first paragraph, its "
               "table of "
               "columns, its table of rows after the seed, its paragraph on the rows entered on 2026.12.02), "
               "the commit that added derived/topak-diagram-batch-findings-2026.12.02.md, "
               "manifests/index.tsv (the latest checkpoint), G13 §4 and §7 (its digest, counts and lists, against the ledger), the "
               "commits rows are graded at (their dates, and whether each contains G12's and G13's commits), and the digests of "
               "tools/findings-lint.py, tools/findings-seed.py and tools/findings-rows.py that §9 and §11 cite. The "
               "counts are the diagram's own recomputation by the rules of tools/findings-lint.py --counts; the "
               "diagram does not run the lint, and L-6 and L-9 are not recomputed. Columns and cards headed as the "
               "diagram's reading are its own; no record makes them.",
               state=STATE_G13_LEDGER)
    c.note = AMENDED_G13
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y

    y = F.status_strip(c, X0, X1, y, [
        ("ADR-0078", "accepted", "Batch 42, 2026.12.14 · R11 · no confirmation required"),
        ("the rule of the ledger", ("In force since Batch 42", "blue", None), ""),
        ("`findings/ledger.tsv`, its seed and the lint", BUILT, ""),
        ("every disposition in it", ("made before the rule was in force · the drafter's own (D-7)", "amber", "6 4"),
         ""),
        ("ADR-0029 A5 (the debt ledger's line, C-5)", ("Ratified and applied, Batch 42", "blue", None), ""),
        ("ADR-0069 R5 to R8 (the lint in `checks`)", "proposed", "dependent revisions"),
        ("ADR-0079 (how a disposition is made)", "accepted", "Batch 42, 2026.12.14"),
        ("a checkpoint that measures the ledger (§7)", (f"G13, the first · {CUT[1]}", "blue", None), ""),
        ("a reader who is not the drafter (ADR-0029 A2)", ("Not met · a residual", "red", "2 3"), ""),
        ("what Z-6's rule leaves out", ("Residual ⟨K4⟩: carried, not met", "red", "2 3"), ""),
        ("ADR-0029 §1, §7, A2.1, A2.2, A2.5", "accepted", ""),
    ])
    y += c.card(X0, y, WW, "`findings/README.md`, its first paragraph, quoted whole", [
        "\"" + README_FIRST + "\"",
        "**Read every count below with that sentence.** A row marked applied, declined or carried was decided by the "
        "custodian under ADR-0078 as drafted, before it was ratified. ADR-0079 §7 BF-1 said that if the record changed "
        "when it was ratified the rows would follow it or be presented again; it was ratified at R11, whose D-1 says "
        "they stand (ADR-0079 §7 BF-1 ⟨B42⟩). The line of the genesis debt ledger that counts the `carried` rows, "
        f"ADR-0029 A5, is ratified and applied in the same batch, and G13 §4 is the first to carry it: "
        f"{BY_DISP_COUNTED['carried']} rows carried as named debt, {BY_DISP_COUNTED[F.NONE]} with no disposition.",
    ], accent="amber", size=14.5, bullets=False) + 44

    # ================================================================== band 1: the row
    y = F.band(c, X0, y, "A row: eighteen columns in three parts, each with its own writer (§4; "
                         "`findings/README.md`, "
               "\"The columns\" and \"Who writes what\")", status="accepted")
    cw = WW / 18
    spans = [(0, 8, "Found", "blue"), (8, 4, "State", "teal"), (12, 4, "Disposition", "brown"), (16, 2, "", "grey")]
    writers = [
        ("Whoever enters the row", [
            "**Written once.** \"Never, once merged. A correction goes in `note`\" (§4). L-1 refuses a change to a "
            "Found column of a row already on the base, and `tools/findings-seed.py --check` and "
            "`tools/findings-rows.py --check` rebuild these cells from the sources and compare.",
            "`severity` is the source's own grade. \"The ledger does not regrade it.\"",
        ], "blue", 0, 8),
        ("Whoever checks the row against the tree", [
            "**Rewritten \"At every check\"**, with the commit and the evidence (§5 S-2). \"A state says "
            "nothing about "
            "any later commit.\"",
            "**A state is not a disposition** (§5). `appears addressed`: \"nobody but the drafter has said "
            "so\" (S-3).",
        ], "teal", 8, 4),
        ("The custodian, alone (§6 D-1; ADR-0029 §1)", [
            "**`disposition`, `disposed`, `ref`: \"Only by the custodian\".** Nothing in the file shows whose hand "
            "wrote a cell: \"The lint reads form\" (§8, Not checked).",
            "**`proposed` is anyone's**, the assistant's included, and decides nothing.",
        ], "brown", 12, 6),
    ]
    wh = max(c.card(0, 0, k * cw - 24, t, b, draw=False, size=S) for t, b, _, _, k in writers)
    for t, b, acc, i, k in writers:
        c.card(X0 + i * cw + 12, y, k * cw - 24, t, b, accent=acc, size=S, h=wh)
    sy = y + wh + 86
    gloss = {
        "id": "`FL-` and four digits", "entered": "the date entered", "source": "the file that states it, or "
                                                            "`session` "
        "and a date", "source_id": "the source's identifier, or its line", "kind": "one of six",
        "severity": "the source's own grade", "statement": "the source's words", "against": "the place in the tree",
        "state": "one of five", "checked_at": "the commit graded at", "evidence": "the file and line opened there",
        "carrier": "where the corpus carries it, or `none`", "proposed": "anyone's proposal, and whose",
        "disposition": "empty, or one of three", "disposed": "date and source of the decision",
        "ref": "the commit or Batch; the reason; the debt's name", "same_as": "the earlier row that is the same item",
        "note": "anything else",
    }
    accent_of = {}
    for i0, k, _, acc in spans:
        for col in F.COLUMNS[i0:i0 + k]:
            accent_of[col] = acc
    accent_of["proposed"] = "grey"
    ch = max(c.card(0, 0, cw - 10, f"`{col}`", [gloss[col]], draw=False, size=12.5, tsize=14.5, bullets=False, pad=10)
             for col in F.COLUMNS)
    for i, col in enumerate(F.COLUMNS):
        c.card(X0 + i * cw + 5, sy, cw - 10, f"`{col}`", [gloss[col]], accent=accent_of[col], size=12.5, tsize=14.5,
               bullets=False, pad=10, h=ch, anchor=f"col-{col}")
    for i0, k, lab, acc in spans[:3]:
        c.region(X0 + i0 * cw - 1, sy - 30, k * cw + 2, ch + 44, f"{lab}: {k} columns", acc, dash=None)
    # the writers' arrows
    c.arrow([(X0 + 4 * cw, y + wh), (X0 + 4 * cw, sy - 34)], "blue", sw=2.4, label="writes once", lw=140)
    c.arrow([(X0 + 10 * cw, y + wh), (X0 + 10 * cw, sy - 34)], "teal", sw=2.4, label="regrades, at a named commit",
            lw=220)
    c.arrow([(X0 + 14.5 * cw, y + wh), (X0 + 14.5 * cw, sy - 34)], "brown", sw=2.6,
            label="decides: applied, declined or carried", lw=300)
    by = sy + ch + 14 + 76
    below = [
        ("What the ledger is, and is not (§1; §10)", [
            "**One file, living** (F-1, F-2): it changes between cuts, and no freeze rule matches its path. "
            "Tab-separated, one row for each finding, no quoting.",
            "**Not a record** (F-3): \"It decides nothing about the design, it has no History, and a row in it does "
            "not change what any record says.\" A finding against a record is applied by that record's own typed "
            "History row, and the ledger row then cites it (D-6).",
        ], "amber", 0, 8),
        ("State is graded, and ages (§5)", [
            "**S-4**: \"Nothing obliges anyone to regrade a row.\" A row whose `checked_at` is behind the latest "
            f"checkpoint's commit is counted as stale: {STALE} of {n} in G13's count, against G12 (below).",
        ], "teal", 8, 4),
        ("Anyone, freely (§4)", [
            "**`proposed`**: \"Anyone's proposal for a disposition, and whose it is\". "
            f"{PROPOSED} rows have one at the pin; {PROPOSED_UNDECIDED} of them have no disposition.",
            "**`same_as`, `note`**: a row that is the same item as an earlier one names it, and \"the disposition is "
            "written on it alone\" (I-4). A correction to a Found column goes in `note`.",
        ], "grey", 12, 6),
    ]
    bh = max(c.card(0, 0, k * cw - 24, t, b, draw=False, size=S) for t, b, _, _, k in below)
    for t, b, acc, i, k in below:
        c.card(X0 + i * cw + 12, by, k * cw - 24, t, b, accent=acc, size=S, h=bh)
    c.arrow([(X0 + 12.5 * cw, by), (X0 + 12.5 * cw, sy + ch + 4)], "grey", sw=2.2, label="proposes", lw=110)
    c.arrow([(X0 + 17 * cw, by), (X0 + 17 * cw, sy + ch + 4)], "grey", sw=2.2, label="links and notes", lw=140)
    y = by + bh + 30
    y += c.legend(X0, y, [
        ("box", "blue", "Found: what was found, in the source's words"),
        ("box", "teal", "State: a grading at a commit"),
        ("box", "brown", "Disposition: the custodian's decision"),
        ("box", "grey", "anyone's: a proposal, a link, a note"),
        ("box", "amber", "pending, or decided before the rule was in force"),
        ("box", "red", "refused, owed, or not built"),
    ]) + 26
    part_of = [("Found", "blue", "Whoever enters the row", "Never, once merged. A correction goes in `note`"),
               ("State", "teal", "Whoever checks the row against the tree", "At every check"),
               ("Disposition", "brown", "`proposed`: anyone. The other three: the custodian (§6)",
                "Only by the custodian"),
               ("", "grey", "Anyone", "Freely")]
    trows = []
    for (i0, k, lab, _), (_, acc, who, changes) in zip(spans, part_of):
        trows.append({"group": (f"{lab} · {k} columns · written by: {who} · changes: {changes}" if lab else
                                f"Outside the three parts · {k} columns · written by: {who} · changes: {changes}"),
                      "accent": acc})
        for col in F.COLUMNS[i0:i0 + k]:
            who_col = ("anyone" if col in ("proposed", "same_as", "note") else
                       "the custodian" if col in F.DISPOSITION else who.lower())
            trows.append([f"`{col}`", D["holds"][col], who_col])
    y += c.table(X0, y, [("Column", 220, {"bold": True}),
                         ("What it holds (`findings/README.md`, \"The columns\", read at build)", WW - 220 - 560),
                         ("Written by (§4)", 560)], trows, size=S, accent="grey") + 60

    # ================================================================== band 2: the rows
    y = F.band(c, X0, y, f"The {n} rows at the pin: by source, by disposition, by state, by severity and by kind "
               f"(`findings/ledger.tsv`, `{DIGEST}`; §7's counts, recomputed)", status=BUILT)
    lw_ = 1560
    gx = X0 + lw_ + 60
    gw = WW - lw_ - 60
    c.text(X0, y + 16, "**By source**: the seed of the self review of 2026.11.11, and the rows entered after it "
           "(`findings/README.md`, \"The seed\" and \"Rows after the seed\")", 15, "ink")

    def now(rs):
        t = F.dispositions(rs, eff)
        return f"{t['applied']} · {t['declined']} · {t['carried']} · {t[F.NONE]}"

    src = [{"group": f"The seed · {F.fl(SEED[0][0])} to {F.fl(SEED[-1][1])} · {SEED[-1][1]} rows · entered "
                     f"2026.11.29",
            "accent": "blue"}]
    extra = {
        0: f" ({PART1_SOURCES} sources: " + ", ".join(f"{v} under `{k}/`" for k, v in D["part1_dirs"].items()) + ")",
        1: f" ({READER_FILES} readers' files under the annex's `findings/`)",
        2: " (`derived/topak-open-findings-register-2026.11.11.md`; Z-7, the drafter's choice)",
    }
    for i, (a, b, what) in enumerate(SEED):
        rs = F.span(rows, a, b)
        src.append([f"{F.fl(a)} to {F.fl(b)}", what + extra[i], str(len(rs)), now(rs)])
    later = F.span(rows, LATER[0][0], LATER[-1][1])
    src.append({"group": f"After the seed · {F.fl(LATER[0][0])} to {F.fl(LATER[-1][1])} · {len(later)} rows · "
                         f"entered "
                         "2026.11.29", "accent": "teal"})
    for a, b, s, what in LATER:
        rs = F.span(rows, a, b)
        src.append([f"{F.fl(a)} to {F.fl(b)}", f"`{s}`: {what}", str(len(rs)), now(rs)])
    hand = F.span(rows, *BY_HAND[:2])
    src.append({"group": f"Entered by hand · {F.fl(BY_HAND[0])} to {F.fl(BY_HAND[1])} · {len(hand)} rows · entered "
                         "2026.12.01", "accent": "brown"})
    src.append([f"{F.fl(BY_HAND[0])} to {F.fl(BY_HAND[1])}", "Four points from the two readings of the AI-control "
                "literature by an outside model: `" + BY_HAND[2][0] + "` and its `-agentic-` companion. \"The "
                                                            "rest of "
                "the two readings is not entered.\"", str(len(hand)), now(hand)])
    batch = F.span(rows, *BATCH[:2])
    src.append({"group": f"From one more later document · {F.fl(BATCH[0])} to {F.fl(BATCH[1])} · "
                         f"{len(batch)} rows · entered 2026.12.02", "accent": "teal"})
    src.append([f"{F.fl(BATCH[0])} to {F.fl(BATCH[1])}", f"`{BATCH[2]}`: {BATCH[3]} to {BATCH[4]}, \"what drawing "
                "and amending twenty-five diagrams that day found in the records, the modules and the ledger\"",
                str(len(batch)), now(batch)])
    one = F.span(rows, IN_SESSION[0], IN_SESSION[0])
    src.append({"group": f"Found in session · {F.fl(IN_SESSION[0])} · {len(one)} row · entered 2026.12.06",
                "accent": "brown"})
    src.append([F.fl(IN_SESSION[0]), f"`{IN_SESSION[1]}`, no document: \"a bundle entrypoint of the form `allow if "
                "not refused` fails open when its rules package is absent\"", str(len(one)), now(one)])
    s8 = F.span(rows, *SESSION_1208[:2])
    src.append({"group": f"Found in session · {F.fl(SESSION_1208[0])} to {F.fl(SESSION_1208[1])} · {len(s8)} rows · "
                         "entered 2026.12.08", "accent": "brown"})
    src.append([f"{F.fl(SESSION_1208[0])} to {F.fl(SESSION_1208[1])}", f"`{SESSION_1208[2]}`, no document: \"what "
                "building and measuring the scripted cell Observer of ADR-0039 §8 found in the reference, its read path "
                "and its transports\"", str(len(s8)), now(s8)])
    s9 = F.span(rows, *SESSION_1209[:2])
    src.append({"group": f"Found in session · {F.fl(SESSION_1209[0])} to {F.fl(SESSION_1209[1])} · {len(s9)} rows · "
                         "entered 2026.12.09", "accent": "brown"})
    src.append([f"{F.fl(SESSION_1209[0])} to {F.fl(SESSION_1209[1])}", f"`{SESSION_1209[2]}`, no document: \"what "
                "building the Reader's facts of ADR-0037 §9 and running the Reader rehearsal at rung 1 found in the "
                "reference, its models, the occupant's run and an earlier plan\"", str(len(s9)), now(s9)])
    b11 = F.span(rows, *BATCH_1211[:2])
    src.append({"group": f"From one more later document · {F.fl(BATCH_1211[0])} to {F.fl(BATCH_1211[1])} · "
                         f"{len(b11)} rows · entered 2026.12.11", "accent": "teal"})
    src.append([f"{F.fl(BATCH_1211[0])} to {F.fl(BATCH_1211[1])}", f"`{BATCH_1211[2]}`: {BATCH_1211[3]} to "
                f"{BATCH_1211[4]}, \"what reading the reference against the ten rules of Holzmann's \"Power of "
                "Ten\" found in its lints, a discarded proposal, the panics inside `apply` and the trace writer\"",
                str(len(b11)), now(b11)])
    b11b = F.span(rows, *BATCH_1211B[:2])
    src.append({"group": f"From one more later document · {F.fl(BATCH_1211B[0])} to {F.fl(BATCH_1211B[1])} · "
                         f"{len(b11b)} rows · entered 2026.12.11", "accent": "teal"})
    src.append([f"{F.fl(BATCH_1211B[0])} to {F.fl(BATCH_1211B[1])}", f"`{BATCH_1211B[2]}`: {BATCH_1211B[3]} to "
                f"{BATCH_1211B[4]}, \"what building and running the compose cluster on 2026.11.26 left as leads\"",
                str(len(b11b)), now(b11b)])
    b13, b13b = F.span(rows, *BATCH_1213[:2]), F.span(rows, *BATCH_1213B[:2])
    src.append({"group": f"From one more later document · {F.fl(BATCH_1213[0])} to {F.fl(BATCH_1213[1])} · "
                         f"{len(b13)} rows · entered 2026.12.13", "accent": "teal"})
    src.append([f"{F.fl(BATCH_1213[0])} to {F.fl(BATCH_1213[1])}", f"`{BATCH_1213[2]}`: {BATCH_1213[3]} and "
                f"{BATCH_1213[4]}, \"that the alignment-practice reading of the same date omits the closest outside "
                "work on enforcement, and that nothing restricts the built-ins a bundle may call\"",
                str(len(b13)), now(b13)])
    src.append({"group": f"From one more later document · {F.fl(BATCH_1213B[0])} · "
                         f"{len(b13b)} row · entered 2026.12.13", "accent": "teal"})
    src.append([F.fl(BATCH_1213B[0]), f"`{BATCH_1213B[2]}`: {BATCH_1213B[3]}, \"that the obligations sketch of the "
                "same date puts a fold in the mechanism and does not weigh the two places the corpus speaks to "
                "that\"", str(len(b13b)), now(b13b)])
    s15 = F.span(rows, SESSION_1215[0], SESSION_1215[0])
    src.append({"group": f"Found in session · {F.fl(SESSION_1215[0])} · {len(s15)} row · entered 2026.12.15",
                "accent": "brown"})
    src.append([F.fl(SESSION_1215[0]), f"`{SESSION_1215[1]}`, no document: \"the pinned prover has a third unsound case, "
                "a `CASE` with two true guards, which no record in force names\"", str(len(s15)), now(s15)])
    said = {
        110: ["L-1 to L-3 of its four leads; L-4 is in `findings/not-entered.tsv`",
              "L-3 and L-4 of its four leads; L-1 and L-2 are in `findings/not-entered.tsv`"],
        178: ["MD-1 to MD-9 and the seven items of its §6: the OpenAI and Medicare scenario entry read \"against the norm "
              "records, the ranking of norms and observability\""],
        179: ["WV-1 to WV-6, \"what reading the records, the command-chain overlay and the norm hierarchy for the world "
              "outside the deployment found that no record says\""],
        180: ["its 8 suggested entries, \"what one article on coordination among people and among agents would have the "
              "corpus state, measure or weigh\""],
    }
    for e in F.ENTRIES_1216:
        a, b = e["rows"]
        docs = "two later documents" if len(e["spans"]) == 2 else "one more later document"
        src.append({"group": f"From {docs} · {F.fl(a)} to {F.fl(b)} · {b - a + 1} rows · entered {e['entered']}, "
                             f"merged with #{e['pr']} on 2026.12.16", "accent": "teal"})
        for s, what in zip(e["spans"], said[e["pr"]]):
            rs = F.span(rows, *s[:2])
            src.append([f"{F.fl(s[0])} to {F.fl(s[1])}", f"`{s[2]}`: {what}", str(len(rs)), now(rs)])
    src.append(["**All rows**", f"**{F.fl(1)} to {F.fl(n)}**", f"**{n}**", f"**{now(rows)}**"])
    st = c.table(X0, y + 32, [("Rows", 210, {"bold": True}), ("Source, and what", lw_ - 210 - 90 - 250),
                              ("Rows", 90), ("Now: applied · declined · carried · none", 250)], src, size=S,
                 accent="grey", anchor="by-source")
    left_bot = y + 32 + st + 14
    for para in [
        f"**The seed** is built by `tools/findings-seed.py` from the register and three tables of its annex at fixed "
        f"digests. Every seeded row was graded at `{SEED_PIN}`, the review's pin, and had no disposition when it was "
        "seeded. Part II of the register, one row for each derived document, is not seeded: the custodian answered "
        "\"drop them\" ⟨Q4⟩.",
        "**After the seed**: from the derived documents dated after 2026.11.11 that are on `main`, a row for each "
        "finding a document gives its own identifier, and for each item of a section it titles \"Suggested entries, "
        "none made\" (Z-6, the drafter's choice). Each is graded as its source states it, by no second reader.",
        "**Entered by hand**: \"at the custodian's instruction, and chosen by the assistant\". The readings give "
        "their points no identifiers, so `source_id` is the line and `tools/findings-rows.py --check` does not "
        "rebuild these rows.",
        f"**From one more later document**: {BATCH[3]} to {BATCH[4]}, each an identified finding. "
        "\"`tools/findings-rows.py --rows` built them from the document, and each is graded as its source states it, "
        f"at the commit that added the document, and by no second reader\": `{BATCH_AT}`. Every one is kind "
        f"`{BATCH_CELLS[0]}`, `{BATCH_CELLS[1]}`, `{BATCH_CELLS[2]}`, with carrier `{BATCH_CELLS[3]}`, no proposal "
        "and no disposition. \"The document says of each item whether the assistant checked it.\" "
        f"{F.fl(BATCH_1211[0])} to {F.fl(BATCH_1211[1])} likewise, {BATCH_1211[3]} to {BATCH_1211[4]} of a second "
        f"such document, built the same way and graded at `{BATCH_1211_AT}`, the commit that added it: every one "
        f"`{BATCH_1211_CELLS[0]}`, `{BATCH_1211_CELLS[1]}`, `{BATCH_1211_CELLS[2]}`, with carrier "
        f"`{BATCH_1211_CELLS[3]}`, no proposal and no disposition. \"The assistant entered them with the document, "
        "unasked; the custodian kept them the same day.\" "
        f"{F.fl(BATCH_1211B[0])} to {F.fl(BATCH_1211B[1])}, {BATCH_1211B[3]} to {BATCH_1211B[4]} of a third, are "
        f"built the same way and stand the same, graded \"at the last commit that changed the document\", "
        f"`{BATCH_1211B_AT}`, one after `{BATCH_1211B_ADDED}`, which added it. \"The document was written before "
        "`tools/findings-rows.py --check` existed\", and the rows \"were entered then, at the custodian's "
        "instruction\". \"The `note` of three says what the assistant saw at entry\"; \"None is regraded.\" "
        f"{F.fl(BATCH_1213[0])} and {F.fl(BATCH_1213[1])}, {BATCH_1213[3]} and {BATCH_1213[4]} of a fourth, and "
        f"{F.fl(BATCH_1213B[0])}, {BATCH_1213B[3]} of a fifth, were entered on 2026.12.13, built the same way and "
        f"standing the same, each graded at the commit that added its document, `{BATCH_1213_AT}` and "
        f"`{BATCH_1213B_AT}`. The README says of each entry that the assistant made it \"with the document, unasked\".",
        "**From the pull requests of 2026.12.16**: FL-1013 to FL-1047, 35 rows of five documents, every one `open` with "
        "carrier `none`, no proposal and no disposition. FL-1013 to FL-1017 are leads of two documents of 2026.11.27, "
        "entered on 2026.12.09 \"to meet the coverage check after the two documents were written, and not at the "
        "custodian's instruction\"; two are kind `question`. They are graded at the last commit that had changed each "
        "document. FL-1018 to FL-1033 were entered \"with the document, at the custodian's direction\", and FL-1034 to "
        "FL-1047 with their documents. FL-1018 to FL-1039 are graded at the commit their document was read against, "
        "`4effcc3` or `56c8ce2`, and FL-1040 to FL-1047 at the one that added theirs. Before the merges all four "
        "pull requests began at FL-1013; three were renumbered.",
        f"**Found in session**: {F.fl(IN_SESSION[0])}, \"a finding made in session, with no document\", so `source` is "
        f"`{IN_SESSION[1]}` and `source_id` its line (README, \"What gets a row\"). Kind `{IN_SESSION_CELLS[0]}`, "
        f"`{IN_SESSION_CELLS[1]}`, `{IN_SESSION_CELLS[2]}` at `{IN_SESSION_AT}`, with carrier `{IN_SESSION_CELLS[3]}`, "
        "a proposal by the assistant and no disposition. "
        f"{F.fl(SESSION_1208[0])} to {F.fl(SESSION_1208[1])} likewise, eight rows of `{SESSION_1208[2]}`, all "
        f"`ungraded` at `{SESSION_1208_AT}` and with no disposition: four carried by GAPS I50, four with carrier "
        f"`none`, and a proposal on {' and '.join(SESSION_1208_PROPOSED)}. "
        f"{F.fl(SESSION_1209[0])} to {F.fl(SESSION_1209[1])} likewise, six rows of `{SESSION_1209[2]}`, all "
        f"`ungraded` at `{SESSION_1209_AT}`, with no proposal and no disposition: one carried by GAPS I51, one by the "
        "Reader rehearsal plan's §1, four with carrier `none`. "
        f"{F.fl(SESSION_1215[0])} likewise, one row of `{SESSION_1215[1]}`, `{SESSION_1215_CELLS[1]}` and "
        f"`{SESSION_1215_CELLS[2]}` at `{SESSION_1215_AT}`, the commit before the amendment that would record it: its "
        "carrier is ADR-0046 A4 and ADR-0045 A7, [[amber|both pending]], with a proposal by the assistant and no "
        "disposition. The README says the assistant entered it \"at the custodian's direction\".",
        "**Not entered** (README): a finding a document states only in prose, with no identifier; and anything from "
        "the six later documents that have neither an identified finding nor a suggested-entries section. The last "
        "column counts a row with a `same_as` under the row it names, as the lint's `--counts` does.",
    ]:
        left_bot += c.para(X0, left_bot, lw_, para, 13.5, "muted") + 4

    gy = y
    bars = [
        ("By disposition, as the cells are written", _parts(BY_DISP, F.DISP_ACCENT),
         "**A carried row is still owed** (D-4), and every cut counts it. Only applied and declined take a finding "
         f"off what is owed: {BY_DISP['applied'] + BY_DISP['declined']} of {n}. The lint's `--counts` puts the "
         f"{len(SAME_AS)} rows with a `same_as` under the row they name: applied {BY_DISP_COUNTED['applied']} · "
         f"declined {BY_DISP_COUNTED['declined']} · carried {BY_DISP_COUNTED['carried']} · not dispositioned "
         f"{BY_DISP_COUNTED[F.NONE]}."),
        ("By state, each graded at the commit in `checked_at`", _parts(BY_STATE, F.STATE_ACCENT),
         "**A state is a grading, not a decision.** `appears addressed` is drawn teal and `applied` green because "
         "they are different things: L-4 lets `applied` be written only on a row graded appears addressed or "
         f"superseded, and at the pin {STATE_X_DISP['appears addressed'][3]} row graded appears addressed has no "
         f"disposition: {F.fl(SESSION_1208[0] + 5)}, \"fixed in the same session\" (README)."),
        ("By severity, the source's own grade", _parts(BY_SEVERITY, F.SEV_ACCENT),
         "**The ledger does not regrade a severity** (§4). Only the verified findings of the self review and SF-1 to "
         "SF-26 and MD-1 to MD-9 carry one; a suggested entry, all of Part I and "
         f"{BATCH[3]} to {BATCH[4]}, {F.fl(IN_SESSION[0])}, {F.fl(SESSION_1208[0])} to {F.fl(SESSION_1208[1])}, "
         f"{F.fl(SESSION_1209[0])} to {F.fl(SESSION_1209[1])}, {BATCH_1211[3]} to {BATCH_1211[4]}, "
         f"{F.fl(BATCH_1211B[0])} to {F.fl(BATCH_1211B[1])}, {F.fl(BATCH_1213[0])} to {F.fl(BATCH_1213B[1])}, "
         f"{F.fl(SESSION_1215[0])} to {F.fl(F.ENTRIES_1216[0]['rows'][1])} and WV-1 to WV-6 are `ungraded`."),
        ("By kind, the register's six (F-4)", _parts(BY_KIND, F.KIND_ACCENT), None),
    ]
    for title, parts, note in bars:
        c.text(gx, gy + 16, title, 15, "ink", bold=True)
        gy += 28
        gy += F.bar(c, gx, gy, gw, parts, h=38) + 10
        gy += F.key(c, gx, gy, parts, "rows", maxw=gw) + 6
        if note:
            gy += c.para(gx, gy, gw, note, 13.5, "muted")
        gy += 20
    y = max(left_bot, gy) + 24
    mw = (WW - 60) / 2
    m1 = _matrix(c, X0, y, mw, "Severity against disposition (the diagram's cross-count; a `same_as` row under "
                               "the row "
                 "it names)", "Severity", SEV_X_DISP, F.SEV_ACCENT, n)
    m2 = _matrix(c, X0 + mw + 60, y, mw, "State against disposition (the diagram's cross-count)", "State",
                 STATE_X_DISP, F.STATE_ACCENT, n)
    y += max(m1, m2) + 60

    # ================================================================== band 3: dispositions and the lint
    y = F.band(c, X0, y, "A disposition: the custodian's, in ADR-0029 A2.1's three ways, and what the lint "
                         "holds each "
               "to (§6 D-1 to D-8; §8; `findings/README.md`)", status="accepted")
    y += F.row_cards(c, X0, y, WW, 26, [
        (f"`applied` · {BY_DISP['applied']} rows", [
            "**\"a change answers the finding\"** (D-2).",
            "**Held to** (L-4, L-6): the state is appears addressed or superseded; `ref` names a commit of the "
            "repository, or a Batch (`Batch 41, ADR-0015 E2`); where it names a commit, the row's `checked_at` has "
            "to contain it, \"so the state was graded after the change and not before\".",
            "**Not checked**: \"that the change `applied` cites does answer the finding\". L-6 checks that the "
            "commit "
            "exists and came before the grading, \"and nothing more\".",
        ], "green", {}),
        (f"`declined` · {BY_DISP['declined']} rows", [
            "**\"the finding is not acted on\"** (D-3). `ref` gives the reason in at least a sentence. \"This covers "
            "a finding that is wrong, one that has been overtaken, and one the custodian chooses not to answer.\"",
            "**Held to** (L-4): a `disposed` and a `ref`.",
            "**\"Declining a finding does not make the sentence it was against true\"** (D-6).",
        ], "grey", {}),
        (f"`carried` · {BY_DISP['carried']} rows · still owed", [
            "**\"the finding is named debt\"** (D-4). \"A carried row is still owed, and every cut counts it\".",
            "**Held to** (L-4, L-9): `carrier` is not `none`, and names at least one thing that can carry a debt in "
            "a form the lint can look up: `G12 item 121`, `G11 items 88, 90 and 92`, `ADR-0054 open obligations`, "
            "`ADR-0033 A18 (pending)`, `GAPS I47`. Each one named has to be there and open.",
            "**\"When a cut closes an item, the rows it carried need a new disposition in the same change.\"**",
        ], "red", {"tint": False}),
        (f"No disposition · {BY_DISP[F.NONE]} rows", [
            "**`disposition` is empty.** The row is undecided, whatever its state: "
            f"{STATE_X_DISP['open'][3]} are open, {STATE_X_DISP['partly addressed'][3]} partly addressed and "
            f"{STATE_X_DISP['cannot tell'][3]} cannot be told (counted the lint's way).",
            f"**{CARRIER_NONE} rows have carrier `none`**, {CARRIER_NONE_UNDECIDED} of them undecided: on a list, "
            "counted at every cut, and \"visibly without a disposition\" (Consequences).",
            f"**A row with a `same_as` has no disposition of its own** (L-5): {len(SAME_AS)} rows.",
        ], "violet", {"dash": "6 4"}),
        ("A changed disposition keeps the old one (D-5; L-7)", [
            "**\"A disposition is changed only by the custodian, and `note` keeps what it was.\"** `note` gains "
            "`was declined: <its old ref>`, or whichever it was.",
            "**The custodian's, and the drafter's own** (D-1, D-7): \"Until a reader who is not the author has read "
            "the finding, an applied or declined row is author-dispositioned\". \"Dispositioning every row does not "
            "complete the review A2.1 asks for, and does not move the A2.5 line.\"",
        ], "brown", {}),
    ], size=S) + 24
    lint_w = 2360
    c.text(X0, y + 16,
           "**The lint, `tools/findings-lint.py`** (`" + CITES["tools/findings-lint.py"] + "`, the digest "
           "§11 cites): strict in `checks` from its first run, not ratcheted (§8, drafter's choice)", 15, "ink")
    lt = c.table(X0, y + 32, [("Rule", 80, {"bold": True}), ("What it refuses a ledger for not holding", 1560),
                              ("Compared with", lint_w - 80 - 1560)], [
        ["L-1", "No row is removed, no identifier changes, and no Found column of a row already on the base changes",
         "the base commit; with no base, it compares nothing and says so"],
        ["L-2", "Identifiers are unique and in order (as built: `FL-0001` onward with no gap). `kind`, `severity`, "
                "`state` and `disposition` take only the values §2 to §6 name", "the ledger alone"],
        ["L-3", "`source` is a path in the tree or a session date, and `checked_at` is a commit of the repository",
         "the tree and its commits"],
        {"cells": ["L-4", "**A `disposition` has a `disposed` and a `ref`. `carried` has a `carrier` that is not "
                          "`none`. `applied` has a `state` of appears addressed or superseded**", "the row"],
         "accent": "brown"},
        ["L-5", "`same_as` names a row that exists (as built: an earlier one) and has no `same_as` of its own, and a "
                "row with a `same_as` has no `disposition`", "the ledger alone"],
        {"cells": ["L-6 ⟨R8⟩", "**An `applied` row's `ref` names a commit of the repository or a Batch, and the "
                               "commit in `checked_at` contains each commit `ref` names** (D-2's \"at a `checked_at` "
                               "that contains the change\")", "the repository's commits"], "accent": "brown"},
        {"cells": ["L-7 ⟨R8⟩", "**A disposition that changed, or was taken back, leaves `was` and the old "
                               "disposition "
                               "in `note`** (D-5)", "the base commit"], "accent": "brown"},
        ["L-8 ⟨R8⟩", "No two rows have the same `source` and `source_id`, so a finding is not entered twice",
         "the ledger alone"],
        {"cells": ["L-9 ⟨R8⟩", "**A `carried` row's carrier names at least one open-list item, record or row of "
                               "`mechanism/GAPS-AND-ASSUMPTIONS.md`, and each one it names is there and open**: the "
                               "item is in a checkpoint's open list and the latest cut to state it does not close or "
                               "discharge it; the record's file exists, and an amendment named as pending is still "
                               "Pending in its History; the gaps row exists",
                   "the checkpoints' open lists (to G13), `decisions/`, the gaps register"], "accent": "brown"},
        ["form", "The header is §4's eighteen columns, every row has eighteen cells, and no Found or State cell is "
                 "empty (as built; a reading of §8 and not its words)", "the ledger alone"],
    ], size=S, accent="grey")
    side = F.stack(c, X0 + lint_w + 40, y, WW - lint_w - 40, [
        ("Not checked, and the custodian's to read at review (§8)", [
            "**That every finding in a new frozen file has a row** (W-1). The rows check covers what Z-6's "
            "rule takes "
            "from a later derived document. \"A finding stated only in prose has no form to read, and a frozen file "
            "outside `derived/` is not read\".",
            "**\"that a disposition is the custodian's (D-1). The lint reads form\".**",
            "**\"that a state is right, or that the change `applied` cites does answer the finding.\"**",
            "⟨R10⟩ **\"that a disposition written from 2026.12.14 names a pass.\"** \"Neither the lint nor the check "
            "of PL-3 refuses a disposition written by hand that names none\".",
        ], "red", {"tint": False, "dash": "6 4"}),
        ("Two more checks in the same step of `checks` (§8 ⟨R8⟩ ⟨K2⟩)", [
            f"**`tools/findings-seed.py --check`** (`{CITES['tools/findings-seed.py']}`) rebuilds the seed and "
            f"compares the Found columns of the ledger's first {SEED[-1][1]} rows.",
            f"**`tools/findings-rows.py --check`** (`{CITES['tools/findings-rows.py']}`) requires a row, by `source` "
            "and `source_id`, for each item Z-6's rule takes from a derived document dated after 2026.11.11, or a "
            "line in `findings/not-entered.tsv` giving the reason there is none.",
            "**The lint's `--selftest`** breaks a ledger of six rows thirty ways and shows each one refused.",
            "⟨R10⟩ **A third runs there too: the check of ADR-0079 §6 PL-3**, `tools/findings-present.py check`, "
            "which holds every row that names a pass to that pass's sheet; \"no rule is added to the lint\" "
            "(drafter's choice), and D-1 now says \"A disposition is written at a pass\" (" + linked(h14, "H14") + ").",
        ], "teal", {}),
        ("Four gaps the mechanisms do not close (Open obligations ⟨R8⟩)", [
            "The lint does not bind a merge while the required-checks ruleset is disabled; it still is (G13 item 114).",
            "Nothing compares the counts a checkpoint states with the ledger at its commit, and the cut procedure "
            "does not know the ledger. G13's counts are the ledger's: this diagram compares them when it is built, and no "
            "check of the ledger's own does.",
            "No column records that a reader who is not the author has read a row, so D-7's \"author-dispositioned\" "
            "has nowhere to be lifted.",
            "A Batch that applies a finding does not set its row.",
        ], "red", {"tint": False}),
    ], gap=16, size=S)
    y = max(y + 32 + lt, side) + 60

    # ================================================================== band 4: C-3
    y = F.band(c, X0, y, f"The {len(SERIOUS_OWED)} High and Medium-High rows that are neither applied nor declined "
               "(§7 C-3: a checkpoint lists them by identifier)", status=("Every one still owed", "red", None))
    y += c.para(X0, y, WW, f"**All {BY_SEVERITY['High']} High and all {BY_SEVERITY['Medium-High']} Medium-High rows "
                f"of the ledger are on this list**: none has been applied or declined. {SERIOUS_CARRIED} are "
                f"carried, "
                "by the custodian's instruction in session of 2026.11.29, \"accept all carried\", on G12 item 122, which G13 "
                "keeps open as their named carrier "
                f"(ADR-0079 Context: \"One instruction covered eleven rows graded High or Medium-High\"); "
                f"{len(SERIOUS_OWED) - SERIOUS_CARRIED} have no disposition. A carried row is still owed. Each "
                "statement is the ledger's cell, which is the source's words, read at build. **G13 §7 lists the same "
                f"{len(SERIOUS_OWED)} identifiers.** Every one of these rows is graded behind G12's commit but the last "
                f"two, {' and '.join(SERIOUS_NOT_BEHIND)}, entered on 2026.12.16.", 14.5, "muted") + 14
    by_id = {r["id"]: r for r in rows}
    srows = []
    for i in SERIOUS_OWED:
        r = by_id[i]
        dsp = eff[i]
        srows.append({"cells": [i, r["severity"], f"`{r['source_id']}`", f"`{r['source']}`", r["statement"],
                                f"{r['state']} at `{r['checked_at'][:7]}`",
                                "[[red|carried, still owed]]" if dsp == "carried" else "none",
                                r["carrier"]],
                      "accent": F.SEV_ACCENT[r["severity"]]})
    y += c.table(X0, y, [("Row", 100, {"bold": True}), ("Severity", 120), ("Its source's id", 120), ("Source", 660),
                         ("Statement, in the source's words", 1300), ("State", 190), ("Disposition", 190),
                         ("Carrier", WW - 2680)], srows, size=S, accent="red", anchor="serious") + 60

    # ================================================================== band 5: S-4, and the small files
    y = F.band(c, X0, y, f"Stale rows (§5 S-4): {STALE} of {n} are graded behind G12's commit, the count G13 states, and all "
               f"{n} behind G13's; and the small things the ledger holds beside its rows", status=BUILT)
    tw_ = 1700
    c.text(X0, y + 16, f"**Rows by the commit they are graded at**, against G12 (`{PREV[2]}`, {PREV[1]}). No row is graded at "
           f"a commit that contains G13 (`{cut_commit}`, {cut_date})", 15, "ink")
    grows = []
    for commit, k in D["graded"]:
        b = GRADED[commit[:7]][1]
        s_ = D["seed_at"][commit]
        what = ("the review's pin: every seeded row not regraded since" if commit[:7] == SEED_PIN else
                "seeded rows, regraded" if s_ == k else
                "rows after the seed, graded at the commit their source was read against" if commit[:7] in READ_AGAINST else
                "rows after the seed, graded at the last commit that changed their source, or regraded")
        grows.append({"cells": [f"`{commit[:7]}`", D["dates"][commit], str(k), str(s_), str(k - s_),
                                "[[red|behind G12]]" if b else "contains G12", what],
                      "accent": "red" if b else "teal"})
    grows.append(["**all**", "", f"**{n}**", f"**{SEED[-1][1]}**", f"**{n - SEED[-1][1]}**",
                  f"**{STALE} behind · {n - STALE} not**", ""])
    gt = c.table(X0, y + 32, [("Commit", 110, {"bold": True}), ("Its date", 110), ("Rows", 70), ("Seeded", 80),
                              ("Later", 70), ("Against G12", 220), ("What", tw_ - 660)], grows, size=S,
                 accent="grey", anchor="graded")
    rb = F.stack(c, X0 + tw_ + 40, y, WW - tw_ - 40, [
        ("What stale means, and does not (§5 S-2, S-4; §9 Z-4)", [
            "**\"Every state is graded at a commit, which `checked_at` names, with the file and line opened there in "
            "`evidence`.\"** The lint counts a row as stale when the cut's commit is not contained in the commit the "
            "row is graded at.",
            f"**The count depends on the cut.** G13 §7 states \"{STALE}, graded behind G12's commit\". Now that "
            f"`manifests/index.tsv` names G13, the lint's test gives {n}, every row: a row graded before a cut cannot contain "
            f"it. The {STALE} says which gradings are old; the {n} says that nothing has been regraded since the cut.",
            f"**The seed is stale on arrival** (Consequences): {GRADED[SEED_PIN][0]} rows are still graded at "
            f"`{SEED_PIN}`, the pin of the self review of 2026.11.11, \"and not since\" (G13 item 128). \"Until rows are regraded, the ledger is the "
            "register's grading in another file.\" What the corpus has answered since then is not reflected in them.",
            "**Stale is not wrong, and not owed**: \"Nothing obliges anyone to regrade a row.\" It is counted \"so "
            "that an old grading shows as old\". Regrading has no mechanism (ADR-0079, Open obligations).",
        ], "teal", {"tint": False}),
        (f"`findings/not-entered.tsv` (`{NOT_ENTERED_SHA}`): {NOT_ENTERED[0] + len(NOT_ENTERED_1216)} lines", [
            "**The items that are deliberately not rows, each with its reason** (README). An item of a later derived "
            "document needs a row or a line there; `tools/findings-rows.py --check` fails otherwise.",
            f"**Six are {NOT_ENTERED[2][0]} to {NOT_ENTERED[2][-1]} of `{NOT_ENTERED[1]}`**, each "
            f"with one reason: \"{NOT_ENTERED[3]}\".",
            f"**Three came with #110 on 2026.12.16**: L-4 of `{NOT_ENTERED_1216[0][0]}`, and L-1 and L-2 of "
            f"`{NOT_ENTERED_1216[1][0]}`, each \"a limit of the document, not a finding against the tree\".",
            f"**ADR-0078 cites the file at `{NOT_ENTERED_CITED}`**, when it held the six.",
        ], "grey", {"anchor": "not-entered"}),
        (f"`same_as`: {len(SAME_AS)} rows in three groups (§3 I-4; §9 Z-3)", [
            "**The later row names the earlier; the disposition is written on the earlier alone.** Set by the seed "
            "from the register's §5 item 9 alone: " + "; ".join(
                ", ".join(k for k, v in SAME_AS.items() if v == p) + f" name {p}"
                for p in sorted(set(SAME_AS.values()))) + ".",
            "**The readers' findings that met a known defect again are linked in `note` on both rows, and are not "
            "merged** (drafter's choice): \"A merge hides a finding behind another row's disposition, so it is left "
            "to a reader.\"",
        ], "grey", {}),
    ], gap=16, size=S)
    y = max(y + 32 + gt, rb) + 60

    # ================================================================== band 6: the record, clause by clause
    y = F.band(c, X0, y, "The record, clause by clause: what gets a row, identifiers, what a checkpoint "
                         "measures, and "
               "what the ledger is not (§1 to §3, §7, §10)", status="accepted",
               extra="R11 · in force since Batch 42")
    y += F.row_cards(c, X0, y, WW, 26, [
        ("§2 · What gets a row: a fact is stated in one place ⟨Q1⟩", [
            "**W-1. A finding stated in a frozen file gets a row**: a checkpoint, a derived document or directory, "
            "the narrative archive, a process log, a results or evidence file. \"The row is where the corpus "
            "says how "
            "that finding stands, because the file cannot.\"",
            "**W-2. A finding made with no document gets a row, and the row is its statement**: in a session, at the "
            "review of a pull request, by an outside reader.",
            "**W-3. What a living file states of itself is not copied**: a record's Open obligations and Pending "
            "line, the rows of `mechanism/GAPS-AND-ASSUMPTIONS.md`, the errata in `checkpoints/README.md`, what a "
            "ratcheted check prints. The custodian's answer: \"What is found.\" The ledger answers \"what has been "
            "found\", and alone does not answer \"what is owed\".",
            "**W-4. A finding against a living file is a finding.** **W-5.** A finding its own review dropped at "
            "verification gets no row.",
        ], "blue", {}),
        ("§1 F-4 · What a finding is · §3 · Identifiers ⟨Q2⟩", [
            "**F-4.** \"A **finding** is a statement, by a person, a model or a check, that something in the tree is "
            "wrong, missing, stale, unbounded or undecided, made against a named place in the tree.\" Not ADR-0007's "
            "Observer finding: a row \"enables and removes nothing\".",
            "**I-1.** `FL-` and four digits, in the order rows are entered. \"It is never reused and never changed, "
            "and a row is never removed.\" The custodian's answer: \"New ids\".",
            "**I-2.** The row keeps the identifier its source gave (`CR-41`, `K1-3`, `SF-4`) in `source_id`.",
            "**I-3. An identifier is final when its row is merged to `main`.** Two branches that each add rows take "
            "the same numbers, and the second to merge renumbers its own; so a frozen document does not cite the "
            "ledger identifiers of its own findings.",
            "**I-4.** When two rows are the same item, the later names the earlier in `same_as`.",
        ], "blue", {}),
        ("§7 · Every checkpoint measures the ledger and states its counts ⟨Q3⟩", [
            "**C-1.** The checkpoint's manifest measures the ledger; it is not added to `manifests/EXCLUDE`.",
            "**C-2.** The open list states the ledger's digest at the cut, and its counts: by state, by disposition, "
            "by severity, and the rows stale under S-4.",
            "**C-3.** It lists by identifier every High or Medium-High row neither applied nor declined.",
            "**C-4.** The open list no longer carries a review's findings as one item, as G12's item 121 does.",
            "**C-5.** The genesis debt ledger gains a line: ADR-0029 A5, [[blue|ratified and applied in Batch 42]].",
            f"**G13 is the first checkpoint cut under it** ({CUT[1]}). It measures the ledger at `{DIGEST}`, states the "
            "counts above, lists the rows of C-3, restates items 121 and 122, and carries A5's line. Each clause against "
            "what G13 carries, and where G13 says more than the ledger holds, is on " + linked(h13_sec, "H13") + ".",
        ], "blue", {"status": "accepted", "status_extra": "first done at G13"}),
        ("§10 · What the ledger is not", [
            "**N-1. Not an issue tracker** (drafter's choice): a file in the tree, so a manifest measures it, a "
            "checkpoint cites it by digest, and a disposition is a signed commit on `main`.",
            "**N-2. Not a way around private handling**: a safety finding under `SECURITY.md` has no row until the "
            "custodian discloses it.",
            "**N-3. Not a second register**: a later review enters its findings as rows.",
            "**N-4. Not a committed report**: counts and views are computed from the ledger. \"The only counts "
            "written down are a checkpoint's (C-2).\" The counts on this diagram are a view, recomputed at each "
            "build.",
            "**N-5. Not ADR-0070's improvement loop** ⟨K3⟩: no owner or boundary column, and a row is never called "
            "closed (S-3). ADR-0070 (Proposed) may adopt and extend this ledger.",
        ], "blue", {}),
    ], size=S) + 60

    # ================================================================== band 7: ratification, options, obligations
    y = F.band(c, X0, y, "Ratification condition item by item (§11), where the record's text is behind the ledger, "
               "the options, the obligations and the History", status="accepted",
               extra="six of seven conditions met, as the record marks them; two residuals carried")
    y += c.table(X0, y, [("", 50, {"bold": True}), ("Condition (§11)", 1050),
                         ("State, as the record marks it at R11 and at ratification", 1300),
                         ("The pin (the diagram's reading)", WW - 2400)], [
        {"cells": ["1", f"**The ledger exists and holds the seed** (§9): {SEED[-1][1]} rows, each with its state at "
                        f"`{SEED_PIN}` and no disposition",
                   MET + ": `findings/ledger.tsv`, built by `tools/findings-seed.py`, whose `--check` passes; on "
                   "`main` since `ee92b93`. The record cites the ledger at `30ba0f44906dc756`, 938 rows",
                   f"The ledger is `{DIGEST}`, {n} rows. The seed script is the digest the record cites. "
                   f"{GRADED[SEED_PIN][0]} of the {SEED[-1][1]} seeded rows are still graded at `{SEED_PIN}`; the "
                   "rest were regraded, and rows have dispositions (" + linked(h13, "H13") + ")"],
         "accent": "green"},
        {"cells": ["2", "**The lint exists, runs strict in `checks`, and is shown refusing each of L-1 to L-9** on a "
                        "change made to break it",
                   MET + " for the lint and its refusals, by the assistant's runs, and for a run in `checks` for L-1 "
                   "to L-5 (pull requests #113 and #114, and `main` at `ee92b93`). " + MET + " since R11 for L-6 to L-9 "
                   "and the two checks: the step passed in `checks` on `main` at `80d8fd3` (run 49356718451), \"by "
                   "the assistant's reading of the run through GitHub's API\"",
                   "The lint is the digest the record cites. The run is not in the tree, and the diagram does not "
                   "read it"], "accent": "green"},
        {"cells": ["3", "**Every derived document dated after 2026.11.11 that states findings has its rows** (Z-6)",
                   MET + " under Z-6's rule, to which R11 narrows the line ⟨K4⟩. What the rule leaves out is "
                   "[[amber|carried as a residual]] and " + NOTMET + ": a finding stated only in prose, and the "
                   "documents in open pull requests",
                   f"{len(later)} rows, {F.fl(LATER[0][0])} to {F.fl(LATER[-1][1])}; {len(hand)} entered by hand "
                   f"on 2026.12.01; {len(batch)} on 2026.12.02 from a document dated after the record's count, "
                   f"{BATCH[3]} to {BATCH[4]}; {len(b11)} on 2026.12.11 from another, {BATCH_1211[3]} to "
                   f"{BATCH_1211[4]}; and {len(b11b)} the same day from a third, {F.fl(BATCH_1211B[0])} to "
                   f"{F.fl(BATCH_1211B[1])}, with the pull request that carries it; and {len(b13) + len(b13b)} on "
                   f"2026.12.13 from two more, {F.fl(BATCH_1213[0])} to {F.fl(BATCH_1213B[1])}; and 35 from five more, FL-1013 to "
                   "FL-1047, with the four pull requests merged on 2026.12.16"], "accent": "green"},
        {"cells": ["4", "**The custodian has dispositioned at least one row each way** (D-2, D-3, D-4), \"so that "
                        "each form is exercised before the rule is in force\"",
                   MET + " since R10 (2026.12.14): \"87 rows applied, 25 declined and 168 carried\", by the lint's "
                   "counts on `main` at `80d8fd3`, \"and each way at a pass\". It was " + NOTMET + " to R9",
                   f"At the pin {BY_DISP['applied']} rows are "
                   f"applied, {BY_DISP['declined']} declined and {BY_DISP['carried']} carried. Until R10 the "
                   "record's text was behind the ledger here; the diagram reported it, and a row of the ledger "
                   f"states it (DF-22 of `{BATCH[2]}`), still open"], "accent": "green"},
        {"cells": ["5", "**The dependent entries of Annex A are drafted**, and the pin of ADR-0029 moved",
                   MET + " for item 1 (ADR-0029 A5) and for item 2 (ADR-0069 R5, revised again "
                   "to R8). \"A5 is ratified and applied with this record.\" ⟨B42⟩",
                   "ADR-0029's Pending line: A5 \"ratified 2026.12.14 (Batch 42) and applied inline\". ADR-0069 "
                   "stays Proposed"], "accent": "green"},
        {"cells": ["6", "**A reader who is not the drafter** (ADR-0029 A2)",
                   NOTMET + ". \"It stood so at ratification, and is named as a residual pending independent "
                   "review\" ⟨B42⟩",
                   "The B42 row: \"Not reviewed by a reader other than the drafter\" (ADR-0029 A2.5)"],
         "accent": "red"},
        {"cells": ["7", "**The custodian's reading of every drafter's choice and recommendation**",
                   "Q1 to Q4 are answered. " + MET + " at ratification ⟨B42⟩: \"the custodian adopted the drafter's "
                   "choices as written, R10's among them\": the ledger's place (F-1), the closed set of three "
                   "dispositions (§6), a strict lint (§8), no issue tracker (N-1); the lint's three readings, no "
                   "merging of the readers' links (Z-3), four rows for item 11 (Z-7), Z-6's rule; the forms of L-6 "
                   "to L-9 and the unbroken-series rule", "—"], "accent": "green"},
    ], size=S, accent="blue") + 24
    g = 30
    w3 = (WW - 2 * g) / 3
    b1 = F.stack(c, X0, y, w3, [
        ("Where the record's text is behind the ledger at the pin, or was until Batch 42 (the diagram's reading)", [
            "**The Status note said \"No row has a disposition.\"** [[green|Replaced at ratification]]: the note "
            "now says \"rows have been dispositioned each way (§11)\". At the pin "
            f"{BY_DISP['applied'] + BY_DISP['declined'] + BY_DISP['carried']} rows have one.",
            "**§11: the disposition condition was marked Not met** while each of the three forms had been written. "
            "[[green|Marked Met at R10]] (row 4 above).",
            f"**§11 cites the ledger at `30ba0f44906dc756`, 938 rows.** At the pin it is `{DIGEST}`, {n} rows: it "
            "is a living file, and the record names the ledger it was built with.",
            "**`findings/README.md` says \"only a disposition closes a row\"**; the record, since R9, \"does not "
            "call a row closed\", because a carried row is still owed (S-3).",
            "The diagram changed none of these. A diagram edits no record; they were reported as findings, and rows "
            f"of the ledger state them: {', '.join(BATCH_STATES)} of `{BATCH[2]}`, in the order above (DF-22 states "
            "the second and the third). **R10 and the ratification answer the first and the second in the record** "
            "(2026.12.14, Batch 42); the third and the fourth stand. Each row is still open, with no "
            "disposition: a revision sets no row.",
        ], "red", {"tint": False, "dash": "6 4"}),
        ("Annex A: two dependent entries; the first is ratified, the second is on a Proposed record", [
            "**1. ADR-0029, amendment (dependent), on §7** (C-5 ⟨Q3⟩): drafted as A5, [[blue|ratified in Batch 42 "
            "and applied]], with no confirmation criterion, by the custodian's decision. A5 had said C3 would attach "
            "if A2.1 is read as naming each debt in the checkpoint itself.",
            "**2. ADR-0069, R-revision (dependent on ADR-0078, Proposed)**, as its rows were named: drafted as R5 and "
            "revised as R6, R7 and R8. ADR-0069 is itself Proposed, and still calls ADR-0078 Proposed (G13 item 113).",
        ], "amber", {}),
    ], gap=16, size=S)
    b2 = F.stack(c, X0 + w3 + g, y, w3, [
        ("Open obligations", [
            "**Four gaps the mechanisms do not close** (band above).",
            "**Regrading the seed** at the commit of the latest checkpoint. Nothing here obliges it (S-4), and it was not done "
            "for G13.",
            "**One report over every carrier**: the ledger, each record's Open obligations and Pending line, the "
            "gaps register and the ratchets. Not decided.",
            "**The ledger after bootstrap**: who dispositions after epoch 0 is not decided.",
            "**ADR-0070's F1 to F9** (G12 item 115) stay on ADR-0070 until it adopts this ledger ⟨K3⟩.",
            "**Living records that state findings against other records** have no rows: ADR-0075 Annex A's 13, the "
            "numbered findings of ADR-0054, ADR-0055, ADR-0057, ADR-0058 and ADR-0068, and ADR-0004's correction of "
            "two frozen checkpoints. Not decided.",
            "**ADR-0057, ADR-0071 and ADR-0074** were not re-read.",
            "**What remains of Z-6**, a residual (G13 §1.2): the findings those documents state only in prose; the practice assessment's "
            "seven items; the documents in open pull requests.",
            "**Pointers on ratification**: `checkpoints/README.md`, `derived/README.md`, the contributing guide, "
            "G12 item 121's successor in the next cut, and the `ratifying-records` skill. **G13 item 121 is the successor**, and "
            "`checkpoints/README.md` says that G13 measures the ledger. The contributing guide and the skill do not name the "
            "ledger at the pin (read at build).",
        ], "red", {"tint": False, "status": "open"}),
    ], gap=16, size=S)
    b3 = F.stack(c, X0 + 2 * (w3 + g), y, w3, [
        ("Consequences, negative", [
            f"**The reading is not made shorter.** The seed has {SEED[-1][1]} rows \"and one person to disposition "
            "them\".",
            "**The seed is stale on arrival** (Z-4).",
            "**A disposition is the drafter's own** (D-7), \"and reads as more than that to someone who does not "
            "know it\".",
            "**§2's \"every\" is not checked** (§8): a finding in prose is not.",
            "**A cut that closes an open-list item turns the lint red** until the rows that item carried are "
            "dispositioned again (L-9). \"That is the coupling the rule is for\".",
            "**The carrier rule reads the checkpoints' tables by their form.**",
            "**The ledger is not everything that is owed** (W-3).",
            "**Known open defects are in one public file.** They are public already.",
        ], "grey", {"tint": False}),
        ("What is settled, and by whom (provenance note)", [
            "**The custodian**: ⟨K1⟩ a record is drafted for how the corpus keeps its outstanding findings; ⟨K2⟩ "
            "six mechanisms built as one change; ⟨K3⟩ the ledger is defined on its own terms, independent of "
            "ADR-0070. ⟨Q1⟩ \"What is found.\" ⟨Q2⟩ \"New ids\" ⟨Q3⟩ \"Yes\" ⟨Q4⟩ \"drop them\".",
            "**The drafter**: every other choice, marked where the alternative was live.",
        ], "brown", {"tint": False}),
    ], gap=16, size=S)
    y = max(b1, b2, b3) + 30
    c.text(X0, y + 16, "**Options considered, whole**", 15, "ink")
    y += 32 + c.table(X0, y + 32, [("Option", 1100, {"bold": True}), ("Disposition", WW - 1100)], [
        {"cells": ["Keep the practice: each review writes its own dated register",
                   "[[red|Rejected.]] It is what the register's §5 describes: the newest one is frozen at a commit "
                   "150 behind `main`, and nothing in it has been dispositioned"], "accent": "red"},
        {"cells": ["Carry every finding in the checkpoint's open list",
                   "[[red|Rejected.]] The list is written by hand at each cut and frozen between cuts. G12's runs to "
                   "item 122, and carries a review with 485 standing findings as one item"], "accent": "red"},
        {"cells": ["Revise the frozen documents to say how each finding stands",
                   "[[red|Rejected.]] It ends the freeze that the records citing those files by path and digest "
                   "rely on"], "accent": "red"},
        {"cells": ["An issue tracker", "[[red|Rejected]] (drafter's choice). It is outside the tree: no manifest "
                   "measures it, no checkpoint can cite it by digest, and its history is the carrier's and not the "
                   "repository's (§10 N-1)"], "accent": "red"},
        {"cells": ["A ledger that also indexes every Open obligation and pending amendment (the register's scope)",
                   "[[red|Not taken]] ⟨Q1⟩. One list, and a second statement of every fact a record already states "
                   "of itself (§2 W-3)"], "accent": "amber"},
        {"cells": ["Key rows by the source's identifier, minting none",
                   "[[red|Not taken]] ⟨Q2⟩. The key is not unique (§3)"], "accent": "amber"},
        {"cells": ["The ledger as a Markdown table", f"[[red|Rejected.]] At {SEED[-1][1]} rows a table is not read, "
                   "and its columns are not checked"], "accent": "red"},
        {"cells": ["Ratchet the count of rows not dispositioned",
                   "[[red|Rejected.]] A new review adds rows, and should"], "accent": "red"},
    ], size=S, accent="grey") + 30
    c.text(X0, y + 16, f"**History** ({len(D['history'])} rows; the draft and R1 to R10 each \"not reviewed\"): each row's own lead, read at "
           "build", 15, "ink")
    hrows = []
    for tag, kind, lead, source, state in D["history"]:
        if tag == "B42":      # its A2.5 sentence is ADR_QUOTES["b42_a25"]
            F.need("Accepted (genesis)" in state, ADR, "History row B42's state is no longer Accepted: amend H12")
        elif tag != "R11":
            F.need("not reviewed" in state, ADR, f"History row {tag} no longer says not reviewed: amend H12")
        hrows.append([tag, kind, lead, source, state])
    y += 32 + c.table(X0, y + 32, [("Tag", 60, {"bold": True}), ("Kind", 260), ("Change, its lead", 1500),
                                   ("Source", 980), ("State", WW - 2800)], hrows, size=S, accent="grey")
    c.ymax = max(c.ymax, y)
    return c
