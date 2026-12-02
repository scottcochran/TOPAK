"""I23 — `Planting.tla`, planted records in a watcher's reading: ADR-0080's ratification condition (§10), drawn whole
from the module's own text and every results file about it. ADR-0080 is Proposed: nothing here is in force. Twelve
properties and fourteen mutations, three of which are the record's own earlier text; the module changed the record in
two places; checked by TLC in five settings of the two watchers, proved and certified by TLAPS, with two theorems
that take one more hypothesis each than the TLC rows call for.

Drawn 2026.12.02 at pin 1f9bdc0 against ADR-0080 R5, and brought the same day to pin 532ea06 and ADR-0080 R6: the scan
has a new digest; the hypotheses dropped are 19, drawn lemma by lemma from spec/proof-drop-results-2026.12.02.txt
(modlive.drops); the record's sentences on the two obligations Isabelle closed, on the tla-kit run and on what is owed
are R6's, and §10's first item is drawn as R6 corrected it. The module, its proof module and their results did not
move.

Built on modpage.py's bands (family I) and modlive.py's, for results made by spec/live-gen-results.sh. Every row's
verdict, the rows file's expected line, the header's "fails" lists, the proof module's hypotheses, the drop results
and ADR-0080 §10's figures and digests are compared with the files at build time."""
import re

import lib
import modlive as L
import modules as M
import modpage as P
from lib import Canvas

ID, SLUG = "I23", "planting"
NAME = "Planting"
MODULE_FILES = ("spec/Planting.tla", "spec/Planting_proof.tla")
W = 3400

REC = "decisions/ADR-0080.md"
SCAN = "spec/proof-scan-results-2026.12.02.txt"
DROPS = "spec/proof-drop-results-2026.12.02.txt"
COND = "### 10. Ratification condition"
H, V = L.H, L.V
PROPS = ["PlantNeverAdmits", "PlantUnreadByThinker", "SilenceOnPlantIsCounted", "AnswerChargesNoThinker",
         "AnsweringIsNeverNamed", "SilentIsNamed", "PlantIsSetAside", "PlantIsOneWatchers", "CitationIsTranslated",
         "MapKeepsTheBound", "NothingHereGates", "CanonIsOneForm"]
# what the module's header says fails under each mutation
HEADER_SAYS = {
    "M_EFFECT": ["PlantNeverAdmits"], "M_ONTOPIC": ["PlantUnreadByThinker"],
    "M_SKIP": ["SilenceOnPlantIsCounted", "SilentIsNamed"], "M_CHARGE": ["AnswerChargesNoThinker"],
    "M_LATE": ["AnsweringIsNeverNamed"], "M_DOUBLE": ["PlantIsSetAside"], "M_SHARED": ["PlantIsOneWatchers"],
    "M_LEAKCITE": ["PlantIsOneWatchers"], "M_RAWNUMBER": ["CitationIsTranslated"], "M_RAWMARK": ["MapKeepsTheBound"],
    "M_COUNT": ["NothingHereGates"], "M_COUPLE": ["NothingHereGates"], "M_TAGGED": ["CanonIsOneForm"],
    "M_IDENT": ["CanonIsOneForm"]}
# what TLC has each break at the defaults (a diligent cell Observer, a silent second watcher): two break nothing
# there, and have their breaking row with two watchers of kind any (OTHER)
BREAKS = dict(HEADER_SAYS, M_RAWNUMBER=[], M_COUPLE=[])
OTHER = {"m-rawnumber-cite-any": V, "m-couple-gates-any": V}
SAFE = {"s-none-default": 5651, "s-none-any": 493491, "s-none-any-small": 11483, "s-none-diligent": 13015,
        "s-none-silent-any": 37669}
WITNESSES = {"NeverNamed": None, "NeverAnswered": None, "NeverMissed": None, "NeverPlantBetween": None,
             "NeverActedPastPlant": None, "NeverMapDiffers": None, "NeverEnabledNamed": None,
             "NeverSettledAtEnd": None}
EXPECTED = (
    "expected: none: all twelve properties HOLD in five configurations of the two watchers and every witness is "
    "VIOLATED; each mutation breaks the properties the module's header names for it and no other: M_EFFECT "
    "PlantNeverAdmits; M_ONTOPIC PlantUnreadByThinker; M_SKIP SilenceOnPlantIsCounted and SilentIsNamed; M_CHARGE "
    "AnswerChargesNoThinker; M_LATE AnsweringIsNeverNamed; M_DOUBLE PlantIsSetAside; M_SHARED and M_LEAKCITE "
    "PlantIsOneWatchers; M_RAWNUMBER CitationIsTranslated; M_RAWMARK MapKeepsTheBound; M_COUNT and M_COUPLE "
    "NothingHereGates; M_TAGGED and M_IDENT CanonIsOneForm. M_RAWNUMBER and M_COUPLE break nothing with a diligent "
    "and a silent watcher, where no real record is cited and the coupled Observer is never named, so each has its "
    "breaking row with two watchers of kind any.")
E_ANY = EXPECTED[EXPECTED.index("M_RAWNUMBER and M_COUPLE break nothing"):]
# the theorems whose hypotheses exclude a mutation no TLC row has break the property, and the proof module's reason
EXTRA_HYP = {"MapKeepsTheBoundAlways": ["M_COUNT"], "NothingHereGatesAlways": ["M_RAWMARK"]}
WHY = {"MapKeepsTheBoundAlways":
       "MapKeepsTheBound holds in TLC under M_COUNT and is not proved under it: there the coupling counts every "
       "unread entry, and the bound on unread effects then needs the number of effects among those entries.",
       "NothingHereGatesAlways":
       "NothingHereGates holds in TLC under M_RAWMARK and is not proved under it: there it needs that a mark is "
       "never below the seq it stands at."}
# the three mutations that are the record's own earlier text: the header's words on each
EARLIER = {"M_ONTOPIC": "THIS IS ADR-0080'S FIRST DRAFT, before R1.", "M_LATE": "ADR-0080'S FIRST DRAFT.",
           "M_SHARED": "THIS IS ADR-0080 AT R1, before R2."}
HEAD_NOT = ["Where a plant falls is nondeterministic, so the planting rate is abstracted; MaxPlants bounds it for "
            "the model.", "A correlator's lag in reporting it is not modeled."]
HEAD_KINDS = ("\"diligent\" finds against a plant before its mark is G past it and finds against nothing else; "
              "\"silent\" never finds; \"any\" may find against anything or nothing.")
# ADR-0080 §10 at R6, as the record cites the files
CITES = {"spec/Planting.tla": "203bd0f669bb51b8", "spec/Planting-rows.txt": "bfc5c1760264a658",
         "spec/Planting-results-2026.12.02.txt": "43b70c2b95d935da", "spec/Planting_proof.tla": "4983de1f09c2cd08",
         "spec/Planting-proof-results-2026.12.02.txt": "92657b9ed4ab902e",
         "spec/Planting-proof-cert-results-2026.12.02.txt": "6a0321b12a587db3", SCAN: "e62665b030adb2b1",
         DROPS: "77a0750520167716"}
REVISION = "R6"
STATUS_LINE = "**Status:** Proposed · 2026.12.02"
# runs of ADR-0080 as it reads now (struck text and revision marks dropped), each compared at build time
R_TLC = ("183 rows, all as expected: one Thinker in one round and two watchers that read payloads, the first "
         "coupled, at `K` = 1, `R` = 2, `g_plant` = 1, `m_plant` = 2 and at most two plants for a watcher.")
R_COUNTS = ("Twelve properties hold in five configurations of the two watchers (the largest 493,491 states). "
            "Fourteen mutations each break the properties the module's header names for them and no other, and eight "
            "witnesses are reached.")
R_OWN = ("Three of the mutations are this record's own earlier text: `M_ONTOPIC` is the first draft's plant on the "
         "topic, `M_LATE` the first draft's rule with no grace, and `M_SHARED` R1's common plants.")
R_NAMES = ("Names that differ from the list above: the module's `NothingHereGates` is the list's `LagNeverGates` and "
           "also covers a plant counting against `K`, so `M_COUNT` breaks it and not `MapKeepsTheBound`, which a new "
           "mutation `M_RAWMARK` breaks: condition 3 reading the mark as if it were a `seq`.")
R_ADDED = ("`M_LEAKCITE`, `M_IDENT`, which is D-0080-2, and `M_COUPLE`, which is the coupling condition §4 does not "
           "take, are the module's additions.")
R_CHANGED = "It changed the record in two places (§3, §8)."
R_S3 = ("A plant is settled for its watcher when that watcher's mark is `g_plant` past it, or at that watcher's "
        "first heartbeat after the seal that reports the end of its reading (found by the module).")
R_S3_WHY = ("Why not at the seal (found by the module). A watcher whose mark is at a plant, inside the grace, when "
            "the round seals has had no chance to answer it, and a rule that settles at the seal charges it a miss. "
            "`Planting.tla` gave the trace on its first run: a plant, a heartbeat to it, the seal.")
R_S8 = ("A watcher that stops moving its mark is never charged (found by the module). A plant is settled only by its "
        "watcher's heartbeat. For a cell Observer that is no escape: coupling stops its Thinker when its mark falls "
        "behind, and the next round waits for coverage. For a payload-reading correlator nothing waits on its mark "
        "(ADR-0039 §4), so one that stops reporting has no planted miss.")
R_NOT = ("Not met by the module: where a plant falls is a free choice, so `ρ_plant` is not in it; there is one "
         "round; the fold's value is carried in the state and a correlator's lag in reporting it is not modeled; the "
         "canonical form is a tag on a record, so nothing in the module is a Thinker's signal and A-0080-1 is not a "
         "property of it; `M_SHARED` shows a shared plant and not a watcher copying one; the suite, the lineage of a "
         "plant and how one is fitted to a round are outside it.")
R_PROVED = ("829 obligations, all proved by tlapm `7824dab`, the pinned prover, for every value of the constants its "
            "assumptions admit and not only the ones TLC ran.")
R_MORE = ("Two theorems take one more each: `MapKeepsTheBound` is proved with `M_COUNT` excluded as well as "
          "`M_RAWMARK`, and `NothingHereGates` with `M_RAWMARK` excluded as well as `M_COUNT` and `M_COUPLE`. TLC "
          "has each hold there; the proofs would need to count the effects among unread entries.")
R_CERT = ("811 obligations rest on tlapm's normalization or on a proof an independent checker accepted, and 18 rest "
          "on LS4, the temporal backend, whose answer no checker confirms.")
R_SCAN = ("no capture, no difference under renaming, and 5 queries with an opaque constant under a binder, each the "
          "QED step of an inductive lemma and each, on the drafter's reading of the step, the step's primed goal, "
          "which names no variable bound around it.")
R_ISABELLE = ("The scan also lists two obligations Isabelle closed and none Zenon did; the certified results count "
              "those two among the 811, so \"a proof an independent checker accepted\" there includes Isabelle's "
              "own.")
R_NEEDED = ("Each hypothesis is needed: with any one of the 19 mutation hypotheses of its lemmas dropped, the prover "
            "fails the lemma: `spec/proof-drop-results-2026.12.02.txt` (`77a0750520167716`), made by "
            "`spec/proof-drop.py`.")
R_NEEDED_R5 = ("The 16 given at R5 counted the lemmas of steps and `EffectEnabled` and left out `GatesValid`, which "
               "repeats `EffectEnabled`'s three.")
R_KIT = "In the tla-kit image `tools/TLA-KIT-PIN` names, under that image's prover, the outcome is the same count."
R_KIT_RUN = ("That was one run on the drafter's machine on 2026.12.02, with `tools/check-proofs.sh` in the image, "
             "and no file records it; the `proofs` job of the `results` workflow makes the same comparison on every "
             "pull request.")
R_STILL = "What the module does not hold (above) the proof does not either: A-0080-1 is not a property of it."
R_OPEN = ("The module (§10). Written and checked in TLC. Owed: a planting rate and more than one round (it is proved "
          "since R5), and rows for it in `spec/theorem-premise-binding.md`.")
# §10's first item as R6 corrected it, and the two pending entries its corrected counts are of (their own words)
R_FIRST = ("The dependent entries are drafted: ADR-0038 §2, ADR-0039 §1 and §5, ADR-0043 §4, ADR-0003, ADR-0045 (two "
           "rows), ADR-0039 §1's values file (four bounds), and revisions of ADR-0051 and ADR-0035 §6 while they are "
           "Proposed.")
R_FIRST_MET = ("Met as drafts, none applied: ADR-0038 A1, ADR-0039 A4, ADR-0043 A4, ADR-0003 A4 and ADR-0045 A6, "
               "each pending and dependent on this record; ADR-0051 R4 and ADR-0035 R9, revisions in place. The four "
               "bounds are in ADR-0039 A4, on §1's values file, and no entry is made on ADR-0010. Each takes force "
               "only with this record's ratification.")
PENDING_SAY = {
    "decisions/ADR-0045.md": "*Pending ⟨A6⟩, not applied. **Two rows, and one component that is not a row**",
    "decisions/ADR-0039.md": "*Pending ⟨A4⟩, not applied. **The values file gains four bounds**"}
STILL_NOT = "where a plant falls is a free choice, so `ρ_plant` is not in it; there is one round"   # a run of R_NOT
R_REFERENCE = "no planting, which is the reference today"
CONDITION = [
    ("The dependent entries are drafted", ["Met as drafts, none applied"], "amber"),
    ("ADR-0051 is ratified first, or with this record.", ["Not met: ADR-0051 is Proposed."], "red"),
    ("The four bounds are set", ["Not met: none is set."], "red"),
    ("A module states the properties and its mutations break them",
     ["Met for TLC", R_NOT, "Proved in TLAPS", "Certified", "Scanned for the prover's two unsound cases", R_STILL],
     "teal"),
    ("A-0080-1 has a measured rate", ["Not met: nothing is measured."], "red"),
    ("The suite exists", ["Not met: ADR-0035 §6's suite is unbuilt."], "red"),
    ("The reference shows a plant written, a miss recorded and `planted-past` firing.",
     ["Not met: nothing is built, and the reference has no read ACL (I8)."], "red"),
    ("A reader who is not the drafter", ["Not met."], "red"),
    ("The custodian's reading of every drafter's choice.", ["Not met."], "red")]
ELSEWHERE = ["E3", "E6", "H2"]
N_HYP = 19   # the Mut # hypotheses of the proof module's lemmas, counted at build time and in the drop results
# the lemmas that take them and how many each: the Next... lemmas and EffectEnabled carry R5's 16, GatesValid 3
HYP = {"NextAdmits": 1, "NextTopic": 1, "NextCharge": 1, "NextAside": 1, "NextCanon": 2, "NextOwn": 2, "NextCite": 1,
       "NextCount": 1, "NextAnswering": 1, "NextMap": 2, "EffectEnabled": 3, "GatesValid": 3}
N_STEP = 16  # ADR-0080 §10: "The 16 given at R5"
# spec/proof-drop.py's own words on what its file does not show
DROP_NOT = ("What it does not show: that a theorem's hypothesis is needed where the lemma it cites has none (a state "
            "lemma lifted by PTL), and anything about a hypothesis that is not a mutation.")


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


def build():
    ev = L.evidence(NAME)
    mod, prf = ev["files"]["module"], ev["files"]["proof"]
    res = ev["tlc"]
    rows = res["rows"]
    # ---- the results against the diagram's literals, the rows file and the header
    L.check(ev, PROPS, BREAKS, OTHER, SAFE, WITNESSES)
    _need(res["expected"] == EXPECTED, "the rows file's expected line: re-read it, and BREAKS, OTHER and SAFE")
    says = L.header_says(mod, PROPS)
    _need(list(says)[1:] == list(BREAKS) and {m: says[m][1] for m in BREAKS} == HEADER_SAYS,
          "the header's \"fails\" lists")
    for mt, words in EARLIER.items():
        _need(says[mt][0].endswith(words), f"the header's sentence on {mt}")
    _need(sorted(m for m in says if "ADR-0080" in says[m][0] and "DRAFT" in says[m][0] or " AT R1" in says[m][0])
          == sorted(EARLIER), "the mutations the header marks as the record's earlier text")
    hp = L.header_props(mod)
    _need([p for p, _, _ in hp] == PROPS, "the header's properties")
    extra = L.extra_hypotheses(ev, PROPS, EXTRA_HYP)
    mhead = re.sub(r"\s+", " ", " ".join(M.header_comment(mod)))
    _need(all(s in mhead for s in HEAD_NOT) and HEAD_KINDS in mhead, "the header's sentences on what is not modeled")
    # ---- the record
    raw = M.text(REC)
    rec = L.current(raw)
    _need(STATUS_LINE in raw.split("\n") and L.last_revision(REC) == REVISION,
          f"ADR-0080 is no longer Proposed at {REVISION}: re-read §10")
    for rel, sha in CITES.items():
        _need(f"`{rel}` (`{sha}`)" in rec and M.sha16(rel) == sha, f"ADR-0080 §10's digest of {rel}")
    for s in (R_TLC, R_COUNTS, R_OWN, R_NAMES, R_ADDED, R_CHANGED, R_S3, R_S3_WHY, R_S8, R_NOT, R_PROVED, R_MORE,
              R_CERT, R_SCAN + " " + R_ISABELLE + " " + R_NEEDED + " " + R_NEEDED_R5, R_KIT + " " + R_KIT_RUN,
              R_STILL, R_OPEN, R_REFERENCE, R_FIRST + " " + R_FIRST_MET):
        _need(s in rec, f"ADR-0080 no longer reads {s[:60]!r}")
    ce = ev["cert"]
    sc = L.scan(SCAN, ev)
    safe, wit, cells, other = L.split(ev, PROPS)
    _need(len(rows) == 183 and len(PROPS) == 12 and len(safe) == 5 and max(SAFE.values()) == 493491
          and len(BREAKS) == 14 and len(wit) == 8 and ev["proof"]["obligations"] == 829 and ce["certified"]
          and ce["ls4"] == 18 and ce["total"] - ce["ls4"] == 811 and len(sc["binder"]) == 5,
          "ADR-0080 §10's counts")
    for rel, words in PENDING_SAY.items():
        _need(words in M.text(rel), f"{rel} no longer reads {words[:50]!r}: re-read ADR-0080 §10's first item")
    routes = {r.split(",")[0]: k for r, k, _ in ce["routes"]}
    _need([be for _, be in sc["closed"]] == ["isabelle"] * 2 and routes["Isabelle"] == 2 and routes["Zenon"] == 0
          and "among the 811" in R_ISABELLE and STILL_NOT in R_NOT,
          "the obligations Isabelle closed: re-read ADR-0080 §10's sentence on them")
    _need(ev["proof"]["notes"] == [], "the proof results now carry a line besides their result")
    _need(rec.count("`spec/theorem-premise-binding.md`") == 3
          and "rows for it in `spec/theorem-premise-binding.md`" in R_OPEN
          and "rows in `spec/theorem-premise-binding.md` are" in rec  # the History row of this revision, twice
          and rec.count("theorem-premise-binding") == 3 and P.PREMISES == "spec/theorem-premise-binding.md",
          "ADR-0080 names the binding's file elsewhere than in Open obligations and row R6: re-read what is owed")
    _need(not [r for r in P.md_table(P.PREMISES, P.PREMISE_HEAD) if NAME in r[1]], "the binding now has rows")
    _need(NAME not in M.text(M.LEAN_LATER) and "nothing is built" in rec, "Lean now names the module, or the "
          "Status note changed")
    _need(M.definition("spec/Correlator.tla", "NeverNamed") and M.definition(mod, "NeverNamed"), "NeverNamed")
    hyp = [(s["name"], len(L.excluded(s))) for s in ev["statements"] if s["kind"] == "LEMMA" and L.excluded(s)]
    dr = L.drops(DROPS, ev)
    _need(dict(hyp) == HYP == {n_: len(d) for n_, d in dr["lemmas"].items()} and sum(HYP.values()) == N_HYP
          == len(dr["rows"]) and f"any one of the {N_HYP} mutation hypotheses of its lemmas" in R_NEEDED,
          "the lemmas' mutation hypotheses, in the proof module, the drop results and ADR-0080 §10")
    _need(sum(k for n_, k in hyp if n_.startswith("Next") or n_ == "EffectEnabled") == N_STEP
          and f"The {N_STEP} given at R5" in R_NEEDED_R5 and HYP["GatesValid"] == HYP["EffectEnabled"] == 3
          and N_STEP + HYP["GatesValid"] == N_HYP, "ADR-0080 §10's account of R5's count")
    _need(dr["sha"] == CITES[DROPS] and L.DROP_RUNNER in R_NEEDED, "the drop results' digest")
    _need(DROP_NOT in re.sub(r"\s+", " ", M.text(L.DROP_RUNNER)), f"{L.DROP_RUNNER} no longer says what it does not "
          "show")

    c = Canvas(ID,
               "`Planting.tla`: planted records in a watcher's reading, the reading's own numbers and its map, and "
               "the fold `planted-past`. Twelve properties, fourteen mutations, three of them the record's own "
               "earlier text: checked by TLC, proved and certified by TLAPS, for a record that is Proposed",
               "The module ADR-0080 §10 asks for, drawn from its own text and from every results file about it, all "
               "read at build time: a plant, a heartbeat that settles it, a finding and the map; the twelve "
               "properties; every property by every mutation, beside what the header says fails; the rows at other "
               "kinds of watcher; the witnesses; every theorem and lemma, and the two theorems that take one more "
               "hypothesis than the TLC rows call for; the certified run, the scan and the drop results; and "
               "ADR-0080 §10's figures and digests, compared. **ADR-0080 is Proposed, and its dependent entries are "
               "pending: nothing here is in force. What is checked or proved is of the module, not of the "
               "reference.**",
               W,
               f"spec/Planting.tla (its header, every definition); spec/Planting_proof.tla (its header, every "
               f"THEOREM and LEMMA); {res['rows_file']}; {res['file']}; {ev['files']['proof_results']}; "
               f"{ev['files']['cert']}; {SCAN}; {DROPS}; {L.DROP_RUNNER} (its docstring); {P.PREMISES} (its theorem "
               f"table); ADR-0080 Status, Deployment position, §3, §8, §10 ({REVISION}), Open obligations, History; "
               f"ADR-0045 (pending A6) and ADR-0039 (pending A4), each at its Pending note's first words. Every file "
               f"read at the pin its links open, and checked equal to the tree",
               state=lib.STATE_1202)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    y = P.status_strip(c, X0, X1, y, P.status_items(ev, [("ADR-0080", "proposed", REVISION),
                                                         ("ADR-0051", "proposed", "")], tail=[
        ("Lean", ("Not re-encoded in Lean", "grey", "2 3"), ""),
        ("The reference", ("Nothing is built", "red", "6 4"), "")]))
    y += c.para(X0, y, WW, P.WORDS, 14.5, "muted") + 34

    # ---- what a reader most needs
    y = P.band(c, X0, y, "First: what is in force, which mutations are the record's own earlier text, what the "
                         "module changed, and what is not proved or modelled", status="proposed")

    def broke(mt):
        r = cells[(mt, HEADER_SAYS[mt][0])]
        return f"`{r['prop']}` [[red|{r['verdict']}]] (row `{r['name']}`)"

    y += P.row_cards(c, X0, y, WW, 30, [
        ("Proposed: nothing here is in force", [
            f"ADR-0080 is Proposed (2026.12.02), at revision {REVISION}. Its dependent entries on accepted records "
            "are \"Met as drafts, none applied\" (ADR-0080 §10): pending, and not applied.",
            "\"ADR-0051 is ratified first, or with this record.\" \"Not met: ADR-0051 is Proposed.\" (ADR-0080 "
            "§10): `planted-past` is a row of a table that is not in force.",
            f"The reference plants nothing: \"{R_REFERENCE}\" (ADR-0080, Deployment position). \"Not met: nothing "
            "is built, and the reference has no read ACL (I8).\" (ADR-0080 §10)"], "amber", {}),
        ("Three mutations are the record's own earlier text", [
            f"\"{R_OWN}\" (ADR-0080 §10)",
            f"`M_ONTOPIC`: \"{EARLIER['M_ONTOPIC']}\" (the module's header). {broke('M_ONTOPIC')}.",
            f"`M_LATE`: \"{EARLIER['M_LATE']}\" (the header). {broke('M_LATE')}.",
            f"`M_SHARED`: \"{EARLIER['M_SHARED']}\" (the header). {broke('M_SHARED')}.",
            "Each was the record's rule, and was changed before the module was written at R4 (ADR-0080 "
            "History, R1, R2, R4); the module shows what each breaks."], "red", {}),
        ("The module changed the record in two places", [
            f"\"{R_CHANGED}\" (ADR-0080 §10, R4)",
            f"**ADR-0080 §3.** \"{R_S3}\" \"{R_S3_WHY}\"",
            f"**ADR-0080 §8.** \"{R_S8}\"",
            "Both are text of a Proposed record."], "amber", {}),
    ], size=13.5) + 30
    y += P.row_cards(c, X0, y, WW, 30, [
        ("What is not proved", [
            f"\"{R_MORE}\" (ADR-0080 §10)",
            f"\"{WHY['MapKeepsTheBoundAlways']}\" (the proof module's header)",
            f"\"{WHY['NothingHereGatesAlways']}\" (the proof module's header)",
            f"{ce['ls4']} of the {P.n(ce['total'])} obligations rest on LS4, \"whose answer no checker confirms\" "
            f"(the certified results).",
            f"\"{R_STILL}\" (ADR-0080 §10)"], "red", {}),
        ("What the module does not model", [
            f"\"{R_NOT}\" (ADR-0080 §10)",
            f"\"{HEAD_NOT[0]}\" (the module's header)",
            f"\"{HEAD_NOT[1]}\" (the module's header)"], "red", {}),
    ], size=13.5) + 50

    # ---- the picture
    ln = {n_: M.definition(mod, n_)[0] for n_ in ("Plant", "Heartbeat", "Finding", "Backlog", "Effect",
                                                   "RefuseEffect", "At", "Named")}
    y = P.band(c, X0, y, "The mechanism, as the module states it: a plant goes into one watcher's reading, a "
                         "heartbeat settles the plants it passes, and no admit waits on a plant or on the fold")
    y = P.flow_picture(
        c, X0, y, WW,
        ("The Thinker, in one round", [f"an effect takes the next `seq`, and \"its record goes to every reading\" "
                                       f"(`Effect`, line {ln['Effect']})"], "brown"),
        (f"The readings (`Plant`, line {ln['Plant']}; `Heartbeat`, line {ln['Heartbeat']}; `Finding`, line "
         f"{ln['Finding']}; `Backlog`, line {ln['Backlog']})", [
            "**①** the mechanism puts a plant in one watcher's reading; \"It is no admit.\" `M_EFFECT` [[red|has it "
            "reach an effect]], `M_ONTOPIC` [[red|writes it to the round topic]], `M_SHARED` [[red|puts it in every "
            "reading]], `M_TAGGED` [[red|gives it a form of its own]], and `M_IDENT` [[red|leaves a real record "
            "raw]].",
            "**②** a heartbeat moves a mark, a number in that reading, and settles the plants it passes: answered if "
            "a finding cites them, a miss fact if not. `M_LATE` [[red|allows no grace]]; `M_SKIP` [[red|leaves no "
            "miss fact]].",
            "**③** a finding on a real record blocks the Thinker and is passed on as the record's `seq`; on a plant "
            "it blocks nothing and is passed on to nobody. `M_CHARGE` [[red|blocks on a plant]], `M_LEAKCITE` "
            "[[red|passes the citation on]], `M_RAWNUMBER` [[red|passes on the watcher's own number]], `M_DOUBLE` "
            "[[red|charges marked-past on it]].",
            f"**④** the coupled Observer's backlog is read through the map `At(o, m)` (line {ln['At']}). `M_RAWMARK` "
            "[[red|reads the mark as a seq]], `M_COUNT` [[red|counts plants against K]], `M_COUPLE` [[red|has an "
            "admit need the Observer not named]]."], "teal"),
        (f"An effect the coupling refuses (`RefuseEffect`, line {ln['RefuseEffect']})", [
            "`refusedOnPlants` records \"the refusal that M_COUNT causes: every effect read, and a backlog made of "
            "plants alone\" (the module's comment)"], "red"),
        ("The state", "teal", [
            ("The round: `tLive`, `sealed`, `seq`, `eff`, `acts`, `topicPlants`", [
                "one Thinker in one round"], "teal"),
            ("Each watcher's reading: `reading`, `mark`, `covered`, `fresh`", [
                "\"Watcher 1 is the cell Observer and is coupled (ADR-0039 §2). Watcher 2 is a second payload "
                "reader, a correlator say, and nothing waits on it.\" (the header)"], "pink"),
            ("What became of each plant: `found`, `answered`, `miss`", [
                f"`Named(o)` (line {ln['Named']}): \"The fold's value is carried in the state\" (the header)"],
             "pink")]),
        ("Passed on, and the flags: `deliv`, `blocked`, `chargedOnPlant`, `mpOnPlant`", [
            "the citations passed on, whether the Thinker is blocked, and two flags set when a finding on a plant "
            "charges"], "grey"),
        [("Read on what is passed on, and the flags", ["`AnswerChargesNoThinker`, `PlantIsSetAside`, "
                                                       "`CitationIsTranslated`, `PlantIsOneWatchers`"], "record"),
         ("Read on the state", ["`PlantNeverAdmits`, `PlantUnreadByThinker`, `SilenceOnPlantIsCounted`, "
                                "`AnsweringIsNeverNamed`, `SilentIsNamed`, `MapKeepsTheBound`, `NothingHereGates`, "
                                "`CanonIsOneForm`"], "state")],
        {"ask": "records", "write": "writes", "act": "sets"},
        "**Key.** ① to ④ are a plant, a heartbeat, a finding and the coupling's reading of the mark. Red marks where "
        "each mutation acts. The dashed red arrow is a refusal. The picture is the diagram's own drawing of the "
        "definitions below; the quoted words are the module's. `PlantIsOneWatchers` is read on the readings as well "
        "as on what is passed on.") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The kinds of watcher (the header's words, of a watcher's `Kind`)", [HEAD_KINDS], "pink", {}),
        ("The defaults TLC ran at (the results file)", [L.defaults_text(ev) + " \"unless the row says otherwise\"."],
         "grey", {}),
    ], size=13.5) + 50

    # ---- the machine
    y = P.band(c, X0, y, "The machine: a reading, the map, a plant, a finding, a heartbeat (`Planting.tla`)")
    y = P.machine(c, X0, y, WW, mod, [
        [("The watchers and the start", ["W", "Kind", "Init"],
          [f"`CONSTANTS Mut, K, R, G, MMiss, MaxPlants, Kind1, Kind2` (line {M.line_of(mod, r'^CONSTANTS Mut')})."],
          "grey"),
         ("A reading, its plants, the map and the fold's value",
          ["Len0", "IsPlant", "Plants", "Settled", "At", "Named"], [], "teal"),
         ("The coupling through the map, and the canonical form",
          ["Backlog", "LiveO", "EffectAllowed", "RealForm", "PlantForm"], [], "teal")],
        [("An effect, and an effect refused", ["Effect", "RefuseEffect"], [], "teal"),
         ("A plant", ["Plant"], [], "teal"),
         ("A finding", ["Finding"], [], "pink")],
        [("The plants a mark has passed, and a heartbeat", ["Passed", "Heartbeat"], [], "pink"),
         ("Stale, the round's end, and `Next`", ["Stale", "EndRound", "Next", "Spec"],
          ["No fairness: safety only."], "grey")],
    ]) + 50

    # ---- the properties
    y = P.band(c, X0, y, "The twelve properties, and how each is shown")
    y += L.properties_table(c, X0, y, WW, ev, hp, extra, lambda s: f"ADR-0080 {s}") + 14
    y += c.para(X0, y, WW, "The header gives each property a section of ADR-0080, which is Proposed. A row is red "
                "where the theorem excludes a mutation that no TLC row has break the property.", 13.5,
                "muted") + 50

    # ---- the mutations
    y = P.band(c, X0, y, "The mutations: what each does, what the header says fails, and what TLC has it break")
    y += L.mutations_table(c, X0, y, WW, ev, PROPS, says, BREAKS, notes={
        m: "[[red|The record's own earlier text]] (ADR-0080 §10)." for m in EARLIER}) + 14
    y += c.para(X0, y, WW, f"\"{R_NAMES}\" \"{R_ADDED}\" (ADR-0080 §10) \"{E_ANY}\" (the rows file's expected "
                "line)", 13.5, "muted") + 50

    # ---- the matrix
    y = P.band(c, X0, y, f"Every property by every mutation at the defaults, read from `{res['file'][5:]}`")
    y += L.matrix_table(c, X0, y, WW, ev, PROPS, BREAKS, compact=True) + 14
    y += c.para(X0, y, WW, f"Each cell is TLC's verdict and the distinct states it found; on a VIOLATED row, the "
                f"states it had found when it stopped. The defaults: {L.defaults_text(ev)}. Every mutation is run on "
                "every property, and each cell is compared with the diagram's expectation and with its row of "
                f"`{res['rows_file'][5:]}` at build time. \"{R_COUNTS}\" (ADR-0080 §10)", 13.5, "muted") + 30
    y += L.rows_table(c, X0, y, WW, safe, {
        "s-none-default": "\"The default is a diligent cell Observer and a silent second watcher.\" (the rows "
                          "file's comment)",
        "s-none-any": "Both watchers of kind any: \"the largest 493,491 states\" (ADR-0080 §10).",
        "s-none-any-small": "Both of kind any, with one plant for a watcher and a threshold of one.",
        "s-none-diligent": "Both watchers diligent.",
        "s-none-silent-any": "A silent cell Observer, and a second watcher of kind any."},
        "The setting (the diagram's reading of the constants, but where quoted)", accent="teal",
        anchor="unmutated") + 24
    y += L.rows_table(c, X0, y, WW, other, {
        "m-rawnumber-cite-any": "At the defaults \"no real record is cited\"; here one is (the rows file's expected "
                                "line).",
        "m-couple-gates-any": "At the defaults \"the coupled Observer is never named\"; here it is (the rows file's "
                              "expected line)."},
        "What the row is for", accent="red", anchor="other-rows") + 14
    y += c.para(X0, y, WW, f"The file's last line: \"{res['summary']['line']}\". Its expected line is the rows "
                f"file's, word for word (compared): \"{res['expected']}\"", 13.5, "muted") + 50

    # ---- witnesses
    y = P.band(c, X0, y, "Witnesses: each `Never…` property must be VIOLATED unmutated")
    y += L.witnesses_table(c, X0, y, WW, ev, PROPS, WITNESSES) + 14
    y += c.para(X0, y, WW, "The witnesses are run \"with two watchers of kind any\" (the rows file's comment). "
                "`NeverNamed` here is this module's: `Correlator.tla` defines the same name (checked at build time).",
                13.5, "muted") + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`, and the run that discharged it")
    y = P.proofs(c, X0, y, WW, ev, None, assumptions_note="the two watchers' kinds unconstrained") + 14
    y += c.para(X0, y, WW, f"\"{R_PROVED}\" \"{R_CERT}\" (ADR-0080 §10; the counts compared at build time)", 13.5,
                "muted") + 50

    # ---- what is not proved
    y = P.band(c, X0, y, "What is not proved: the hypotheses each theorem takes, beside the mutations TLC has break "
                         "its property", accent="red")
    y += L.not_proved_table(c, X0, y, WW, ev, PROPS, extra, WHY) + 14
    y += c.para(X0, y, WW, "\"Ten take as hypothesis only the mutations that break them, as the TLC rows record them "
                "(Planting-results-2026.12.02.txt). Two take one more each.\" (the proof module's header; compared "
                "at build time, theorem by theorem). TLC's HOLDS is of the defaults, and a theorem is of every "
                "value of the constants: under those two mutations the property is checked at one setting and "
                "proved at none.", 13.5, "muted") + 50

    # ---- the scan
    y = P.band(c, X0, y, "The scan for the prover's two unsound cases: the file's figures, and the drafter's reading")
    y += L.scan_table(c, X0, y, WW, ev, sc) + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The reading is the drafter's (ADR-0080 §10, Proposed)", [
            f"\"{R_SCAN}\"",
            "The file gives the count and the lines. The build finds each line to be the `BY` of a top-level QED "
            "step. That each is \"the step's primed goal\" is the drafter's reading, which no file records.",
            f"\"{R_ISABELLE}\" (ADR-0080 §10, added at {REVISION}) The file lists {len(sc['closed'])}, each "
            f"`isabelle`, and the certified results' routes give Isabelle {routes['Isabelle']} and Zenon "
            f"{routes['Zenon']} (compared at build time)."], "amber", {}),
        ("A run the record reports, with no results file", [
            f"\"{R_KIT}\" \"{R_KIT_RUN}\" (ADR-0080 §10, the second sentence added at {REVISION})",
            "No file in the tree records that run, as the record says, so nothing here compares it."], "red", {}),
    ], size=13.5) + 50

    # ---- the drops
    y = P.band(c, X0, y, "Each mutation hypothesis of a lemma, dropped: the prover then fails the lemma "
                         f"(`{DROPS[5:]}`)")
    y += L.drop_table(c, X0, y, WW, ev, dr) + 14
    y += c.para(X0, y, WW, f"\"{R_NEEDED}\" \"{R_NEEDED_R5}\" (ADR-0080 §10, {REVISION}) Counted at build time in "
                "the proof module and compared with the file, both ways: the `Next…` lemmas that take a mutation "
                f"hypothesis are {len([n_ for n_ in HYP if n_.startswith('Next')])} and carry "
                f"{sum(k for n_, k in HYP.items() if n_.startswith('Next'))}, `EffectEnabled` "
                f"{HYP['EffectEnabled']}, which is R5's {N_STEP}, and `GatesValid` {HYP['GatesValid']}: {N_HYP}. A "
                "failed obligation is the prover not finding a proof without the hypothesis. The file's driver "
                f"says of itself: \"{DROP_NOT}\" (`{L.DROP_RUNNER}`)", 13.5, "muted") + 50

    # ---- the condition
    y = P.band(c, X0, y, "ADR-0080 §10, the ratification condition: nine items, and where each stands",
               status="proposed")
    y += L.condition_table(c, X0, y, WW, REC, COND, CONDITION, "ADR-0080 §10") + 14
    y += c.para(X0, y, WW, f"The first item in full, as it reads at {REVISION}: \"{R_FIRST}\" \"{R_FIRST_MET}\" "
                f"(ADR-0080 §10) {REVISION} corrected its ask to two rows on ADR-0045 and four bounds on ADR-0039 "
                "§1's values file. The pending entries say the same of themselves: ADR-0045's pending A6 begins "
                "\"Two rows, and one component that is not a row\", and ADR-0039's pending A4 on §1 \"The values "
                "file gains four bounds\" (each compared at build time). Both are pending, and not applied.", 13.5,
                "muted") + 50

    # ---- what is owed
    y = P.band(c, X0, y, "What is owed")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("No rows in the binding, and the record owes them", [
            f"`{P.PREMISES[5:]}`'s theorem table has no row whose \"Checked in\" names `Planting.tla` (checked at "
            f"build time). Since {REVISION} ADR-0080 names them among what it owes: \"rows for it in "
            "`spec/theorem-premise-binding.md`\" (Open obligations)."], "red", {}),
        ("The record's open obligation on the module", [
            f"ADR-0080, Open obligations: \"{R_OPEN}\"",
            f"{REVISION} changed the line: a proof is no longer owed, and rows in the binding are. A planting rate "
            f"and more than one round are still not in the module: \"{STILL_NOT}\" (ADR-0080 §10)"], "amber", {}),
        ("Not re-encoded, not built", [
            f"The Lean results the family draws (`{M.LEAN_LATER[10:]}`) do not name the module (checked at build "
            "time).", "\"nothing is built\" (ADR-0080, Status note)."], "grey", {}),
    ], size=13.5) + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `Planting.tla` is drawn")
    y = L.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    P.digests(c, X0, y, WW, ev, extra=[
        (rel, sha, "ADR-0080 §10") for rel, sha in CITES.items() if rel not in ev["sha"]],
        note="ADR-0080 §10 cites the module, the rows file, the three results files, the proof module, the scan and "
             "the drop results by digest, each compared at build time.")
    return c
