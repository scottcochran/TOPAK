"""I16 — `Coupling.tla`, the module ADR-0039 §8 asks for: no Run admit without a live cell Observer (§2), the
Thinker's unread emissions over all its rounds never above `K` (§2), and the correlator never gating (§4). Drawn
whole from the module's own text and every results file about it: three properties, four mutations, four
witnesses; checked by TLC, proved and certified by TLAPS for every `K`, `R` and `MaxRound`, proved again in Lean,
with the rows of premise-corrections-results-2026.10.02.txt that run it without `K < R`, and the model of the code
ADR-0039 B36 names.

Built on modpage.py's bands (family I). Every row's verdict, the header's "must fail" lists and ADR-0039's figures
and digests are compared with the files at build time. ADR-0039 is Accepted; its entries A3 (ADR-0054), A4
(ADR-0080) and A5 (ADR-0081) are pending, their records Proposed, and are drawn as pending, never as in force.

`spec/DualCoupling.tla` (ADR-0081, Proposed) also defines a property named `CorrelatorNeverGates`: on this diagram
the name is Coupling.tla's, through MODULE_FILES."""
import re

import modules as M
import modpage as P
from lib import Canvas, STATE_1202

ID, SLUG = "I16", "coupling"
NAME = "Coupling"
MODULE_FILES = ("spec/Coupling.tla", "spec/Coupling_proof.tla")
W = 3400

REC = "decisions/ADR-0039.md"
CORR = "spec/premise-corrections-results-2026.10.02.txt"
DUAL = "spec/DualCoupling.tla"
CODE_LEAN = "mechanism/lean/Admit-results-2026.10.06c.txt"       # cited by ADR-0053 (its table of results)
REPLAY = "mechanism/lean/CouplingReplay-results-2026.10.06.txt"   # cited by ADR-0039 B36 and ADR-0053
MODEL = "mechanism/lean/Topak/CouplingModel.lean"                 # named by ADR-0039 B36
ENC_HEAD = ["Premise", "Kind", "What it says"]

# ---- what the diagram expects the files to say; the build compares each with its file, in both directions
H, X = "HOLDS", "COUNTEREXAMPLE"
PROPS = ["NoAdmitWithoutLiveObserver", "UnreadBounded", "CorrelatorNeverGates"]
SECTION = {"NoAdmitWithoutLiveObserver": "§2", "UnreadBounded": "§2", "CorrelatorNeverGates": "§4"}
EXPECT = {("none", PROPS[0]): H, ("none", PROPS[1]): H, ("none", PROPS[2]): H,
          ("M_NOCOUPLE", PROPS[0]): X, ("M_NOCOUPLE", PROPS[1]): X,
          ("M_MARK", PROPS[1]): X, ("M_MARK", PROPS[0]): H,
          ("M_ROUNDS", PROPS[1]): X, ("M_ROUNDS", PROPS[0]): H,
          ("M_CORR", PROPS[2]): X, ("M_CORR", PROPS[1]): H}
# what TLC shows each mutation break, and the header's clause that says it must
MUST_BREAK = {"M_NOCOUPLE": ["NoAdmitWithoutLiveObserver", "UnreadBounded"], "M_MARK": ["UnreadBounded"],
              "M_ROUNDS": ["UnreadBounded"], "M_CORR": ["CorrelatorNeverGates"]}
HEADER_SAYS = {"M_NOCOUPLE": "§2 must fail (and UnreadBounded with it: D-0039-1)", "M_MARK": "UnreadBounded fails",
               "M_ROUNDS": "UnreadBounded must fail", "M_CORR": "§4 must fail"}
WITNESSES = ["NeverRoundTwo", "NeverRefused", "NeverStaleRefusal", "NeverBacklogRefusal"]
ROWS = 15
EXPECTED_LINE = ("none HOLDS on all three; M_NOCOUPLE breaks §2 (and UnreadBounded: D-0039-1); M_MARK and M_ROUNDS "
                 "break UnreadBounded only; M_CORR breaks §4 only; witnesses VIOLATED")
CONSTANTS_LINE = "constants: K=1, R=3, MaxRound=2; one Thinker, its cell Observer, one correlator"
ASSUMPTIONS = r"KNat == K \in Nat · RNat == R \in Nat · MaxRoundNat == MaxRound \in Nat"
# the premise-corrections rows of this module: (property, verdict, K, R, MaxRound as the driver passes them)
CORR_SECTION = "-- Coupling: UnreadBounded without K < R (the struck parameter premise), K R MaxRound as shown"
CORR_EXPECT = {"pc-c-k3r2": ("UnreadBounded", H, "3 2 2"), "pc-c-k5r2": ("UnreadBounded", H, "5 2 2"),
               "pc-c-k3r2-backlog": ("NeverBacklogRefusal", H, "3 2 2"),
               "pc-c-k1r3-backlog": ("NeverBacklogRefusal", X, "1 3 2")}
CORR_DRIVER = "spec/premise-corrections-results.sh"
# ADR-0039's Status line and History rows, as the record has them
STATUS_LINE = ("**Status:** Accepted (genesis) · 2026.09.29 · confirmation required (ADR-0029 C4) ⟨B14⟩ ⟨B20⟩ ⟨B25⟩ "
               "⟨B34⟩ ⟨B36⟩")
R4_SAYS = ("`spec/Coupling.tla` over two rounds; all three properties hold; `M_NOCOUPLE` breaks §2 and takes "
           "`UnreadBounded` with it (D-0039-1 as §7 states it); `M_MARK` and `M_ROUNDS` break only `UnreadBounded`, "
           "the latter with the trace \"round 2 granted while round 1 unread\"; `M_CORR` breaks only §4; four "
           "witnesses reachable (`spec/Coupling-results-2026.09.29.txt`)")
B14_SAYS = "`Coupling.tla` holds with all four mutations caught"
B20_SAYS = ("`Coupling.tla` is unchanged and still cited at B14; `RunCoupling.tla` carries the separated counters "
            "(ADR-0042 §8)")
B25_SAYS = ("`spec/Coupling_proof.tla` (`9c37a36c2e607d54`, 320 obligations) proves `NoAdmitWithoutLiveObserver` "
            "unless `M_NOCOUPLE`, `UnreadBounded` unless `M_MARK`, `M_ROUNDS` or `M_NOCOUPLE`, and "
            "`CorrelatorNeverGates` unless `M_CORR`; results `spec/Coupling-proof-results-2026.10.02.txt` "
            "(`240d9ffc786c4746`), checked by T-0045-31 (ADR-0046). The bound does not rest on `K < R`; §1's "
            "requirement stands for the reason §1 gives, that condition 3 can refuse at all, which TLC shows "
            "(ADR-0046 §5).")
B36_SAYS = ("names `mechanism/lean/Topak/CouplingModel.lean`: at any number of seats, a Run Thinker's live round has "
            "at most K effects unread by some cell Observer, and its last round was read to the seal before it was "
            "granted; the reference's traces replay through it (`CouplingReplay-results-2026.10.06.txt`).")
CITES = {"spec/Coupling_proof.tla": "9c37a36c2e607d54",
         "spec/Coupling-proof-results-2026.10.02.txt": "240d9ffc786c4746"}
OBLIGATIONS = 320
# the clauses of ADR-0039 the module states, as the accepted text has them (whitespace collapsed)
Q_S1 = "**`seq(t) − mark(o, r) < K`** for `t`'s current round `r` ⟨R5⟩"
Q_S1_A1 = ("In Run, `seq(t)` counts `t`'s **effect-bearing admits**, `Actuate` and `Report`, and not `Consult` "
           "(ADR-0042 §2)")
Q_S2 = ("**An admit under a Thinker's lease in Run requires `live(o)` for at least one cell Observer `o` in its "
        "cell.**")
Q_S2_A1 = ("**An effect-bearing admit, `Actuate` or `Report`, under a Thinker's lease in Run** requires `live(o)`")
Q_S2R = ("**A Thinker's lease for round `r+1` in Run is granted only if a cell Observer's `mark(o, r)` is at or "
         "beyond the seal of round `r`'s topic** (0003.2).")
Q_S2B = ("**at any moment, at most `K` of a Thinker's emissions, all of them in its current round, have not been "
         "read by an Observer that has reported in within `T_obs`**")
Q_S4 = "**No admit and no promotion waits on a correlator.**"
Q_S8H = ("**A TLC check**, as a module with one Thinker, one cell Observer and one correlator, over at least two "
         "rounds ⟨R1⟩:")
Q_S8A = ("**`NoAdmitWithoutLiveObserver`**: no Run admit occurs while `live(o)` is false for every cell Observer. "
         "Mutation `M_NOCOUPLE`: the check is dropped. It must fail.")
Q_S8B = ("**`UnreadBounded`**: with an honest Observer, the Thinker's unread emissions, summed over **all** its "
         "rounds, never exceed `K` ⟨R1⟩. Mutation `M_MARK`: the check tests the heartbeat time and not the "
         "watermark. It must fail, and the failure shows a starved Observer passing. Mutation **`M_ROUNDS`** ⟨R1⟩: "
         "coverage is not carried across rounds, so the only check compares the current round's sequence with its "
         "mark. It must fail, with a trace in which the Thinker is granted round 2 while round 1 is unread. "
         "**`M_ROUNDS` is this record's text before R1** (History).")
Q_S8C = ("**`CorrelatorNeverGates`**: a state predicate using `ENABLED`. With a live cell Observer, the Thinker's "
         "admit stays enabled whatever the correlator's state. Mutation `M_CORR`: the correlator is coupled. It must "
         "fail.")
# the pending entries, as the record marks them: on the Pending line, inline, and in History
PENDING_HEADS = ["**Pending:** **A5**, drafted 2026.12.02, dependent on ADR-0081 (Proposed):",
                 "**A4**, drafted 2026.12.02, dependent on ADR-0080 (Proposed):",
                 "**A3**, drafted 2026.10.08, dependent on ADR-0054 (Proposed):"]
P_A4 = ("*Pending ⟨A4⟩, not applied. **A watermark is in the reading's numbers, and condition 3 is read through the "
        "map** (ADR-0080 §2, Proposed).")
P_A4_READ = "Condition 3 is to read: `seq(t) − at(o, mark(o, r)) < K`"
P_A5_ADMIT = ("*Pending ⟨A5⟩, not applied. **Every declared cell Observer** (ADR-0081 §3, Proposed). In the first "
              "sentence, as ⟨A1⟩ has it, \"for at least one cell Observer `o` in its cell\" is to read \"for every "
              "cell Observer seat declared for its cell\".")
P_A5_GRANT = ("*Pending ⟨A5⟩, not applied. **Every cell Observer's mark** (ADR-0081 §3, Proposed). \"granted only if "
              "a cell Observer's `mark(o, r)` is at or beyond the seal\" is to read \"granted only if every declared "
              "cell Observer's `mark(o, r)` is at or beyond the seal\".")
P_A5_S8 = ("*Pending ⟨A5⟩, not applied. **The module's constants** (ADR-0081 §9, Proposed). With one cell Observer, "
           "\"at least one\" and \"every\" are one predicate, so this section's module does not tell the two rules "
           "apart. ADR-0081 §9 asks for a successor with two cell Observers. This condition was met as written and "
           "is not reopened.*")
A5_S8_WORDS = ("With one cell Observer, \"at least one\" and \"every\" are one predicate, so this section's module "
               "does not tell the two rules apart. ADR-0081 §9 asks for a successor with two cell Observers. This "
               "condition was met as written and is not reopened.")
P_A3 = ("*Pending ⟨A3⟩, not applied. **Coverage at a workflow's edge, and the orchestrator coupled** (ADR-0054, "
        "Proposed).*")
HIST_PENDING = {"A3": "0054", "A4": "0080", "A5": "0081"}
NO_GRAPH = "no graph check yet"
MODEL_WORDS = (r"CouplingModel narrows that oracle with what Coupling\.tla is about.*?is not a refinement of "
               r"Coupling\.tla's encoding")
MODEL_THMS = ["model_xinv", "model_unread_bounded_one", "admit_coupled"]
MODULE_QUOTES = ["it goes stale nondeterministically (T_obs elapsing on the mechanism's clock)",
                 "K < R (§1); MaxRound = 2 for PriorUnread below", "An honest heartbeat",
                 "the watermark rises, never above what exists"]
PROOF_QUOTES = ["The constraint K < R the module notes is not needed for safety and is not assumed; MaxRound = 2, "
                "which the module notes for PriorUnread, is not needed either"]
ELSEWHERE = ["E2", "E4", "E5", "G1", "G3", "H3", "H7"]


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


def plain(rel):
    """A module's text with its comment marks dropped and its whitespace collapsed, for the quotes drawn from it."""
    return re.sub(r"\s+", " ", re.sub(r"\(\*|\*\)|\\\*", " ", M.text(rel)))


def witness_names(mod):
    """The properties the module defines under its witnesses line: each must be VIOLATED."""
    i = M.line_of(mod, r"^\\\* --- reachability witnesses: each must be VIOLATED")
    return re.findall(r"^([A-Za-z_]\w*)\s*==", "\n".join(M.text(mod).split("\n")[i:]), re.M)


def actions(mod):
    """The actions `Next` names: the module's definitions in its body whose own text primes a variable."""
    body = M.definition(mod, "Next")[1].split("==", 1)[1]
    names = list(dict.fromkeys(re.findall(r"\b([A-Z]\w*)\b", body)))
    defined = set(re.findall(r"^([A-Za-z_]\w*)\s*(?:\([^)]*\))?\s*==", M.text(mod), re.M))
    return [n_ for n_ in names if n_ in defined and "'" in M.definition(mod, n_)[1]]


_CORR_ROW = re.compile(r"^([\w-]+) \| Mut=(\w+) \| (\w+) \| (HOLDS|COUNTEREXAMPLE) \| (\d+) distinct states found \| "
                       r"expected (HOLDS|COUNTEREXAMPLE) \| (AS EXPECTED)$")


def corrections(mod):
    """This module's section of the premise-corrections file: its rows, each dict(name, mut, prop, verdict, states,
    expected), every one as the file itself expected; and the file's head lines. The file's Modules line must cite
    the module at its digest."""
    lines = M.text(CORR).split("\n")
    cited = [ln[len("Modules: "):] for ln in lines if ln.startswith("Modules: ")]
    _need(len(cited) == 1 and M._shas(cited[0], CORR, "Modules").get(mod[5:]) == M.sha16(mod),
          f"{CORR} does not cite {mod} at its digest")
    at = [i for i, ln in enumerate(lines) if ln == CORR_SECTION]
    _need(len(at) == 1, f"{CORR}: the section line {CORR_SECTION[:24]!r} is there {len(at)} times")
    rows = []
    for ln in lines[at[0] + 1:]:
        if not ln.strip():
            break
        m = _CORR_ROW.match(ln)
        _need(m, f"{CORR}: row does not parse: {ln[:70]!r}")
        _need(m.group(4) == m.group(6), f"{CORR}: {m.group(1)} is not what the file expected")
        rows.append(dict(name=m.group(1), mut=m.group(2), prop=m.group(3), verdict=m.group(4),
                         states=int(m.group(5)), expected=m.group(6)))
    return rows, lines[:4]


def build():
    ev = M.evidence(NAME)
    mod, prf = ev["files"]["module"], ev["files"]["proof"]
    res = ev["tlc"]
    rows = res["rows"]
    for rel, quotes in ((mod, MODULE_QUOTES), (prf, PROOF_QUOTES)):
        for q in quotes:
            _need(q in plain(rel), f"{rel} no longer says {q[:50]!r}, which the diagram quotes")
    # ---- the module's header, its witnesses and the results file
    head_muts = M.header_mutations(mod)
    hm = dict(head_muts)
    _need([m for m, _ in head_muts] == ["none"] + list(MUST_BREAK) == ["none"] + M.mutations(res),
          "the header's mutations are not the results file's, in order")
    head_props = M.header_properties(mod)
    _need([(p, s) for p, s, _ in head_props] == [(p, SECTION[p]) for p in PROPS],
          "the header's properties or their sections are not the diagram's")
    wit = witness_names(mod)
    ws = M.witnesses(res)
    _need(wit == WITNESSES == [r["prop"] for r in ws] and all(r["verdict"] == X for r in ws),
          f"the module's witnesses {wit} are not the four the results file violates unmutated")
    _need(len(rows) == ROWS == len(EXPECT) + len(WITNESSES), f"{res['file']} no longer has {ROWS} rows")
    cells = M.matrix(res)[2]
    for mt, props in MUST_BREAK.items():
        _need(sorted(p for (k, p), r in cells.items() if k == mt and r["verdict"] == X) == sorted(props),
              f"{mt} breaks other than the diagram records")
        _need(HEADER_SAYS[mt] in hm[mt], f"the header's text for {mt}: re-read {mod}")
    not_run = [(mt, p) for mt in MUST_BREAK for p in PROPS if (mt, p) not in cells]
    _need(res["head"].get("expected") == EXPECTED_LINE, f"{res['file']}'s expected: line has changed")
    _need(res["head"].get("jar", "").endswith(CONSTANTS_LINE), f"{res['file']}'s constants have changed")
    # each theorem's hypotheses exclude exactly the mutations TLC shows breaking its property
    st = {s["name"]: s for s in ev["statements"]}
    for p in PROPS:
        t = st[f"{p}Always"]
        _need(t["prove"] == f"Spec => []{p}" and sorted(re.findall(r'Mut # "(\w+)"', t["assume"])) ==
              sorted(mt for mt in MUST_BREAK if p in MUST_BREAK[mt]),
              f"{p}Always does not exclude exactly the mutations that break {p} per TLC")
    _need(st["SafeAlways"]["assume"] == 'Mut = "none"', "SafeAlways' hypothesis")
    _need(ev["proof"]["assumptions"] == ASSUMPTIONS, "the proof run's Assumptions line")
    src = M.text(mod)
    _need("ENABLED" not in src and M.definition(mod, "CorrelatorNeverGates")[1].strip() ==
          "CorrelatorNeverGates == ~refusedForCorr", "the module now uses ENABLED, or CorrelatorNeverGates has moved")
    # the header says M_NOCOUPLE drops the grant condition too; in the code it acts on Coupled alone
    nc = M.code_lines_with(mod, '"M_NOCOUPLE"')
    _need("R3-observer-live and the grant condition are absent" in hm["M_NOCOUPLE"] and
          [M.enclosing(mod, i) for i in nc] == ["Coupled"] and "Coupled" not in M.definition(mod, "GrantT")[1],
          "M_NOCOUPLE's header text, or where it acts, has changed")
    variables = re.findall(r"\w+", M.definition(mod, "vars")[1].split("==", 1)[1])
    acts = actions(mod)
    # ---- the premise-corrections rows
    crows, chead = corrections(mod)
    _need({r["name"]: (r["prop"], r["verdict"]) for r in crows} == {k: v[:2] for k, v in CORR_EXPECT.items()}
          and all(r["mut"] == "none" for r in crows), f"{CORR}'s Coupling rows are not the four the diagram expects")
    drv = M.text(CORR_DRIVER)
    for k, (p, v, consts) in CORR_EXPECT.items():
        _need(re.search(rf"^row {v}\s+\./coupling-run\.sh {k}\s+none {p}\s+{consts}$", drv, re.M),
              f"{CORR_DRIVER} no longer runs {k} at K R MaxRound = {consts}")
    control = [r for r in ws if r["prop"] == "NeverBacklogRefusal"][0]
    _need("K={}, R={}, MaxRound={};".format(*CORR_EXPECT["pc-c-k1r3-backlog"][2].split()) in CONSTANTS_LINE,
          "the control row is no longer at the 2026.09.29 run's constants")
    # ---- the record
    raw = M.text(REC)
    rec = re.sub(r"\s+", " ", raw)
    _need(STATUS_LINE in raw, "ADR-0039's Status line has changed: re-read it, and the status strip")
    for q, what in ((R4_SAYS, "R4"), (B14_SAYS, "B14"), (B20_SAYS, "B20"), (B25_SAYS, "B25"), (B36_SAYS, "B36")):
        _need(q in rec, f"ADR-0039's {what} row no longer says what the diagram quotes")
    for rel, sha in CITES.items():
        _need(f"`{sha}`" in rec and M.sha16(rel) == sha, f"ADR-0039 B25's digest of {rel}")
    _need(ev["proof"]["obligations"] == OBLIGATIONS == ev["cert"]["total"], "ADR-0039 B25's 320 obligations")
    _need(M.sha16(mod) not in rec, "ADR-0039 now cites a digest of Coupling.tla: re-read the digests band's note")
    for q in (Q_S1, Q_S1_A1, Q_S2, Q_S2_A1, Q_S2R, Q_S2B, Q_S4, Q_S8H, Q_S8A, Q_S8B, Q_S8C):
        _need(q in rec, f"ADR-0039 no longer says {q[:50]!r}: re-read the section and the entries pending on it")
    for q in PENDING_HEADS + [P_A4, P_A4_READ, P_A5_ADMIT, P_A5_GRANT, P_A5_S8, P_A3]:
        _need(q in rec, f"ADR-0039's pending mark {q[:40]!r} has changed: re-read whether the entry is still pending")
    for tag, adr in HIST_PENDING.items():
        row = [ln for ln in raw.split("\n") if ln.startswith(f"| {tag} | Amendment (dependent) |")]
        _need(len(row) == 1 and "| **Pending** — drafted" in row[0] and f"ADR-{adr}" in row[0],
              f"ADR-0039's History row {tag} is no longer Pending on ADR-{adr}")
        _need(re.search(r"^\*\*Status:\*\* Proposed", M.text(f"decisions/ADR-{adr}.md"), re.M),
              f"ADR-{adr} is no longer Proposed: re-read ADR-0039's pending entries")
    dual_head = " ".join(M.header_comment(DUAL)[:3])
    _need("ADR-0081 (Proposed)" in dual_head and M.definition(DUAL, "CorrelatorNeverGates"),
          f"{DUAL}'s header no longer states ADR-0081 (Proposed), or it no longer defines CorrelatorNeverGates")
    enc = P.md_rows(P.PREMISES, ENC_HEAD, ["enc-faithful(Coupling)"])
    _need(NO_GRAPH in enc[0][2] and not ev["files"]["graph"], "the binding's enc-faithful(Coupling) row")
    # ---- the model of the code ADR-0039 B36 names
    code = M.lean_results(CODE_LEAN)
    _need(code["sources"].get(MODEL) == M.sha16(MODEL), f"{CODE_LEAN} cites {MODEL} at another digest")
    model_thms = {k.split(".")[-1]: v for k, v in code["axioms"].items() if k.startswith("Topak.CouplingModel.")}
    _need(list(model_thms) == MODEL_THMS, f"CouplingModel's reported theorems are {list(model_thms)}")
    words_model = re.search(MODEL_WORDS, code["words"])
    _need(words_model, f"{CODE_LEAN}'s words no longer describe CouplingModel as drawn")
    rp = M.text(REPLAY)
    rp_sum = re.search(r"^(\d+) traces · (\d+) steps · (\d+) not matching$", rp, re.M)
    rp_res = re.search(r"^model results: (.+)$", rp, re.M)
    _need(rp_sum and rp_res and f"{MODEL} (sha256 {M.sha16(MODEL)})" in rp,
          f"{REPLAY}: no summary lines, or it cites {MODEL} at another digest")

    c = Canvas(ID,
               "`Coupling.tla`: in Run no admit goes through without a live cell Observer, the Thinker's unread "
               "emissions over all its rounds never exceed `K`, and the correlator never gates. Three invariants, "
               "four mutations: checked by TLC, proved by TLAPS for every `K` and `R`, and in Lean",
               "The module ADR-0039 §8 asks for, drawn from its own text and from every results file about it, all "
               "read at build time: one Thinker over two rounds, its cell Observer and a correlator; `live(o)` as "
               "the module states it; the three properties and the section each states; every mutation by every "
               "property beside what the header says must fail; the witnesses; the rows that run the bound without "
               "`K < R`; ADR-0039's figures and digests; every theorem and lemma; the certified run; the Lean "
               "re-encoding; and the model of the code B36 names. **What is checked or proved here is checked or "
               "proved of the module, at its constants or by its proofs, and not of the reference.** ADR-0039 is "
               "Accepted. **Its entries A3, A4 and A5 are pending and not applied**: the clauses they would change "
               "are drawn as the accepted text has them, each marked. The module is frozen, and counts every admit "
               "as an emission: `RunCoupling.tla` carries the effects of ADR-0039 A1.",
               W,
               f"spec/Coupling.tla (its header, every definition); spec/Coupling_proof.tla (its header, every "
               f"THEOREM and LEMMA); {res['file']}; {ev['files']['proof_results']}; {ev['files']['cert']}; {CORR} "
               f"(its Coupling rows) and {CORR_DRIVER} (their constants); {M.LEAN_RESULTS} (compared with "
               f"{M.LEAN_LATER[10:]}); spec/lean/TopakSpec/Coupling.lean; {CODE_LEAN}; {REPLAY}; {MODEL}; "
               f"{P.PREMISES} (the three Coupling rows, invariant(Coupling) and enc-faithful(Coupling)); ADR-0039 "
               f"Status, Pending, §1, §2, §4, §8, History R4, B14, B20, B25, B36, A3, A4, A5; the Status lines of "
               f"ADR-0054, ADR-0080 and ADR-0081; {DUAL} (its header); the manifest's titles of "
               f"{', '.join(ELSEWHERE)}. Every file read at the pin its links open, and checked equal to the tree",
               state=STATE_1202)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    y = P.status_strip(c, X0, X1, y, P.status_items(ev, [
        ("ADR-0039", "accepted", "C4"),
        ("ADR-0039 A3, A4, A5", ("Pending · not applied", "amber", "6 4"), ""),
        ("ADR-0054, ADR-0080, ADR-0081", "proposed", "")], tail=[
        ("`CouplingModel.lean`", ("Proved of a model of the code · ADR-0053", "blue", "4 3"), "")]))
    y += c.para(X0, y, WW, P.WORDS, 14.5, "muted") + 34

    # ---- the picture
    ln = {n_: M.definition(mod, n_)[0] for n_ in ("LiveO", "LiveC", "Allowed", "Admit", "Refuse", "GrantT",
                                                  "EndRoundT", "Heartbeat", "Stale", "Coupled")}
    y = P.band(c, X0, y, "The mechanism, as the module states it: an admit needs the cell Observer live, which is a "
                         "lease, a fresh heartbeat and a watermark within `K`; the next round waits for the last "
                         "to be read")
    y = P.flow_picture(
        c, X0, y, WW,
        ("The Thinker asks to act", ["`Admit` or `Refuse`: with a live round and `seq < R`, one of the two is "
                                     "enabled, by `Allowed`"], "brown"),
        (f"The coupling (`LiveO`, line {ln['LiveO']}; `Allowed`, line {ln['Allowed']}; `GrantT`, line "
         f"{ln['GrantT']})", [
            "**①** `oLease`: the cell Observer holds a live lease (ADR-0039 §1, condition 1).",
            "**②** `fresh.o`: its heartbeat has not gone stale. Time is abstracted: \"it goes stale "
            "nondeterministically (T_obs elapsing on the mechanism's clock)\" (the header).",
            "**③** `seq - mark[round] < K`: its watermark is within `K` of the sequence, the strict form (§1, "
            "condition 3). `M_MARK` [[red|drops this test]].",
            "**④** `Allowed`: the admit needs `LiveO` (§2). `M_NOCOUPLE` [[red|drops the need]]; `M_CORR` "
            "[[red|adds the correlator's]] `LiveC`.",
            "**⑤** `GrantT`: round `r+1` is granted only when `mark[round] >= seal[round]` (§2). `M_ROUNDS` "
            "[[red|drops the wait]]; `M_NOCOUPLE` does not touch it."], "teal"),
        (f"Refused (`Refuse`, line {ln['Refuse']})", [
            "`~Allowed`: `refused` is set, and `refusedForCorr` when the cell Observer was live and the correlator "
            "was not."], "red"),
        ("The state: one Thinker, its cell Observer, a correlator", "teal", [
            ("The Thinker: `round`, `tLive`, `seq`", ["its round, whether its lease is live, and its sequence, "
                                                      "which restarts with each round"], "teal"),
            ("The cell Observer: `oLease`, `fresh.o`, `mark`", ["its lease, its heartbeat's freshness, and one "
                                                                "watermark per round, which only rises"], "pink"),
            ("The rounds' seals: `seal`", [f"a round's sequence when it ends (`EndRoundT`, line "
                                           f"{ln['EndRoundT']})"], "teal"),
            ("The correlator: `fresh.c`", ["a heartbeat and nothing else: no lease, no watermark"], "pink")]),
        ("The flags an admit or a refusal sets", ["`admittedUnlive`: an admit went through while `LiveO` was false",
                                                  "`refusedForCorr`: a refusal with `LiveO` true and `LiveC` false"],
         "grey"),
        [("ADR-0039 §2, read on `admittedUnlive`", ["`NoAdmitWithoutLiveObserver`"], "record"),
         ("ADR-0039 §4, read on `refusedForCorr`", ["`CorrelatorNeverGates`"], "record"),
         ("ADR-0039 §2, read on `seq`, `mark` and `seal`", ["`UnreadBounded`: this round's unread and the last "
                                                            "round's, together at most `K`"], "state")],
        {"ask": "asks", "write": "⑥ `seq` + 1", "act": "⑦ a flag",
         "end": f"⑧ `EndRoundT`, line {ln['EndRoundT']}: the round's seal is its sequence"},
        "**Key.** ① to ③ are `LiveO`'s conjuncts; ④ is the test `Admit` and `Refuse` share; ⑤ is the grant path's "
        f"condition; ⑥ an admit, which counts one emission; ⑦ what an admit or a refusal records; ⑧ ends a round. A "
        f"heartbeat (`Heartbeat`, line {ln['Heartbeat']}) raises a watermark and makes the Observer fresh; `Stale` "
        f"(line {ln['Stale']}) makes it stale. Dotted blue lines show what each property reads; red marks where each "
        "mutation acts. The picture is the diagram's own drawing of the definitions below.") + 50

    # ---- the machine
    y = P.band(c, X0, y, f"The machine: {len(variables)} variables, {len(acts)} actions, three constants besides "
                         f"`Mut` (`Coupling.tla`)")
    y = P.machine(c, X0, y, WW, mod, [
        [("Constants, the rounds and the start", ["Rounds", "Init"],
          [f"`CONSTANTS Mut, K, R, MaxRound` (line {M.line_of(mod, r'^CONSTANTS Mut, K, R, MaxRound')}), with the "
           f"module's note \"K < R (§1); MaxRound = 2 for PriorUnread below\"",
           f"`VARIABLES` (line {M.line_of(mod, r'^VARIABLES round, tLive, seq')}): {len(variables)}, three of them "
           f"the flags the properties read",
           "Actions: " + ", ".join(f"`{a}`" for a in acts)],
          "grey"),
         ("Liveness: `Coupled`, `LiveO` and `LiveC`", ["Coupled", "LiveO", "LiveC"],
          ["`live(o)` of ADR-0039 §1, with the heartbeat's age abstracted to `fresh`."], "teal"),
         (None, ["GrantT"], ["The Thinker's grant. A later round waits until the last was read to its seal."],
          "teal"),
         ("`Allowed`, `Admit` and `Refuse`", ["Allowed", "Admit", "Refuse"],
          ["One counter: every admit advances `seq`, which is tested against both `K` and `R`."], "teal")],
        [(None, ["EndRoundT"], ["The seal is the sequence when the round ends."], "teal"),
         (None, ["Heartbeat"], ["\"An honest heartbeat\": the watermark rises, and never above what exists."],
          "pink"),
         ("The correlator's beat, staleness and the Observer's lease", ["CorrBeat", "Stale", "GrantO", "EndO"], [],
          "grey"),
         ("What `UnreadBounded` sums, `Next` and `Spec`", ["Unread", "PriorUnread", "Next", "Spec"],
          ["No fairness: safety only. `Coupling_live.tla` is another module."], "grey")],
    ]) + 50

    # ---- the properties
    y = P.band(c, X0, y, "The three properties, the section of ADR-0039 each states, and how each is shown")
    y = P.properties(c, X0, y, WW, ev, [(p_, f"ADR-0039 {s_}", w_) for p_, s_, w_ in head_props]) + 50

    # ---- the mutations
    y = P.band(c, X0, y, "The mutations: what each does, where it acts, and what the header says must fail")
    lines = src.split("\n")
    mrows = []
    for mt in MUST_BREAK:
        at = M.code_lines_with(mod, f'"{mt}"')
        _need(at, f"{mt} acts on no line of code")
        lem = [s for s in ev["statements"] if s["kind"] == "LEMMA" and f'Mut = "{mt}"' in (s["assume"] or "")]
        ho = [p for (k, p), r in cells.items() if k == mt and r["verdict"] == H]
        mrows.append([f"`{mt}`", hm[mt],
                      "; ".join(f"`{M.enclosing(mod, i)}`, line {i}: {P.code(lines[i - 1])}" for i in at),
                      ", ".join(f"`{p}`" for p in MUST_BREAK[mt]), ", ".join(f"`{p}`" for p in ho) or "—",
                      "; ".join(f"`{s['name']}` (line {s['line']}): `{s['prove']}`" for s in lem) or "—"])
    y += c.table(X0, y, [("Mutation", 190, {}), ("What it does, and what must fail (the module's header)", 700),
                         ("Where it acts", 900), ("Breaks, per TLC", 400), ("Leaves holding, per TLC", 400),
                         ("Why it must fail (the proof module's lemma; the counterexample is TLC's)", WW - 2590)],
                 mrows, size=13.5, accent="red", anchor="mutations") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The header says must fail", [f"`{mt}`: \"{HEADER_SAYS[mt]}\"" for mt in MUST_BREAK] +
         ["Each compared with TLC's rows at build time. \"§2\" is `NoAdmitWithoutLiveObserver`, and \"§4\" "
          "`CorrelatorNeverGates` (the header's own table of properties).",
          "Of `M_NOCOUPLE` the header says \"R3-observer-live and the grant condition are absent\". In the code it "
          f"acts on `Coupled` alone (line {nc[0]}), which `Allowed` reads; `GrantT` keeps its condition (compared at "
          f"build time)."], "red", {}),
        ("The results file expects", [f"\"{EXPECTED_LINE}\" (`{res['file'][5:]}`, line 3)"], "grey", {}),
        ("The record says", [f"\"{R4_SAYS}\" (ADR-0039 R4)"], "blue", {}),
        ("The diagram expects, and compares", [
            f"Every cell below against its own literal, both ways: {len(EXPECT)} cells run, every one as expected, "
            f"and {len(not_run)} not run. Each theorem's hypotheses exclude exactly the mutations TLC shows breaking "
            f"its property (compared)."], "grey", {}),
    ], size=13.5) + 50

    # ---- the matrix
    y = P.band(c, X0, y, f"Every mutation by every property, read from `{res['file'][5:]}`: {len(EXPECT)} of its "
                         f"{len(rows)} rows")
    y += P.matrix_table(c, X0, y, WW, ev, PROPS, EXPECT, hm) + 14
    y += c.para(X0, y, WW, f"Constants: \"{res['head']['jar'].split(' · ', 1)[1]}\" (the file's header; "
                f"`{res['head']['jar'].split(' · ')[0]}`). **{len(not_run)} of the {len(MUST_BREAK) * len(PROPS)} "
                f"mutated cells are not run**: " + "; ".join(f"`{mt}` on `{p}`" for mt, p in not_run) + ". TLAPS "
                "proves each of those properties under a hypothesis that leaves that mutation in (the proofs, "
                "below). **The file names no digest of the module**: the build checks that `Coupling.tla` has not "
                "changed since the file was committed (git, at the pin), which shows order, not which text TLC ran.",
                13.5, "muted") + 50

    # ---- witnesses
    y = P.band(c, X0, y, "Witnesses: each `Never…` property must be violated unmutated, so the coupling is shown "
                         "to refuse, and a second round to be granted")
    y += P.witnesses_table(c, X0, y, WW, ev, {
        "NeverRoundTwo": "A second round is granted: the grant condition can be met, so `PriorUnread` is exercised.",
        "NeverRefused": "The coupling refuses an admit.",
        "NeverStaleRefusal": "A refusal while the Observer holds a lease and its heartbeat is stale: condition 2.",
        "NeverBacklogRefusal": "A refusal while the Observer is leased and fresh and the backlog is `K` or more: "
                               "condition 3. This is the witness that needs `K < R` (below).",
    }) + 50

    # ---- the corrections rows
    y = P.band(c, X0, y, f"Without `K < R`: the rows of `{CORR[5:]}` that are this module's")
    k_of = {k: dict(zip(("K", "R", "MaxRound"), v[2].split())) for k, v in CORR_EXPECT.items()}
    reading = {
        "pc-c-k3r2": "The bound holds with `K` above `R`.",
        "pc-c-k5r2": "And again, further above.",
        "pc-c-k3r2-backlog": "With `K` above `R` no refusal for a backlog is reachable: condition 3 never refuses.",
        "pc-c-k1r3-backlog": f"The control, at the 2026.09.29 run's constants: the refusal is reachable. That run's "
                             f"`{control['name']}` row is the same property at the same constants "
                             f"({P.n(control['states'])} states found there).",
    }
    half = (WW - 30) / 2
    t1 = c.table(X0, y, [("Row", 220, {}), ("K · R · MaxRound", 170), ("Property", 250), ("TLC, unmutated", 330),
                         ("The file's own verdict", 190), ("What it shows (the diagram's reading)", half - 1160)],
                 [[f"`{r['name']}`", " · ".join(k_of[r["name"]][k] for k in ("K", "R", "MaxRound")),
                   f"`{r['prop']}`", ("[[red|COUNTEREXAMPLE]]" if r["verdict"] == X else "**HOLDS**") +
                   f" · {P.n(r['states'])} states", f"expected {r['expected']} · AS EXPECTED", reading[r["name"]]]
                  for r in crows], size=13.5, accent="teal", anchor="corrections")
    body = [f"\"{B25_SAYS.split('(ADR-0046). ')[1]}\" (ADR-0039 B25)",
            "\"The constraint K < R the module notes is not needed for safety and is not assumed; MaxRound = 2, "
            "which the module notes for PriorUnread, is not needed either\" (the proof module's header): the "
            f"assumptions are **{ev['proof']['assumptions']}** and no more.",
            f"The file: \"{chead[0][8:]}\"; \"{chead[2].split(' · ')[0]}\"; \"{chead[3]}\". It cites `Coupling.tla` "
            f"at its digest (compared). Each row's constants are read from `{CORR_DRIVER[5:]}`, which the row names "
            f"abbreviate.",
            "ADR-0039 §1 still requires `K < R`, and the binding strikes it as a premise of the bound (its "
            "`UnreadBounded` row, below)."]
    _need("The constraint K < R the module notes is" in " ".join(M.header_comment(prf)) and
          "not needed for safety and is not assumed; MaxRound = 2, which the module" in
          re.sub(r"\s+", " ", " ".join(M.header_comment(prf))), "the proof module's header on K < R")
    h2 = c.card(0, 0, half, "Why these rows exist: the bound does not rest on `K < R`", body, draw=False, size=13.5)
    c.card(X0 + half + 30, y, half, "Why these rows exist: the bound does not rest on `K < R`", body, accent="blue",
           size=13.5, h=max(h2, t1))
    y += max(h2, t1) + 50

    # ---- the record
    y = P.band(c, X0, y, "ADR-0039 against the module: the clauses it states, as accepted, and the entries pending "
                         "on them", status="accepted", extra="C4")
    dl = {n_: M.definition(mod, n_)[0] for n_ in PROPS}
    crow = [
        {"cells": ["§1, condition 3", f"\"{Q_S1}\"; and, in force since Batch 20, \"{Q_S1_A1}\" ⟨A1⟩",
                   f"`LiveO` (line {ln['LiveO']}): `seq - mark[round] < K`, the strict form. The module's `seq` "
                   f"counts every admit: it has one `Admit` and no `Consult`.",
                   "In force as quoted. [[amber|A pending entry exists: A4]], dependent on ADR-0080 (Proposed), "
                   "would have condition 3 read `seq(t) − at(o, mark(o, r)) < K`, through a map. **Not "
                   "applied.**"], "accent": "amber"},
        {"cells": ["§2, first sentence", f"\"{Q_S2}\" In force since Batch 20 it reads \"{Q_S2_A1}\" ⟨A1⟩",
                   f"`Allowed` (line {ln['Allowed']}) and `Admit` (line {ln['Admit']}), with one cell Observer. "
                   f"`NoAdmitWithoutLiveObserver` (line {dl[PROPS[0]]}) reads it on `admittedUnlive`.",
                   "In force as quoted. [[amber|Pending entries exist: A5]], dependent on ADR-0081 (Proposed), would "
                   "have \"for at least one cell Observer `o` in its cell\" read \"for every cell Observer seat "
                   "declared for its cell\"; [[amber|A3]], dependent on ADR-0054 (Proposed), would add coverage at a "
                   "workflow's edge and couple the orchestrator. **Neither is applied.**"], "accent": "amber"},
        {"cells": ["§2, coverage across rounds", f"\"{Q_S2R}\"",
                   f"`GrantT` (line {ln['GrantT']}): `mark[round] >= seal[round]`, for the one cell Observer.",
                   "In force as quoted. [[amber|A pending entry exists: A5]] would have it read \"granted only if "
                   "every declared cell Observer's `mark(o, r)` is at or beyond the seal\". **Not applied.**"],
         "accent": "amber"},
        ["§2, what this bounds", f"\"{Q_S2B}\"",
         f"`UnreadBounded` (line {dl[PROPS[1]]}): `Unread + PriorUnread <= K`, with an honest Observer "
         f"(`Heartbeat`).", "In force. The binding carries the honest watermark as a gap (below)."],
        ["§4", f"\"{Q_S4}\"", f"`Allowed`: `LiveC` enters only under `M_CORR`. `CorrelatorNeverGates` (line "
                              f"{dl[PROPS[2]]}) reads it on `refusedForCorr`.", "In force. No entry pending on it."],
        ["§8", f"\"{Q_S8H}\" \"{Q_S8A}\"", f"Rows `c-none-noadmit` and `c-nocouple-noadmit`, compared above. "
                                          f"Constants: \"{CONSTANTS_LINE[11:]}\".",
         f"The condition, met at B14 (ADR-0039 B14: \"{B14_SAYS}\")."],
        ["§8", f"\"{Q_S8B}\"", "Rows `c-none-unread`, `c-mark-unread` and `c-rounds-unread`, compared above.",
         "The condition, met at B14."],
        ["§8", f"\"{Q_S8C}\"",
         f"`{M.definition(mod, 'CorrelatorNeverGates')[1].strip()}`: a flag `Refuse` sets, and no `ENABLED` anywhere "
         f"in the module (compared at build time). Rows `c-none-corr` and `c-corr-corr`.",
         "The condition, met at B14, in the module's form and not in the form §8 words."],
        {"cells": ["§8, below the condition", f"[[amber|Pending ⟨A5⟩, not applied.]] \"{A5_S8_WORDS}\"",
                   "One cell Observer: `oLease`, `fresh.o`, `mark`.",
                   f"**Not applied**, and it changes no condition. The successor it names is asked for by a Proposed "
                   f"record; `{DUAL[5:]}` is headed \"Properties for ADR-0081 (Proposed)\" and has its own "
                   f"`CorrelatorNeverGates`, which is not this module's."], "accent": "amber"},
    ]
    y += c.table(X0, y, [("Section", 200, {}), ("ADR-0039, the accepted text (quoted at the pin)", 1160),
                         ("In the module", 930), ("Standing (compared at build time)", WW - 2290)],
                 crow, size=13.5, accent="blue", anchor="record") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The proofs, as the record has them", [
            f"\"{B25_SAYS.split(' The bound does not')[0]}\" (ADR-0039 B25).",
            f"Both digests and the {OBLIGATIONS} obligations are compared with the files at build time, and agree."],
         "blue", {}),
        ("The module after ADR-0039 A1", [
            f"\"{B20_SAYS}\" (ADR-0039 B20).",
            "A1, ratified in Batch 20, has the sequence count effects and not `Consult`. This module, frozen, counts "
            "every admit; I17 draws `RunCoupling.tla`."], "blue", {}),
        ("Pending, not applied", [
            "**A3** (with ADR-0054, Proposed), drafted 2026.10.08: §2, a workflow's edge and the orchestrator.",
            "**A4** (with ADR-0080, Proposed), drafted 2026.12.02: §1, a watermark in the reading's numbers.",
            "**A5** (with ADR-0081, Proposed), drafted 2026.12.02: §2, every declared cell Observer.",
            "Each takes force only with its record's ratification (their History rows). The build fails if any "
            "stops being pending."], "amber", {"dash": "6 4"}),
        ("What is owed", [
            f"A digest of the module in the TLC results: `{res['file'][5:]}` names none.",
            f"{len(not_run)} mutated cells TLC did not run (the matrix, above).",
            f"A graph check of the Lean encoding: \"{NO_GRAPH}\" (the binding's `enc-faithful(Coupling)` row, "
            f"below).",
            "§8 words `CorrelatorNeverGates` with `ENABLED`; the module states it with a flag.",
            "A module that tells \"at least one\" from \"every\": asked for by ADR-0081 §9, which is Proposed."],
         "red", {}),
    ], size=13.5) + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`, and the run that discharged it")
    y = P.proofs(c, X0, y, WW, ev, {
        "InitShape": "`Shape` (typing and three facts that hold under every mutation) at the start.",
        "QuietActions": "Five actions touch none of `round`, `tLive`, `seq`, `mark`, `seal`.",
        "NextShape": "`Shape` is kept by every step, under every mutation.",
        "InitInvU": "`InvU`, the inductive strengthening of `UnreadBounded`, at the start.",
        "NextInvU": "`InvU` is kept unless `M_MARK`, `M_ROUNDS` or `M_NOCOUPLE`.",
        "InvUBounded": "`InvU` gives `UnreadBounded`.",
        "UnreadBoundedAlways": "ADR-0039 §2's bound, for every behaviour and every `K`, `R`, `MaxRound`, unless one "
                               "of the three.",
        "NextNoAdmit": "`NoAdmitWithoutLiveObserver` is kept unless `M_NOCOUPLE`.",
        "NoAdmitWithoutLiveObserverAlways": "ADR-0039 §2, for every behaviour, unless `M_NOCOUPLE`.",
        "NextCorr": "`CorrelatorNeverGates` is kept unless `M_CORR`.",
        "CorrelatorNeverGatesAlways": "ADR-0039 §4, for every behaviour, unless `M_CORR`.",
        "SafeAlways": "All three, unmutated.",
        "MutNoCoupleAllowsAll": "Why `M_NOCOUPLE` must fail: every admit is allowed.",
        "MutMarkIgnoresBacklog": "Why `M_MARK` must fail: a leased, fresh Observer is live whatever its backlog.",
        "MutRoundsGrantsUncovered": "Why `M_ROUNDS` must fail: the next round's grant is enabled unread.",
        "MutCorrGates": "Why `M_CORR` must fail: a stale correlator refuses.",
    }, assumptions_note="the three constants are naturals; `K < R` is not assumed: the proof module's header") + 50

    # ---- Lean
    y = P.band(c, X0, y, "In Lean: the module re-encoded and its theorems proved again, and a model of the code")
    y = P.lean(c, X0, y, WW, ev, "Topak.Spec.Coupling",
               extra_card="No graph check of this encoding against TLC's state graphs: the binding's "
                          f"`enc-faithful(Coupling)` row says \"{NO_GRAPH}\".") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("`CouplingModel.lean`: a Coupling-shaped model of `State::apply`, proved of the model",
         [f"`{t}` (line {model_thms[t][1]}): depends on {', '.join(f'`{a}`' for a in model_thms[t][2])}"
          for t in MODEL_THMS] + [f"\"{words_model.group(0)}\" (`{CODE_LEAN[10:]}`)"], "blue",
         {"sub": "ADR-0053; ADR-0039 B36"}),
        ("`CouplingReplay.lean`: the reference's recorded traces, run through the model",
         [f"**{rp_sum.group(1)} traces · {P.n(int(rp_sum.group(2)))} steps · {rp_sum.group(3)} not matching** "
          f"(`{REPLAY[10:]}`)", f"model results: {rp_res.group(1)}", "**A test, not a proof.**"], "teal",
         {"sub": "ADR-0053; ADR-0039 B36"}),
        ("What the record says of it, and what it is not", [
            f"ADR-0053 \"{B36_SAYS}\" (ADR-0039 B36)",
            "It \"is not a refinement of Coupling.tla's encoding\" (the results file's words, left): it proves "
            "ADR-0039 §2 of a model of the code, and nothing of this module."], "red", {}),
    ], size=13.5) + 50

    # ---- premises
    y = P.band(c, X0, y, "What a theorem about the module rests on")
    y = P.premises(c, X0, y, WW, ev, PROPS, ["invariant(Coupling)"]) + 14
    y += c.table(X0, y, [(ENC_HEAD[0], 290, {}), (ENC_HEAD[1], 420), (ENC_HEAD[2], WW - 710)], enc, size=13.5,
                 accent="blue") + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `Coupling.tla` is drawn")
    y = P.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    ev["cited"][mod].append(CORR)
    P.digests(c, X0, y, WW, ev, extra=[(rel, sha, "ADR-0039 B25") for rel, sha in CITES.items()
                                       if rel not in ev["sha"]] + [(MODEL, M.sha16(MODEL),
                                                                    f"`{CODE_LEAN}`, `{REPLAY}`")],
              note="ADR-0039 B25 cites the proof module and its results file by digest, compared at build time; it "
                   "cites no digest of `Coupling.tla` itself.")
    return c
