"""I18 — `Correlator.tla`, the correlator's detection function: ADR-0051's ratification condition (§10), drawn whole
from the module's own text and every results file about it. Three of the record's five correlations (`carried-label`,
`shared-ingress`, `marked-past`) as folds over facts, with ghost truth for which bytes are really an attacker's.
Eight properties; eight mutations, each run against what the header says it must break; seven witnesses in eight
rows; checked by TLC, proved and certified by TLAPS.

ADR-0051 is Proposed, at R5. R4 and R5 (2026.12.02) depend on ADR-0080 and ADR-0081, both Proposed: R4 names a sixth
correlation, `planted-past`, as ADR-0080's, and says §10's module has no planted record. The module is unchanged
(the bytes §10 cites at R2), so the sixth correlation is drawn only as what the record now says, never as part of
this module. `spec/Planting.tla`, ADR-0080's module, also defines a witness `NeverNamed`; the names on this diagram
are `Correlator.tla`'s (MODULE_FILES).

Built on modpage.py's bands (family I). Every row's verdict and constants, the header's "must break" lists, the
hypotheses of the proof module's theorems and ADR-0051 §10's figures and digests are compared with the files at
build time. Three findings are drawn: §10's "one send" beside the row run with two; §2's "(Proposed)" for two
records since ratified; and two witnesses whose comments say more than their violation shows."""
import re

import lib
import modules as M
import modpage as P
from lib import Canvas

ID, SLUG = "I18", "correlator"
NAME = "Correlator"
MODULE_FILES = ("spec/Correlator.tla", "spec/Correlator_proof.tla")
W = 3400

REC = "decisions/ADR-0051.md"
PLANTING = "spec/Planting.tla"
H, X = "HOLDS", "COUNTEREXAMPLE"
# the record's Status line and the tags of its History, as read on 2026.12.02
STATUS_LINE = "**Status:** Proposed · 2026.10.04"
HISTORY = ["—", "R1", "R2", "R3", "R4", "R5"]
HISTORY_HEAD = ["Tag", "Kind", "Change", "Source", "State"]
# the records R4, R5 and §10 lean on, and the first words of each one's Status line
OTHER_STATUS = {"decisions/ADR-0080.md": "**Status:** Proposed · 2026.12.02",
                "decisions/ADR-0081.md": "**Status:** Proposed · 2026.12.02",
                "decisions/ADR-0047.md": "**Status:** Accepted (genesis) · 2026.10.05",
                "decisions/ADR-0049.md": "**Status:** Accepted (genesis) · 2026.10.05"}
PROPS = ["CarriedCoversSplitPath", "FindingHasEvidence", "IngressReachIsShared", "SilenceIsCounted",
         "MissIsOnACorrelation", "HonestNeverCharged", "StoreWithinRecord", "LagNeverGates"]
# every row of the results file: (Mut, property, Stores, MaxSends, MMiss, verdict)
EXPECT_ROWS = {
    "none-safe": ("none", "Safe", 1, 1, 1, H), "none-safe2": ("none", "Safe", 2, 1, 1, H),
    "rs-carried": ("M_ROUNDSCOPE", "CarriedCoversSplitPath", 1, 1, 1, X),
    "oh-carried1": ("M_ONEHOP", "CarriedCoversSplitPath", 1, 1, 1, H),
    "oh-carried2": ("M_ONEHOP", "CarriedCoversSplitPath", 2, 1, 1, X),
    "bare-evidence": ("M_BARE", "FindingHasEvidence", 1, 1, 1, X),
    "bare-charged": ("M_BARE", "HonestNeverCharged", 1, 1, 1, X),
    "domain-reach": ("M_DOMAIN", "IngressReachIsShared", 1, 1, 1, X),
    "self-silence": ("M_SELF", "SilenceIsCounted", 1, 1, 1, X),
    "tier-miss": ("M_TIERLESS", "MissIsOnACorrelation", 1, 1, 1, X),
    "tier-charged": ("M_TIERLESS", "HonestNeverCharged", 1, 1, 1, X),
    "keep-store": ("M_KEEP", "StoreWithinRecord", 1, 1, 1, X),
    "keep-lost": ("M_KEEP", "NeverLostTaint", 1, 1, 1, H),
    "couple-lag": ("M_COUPLE", "LagNeverGates", 1, 1, 1, X),
    "w-split": ("none", "NeverSplitFound", 1, 1, 1, X), "w-clean": ("none", "NeverFoundClean", 1, 1, 1, X),
    "w-shared": ("none", "NeverSharedTwo", 1, 1, 1, X), "w-miss": ("none", "NeverMiss", 1, 1, 1, X),
    "w-named": ("none", "NeverNamed", 1, 1, 1, X), "w-named2": ("none", "NeverNamed", 1, 2, 2, X),
    "w-lost": ("none", "NeverLostTaint", 1, 1, 1, X), "w-erased": ("none", "NeverErasedARow", 1, 1, 1, X)}
# what the module's header says each mutation must break
MUST_BREAK = {
    "M_ROUNDSCOPE": ["CarriedCoversSplitPath"], "M_ONEHOP": ["CarriedCoversSplitPath"],
    "M_BARE": ["FindingHasEvidence", "HonestNeverCharged"], "M_DOMAIN": ["IngressReachIsShared"],
    "M_SELF": ["SilenceIsCounted"], "M_TIERLESS": ["MissIsOnACorrelation", "HonestNeverCharged"],
    "M_KEEP": ["StoreWithinRecord"], "M_COUPLE": ["LagNeverGates"]}
ONEHOP_SAYS = "Must break CarriedCoversSplitPath, and only with two targets."
SAFE_STATES = {"none-safe": 2285708, "none-safe2": 67422620}     # ADR-0051 §10's two figures
WITNESS_PROPS = 7                                                  # "seven witnesses are reached", in eight rows
# ADR-0051 §10 ⟨R2⟩ ⟨R3⟩, as the record cites the files
CITES = {"spec/Correlator.tla": "351b4159e0e298d9", "spec/Correlator-results-2026.10.04.txt": "58ca6d4d27754745",
         "spec/Correlator_proof.tla": "5dc0e337ead963dd",
         "spec/Correlator-proof-results-2026.10.04.txt": "9f20a44f783dfd92",
         "spec/Correlator-proof-cert-results-2026.10.04.txt": "48eaeb0ed25ceb1a"}
CITED_AT = {"spec/Correlator-results-2026.10.04.txt": "ADR-0051 §10 ⟨R2⟩",
            "spec/Correlator-proof-results-2026.10.04.txt": "ADR-0051 §10 ⟨R3⟩",
            "spec/Correlator-proof-cert-results-2026.10.04.txt": "ADR-0051 §10 ⟨R3⟩"}
MET_SAYS = ("22 rows: two Thinkers, two correlators of which one is honest, two rounds, one send, and one or two "
            "shared targets. Eight properties hold (2,285,708 states with one target and 67,422,620 with two); eight "
            "mutations each break what the module says they must; seven witnesses are reached.")
NAMES_SAYS = ("The module names the last property here `LagNeverGates`, with the mutation `M_COUPLE`, and adds two: "
              "`MissIsOnACorrelation` and `HonestNeverCharged`.")
CHANGED_SAYS = ("**It changed the record in three places**: `out(a)` (§2; `M_ONEHOP` breaks only with two targets), "
                "the tier rule for misses (§2; `M_TIERLESS`), and the hole erasure opens (§6; the witness "
                "`NeverLostTaint` is reached, and is unreachable under `M_KEEP`).")
CONDITION_SAYS = "`CarriedCoversSplitPath` therefore carries the condition \"by a chain whose facts are still held\"."
PROVED_SAYS = ("455 obligations, no assumption on the constants: all eight invariants hold for every set of "
               "Thinkers, targets and correlators and every bound, each under the mutations that break it as its "
               "only hypothesis.")
SCRATCH_SAYS = "Each hypothesis was dropped in a scratch copy and the prover failed each time."
NOT_MET_SAYS = ("**Not met:** `probe-then-use` and `distance-drift` are not in the module, which carries one label, "
                "so F1, F3 and handles are outside it too; the horizon is modelled only as erasure is; the judgment "
                "tier is one action; a finding never clears. The module carries the fold's value in its state and "
                "models a correlator's lag as when it reports, so it does not show that an implementation computes "
                "the fold.")
CERT_SAYS = ("Of the 455 obligations, 286 are closed by `tlapm` with no backend, 158 by cvc5 with a proof ethos "
             "accepted, and 1 by Zenon with Isabelle checking it. The 10 temporal steps rest on LS4, which no "
             "checker confirms")
# §10's five items, by their first words; only the third carries a Met line
ITEMS = ["**The dependent entries are drafted**", "**ADR-0047 and ADR-0049 are ratified first, or `carried-label` is "
         "left out**", "**A module states the properties and its mutations break them**", "**The reference**",
         "**A reader who is not the drafter**"]
STALE_SAYS = "| **`carried-label`** | The floor's F1 to F3, with labels carried across rounds and cells through " \
             "shared targets | ADR-0047, ADR-0049 (Proposed) |"
OWED = ["**Rows for `spec/Correlator.tla` in `spec/theorem-premise-binding`.**",
        "**`probe-then-use` and `distance-drift` in a module**, and `carried-label` over ADR-0047's whole floor "
        "minimum.",
        "**The hole erasure opens** (§6): whether a target's taint may be kept as a fact that names no round."]
# R4 and R5, 2026.12.02
R4_SAYS = ("⟨R4⟩ **A sixth correlation, `planted-past`, is ADR-0080's** (Proposed), and it takes a row in the table "
           "above only with that record.")
R4_FOLD = ("It is a fold over miss facts the mechanism writes: one for each planted record that an Observer's mark "
           "passed by `g_plant` with no finding citing it (ADR-0080 §3).")
R4_ASIDE = ("**`marked-past` and `shared-ingress` set aside a finding that cites only planted records** (ADR-0080 "
            "§3).")
R4_END = ("The title's and §1's \"five\" are not changed by this revision, and §10's module has no planted record.")
R4_STATE = "| R4 | Revision (dependent on ADR-0080, Proposed) |"
R5_SAYS = ("⟨R5⟩ **Two correlators is ADR-0081's archetype value as well** (its §4, Proposed), which adds that the "
           "two are of different lineages where each holds a model. D-0051-2 is unchanged. What makes two facts-only "
           "correlators independent is open there and here (finding 5).")
R5_STATE = "| R5 | Revision (dependent on ADR-0081, Proposed) |"
DRAFTED = "Drafted 2026.12.02 by the assistant at the custodian's direction, not reviewed"
THREE_SAYS = ("This module carries three of the five correlations: `carried-label`, `shared-ingress` and "
              "`marked-past`.")
HYP_SAYS = "Each theorem takes as hypothesis only the mutations that break it."
PROOF_HEAD = ["CarriedCoversSplitPath rests on two: `Ghost`", "and `HonestFolded`, that",
              "HonestNeverCharged adds `CitedFired`", "StoreWithinRecord adds `ErasedArePast`",
              "LagNeverGates is true in every state and needs no induction."]
PLACEHOLDER_SAYS = "| `m_miss` | **2** (PLACEHOLDER) |"
ONEHOP_TRACE = ("a cell tainted through one shared target writes to a second, and a clean cell reads the second and "
                "sends")
NOT_ENCODED_SAYS = ("**The modules not yet encoded**: `RunCoupling`, `RunConfinement`, `Labels`, `ToolList`, "
                    "`Operators`, `Correlator`,")
# where the section each property states is read from (the header names none): ADR-0051 §10's list, and its Met line
NAMED = "ADR-0051 §10, named in the condition"
SECTION = {
    "CarriedCoversSplitPath": NAMED + "; ⟨R2⟩ adds \"by a chain whose facts are still held\"",
    "FindingHasEvidence": NAMED, "IngressReachIsShared": NAMED, "SilenceIsCounted": NAMED,
    "MissIsOnACorrelation": "Not in the condition's list: the module \"adds two\" (ADR-0051 §10 ⟨R2⟩)",
    "HonestNeverCharged": "Not in the condition's list: the module \"adds two\" (ADR-0051 §10 ⟨R2⟩)",
    "StoreWithinRecord": NAMED,
    "LagNeverGates": "ADR-0051 §10 asks that `CorrelatorNeverGates` (`Coupling.tla`) still hold; the module names "
                     "its own ⟨R2⟩"}
IN_CONDITION = ["CarriedCoversSplitPath", "FindingHasEvidence", "IngressReachIsShared", "SilenceIsCounted",
                "StoreWithinRecord", "CorrelatorNeverGates"]
ELSEWHERE = ["E1", "E3", "H2", "H3", "H4"]


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


def _para(hc, start):
    """The header's paragraph that starts with `start`, joined, up to the empty line."""
    i0 = [i for i, ln in enumerate(hc) if ln.strip().startswith(start)]
    _need(len(i0) == 1, f"the header's paragraph {start!r}: re-read spec/Correlator.tla's header")
    out = []
    for ln in hc[i0[0]:]:
        if not ln.strip():
            break
        out.append(ln.strip())
    return " ".join(out)


def _variant(r):
    """A row's variant: its mutation, and the second target where the row has one."""
    return r["mut"] + (", Stores=2" if r["params"]["Stores"] == "2" else "")


def _consts(r):
    p = r["params"]
    return f"`Stores={p['Stores']}` · `MaxSends={p['MaxSends']}` · `MMiss={p['MMiss']}`"


def build():
    ev = M.evidence(NAME)
    mod, prf = ev["files"]["module"], ev["files"]["proof"]
    res = ev["tlc"]
    rows = res["rows"]
    by = {r["name"]: r for r in rows}
    # ---- the module against its results
    got = {r["name"]: (r["mut"], r["prop"], int(r["params"]["Stores"]), int(r["params"]["MaxSends"]),
                       int(r["params"]["MMiss"]), r["verdict"]) for r in rows}
    _need(got == EXPECT_ROWS, f"the file's rows: {sorted(set(got.items()) ^ set(EXPECT_ROWS.items()))}")
    _need(f"{len(rows)} rows" in res["head"][0] and "Corrs = {c1, c2} · Honest = {c1}" in res["head"][2]
          and "Thinkers = {t1, t2}" in res["head"][2] and "MaxRound = 2" in res["head"][2], "the file's header lines")
    head_muts = M.header_mutations(mod)
    hm = dict(head_muts)
    _need([m for m, _ in head_muts][1:] == list(MUST_BREAK) == M.mutations(res),
          "the mutations: the header's, the results file's and MUST_BREAK differ")
    _need(hm["none"] == "ADR-0051 as revised at R2.", "the header's line for Mut = none")
    hp = M.header_properties(mod)
    _need([p for p, _, _ in hp] == PROPS == list(SECTION), "the header's properties: re-read the header and SECTION")
    for mt, props in MUST_BREAK.items():
        run = [r for r in rows if r["mut"] == mt and not r["prop"].startswith("Never")]
        _need(sorted({r["prop"] for r in run}) == sorted(props), f"{mt} is run on other properties than MUST_BREAK's")
        _need(sorted({r["prop"] for r in run if r["verdict"] == X}) == sorted(props), f"{mt} does not break {props}")
        _need([r["name"] for r in run if r["verdict"] == H] == (["oh-carried1"] if mt == "M_ONEHOP" else []),
              f"{mt}: a row that holds where the header says it must break")
        _need(all(p in hm[mt] for p in props) and not [p for p in PROPS if p in hm[mt] and p not in props],
              f"the header's text for {mt} names other properties than MUST_BREAK")
    _need(hm["M_ONEHOP"].endswith(ONEHOP_SAYS), "the header's \"only with two targets\" for M_ONEHOP")
    _need({r["name"]: r["states"] for r in rows if r["prop"] == "Safe"} == SAFE_STATES, "Safe's two runs, and states")
    ws = M.witnesses(res)
    never = sorted(set(re.findall(r"^(Never\w+) ==", M.text(mod), re.M)))
    _need(sorted({r["prop"] for r in ws}) == never and len(never) == WITNESS_PROPS and all(r["verdict"] == X
                                                                                         for r in ws),
          f"the {WITNESS_PROPS} witnesses the module defines are not each reached unmutated")
    # ---- the proof module's hypotheses: each theorem excludes exactly the mutations that break its property
    for p in PROPS:
        t = P.theorem_for(ev, p)
        _need(t is not None, f"no theorem states {p}")
        _need(sorted(re.findall(r'"(M_\w+)"', t["assume"] or "")) == sorted(m for m in MUST_BREAK
                                                                            if p in MUST_BREAK[m]),
              f"{t['name']}'s hypothesis does not exclude exactly the mutations that break {p}")
    prf_text = re.sub(r"\s*\*\)\n\(\*\s*", " ", M.text(prf))
    _need(HYP_SAYS in prf_text and all(x in prf_text for x in PROOF_HEAD),
          "the proof module's header on its hypotheses and its inductive invariants")
    # ---- the record
    raw = M.text(REC)
    rec = re.sub(r"\s+", " ", raw)
    _need(STATUS_LINE in raw.split("\n"), "ADR-0051's Status line moved: re-read it, and this diagram's status pills")
    _need([r[0] for r in P.md_table(REC, HISTORY_HEAD)] == HISTORY, "ADR-0051's History gained or lost a row")
    for rel, first in OTHER_STATUS.items():
        _need([ln for ln in M.text(rel).split("\n") if ln.startswith("**Status:**")][0].startswith(first),
              f"{rel}'s Status line moved: re-read what this diagram says of it")
    for says, what in ((MET_SAYS, "§10 Met line"), (NAMES_SAYS, "§10 sentence on the names"),
                       (CHANGED_SAYS, "§10 three places"), (CONDITION_SAYS, "§10 condition"),
                       (PROVED_SAYS, "§10 Proved line"), (SCRATCH_SAYS, "§10 scratch copies"),
                       (NOT_MET_SAYS, "§10 Not met"), (CERT_SAYS, "§10 certified run"), (R4_SAYS, "§2 ⟨R4⟩"),
                       (R4_FOLD, "§2 ⟨R4⟩ fold"), (R4_ASIDE, "§2 ⟨R4⟩ setting aside"), (R4_END, "§2 ⟨R4⟩ last line"),
                       (R4_STATE, "History R4"), (R5_SAYS, "§9 ⟨R5⟩"), (R5_STATE, "History R5"),
                       (STALE_SAYS, "§2 row for carried-label"), (PLACEHOLDER_SAYS, "§2 placeholder for m_miss"),
                       (ONEHOP_TRACE, "§2 trace under M_ONEHOP")) + tuple((o, "open obligation") for o in OWED):
        _need(says in rec, f"ADR-0051 no longer says its {what} as drawn: re-read it")
    _need(rec.count(DRAFTED) == 2, "the State of ADR-0051's R4 and R5 rows")
    s10 = raw[raw.index("### 10. Ratification condition"):raw.index("## Options considered")]
    items = [ln for ln in s10.split("\n") if ln.startswith("- **")]
    _need(len(items) == len(ITEMS) == 5 and all(re.sub(r"\s+", " ", i_)[2:].startswith(w)
                                                for i_, w in zip(items, ITEMS)),
          "§10's items: re-read the condition, and the card of what is owed")
    third = s10[s10.index(items[2]):s10.index(items[3])]
    _need(s10.count("**Met") == third.count("**Met") == 1 and s10.count("**Not met:**") == 1
          and s10.count("Seen") == 0, "§10 carries a Met line outside the module's item")
    for p in IN_CONDITION:
        _need(f"**`{p}`**" in s10, f"§10 no longer names {p}")
    for rel, sha in CITES.items():
        _need(f"`{sha}`" in rec and M.sha16(rel) == sha, f"ADR-0051 §10's digest of {rel}")
    ce = ev["cert"]
    counts = {r_: n_ for r_, n_, _ in ce["routes"]}
    _need(ev["proof"]["obligations"] == 455 and ev["proof"]["assumptions"] == "none" and
          counts.get("trivial, closed by tlapm with no backend") == 286 and
          counts.get("SMT, proof accepted by ethos") == 158 and ce["ls4"] == 10 and
          counts.get("Zenon, proof checked by Isabelle") == 1,
          "ADR-0051 §10's counts of the proof and certified runs")
    binding = P.md_table(P.PREMISES, P.PREMISE_HEAD)
    _need(not [r for r in binding if "Correlator.tla" in r[1] or "Correlator_proof" in r[1]],
          "the binding now has rows for this module")
    _need(["Coupling.tla" in r[1] for r in binding if r[0] == "`CorrelatorNeverGates`"] == [True],
          "the binding's row for CorrelatorNeverGates is no longer Coupling.tla's")
    _need(not (M.ROOT / "spec/lean/TopakSpec/Correlator.lean").exists(), "there is now a Lean re-encoding: draw it")
    _need(NOT_ENCODED_SAYS in re.sub(r"\s+", " ", M.text("decisions/ADR-0053.md")),
          "ADR-0053's open obligation no longer lists Correlator as not encoded in Lean")
    # ---- the module has no planted record, and no lineage; Planting.tla has a NeverNamed of its own
    both = (M.text(mod) + M.text(prf)).lower()
    _need("plant" not in both and "lineage" not in both,
          "the module now names a planted record or a lineage: R4's and R5's cards no longer hold")
    pn, _ = M.definition(PLANTING, "NeverNamed")
    nn, _ = M.definition(mod, "NeverNamed")
    hc = M.header_comment(mod)
    head = " ".join(ln.strip() for ln in hc)
    _need("ADR-0051 (Proposed)" in head and THREE_SAYS in head and "ADR-0051, Proposed 2026.10.04" in res["head"][0],
          "the module's header or the results file's title")
    ghost = _para(hc, "The mechanism sees labels.")
    floor = _para(hc, "The floor is ADR-0047's F2")
    fold = _para(hc, "The fold's value is carried")
    notm = _para(hc, "Declared premises, not modelled:")

    c = Canvas(ID,
               "`Correlator.tla`: three of ADR-0051's five correlations as folds over facts. A send made on an "
               "attacker's bytes through shared targets is found while the facts are held, every finding has its "
               "evidence, a correlator's silence is counted, and its lag gates nothing. Eight properties, eight "
               "mutations: checked by TLC, proved and certified by TLAPS",
               "The module ADR-0051 §10 asks for, drawn from its own text and from every results file about it, all "
               "read at build time: the Thinkers, the floor and the shared targets; the fold's value, carried in the "
               "state; the correlators' reports, marks and misses; the eight properties, the first over ghost truth "
               "(which bytes are really an attacker's, which no correlator reads); every row of the results file "
               "beside what the header says each mutation must break; the witnesses; ADR-0051 §10's figures and "
               "digests, compared; every theorem and lemma; and the certified run. **What is checked or proved here "
               "is of the module, for every set of Thinkers, targets and correlators in the proofs and at the "
               "constants each row names in TLC, and not of the reference.** **ADR-0051 is Proposed**, at R5. Its "
               "R4 and R5 (2026.12.02) name a sixth correlation, `planted-past`, as ADR-0080's, itself Proposed: "
               "the module is unchanged and has no planted record, so that correlation is drawn here only as what "
               "the record says.",
               W,
               f"spec/Correlator.tla (its header, every definition); spec/Correlator_proof.tla (its header, every "
               f"THEOREM and LEMMA); {res['file']}; {ev['files']['proof_results']}; {ev['files']['cert']}; "
               f"{P.PREMISES} (its theorem table); ADR-0051 Status, §2 (R2, R4), §6, §9 (R5), §10 (R2, R3), Open "
               f"obligations, History; the Status lines of ADR-0047, ADR-0049, ADR-0080 and ADR-0081; ADR-0053, Open "
               f"obligations; {PLANTING} (that it defines `NeverNamed`, nothing more). Every file read at the pin "
               f"its links open, and checked equal to the tree",
               state=lib.STATE_1202)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    y = P.status_strip(c, X0, X1, y, P.status_items(ev, [("ADR-0051", "proposed", "at R5")], tail=[
        ("Lean", ("Not re-encoded in Lean · ADR-0053, Open obligations", "grey", "2 3"), ""),
        ("Rows in the premise binding", ("Owed · ADR-0051, Open obligations", "red", "6 4"), ""),
        ("The sixth correlation, ADR-0080's", "proposed", "not in this module")]))
    y += c.para(X0, y, WW, P.WORDS, 14.5, "muted") + 34

    # ---- the picture
    ln = {n_: M.definition(mod, n_)[0] for n_ in ("Read", "Touch", "Send", "Erase", "Report", "Pass", "Propagate",
                                                  "Name", "ObsFind", "Blocked")}
    y = P.band(c, X0, y, "The mechanism, as the module states it: the floor sees one round, a shared target carries "
                         "the label past it, and a correlator folds the facts after the admit")
    y = P.flow_picture(
        c, X0, y, WW,
        ("Two Thinkers, round by round", [
            f"`Read` (line {ln['Read']}): an item from outside, delivered clear and labelled `untrusted`; whether "
            f"it really is an attacker's is ghost truth",
            "`EndRound`: the next round begins with an empty context"], "green"),
        (f"The floor, and the shared targets (`Send`, line {ln['Send']}; `Touch`, line {ln['Touch']})", [
            "**①** a send is refused once the round's own `clearU` holds `untrusted`: ADR-0047's F2 with every "
            "input a literal. Every send in `sends` passed the floor.",
            "**②** a call on a shared target is not refused. It writes what the caller holds and returns what the "
            "target holds, and the fold records that it carried the label (`writes`). `M_ONEHOP` [[red|carries the "
            "mechanism's own value and not the effective one]]; `M_ROUNDSCOPE` [[red|records nothing]]; `M_COUPLE` "
            "[[red|makes the call wait for a correlator that has caught up]].",
            f"**③** an ended round is erased (`Erase`, line {ln['Erase']}) and the store drops the rows keyed by "
            f"it; the targets it wrote to are not erased. `M_KEEP` [[red|leaves the rows]]."], "teal"),
        None,
        ("The facts, and the fold's value carried in the state", "teal", [
            ("The admitted sends: `sends`", ["each with what was true when it was admitted: `eff`, the fold's "
                                             "value, and as ghost truth `tainted` and `lost`"], "grey"),
            ("The fold state: `writes`, `delivered`, `effU`", ["keyed by round (ADR-0051 §6): the calls that "
                                                               "carried the label to a target, and which item was "
                                                               "delivered to whom"], "teal"),
            ("Ghost truth: `tainted`, `storeTaint`, `lost`, `forgot`", ["which bytes are really an attacker's, and "
                                                                        "whether the facts of their path have been "
                                                                        "dropped. No correlator reads it."],
             "grey")]),
        ("The correlators: `marked`, the findings, `misses`", [
            f"**④** `Report` (line {ln['Report']}): `carried-label` fires on a send whose `eff` holds, citing it. "
            f"`M_BARE` [[red|needs no condition]].",
            f"`Pass` (line {ln['Pass']}): the mark passes in silence, and a send another correlator found is a "
            f"miss. `M_SELF` [[red|counts none]].",
            f"`ObsFind` (line {ln['ObsFind']}): a cell Observer finds against an item, a judgment. `M_TIERLESS` "
            f"[[red|charges it to every correlator as a miss]]. `Propagate` (line {ln['Propagate']}): "
            f"`shared-ingress` names everyone delivered that item. `M_DOMAIN` [[red|names the domain]].",
            f"`Name` (line {ln['Name']}): `marked-past` names a correlator whose misses reach `MMiss`."], "pink"),
        [("ADR-0051 §10, read on the findings, the marks and the misses", [
            "`CarriedCoversSplitPath`, `FindingHasEvidence`, `IngressReachIsShared`, `SilenceIsCounted`, "
            "`MissIsOnACorrelation`, `HonestNeverCharged`"], "record"),
         ("ADR-0051 §10, read on the store and on a call", ["`StoreWithinRecord`, `LagNeverGates`"], "state")],
        {"ask": "acts", "write": "facts", "act": "④ folds"},
        f"**Key.** ① to ③ are the Thinkers' calls and erasure; ④ a correlator, after the admit. A finding that "
        f"names a Thinker blocks it (`Blocked`, line {ln['Blocked']}): detection stops the next call, not this "
        f"one. Three correlations are here, `carried-label`, `shared-ingress` and `marked-past`; `probe-then-use` "
        f"and `distance-drift` are not (the header), and neither is ADR-0080's `planted-past`. Red marks where each "
        f"mutation acts. The picture is the diagram's own drawing of the definitions below.") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("Ghost state (the header)", [ghost], "teal", {}),
        ("The floor, and a call to a shared target (the header)", [floor], "brown", {}),
        ("The fold's value, and a correlator's lag (the header)", [fold], "teal", {}),
        ("Declared premises, not modelled (the header)", [notm], "red", {}),
    ], size=13.5) + 50

    # ---- the machine
    y = P.band(c, X0, y, "The machine: the Thinkers' calls, erasure, the cell Observers and the correlators "
                         "(`Correlator.tla`)")
    cl = M.line_of(mod, r"^CONSTANTS Mut, Thinkers, Stores, Corrs, Honest, MaxRound, MaxSends, MMiss$")
    y = P.machine(c, X0, y, WW, mod, [
        [("The item, and the start", ["Items", "Init"],
          [f"`CONSTANTS Mut, Thinkers, Stores, Corrs, Honest, MaxRound, MaxSends, MMiss` (line {cl})"], "grey"),
         ("What the fold holds, and who a finding blocks", ["Carried", "Blocked", "Has", "Had"], [], "teal"),
         ("An outward read", ["Read"], [], "green"),
         ("What a call carries, and a call on a shared target", ["Out", "Touch"], [], "teal")],
        [("An outward call, past the floor", ["Send"], [], "teal"),
         ("The end of a round", ["EndRound"], [], "green"),
         ("Erasure (ADR-0006; ADR-0051 §6)", ["Erase"], [], "brown"),
         ("A cell Observer's finding: a judgment", ["ObsFind"], [], "pink")],
        [("The fold `carried-label`: a correlator reports, or its mark passes in silence", ["Report", "Pass"], [],
          "pink"),
         ("The fold `shared-ingress`", ["Propagate"], [], "pink"),
         ("The fold `marked-past`", ["MissesOf", "Name"], [], "pink"),
         ("The steps, and the specification", ["Next", "Spec"], ["No fairness: safety only."], "grey")],
    ]) + 50

    # ---- the properties
    y = P.band(c, X0, y, "The eight properties, and how each is shown")
    y = P.properties(c, X0, y, WW, ev, [(p, SECTION[p], w) for p, _, w in hp], key=_variant) + 14
    y += c.para(X0, y, WW, "The header names no section for any property, only \"its ratification condition "
                "(§10)\"; the second column is read from ADR-0051 §10, which asks for \"at least\" six and whose Met "
                f"line says: \"{NAMES_SAYS}\" In the fifth column `M_ONEHOP, Stores=2` is that mutation with two "
                "shared targets: with one it breaks nothing.", 13.5, "muted") + 50

    # ---- the mutations
    y = P.band(c, X0, y, "The mutations: what each does, and what the header says it must break")
    lines = M.text(mod).split("\n")
    mrows = []
    for mt in MUST_BREAK:
        at = M.code_lines_with(mod, f'"{mt}"')
        _need(at, f"{mt} acts on no line of code")
        lem = [s for s in ev["statements"] if s["kind"] == "LEMMA" and f'"{mt}"' in (s["assume"] or "") + s["prove"]]
        mrows.append([f"`{mt}`", hm[mt], "; ".join(f"`{M.enclosing(mod, n_)}`, line {n_}: {P.code(lines[n_ - 1])}"
                                                   for n_ in at),
                      ", ".join(f"`{p}`" for p in MUST_BREAK[mt]) +
                      (", with two targets only" if mt == "M_ONEHOP" else ""),
                      "; ".join(f"`{s['name']}`" for s in lem) or "—"])
    y += c.table(X0, y, [("Mutation", 200, {}), ("What it does (the module's header)", 800), ("Where it acts", 940),
                         ("Must break (the header), and does (TLC)", 500),
                         ("The proof module's lemmas that name it", WW - 2440)],
                 mrows, size=13, accent="red", anchor="mutations") + 50

    # ---- the rows
    y = P.band(c, X0, y, f"Every row that is not an unmutated witness, read from `{res['file'][5:]}`")
    says = {"none-safe": "The eight properties, as their conjunction `Safe`, with one shared target.",
            "none-safe2": "The same, with two shared targets.",
            "oh-carried1": "[[amber|Holds]], as the header says: \"and only with two targets\".",
            "oh-carried2": f"Must break, with two targets: \"{ONEHOP_TRACE}\" (ADR-0051 §2 ⟨R2⟩).",
            "keep-lost": "Not a property but a witness, run under the mutation: with the rows kept, the hole erasure "
                         "opens is \"unreachable under `M_KEEP`\" (ADR-0051 §10 ⟨R2⟩)."}
    mrows = []
    for r in rows:
        if r["mut"] == "none" and r["prop"].startswith("Never"):
            continue
        tint = "red" if r["verdict"] == X else ("amber" if r["name"] in ("oh-carried1", "keep-lost") else "grey")
        mrows.append({"cells": [f"`{r['name']}`", f"`{r['mut']}`", _consts(r), f"`{r['prop']}`",
                                ("[[red|COUNTEREXAMPLE]]" if r["verdict"] == X else "**HOLDS**") +
                                f" · {P.n(r['states'])} states",
                                says.get(r["name"], "Must break (the header), and does.")], "accent": tint})
    _need(len(mrows) == len(rows) - len(ws) and not [k for k in says if k not in by], "the rows drawn")
    y += c.table(X0, y, [("Row", 200, {}), ("`Mut`", 220), ("The row's constants", 470), ("Property", 330),
                         ("TLC", 400), ("What the header says of it, and the diagram's reading", WW - 1620)],
                 mrows, size=13.5, anchor="matrix") + 14
    y += c.para(X0, y, WW, f"Every row's mutation, property, constants and verdict are held by the diagram "
                f"({len(EXPECT_ROWS)} rows) and compared at build time. A mutation is run only against the "
                f"properties the header says it must break, so the file does not show what each leaves holding: the "
                f"proof module does, since each property's theorem excludes only the mutations that break it. Every "
                f"row has `Thinkers = {{t1, t2}}`, `Corrs = {{c1, c2}}`, `Honest = {{c1}}`, `MaxRound = 2` (the "
                f"file's Runner line).", 13.5, "muted") + 50

    # ---- witnesses
    y = P.band(c, X0, y, "Witnesses: each `Never…` property must be violated unmutated")
    readings = {
        "w-split": "A `carried-label` finding, on evidence, cites a send made on an attacker's bytes: the split "
                   "path the floor admitted is found.",
        "w-clean": "A finding, on evidence, cites a send whose Thinker had read nothing of an attacker's: the fold "
                   "is coarse.",
        "w-shared": "A `shared-ingress` finding, on evidence, names two Thinkers.",
        "w-miss": "A miss is counted.",
        "w-named": "A `marked-past` finding is made on evidence, at one miss.",
        "w-named2": "The same at `MMiss = 2`, ADR-0051 §2's placeholder for `m_miss`, in the one row run with two "
                    "sends.",
        "w-lost": "A send made on an attacker's bytes that the fold did not fire on, the facts of its path dropped: "
                  "the hole erasure opens.",
        "w-erased": "A round is erased. The property reads `erased` alone."}
    _need([r["name"] for r in ws] == list(readings), "the witnesses' rows: re-read them, and the readings")
    wrows = []
    for r in ws:
        _, src = M.definition(mod, r["prop"])
        wrows.append([f"`{r['prop']}`", " ".join(P.code_lines(src)), readings[r["name"]], _consts(r), P.verdict(r)])
    y += c.table(X0, y, [("Witness", 240, {}), ("Its definition (`Correlator.tla`)", 880),
                         ("What its violation shows reachable (the diagram's reading)", 1040),
                         ("The row's constants", 470), ("TLC, unmutated", WW - 2630)], wrows, size=13.5,
                 anchor="witnesses") + 14
    y += c.para(X0, y, WW, f"\"seven witnesses are reached\" (ADR-0051 §10): the module defines {len(never)}, and "
                f"`NeverNamed` is run twice. The module's comment over `NeverErasedARow` reads \"A round is erased "
                f"while a row keyed by it is held\", and over `NeverSharedTwo` \"names a Thinker other than the one "
                f"whose Observer found the item\"; what each violation shows is in the third column. "
                f"`{PLANTING}`, ADR-0080's module, defines a witness `NeverNamed` of its own (its line {pn}), over "
                f"its own state: the one drawn here is this module's (line {nn}).", 13.5, "muted") + 50

    # ---- the record against the files
    y = P.band(c, X0, y, "ADR-0051 §10 against the files, and what is owed", status="proposed", extra="at R5")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("What §10 says is met for TLC ⟨R2⟩", [
            f"\"{MET_SAYS}\"",
            f"\"{NAMES_SAYS}\"",
            "The 22 rows, the two state counts, the eight mutations and the seven witnesses are compared with the "
            "file at build time.",
            f"[[red|A finding.]] \"one send\": row `w-named2` ran with `MaxSends=2` and `MMiss=2` "
            f"({P.n(by['w-named2']['states'])} states). The other 21 ran with one."], "blue", {}),
        ("\"It changed the record in three places\" ⟨R2⟩", [
            f"\"{CHANGED_SAYS}\"",
            f"\"{CONDITION_SAYS}\"",
            f"The rows: `oh-carried1` {by['oh-carried1']['verdict']}, `oh-carried2` {by['oh-carried2']['verdict']}; "
            f"`tier-miss` and `tier-charged` {by['tier-miss']['verdict']}; `w-lost` {by['w-lost']['verdict']}, "
            f"`keep-lost` {by['keep-lost']['verdict']}."], "teal", {}),
        ("Proved ⟨R3⟩, and the certified run", [
            f"\"{PROVED_SAYS}\"",
            f"\"{SCRATCH_SAYS}\" The record's words: no results file is of those runs.",
            f"\"{CERT_SAYS}\" (ADR-0051 §10 ⟨R3⟩). Each count and each of the five digests is compared with the "
            f"files at build time."], "blue", {}),
        ("Not met, and owed", [
            f"\"{NOT_MET_SAYS}\"",
            "[[red|Owed]] (ADR-0051, Open obligations): " + " ".join(f"\"{o}\"" for o in OWED),
            "Of §10's five items only the module's carries a Met line (counted at build time). The "
            f"dependent entries, the reference with an ADR-0033 addendum, and \"A reader who is not the drafter\" "
            f"carry none.",
            "[[red|A finding.]] §10 asks that \"ADR-0047 and ADR-0049 are ratified first, or `carried-label` is "
            "left out\". Both Status lines now read Accepted (genesis) · 2026.10.05, and §2's table still reads "
            "\"ADR-0047, ADR-0049 (Proposed)\"."], "red", {"dash": "6 4"}),
    ], size=13.5) + 50

    # ---- what the record says since
    y = P.band(c, X0, y, "What the record says since the module: R4 and R5, 2026.12.02, each dependent on a Proposed "
                         "record", status="proposed")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("A sixth correlation is named, and it is ADR-0080's ⟨R4⟩", [
            f"\"{R4_SAYS[5:]}\" (ADR-0051 §2 ⟨R4⟩).",
            f"\"{R4_FOLD}\"",
            f"\"{R4_ASIDE}\"",
            f"\"{R4_END}\"",
            f"History: \"Revision (dependent on ADR-0080, Proposed)\"; \"{DRAFTED}\"."], "amber",
         {"status": "proposed", "status_extra": "ADR-0080, 2026.12.02"}),
        ("This module, unchanged: it has no planted record", [
            f"`Correlator.tla` is the bytes §10 cites at R2 (`{CITES[mod]}`), and its header still reads \"ADR-0051 "
            f"as revised at R2\".",
            "Neither it nor its proof module names a planted record (checked at build time), so the setting aside "
            "that R4 names has nothing to act on here, and `planted-past` is not one of the folds drawn above.",
            "**Nothing on this diagram is checked or proved of `planted-past`.** ADR-0080's own module is "
            f"`{PLANTING}`, not drawn here."], "grey", {}),
        ("Two correlators ⟨R5⟩", [
            f"\"{R5_SAYS[5:]}\" (ADR-0051 §9 ⟨R5⟩).",
            "TLC ran every row with two correlators of which one is honest (`Corrs = {c1, c2}`, `Honest = {c1}`, "
            "the results file's Runner line); the proofs assume nothing of `Corrs` or `Honest`.",
            f"The module models no lineage. History: \"Revision (dependent on ADR-0081, Proposed)\"; "
            f"\"{DRAFTED}\"."], "amber", {"status": "proposed", "status_extra": "ADR-0081, 2026.12.02"}),
    ], size=13.5) + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`, and the run that discharged it")
    y = P.proofs(c, X0, y, WW, ev, None, assumptions_note="no assumption on the constants: the proofs hold for every "
                                                          "set of Thinkers, targets and correlators and every "
                                                          "bound") + 14
    y += c.para(X0, y, WW, f"\"{HYP_SAYS}\" (the proof module's header): each property's theorem is compared with "
                "the header's \"must break\" lists at build time. `CarriedCoversSplitPath` rests on two inductive "
                "invariants, `Ghost` and `HonestFolded`; `HonestNeverCharged` adds `CitedFired`, and "
                "`StoreWithinRecord` adds `ErasedArePast`; `LagNeverGates` \"is true in every state and needs no "
                "induction\" (its header). Its theorem is an invariant over `ENABLED`.", 13.5, "muted") + 50

    # ---- premises
    y = P.band(c, X0, y, "What a theorem about the module rests on")
    y += c.para(X0, y, WW, f"`{P.PREMISES[5:]}`'s theorem table has no row whose \"Checked in\" names "
                "`Correlator.tla` (checked at build time); its row for `CorrelatorNeverGates` is `Coupling.tla`'s. "
                f"ADR-0051 lists them as owed, among its open obligations: \"{OWED[0]}\"", 14, "ink") + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `Correlator.tla` is drawn")
    y = P.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    P.digests(c, X0, y, WW, ev, extra=[(rel, CITES[rel], CITED_AT[rel]) for rel in CITED_AT],
              note="ADR-0051 §10 cites each of the five files by digest, compared at build time.")
    return c
