"""I22 — `DualCoupling.tla`, coupling in Run to every declared cell Observer seat: ADR-0081's ratification condition
(§9), drawn whole from the module's own text and every results file about it. ADR-0081 is Proposed: nothing here is
in force. Four properties and four mutations, one of which, `M_ANYONE`, is ADR-0039 §2 as accepted; checked by TLC at
three settings of the seats, proved and certified by TLAPS, with one theorem that takes more hypotheses than the TLC
rows call for.

Drawn 2026.12.02 at pin 1f9bdc0 against ADR-0081 R3, and brought the same day to pin 532ea06 and ADR-0081 R4: the
module's header now names both properties `M_FASTER` breaks, so the red note on that row is gone and HEADER_SAYS is
compared with BREAKS for equality; the module, both results files, the proof module, the certified results and the
scan have new digests; the hypotheses dropped are 13, drawn lemma by lemma from spec/proof-drop-results-2026.12.02.txt
(modlive.drops); the record's sentences on the tla-kit run, on the "Zenon error" line and on what is owed are R4's.

Built on modpage.py's bands (family I) and modlive.py's, for results made by spec/live-gen-results.sh. Every row's
verdict, the rows file's expected line, the header's "must fail" lists, the proof module's hypotheses, the drop
results and ADR-0081 §9's figures and digests are compared with the files at build time."""
import re

import lib
import modlive as L
import modules as M
import modpage as P
from lib import Canvas

ID, SLUG = "I22", "dual-coupling"
NAME = "DualCoupling"
MODULE_FILES = ("spec/DualCoupling.tla", "spec/DualCoupling_proof.tla")
W = 3400

REC = "decisions/ADR-0081.md"
ACCEPTED = "decisions/ADR-0039.md"
SCAN = "spec/proof-scan-results-2026.12.02.txt"
DROPS = "spec/proof-drop-results-2026.12.02.txt"
COND = "### 9. Ratification condition"
H, V = L.H, L.V
PROPS = ["NoAdmitWithoutEveryObserver", "UnreadBoundedEach", "NoGrantWithoutEveryCoverage", "CorrelatorNeverGates"]
# what the module's header says must fail under each mutation: since ADR-0081 R4 the same as BREAKS (compared)
HEADER_SAYS = {"M_ANYONE": PROPS[:3], "M_FASTER": PROPS[:2], "M_ONECOVER": PROPS[1:3], "M_CORR": [PROPS[3]]}
HEAD_FASTER = ("NoAdmitWithoutEveryObserver and UnreadBoundedEach must fail: the seat further behind is then not "
               "live.")
# what TLC has each break at the defaults (two declared seats, seat 1 a colluder)
BREAKS = {"M_ANYONE": PROPS[:3], "M_FASTER": PROPS[:2], "M_ONECOVER": PROPS[1:3], "M_CORR": [PROPS[3]]}
SAFE = {"s-none-colluder": 92944, "s-none-honest": 24976, "s-none-one": 3368}
OTHER = {"m-anyone-one": H, "m-faster-one": H, "m-onecover-one": H,
         "m-anyone-honest-admit": V, "m-anyone-honest-unread": V, "m-anyone-honest-grant": V}
WITNESSES = {"NeverRoundTwo": None, "NeverRefused": None, "NeverRefusedForUnleased": None,
             "NeverEnabledWithCorrsDown": None,
             "NeverColluderAhead": "A seat outside `Honest` reports a mark above the sequence: ADR-0081 §9's \"a "
                                   "colluder whose mark is ahead of what exists\" (the module has no comment on it)."}
EXPECTED = (
    "expected: none: all four properties HOLD with two declared seats of which one is a colluder, with two honest "
    "seats, and with one seat, and every witness is VIOLATED; M_ANYONE, which is ADR-0039 §2 as accepted, breaks "
    "NoAdmitWithoutEveryObserver, UnreadBoundedEach and NoGrantWithoutEveryCoverage with two seats, honest or not, "
    "and nothing with one seat; M_FASTER breaks NoAdmitWithoutEveryObserver and UnreadBoundedEach only; M_ONECOVER "
    "breaks UnreadBoundedEach and NoGrantWithoutEveryCoverage only; M_CORR breaks CorrelatorNeverGates only; with "
    "one seat declared (D-0081-1) M_ANYONE, M_FASTER and M_ONECOVER break nothing.")
# the theorems whose hypotheses exclude a mutation no TLC row has break the property, and the proof module's reason
EXTRA_HYP = {"CorrelatorNeverGatesAlways": ["M_ANYONE", "M_FASTER"]}
WHY = {"CorrelatorNeverGatesAlways":
       "CorrelatorNeverGates holds in TLC under M_ANYONE and M_FASTER at two declared seats, and is not proved under "
       "either: under M_ANYONE it is false when no seat is declared, and under M_FASTER it needs a greatest mark "
       "among the declared seats, which the module does not give for an arbitrary set."}
HEAD_ROUND = "UnreadBoundedEach is stated for MaxRound = 2, as Coupling.tla's is: its PriorUnread names round 1."
HEAD_PASTMARK = "The invariant PastMark says more, for every round."
HEAD_ACCEPTED = "THIS IS ADR-0039 §2 AS ACCEPTED, and ADR-0081 declares it as D-0081-2."
HEAD_NOT = ["Every admit here is an effect: Consult, which RunCoupling.tla separates, is not modeled.",
            "Time is abstracted: a heartbeat makes an Observer fresh, and it goes stale nondeterministically."]
# ADR-0081 §9 at R4, as the record cites the files
CITES = {"spec/DualCoupling.tla": "3b51275979b6134b", "spec/DualCoupling-rows.txt": "4ce8b6569bee9824",
         "spec/DualCoupling-results-2026.12.02.txt": "7729cc8ec0916745",
         "spec/DualCoupling_proof.tla": "2b0f40819552d091",
         "spec/DualCoupling-proof-results-2026.12.02.txt": "8795e2d5a03d8c89",
         "spec/DualCoupling-proof-cert-results-2026.12.02.txt": "0c26a56e2b43b645", SCAN: "e62665b030adb2b1",
         DROPS: "77a0750520167716"}
REVISION = "R4"
STATUS_LINE = "**Status:** Proposed · 2026.12.02"
ACCEPTED_SAYS = "requires `live(o)` for at least one cell Observer `o` in its cell"
# runs of ADR-0081 §9 as it reads now (struck text and revision marks dropped), each compared at build time
R_TLC = ("30 rows, all as expected: one Thinker over two rounds, the declared cell Observers and two correlators, at "
         "`K` = 1 and `R` = 3.")
R_STATES = ("The four properties hold with two seats of which one is a colluder whose watermark is its own assertion "
            "(92,944 states), with two honest seats (24,976) and with one seat (3,368).")
R_IS = "`M_ANYONE` is ADR-0039 §2 as accepted."
R_HONEST = ("`M_ANYONE` breaks the first three with two seats, with two honest seats as well as with a colluder: "
            "with no adversary, one honest Observer lags and the other keeps the cell admitting.")
R_ONE = ("With one seat declared, `M_ANYONE`, `M_FASTER` and `M_ONECOVER` break nothing, which is §8's composition "
         "note.")
R_FASTER = "`M_FASTER` also breaks `NoAdmitWithoutEveryObserver`, since the Observer further behind is then not live."
R_FOURTH = "The fourth mutation, `M_CORR`, couples a correlator and breaks `CorrelatorNeverGates` only."
R_WIT = ("Five witnesses are reached, among them a refusal for a declared seat that holds no lease and a colluder "
         "whose mark is ahead of what exists.")
R_NOT = ("Not met by the module: Build's promotion (§3, third row) is not in it, nor a lineage, nor `Consult`, which "
         "`RunCoupling.tla` separates; a correlator is a flag that goes up and down.")
R_PROVED = ("424 obligations, all proved by tlapm `7824dab`, the pinned prover, for every value of the constants its "
            "assumptions admit and not only the ones TLC ran.")
R_MORE = ("One theorem takes two more: `CorrelatorNeverGates` is proved with `M_ANYONE` and `M_FASTER` excluded as "
          "well as `M_CORR`.")
R_CERT = ("419 obligations rest on tlapm's normalization or on a proof an independent checker accepted, and 5 rest "
          "on LS4, the temporal backend, whose answer no checker confirms.")
R_SCAN = ("no capture, no difference under renaming, and 2 queries with an opaque constant under a binder, each the "
          "QED step of an inductive lemma and each, on the drafter's reading of the step, the step's primed goal, "
          "which names no variable bound around it.")
R_NEEDED = ("Each hypothesis is needed: with any one of the 13 mutation hypotheses of its lemmas dropped, the prover "
            "fails the lemma: `spec/proof-drop-results-2026.12.02.txt` (`77a0750520167716`), made by "
            "`spec/proof-drop.py`.")
R_NEEDED_R3 = ("The 10 given at R3 counted the three lemmas of steps that take a mutation hypothesis (`NextInvU`, "
               "`NextNoAdmit`, `NextNoGrant`) and `EffectEnabled`, and left out `CorrValid`, which repeats "
               "`EffectEnabled`'s three.")
R_KIT = "In the tla-kit image `tools/TLA-KIT-PIN` names, under that image's prover, the outcome is the same count."
R_KIT_RUN = ("That was one run on the drafter's machine on 2026.12.02, with `tools/check-proofs.sh` in the image, "
             "and no file records it; the `proofs` job of the `results` workflow makes the same comparison on every "
             "pull request.")
# the one line the proof results carry besides their result
ZENON = "Zenon error: exhausted search space without finding a proof"
R_ZENON_WHY = ("one backend giving up on an obligation. Every obligation is proved, so another backend closed it; "
               "the file does not say which obligation or which backend. `Coupling-proof-results` and "
               "`RunCoupling-proof-results` carry the same line.")
R_ZENON = (f"The proof results file also carries a line \"{ZENON}\" before \"All 424 obligations proved\": " +
           R_ZENON_WHY)
R_STILL = "Still not in the module or the proof: Build's promotion, a lineage, `Consult`."
# §9's first item: the entries R4 added, and the revision each names as that record's last History row
R_FIVE = ("Five more, which R1 missed and the drawing of the diagrams found: ADR-0054 R8 and ADR-0055 R4, notes on "
          "three lineages in place; and revisions of this record's pending entries where an older pending entry, or "
          "in ADR-0037's case a section of accepted text, speaks of one Observer, one pair or alternation: ADR-0039 "
          "R6 (on ⟨A3⟩'s workflow clause), ADR-0037 R6 (§5's one pair) and ADR-0024 R3 (on ⟨A4⟩'s alternation).")
FIVE = {"ADR-0054": "R8", "ADR-0055": "R4", "ADR-0039": "R6", "ADR-0037": "R6", "ADR-0024": "R3"}
R_OPEN = ("The module (§9), and a successor to ADR-0039 §8's. Written and checked in TLC. Owed: Build's promotion in "
          "it (it is proved since R3), and rows for it in `spec/theorem-premise-binding.md`.")
CONDITION = [
    ("The dependent entries are drafted", ["Met as drafts, none applied"], "amber"),
    ("A module states the properties and its mutations break them",
     ["Met for TLC", R_NOT, "Proved in TLAPS", "Certified", "Scanned for the prover's two unsound cases", R_STILL],
     "teal"),
    ("The floor gates are rerun", ["Not met."], "red"),
    ("Three lineages pass the criterion pair by pair",
     ["Not met: ADR-0035 is Proposed, its thresholds are not set, and no lineage is projected."], "red"),
    ("The reference seats two cell Observers and two correlators and shows the refusals",
     ["Not met: nothing is built."], "red"),
    ("A reader who is not the drafter", ["Not met."], "red"),
    ("The custodian's reading of every drafter's choice.", ["Not met."], "red")]
ELSEWHERE = ["E6", "H2"]
N_HYP = 13   # the Mut # hypotheses of the proof module's lemmas, counted at build time and in the drop results
# the lemmas that take them and how many each: the Next... lemmas and EffectEnabled carry R3's 10, CorrValid 3
HYP = {"NextInvU": 3, "NextNoAdmit": 2, "NextNoGrant": 2, "EffectEnabled": 3, "CorrValid": 3}
N_STEP = 10  # ADR-0081 §9: "The 10 given at R3"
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
          "the header's \"must fail\" lists")
    _need(all(set(HEADER_SAYS[m]) <= set(BREAKS[m]) for m in BREAKS), "a mutation leaves holding what the header "
          "says must fail")
    _need(HEADER_SAYS == BREAKS, "the header's \"must fail\" lists are no longer what TLC has each mutation break at "
          "the defaults: re-read the header and the results, and say which differs")
    _need(says["M_FASTER"][0].endswith(HEAD_FASTER), "the header's sentence on M_FASTER")
    _need(HEAD_ACCEPTED in says["M_ANYONE"][0], "the header's sentence on M_ANYONE")
    hp = L.header_props(mod)
    _need([p for p, _, _ in hp] == PROPS, "the header's properties")
    extra = L.extra_hypotheses(ev, PROPS, EXTRA_HYP)
    phead = re.sub(r"\s+", " ", " ".join(M.header_comment(prf)))
    mhead = re.sub(r"\s+", " ", " ".join(M.header_comment(mod)))
    _need(HEAD_ROUND + " " + HEAD_PASTMARK in phead and all(s in mhead for s in HEAD_NOT),
          "the headers' sentences on what is not modeled, and on PastMark")
    # ---- the record
    raw = M.text(REC)
    rec = L.current(raw)
    _need(STATUS_LINE in raw.split("\n") and L.last_revision(REC) == REVISION,
          f"ADR-0081 is no longer Proposed at {REVISION}: re-read §9")
    for rel, sha in CITES.items():
        _need(f"`{rel}` (`{sha}`)" in rec and M.sha16(rel) == sha, f"ADR-0081 §9's digest of {rel}")
    for s in (R_TLC, R_STATES, R_IS, R_HONEST, R_ONE, R_FASTER, R_FOURTH, R_WIT, R_NOT, R_PROVED, R_MORE, R_CERT,
              R_SCAN, R_NEEDED + " " + R_NEEDED_R3, R_KIT + " " + R_KIT_RUN + " " + R_ZENON, R_STILL, R_OPEN,
              R_FIVE):
        _need(s in rec, f"ADR-0081 no longer reads {s[:60]!r}")
    _need(ACCEPTED_SAYS in M.text(ACCEPTED) and f"\"{ACCEPTED_SAYS}\"" in raw, "ADR-0039 §2's sentence")
    for adr, tag in FIVE.items():
        _need(L.last_revision(f"decisions/{adr}.md") == tag and f"{adr} {tag}" in R_FIVE,
              f"{adr} is no longer at {tag}: re-read ADR-0081 §9's first item")
    ce = ev["cert"]
    sc = L.scan(SCAN, ev)
    _need(len(rows) == 30 and ev["proof"]["obligations"] == 424 and ce["certified"] and ce["ls4"] == 5
          and ce["total"] - ce["ls4"] == 419 and len(sc["binder"]) == 2 and len(L.split(ev, PROPS)[1]) == 5,
          "ADR-0081 §9's counts")
    _need(rec.count("`spec/theorem-premise-binding.md`") == 3
          and "rows for it in `spec/theorem-premise-binding.md`" in R_OPEN
          and "rows in `spec/theorem-premise-binding.md` are" in rec  # the History row of this revision, twice
          and rec.count("theorem-premise-binding") == 3 and P.PREMISES == "spec/theorem-premise-binding.md",
          "ADR-0081 names the binding's file elsewhere than in Open obligations and row R4: re-read what is owed")
    _need(not [r for r in P.md_table(P.PREMISES, P.PREMISE_HEAD) if NAME in r[1]], "the binding now has rows")
    _need(ev["proof"]["notes"] == [ZENON] and f"All {ev['proof']['obligations']} obligations proved" in R_ZENON,
          "the proof results' lines besides its result: re-read ADR-0081 §9's sentence on them")
    _need(NAME not in M.text(M.LEAN_LATER) and "nothing is built" in rec, "Lean now names the module, or the "
          "Status note changed")
    _need(M.definition("spec/Coupling.tla", "CorrelatorNeverGates") and M.definition(mod, "CorrelatorNeverGates"),
          "CorrelatorNeverGates")
    hyp = [(s["name"], len(L.excluded(s))) for s in ev["statements"] if s["kind"] == "LEMMA" and L.excluded(s)]
    dr = L.drops(DROPS, ev)
    _need(dict(hyp) == HYP == {n_: len(d) for n_, d in dr["lemmas"].items()} and sum(HYP.values()) == N_HYP
          == len(dr["rows"]) and f"any one of the {N_HYP} mutation hypotheses of its lemmas" in R_NEEDED,
          "the lemmas' mutation hypotheses, in the proof module, the drop results and ADR-0081 §9")
    _need(sum(k for n_, k in hyp if n_.startswith("Next") or n_ == "EffectEnabled") == N_STEP
          and f"The {N_STEP} given at R3" in R_NEEDED_R3 and HYP["CorrValid"] == HYP["EffectEnabled"] == 3
          and N_STEP + HYP["CorrValid"] == N_HYP, "ADR-0081 §9's account of R3's count")
    _need(dr["sha"] == CITES[DROPS] and L.DROP_RUNNER in R_NEEDED, "the drop results' digest")
    nexts = [s_["name"] for s_ in ev["statements"] if s_["kind"] == "LEMMA" and s_["name"].startswith("Next")]
    took = [n_ for n_ in HYP if n_.startswith("Next")]
    _need(nexts == ["NextShape"] + took and len(took) == 3
          and "the three lemmas of steps that take a mutation hypothesis (" + ", ".join(f"`{n_}`" for n_ in took) + ")"
          in R_NEEDED_R3, "the lemmas of steps: re-read ADR-0081 §9's account of R3")
    _need(DROP_NOT in re.sub(r"\s+", " ", M.text(L.DROP_RUNNER)), f"{L.DROP_RUNNER} no longer says what it does not "
          "show")

    c = Canvas(ID,
               "`DualCoupling.tla`: an admit in Run needs every declared cell Observer seat live, and the next round "
               "every seat's coverage. Four properties, four mutations, one of them the rule in force today: checked "
               "by TLC, proved and certified by TLAPS, for a record that is Proposed",
               "The module ADR-0081 §9 asks for, drawn from its own text and from every results file about it, all "
               "read at build time: the coupling, the grant and the two correlators; the four properties; every "
               "property by every mutation, beside what the header says must fail; the rows at other settings of the "
               "seats; the witnesses; every theorem and lemma, and the one theorem that takes more hypotheses than "
               "the TLC rows call for; the certified run, the scan and the drop results; and ADR-0081 §9's figures "
               "and digests, compared. **ADR-0081 is Proposed, and its dependent entries are pending: nothing here "
               "is in force. What is checked or proved is of the module, not of the reference.**",
               W,
               f"spec/DualCoupling.tla (its header, every definition); spec/DualCoupling_proof.tla (its header, "
               f"every THEOREM and LEMMA); {res['rows_file']}; {res['file']}; {ev['files']['proof_results']}; "
               f"{ev['files']['cert']}; {SCAN}; {DROPS}; {L.DROP_RUNNER} (its docstring); {P.PREMISES} (its theorem "
               f"table); ADR-0081 Status, §9 ({REVISION}), Open obligations, History; ADR-0039 §2; ADR-0054, "
               f"ADR-0055, ADR-0039, ADR-0037 and ADR-0024 (each its last History row). Every file read at the pin "
               f"its links open, and checked equal to the tree",
               state=lib.STATE_1202)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    y = P.status_strip(c, X0, X1, y, P.status_items(ev, [("ADR-0081", "proposed", REVISION),
                                                         ("ADR-0039 §2", "accepted", "in force")], tail=[
        ("Lean", ("Not re-encoded in Lean", "grey", "2 3"), ""),
        ("The reference", ("Nothing is built", "red", "6 4"), "")]))
    y += c.para(X0, y, WW, P.WORDS, 14.5, "muted") + 34

    # ---- what a reader most needs
    y = P.band(c, X0, y, "First: what is in force, what the accepted rule does here, and what is not proved or "
                         "modelled", status="proposed")
    hon = [r for r in rows if r["name"].startswith("m-anyone-honest-")]
    one = next(r for r in rows if r["name"] == "m-anyone-one")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("Proposed: nothing here is in force", [
            f"ADR-0081 is Proposed (2026.12.02), at revision {REVISION}. Its dependent entries on accepted records "
            "are \"Met as drafts, none applied\" (ADR-0081 §9): pending, and not applied.",
            f"**The accepted text is in force.** ADR-0039 §2: an admit \"{ACCEPTED_SAYS}\".",
            "The reference: \"Not met: nothing is built.\" (ADR-0081 §9)"], "amber", {}),
        ("The rule in force today is a mutation of this module", [
            f"`M_ANYONE`: \"{HEAD_ACCEPTED}\" (the module's header). \"{R_IS}\" (ADR-0081 §9)",
            "**It breaks with two honest Observers, and no colluder** (`Honest={1,2}`): " +
            "; ".join(f"`{r['prop']}` [[red|{r['verdict']}]] (row `{r['name']}`)" for r in hon) + ".",
            f"\"{R_HONEST}\" (ADR-0081 §9)",
            f"With one seat declared it breaks nothing: `Safe` **{one['verdict']}** (row `{one['name']}`, "
            f"`{one['over']}`). One seat is the archetype as accepted today (D-0081-1)."], "red", {}),
        ("What is not proved", [
            f"\"{R_MORE}\" (ADR-0081 §9)",
            f"\"{WHY['CorrelatorNeverGatesAlways']}\" (the proof module's header)",
            f"\"{HEAD_ROUND}\" (the proof module's header)",
            f"{ce['ls4']} of the {P.n(ce['total'])} obligations rest on LS4, \"whose answer no checker confirms\" "
            f"(the certified results)."], "red", {}),
        ("What the module does not model", [
            f"\"{R_NOT}\" (ADR-0081 §9)",
            f"\"{HEAD_NOT[0]}\" (the module's header)",
            f"\"{HEAD_NOT[1]}\" (the module's header)",
            f"\"{R_STILL}\" (ADR-0081 §9)"], "red", {}),
    ], size=13.5) + 50

    # ---- the picture
    ln = {n_: M.definition(mod, n_)[0] for n_ in ("ObserverLive", "Effect", "RefuseEffect", "GrantT", "CoverageOK",
                                                   "LiveO", "FlipC")}
    y = P.band(c, X0, y, "The mechanism, as the module states it: an effect needs every declared seat live, the next "
                         "round every seat's coverage, and no correlator is asked")
    y = P.flow_picture(
        c, X0, y, WW,
        ("The Thinker, in a round", ["one Thinker `t` over `MaxRound` rounds; \"Every admit here is an effect\" (the "
                                     "header)"], "brown"),
        (f"The coupling (`ObserverLive`, line {ln['ObserverLive']}; `Effect`, line {ln['Effect']}; `GrantT`, line "
         f"{ln['GrantT']})", [
            f"**①** an effect needs `LiveO(o)` (line {ln['LiveO']}) for every `o` in `Declared`: a lease, a fresh "
            "heartbeat, a mark within `K` of the sequence. `M_ANYONE` [[red|asks for any one seat]]: ADR-0039 §2 as "
            "accepted. `M_FASTER` [[red|measures the backlog against the mark further ahead]].",
            f"**②** the next round's grant needs every declared seat's mark at the seal (`CoverageOK`, line "
            f"{ln['CoverageOK']}). `M_ANYONE` and `M_ONECOVER` [[red|ask for one seat's]].",
            f"**③** a correlator goes down or comes back (`FlipC`, line {ln['FlipC']}), and nothing waits on it. "
            "`M_CORR` [[red|has an effect also need a correlator up]]."], "teal"),
        (f"An effect the coupling refuses (`RefuseEffect`, line {ln['RefuseEffect']})", [
            "`refusedForUnleased` records the refusal \"for a declared seat that holds no lease, with every other "
            "declared seat live\" (the module's comment)"], "red"),
        ("The state", "teal", [
            ("The round: `round`, `tLive`, `seq`, `seal`", ["the sequence of the round's effects, and the seal each "
                                                            "round ends at"], "teal"),
            ("The declared seats: `oLease`, `fresh`, `mark`", [
                "a seat in `Honest` \"never reports a watermark above what the sequence says exists\"; one outside "
                "\"may report any watermark: it is the colluder of ADR-0039 §5\" (the header)"], "pink"),
            ("Two correlators: `cUp`", ["up or down"], "grey")]),
        ("The flags: `admittedUnlive`, `grantedUncovered`", ["set when an effect is admitted with a declared seat "
                                                             "not live, or a round granted with one short of the "
                                                             "seal"], "grey"),
        [("Read on the flags", ["`NoAdmitWithoutEveryObserver`, `NoGrantWithoutEveryCoverage`"], "record"),
         ("Read on the state", ["`UnreadBoundedEach`, `CorrelatorNeverGates`"], "state")],
        {"ask": "an effect", "write": "admits", "act": "sets"},
        "**Key.** ① to ③ are the admit, the next round's grant and the correlators. Red marks where each mutation "
        "acts. The dashed red arrow is a refusal. The picture is the diagram's own drawing of the definitions "
        "below; the quoted words are the module's.") + 50

    # ---- the machine
    y = P.band(c, X0, y, "The machine: the seats, `live(o)`, coverage, an effect and its refusal, a heartbeat "
                         "(`DualCoupling.tla`)")
    y = P.machine(c, X0, y, WW, mod, [
        [("The rounds, the correlators and the start", ["Rounds", "Corrs", "Init"],
          [f"`CONSTANTS Mut, K, R, MaxRound, Declared, Honest` (line {M.line_of(mod, r'^CONSTANTS Mut')}). TLC's "
           f"defaults: {L.defaults_text(ev)}."], "grey"),
         ("A seat is live, the two mutated forms, and what an effect needs",
          ["LiveO", "Ahead", "LiveFaster", "ObserverLive", "EffectAllowed"], [], "teal"),
         ("Coverage, and the next round's grant", ["Covered", "CoverageOK", "GrantT"], [], "teal")],
        [("An effect, and an effect refused", ["Effect", "RefuseEffect"], [], "teal"),
         ("The round's end, and a heartbeat", ["EndRoundT", "Exists", "Heartbeat"], [], "pink"),
         ("Stale, the seats' leases, a correlator, and `Next`", ["Stale", "GrantO", "EndO", "FlipC", "Next", "Spec"],
          ["No fairness: safety only."], "grey")],
    ]) + 50

    # ---- the properties
    y = P.band(c, X0, y, "The four properties, and how each is shown")
    y += L.properties_table(c, X0, y, WW, ev, hp, extra,
                            lambda s: "ADR-" + s if s and s[0].isdigit() else s) + 14
    y += c.para(X0, y, WW, "The header writes the sections as \"0081 §3\" and \"0039 §4\": ADR-0081 §3 is Proposed, "
                "ADR-0039 §4 is accepted. A row is red where the theorem excludes a mutation that no TLC row has "
                "break the property. `CorrelatorNeverGates` here is this module's: `Coupling.tla` defines the same "
                "name (checked at build time).", 13.5, "muted") + 50

    # ---- the mutations
    y = P.band(c, X0, y, "The mutations: what each does, what the header says must fail, and what TLC has it break")
    y += L.mutations_table(c, X0, y, WW, ev, PROPS, says, BREAKS) + 14
    y += c.para(X0, y, WW, "For every mutation the header's \"must fail\" list is what TLC has it break at the "
                f"defaults (compared at build time, both ways). \"{R_FASTER}\" \"{R_FOURTH}\" (ADR-0081 §9; the "
                f"header's entry for `M_FASTER` names both properties since {REVISION}.)", 13.5, "muted") + 50

    # ---- the matrix
    y = P.band(c, X0, y, f"Every property by every mutation at the defaults, read from `{res['file'][5:]}`")
    y += L.matrix_table(c, X0, y, WW, ev, PROPS, BREAKS) + 14
    y += c.para(X0, y, WW, f"The defaults: {L.defaults_text(ev)}, so seat 1 is a colluder. Every mutation is run on "
                "every property, and each cell is compared with the diagram's expectation and with its row of "
                f"`{res['rows_file'][5:]}` at build time. On a VIOLATED row the states are those TLC had found when "
                "it stopped.", 13.5, "muted") + 30
    safe, wit, cells, other = L.split(ev, PROPS)
    y += L.rows_table(c, X0, y, WW, safe, {
        "s-none-colluder": "Two declared seats, seat 1 a colluder \"whose watermark is its own assertion\" (ADR-0081 "
                           "§9).",
        "s-none-honest": "Two declared seats, both honest.",
        "s-none-one": "One declared seat: D-0081-1, the archetype as accepted today."},
        "The setting (the rows file's comments, and ADR-0081 §9)", accent="teal", anchor="unmutated") + 24
    y += L.rows_table(c, X0, y, WW, other, {
        "m-anyone-one": "With one seat, \"at least one\" and \"every\" are one predicate (the header): nothing "
                        "breaks.",
        "m-faster-one": "With one seat the mark further ahead is the seat's own.",
        "m-onecover-one": "With one seat, one seat's coverage is every seat's.",
        "m-anyone-honest-admit": "\"the accepted rule fails without a colluder\" (the rows file's comment).",
        "m-anyone-honest-unread": "The same, of the bound for each honest seat.",
        "m-anyone-honest-grant": "The same, of the next round's grant."},
        "What the row is for (the diagram's reading, but where quoted)", accent="red", anchor="other-rows") + 14
    y += c.para(X0, y, WW, f"\"{R_ONE}\" (ADR-0081 §9) The file's last line: \"{res['summary']['line']}\". Its "
                f"expected line is the rows file's, word for word (compared): \"{res['expected']}\"", 13.5,
                "muted") + 50

    # ---- witnesses
    y = P.band(c, X0, y, "Witnesses: each `Never…` property must be VIOLATED unmutated")
    y += L.witnesses_table(c, X0, y, WW, ev, PROPS, WITNESSES) + 14
    y += c.para(X0, y, WW, f"\"{R_WIT}\" (ADR-0081 §9)", 13.5, "muted") + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`, and the run that discharged it")
    y = P.proofs(c, X0, y, WW, ev, None,
                 assumptions_note="`Declared` any set, `Honest` any subset of it") + 14
    y += c.para(X0, y, WW, f"\"{R_PROVED}\" \"{R_CERT}\" (ADR-0081 §9; the counts compared at build time) Of the "
                f"line the run also printed, the record says since {REVISION}: \"{R_ZENON_WHY}\" (ADR-0081 §9; that "
                "the line is the file's only one besides its result is compared at build time.)", 13.5, "muted") + 50

    # ---- what is not proved
    y = P.band(c, X0, y, "What is not proved: the hypotheses each theorem takes, beside the mutations TLC has break "
                         "its property", accent="red")
    y += L.not_proved_table(c, X0, y, WW, ev, PROPS, extra, WHY) + 14
    y += c.para(X0, y, WW, "\"The first three take as hypothesis only the mutations that break them, as the TLC rows "
                "record them (DualCoupling-results-2026.12.02.txt). The fourth takes two more than the rows "
                "record.\" (the proof module's header; compared at build time, theorem by theorem). TLC's HOLDS is "
                "of two declared seats at the defaults, and a theorem is of every set of seats: under those two "
                "mutations the property is checked at one size and proved at none.", 13.5, "muted") + 50

    # ---- the scan
    y = P.band(c, X0, y, "The scan for the prover's two unsound cases: the file's figures, and the drafter's reading")
    y += L.scan_table(c, X0, y, WW, ev, sc) + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The reading is the drafter's (ADR-0081 §9, Proposed)", [
            f"\"{R_SCAN}\"",
            "The file gives the count and the lines. The build finds each line to be the `BY` of a top-level QED "
            "step. That each is \"the step's primed goal\" is the drafter's reading, which no file records."],
         "amber", {}),
        ("A run the record reports, with no results file", [
            f"\"{R_KIT}\" \"{R_KIT_RUN}\" (ADR-0081 §9, the second sentence added at {REVISION})",
            "No file in the tree records that run, as the record says, so nothing here compares it."], "red", {}),
    ], size=13.5) + 50

    # ---- the drops
    y = P.band(c, X0, y, "Each mutation hypothesis of a lemma, dropped: the prover then fails the lemma "
                         f"(`{DROPS[5:]}`)")
    y += L.drop_table(c, X0, y, WW, ev, dr) + 14
    y += c.para(X0, y, WW, f"\"{R_NEEDED}\" \"{R_NEEDED_R3}\" (ADR-0081 §9, {REVISION}) Counted at build time in the "
                "proof module and compared with the file, both ways: the `Next…` lemmas that take a mutation "
                f"hypothesis are {len([n_ for n_ in HYP if n_.startswith('Next')])} and carry "
                f"{sum(k for n_, k in HYP.items() if n_.startswith('Next'))}, `EffectEnabled` "
                f"{HYP['EffectEnabled']}, which is R3's {N_STEP}, and `CorrValid` {HYP['CorrValid']}: {N_HYP}. "
                "The record names the three; the fourth lemma of a step, `NextShape`, takes none. A "
                "failed obligation is the prover not finding a proof without the hypothesis. The file's driver "
                f"says of itself: \"{DROP_NOT}\" (`{L.DROP_RUNNER}`)", 13.5, "muted") + 50

    # ---- the condition
    y = P.band(c, X0, y, "ADR-0081 §9, the ratification condition: seven items, and where each stands",
               status="proposed")
    y += L.condition_table(c, X0, y, WW, REC, COND, CONDITION, "ADR-0081 §9") + 14
    y += c.para(X0, y, WW, f"The first item gained a sentence at {REVISION}: \"{R_FIVE}\" (ADR-0081 §9) Each of the "
                "five records has that revision as its last History row (compared at build time). ADR-0054 and "
                "ADR-0055 are Proposed; the entries on ADR-0039, ADR-0037 and ADR-0024 are pending, and not applied.",
                13.5, "muted") + 50

    # ---- what is owed
    y = P.band(c, X0, y, "What is owed")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("No rows in the binding, and the record owes them", [
            f"`{P.PREMISES[5:]}`'s theorem table has no row whose \"Checked in\" names `DualCoupling.tla` (checked "
            f"at build time). Since {REVISION} ADR-0081 names them among what it owes: \"rows for it in "
            "`spec/theorem-premise-binding.md`\" (Open obligations)."], "red", {}),
        ("The record's open obligation on the module", [
            f"\"{R_OPEN}\" (ADR-0081, Open obligations)",
            f"{REVISION} changed the line: a proof is no longer owed, and rows in the binding are. Build's "
            f"promotion is still not in the module: \"{R_STILL}\" (ADR-0081 §9)"], "amber", {}),
        ("Not re-encoded, not built", [
            f"The Lean results the family draws (`{M.LEAN_LATER[10:]}`) do not name the module (checked at build "
            "time).", "\"nothing is built\" (ADR-0081, Status note)."], "grey", {}),
    ], size=13.5) + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `DualCoupling.tla` is drawn")
    y = L.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    P.digests(c, X0, y, WW, ev, extra=[
        (rel, sha, "ADR-0081 §9") for rel, sha in CITES.items() if rel not in ev["sha"]],
        note="ADR-0081 §9 cites the module, the rows file, the three results files, the proof module, the scan and "
             "the drop results by digest, each compared at build time.")
    return c
