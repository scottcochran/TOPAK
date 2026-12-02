"""I17 — `RunCoupling.tla`, the module ADR-0042 §8 asks for: the coupling of ADR-0039 §2 read over effects only, as
ADR-0041 §2 reads it. Three actions where `Coupling.tla` has one, and three counters where it has one. Drawn whole
from the module's own text and every results file about it: five properties, six mutations, five witnesses; checked
by TLC, proved and certified by TLAPS for every `K`, `R` and `MaxRound`, with the rows of
premise-corrections-results-2026.10.02.txt that run it without `K < R`. It is not re-encoded in Lean.

Built on modpage.py's bands (family I). Every row's verdict, the header's "must fail" lists and the records' figures
and digests are compared with the files at build time. ADR-0042, ADR-0041 and ADR-0039 are Accepted; the entries
pending on the clauses the module states (ADR-0042 A3, ADR-0041 A4, ADR-0039 A3, A4 and A5; their records ADR-0054,
ADR-0080 and ADR-0081 are Proposed) are drawn as pending, never as in force."""
import re

import modules as M
import modpage as P
from lib import Canvas, STATE_1202

ID, SLUG = "I17", "run-coupling"
NAME = "RunCoupling"
MODULE_FILES = ("spec/RunCoupling.tla", "spec/RunCoupling_proof.tla")
W = 3400

REC42 = "decisions/ADR-0042.md"
REC41 = "decisions/ADR-0041.md"
REC39 = "decisions/ADR-0039.md"
REC46 = "decisions/ADR-0046.md"
CORR = "spec/premise-corrections-results-2026.10.02.txt"
CORR_DRIVER = "spec/premise-corrections-results.sh"
DUAL = "spec/DualCoupling.tla"

# ---- what the diagram expects the files to say; the build compares each with its file, in both directions
H, X = "HOLDS", "COUNTEREXAMPLE"
PROPS = ["NoEffectWithoutLiveObserver", "UnreadEffectsBounded", "ConsultNeverCoupled", "SealCountsEffects",
         "RoundBoundCountsAll"]
SECTION = {PROPS[0]: "0039 §2", PROPS[1]: "0042 §2", PROPS[2]: "0041 §2", PROPS[3]: "0042 §5", PROPS[4]: "0042 §2"}
EXPECT = {("none", PROPS[0]): H, ("none", PROPS[1]): H, ("none", PROPS[2]): H, ("none", PROPS[3]): H,
          ("none", PROPS[4]): H,
          ("M_EMITSEQ", PROPS[1]): X, ("M_EMITSEQ", PROPS[3]): X, ("M_EMITSEQ", PROPS[0]): H,
          ("M_EMITSEQ", PROPS[2]): H, ("M_EMITSEQ", PROPS[4]): H,
          ("M_COUPLEALL", PROPS[2]): X, ("M_COUPLEALL", PROPS[1]): H, ("M_COUPLEALL", PROPS[0]): H,
          ("M_COUPLEALL", PROPS[3]): H,
          ("M_ROUNDS", PROPS[1]): X, ("M_ROUNDS", PROPS[0]): H, ("M_ROUNDS", PROPS[3]): H,
          ("M_MARK", PROPS[1]): X, ("M_MARK", PROPS[0]): H,
          ("M_NOCOUPLE", PROPS[0]): X, ("M_NOCOUPLE", PROPS[1]): X,
          ("M_BOUNDEFF", PROPS[4]): X}
# what TLC shows each mutation break; what the header's "must fail" sentence names; and where TLC breaks more
MUST_BREAK = {"M_EMITSEQ": ["UnreadEffectsBounded", "SealCountsEffects"], "M_COUPLEALL": ["ConsultNeverCoupled"],
              "M_ROUNDS": ["UnreadEffectsBounded"], "M_MARK": ["UnreadEffectsBounded"],
              "M_NOCOUPLE": ["NoEffectWithoutLiveObserver", "UnreadEffectsBounded"],
              "M_BOUNDEFF": ["RoundBoundCountsAll"]}
HEADER_SAYS = {"M_EMITSEQ": "UnreadEffectsBounded and SealCountsEffects must fail.",
               "M_COUPLEALL": "ConsultNeverCoupled must fail.", "M_ROUNDS": "UnreadEffectsBounded must fail.",
               "M_MARK": "UnreadEffectsBounded must fail.", "M_NOCOUPLE": "NoEffectWithoutLiveObserver must fail.",
               "M_BOUNDEFF": "RoundBoundCountsAll must fail."}
BEYOND_HEADER = {"M_NOCOUPLE": ["UnreadEffectsBounded"]}
WITNESSES = ["NeverRoundTwo", "NeverRefused", "NeverRefusedOnActuates", "NeverConsultedWhileStalled",
             "NeverSealedOnActuates"]
ROWS = 27
EXPECTED_LINE = ("none HOLDS on all five; M_EMITSEQ breaks UnreadEffectsBounded and SealCountsEffects only (the "
                 "reference before ADR-0042: D-0042-1); M_COUPLEALL breaks ConsultNeverCoupled only; M_ROUNDS and "
                 "M_MARK break UnreadEffectsBounded only; M_NOCOUPLE breaks NoEffectWithoutLiveObserver and "
                 "UnreadEffectsBounded (D-0039-1); M_BOUNDEFF breaks RoundBoundCountsAll (its other rows are not "
                 "run: the state space is unbounded); witnesses VIOLATED")
CONSTANTS_LINE = ("constants: K=1, R=4, MaxRound=2; one Thinker and its cell Observer; three actions (Consult, "
                  "Actuate, Report)")
RESULTS_CITE = "ADR-0042 §8, Proposed"
HEADER_LINE1 = "Properties for ADR-0042 (Proposed), Run's mechanism obligations, with the"
ASSUMPTIONS = r"KNat == K \in Nat · RNat == R \in Nat · MaxRoundNat == MaxRound \in Nat"
ACTIONS = ["GrantT", "Consult", "Actuate", "Report", "RefuseEffect", "EndRoundT", "Stale", "GrantO", "EndO",
           "Heartbeat"]
# the premise-corrections rows of this module: (property, verdict, K R MaxRound as the driver passes them)
CORR_SECTION = "-- RunCoupling: UnreadEffectsBounded without K < R, K R MaxRound as shown"
CORR_EXPECT = {"pc-rc-k3r2": ("UnreadEffectsBounded", H, "3 2 2"),
               "pc-rc-k3r2-actuates": ("NeverRefusedOnActuates", H, "3 2 2"),
               "pc-rc-k1r4-actuates": ("NeverRefusedOnActuates", X, "1 4 2")}
CORR_NOT_RERUN = ("RunCoupling's (3) in RunCoupling-results-2026.09.29.txt (rc-emitseq-seal COUNTEREXAMPLE, "
                  "rc-rounds-seal HOLDS)")
# the records' Status lines and History rows, as the records have them
STATUS_42 = ("**Status:** Accepted (genesis) · 2026.09.30 — ~~**§1–§5, §7, §8 only; §6 stays Proposed**~~ **whole, "
             "§6 since 2026.10.04** ⟨B30⟩ · confirmation required (ADR-0029 C4; C2 for §6) ⟨B20⟩ ⟨B22⟩ ⟨B25⟩ ⟨B30⟩ "
             "⟨B31⟩ ⟨B34⟩")
STATUS_41 = ("**Status:** Accepted (genesis) · 2026.09.30 · confirmation required (ADR-0029 C1, C4) ⟨B20⟩ ⟨B25⟩ "
             "⟨B34⟩")
STATUS_39 = ("**Status:** Accepted (genesis) · 2026.09.29 · confirmation required (ADR-0029 C4) ⟨B14⟩ ⟨B20⟩ ⟨B25⟩ "
             "⟨B34⟩ ⟨B36⟩")
B20_SAYS = ("`spec/RunCoupling.tla` (run 2026.09.29) carries the four properties, `M_EMITSEQ` breaking "
            "`UnreadEffectsBounded` and `SealCountsEffects` only")
B25_42 = ("`spec/RunCoupling_proof.tla` (`493b5b19b5e5ae05`) proves `UnreadEffectsBounded` unless `M_EMITSEQ`, "
          "`M_MARK`, `M_ROUNDS` or `M_NOCOUPLE`, `SealCountsEffects` unless `M_EMITSEQ` (the premise table had named "
          "`M_ROUNDS`; ADR-0046 §5), and `RoundBoundCountsAll` unless `M_BOUNDEFF`; results "
          "`spec/RunCoupling-proof-results-2026.10.02.txt` (`66b9c22153bca45c`), checked by T-0045-31 (ADR-0046).")
B25_41 = ("`spec/RunCoupling_proof.tla` (`493b5b19b5e5ae05`, 469 obligations) proves `NoEffectWithoutLiveObserver` "
          "unless `M_NOCOUPLE`, and `ConsultNeverCoupled`, an `ENABLED` invariant, unless `M_COUPLEALL`; results "
          "`spec/RunCoupling-proof-results-2026.10.02.txt` (`66b9c22153bca45c`), checked by T-0045-31 (ADR-0046).")
CITES = {"spec/RunCoupling_proof.tla": "493b5b19b5e5ae05",
         "spec/RunCoupling-proof-results-2026.10.02.txt": "66b9c22153bca45c"}
OBLIGATIONS = 469
S46_5 = ("`RunCoupling`: `SealCountsEffects` breaks under `M_EMITSEQ`, not `M_ROUNDS`, which never touches a seal. "
         "The results file's rows `rc-emitseq-seal` and `rc-rounds-seal` say so; the table transcribed the wrong "
         "one.")
D0042 = "**D-0042-1 is the reference as it stands on 2026.09.29.**"
# the clauses the module states, as the accepted texts have them (whitespace collapsed)
Q39_S2 = "**An effect-bearing admit, `Actuate` or `Report`, under a Thinker's lease in Run** requires `live(o)`"
Q39_S2_ONE = "for at least one cell Observer `o` in its cell"
Q39_S1 = ("In Run, `seq(t)` counts `t`'s **effect-bearing admits**, `Actuate` and `Report`, and not `Consult` "
          "(ADR-0042 §2)")
Q41_S2 = ("**`R3-observer-live` refuses `Actuate` and `Report` under a `thinker` seat when no cell Observer is live. "
          "It does not name `Consult`.**")
Q41_S2B = "**A principal with a lagging Observer can still read and cannot act.**"
Q42_S2 = ("**`seq(t)` is the number of `Actuate` and `Report` admits applied under `t`'s lease in its current "
          "round.**")
Q42_S2R = "**The round bound `R` counts every admit**, `Consult` included."
Q42_S5 = "**A Run round ends when its lease ends, and the topic seals at the final sequence number.**"
Q42_S5B = "The seal now counts every effect, so the condition means what R1 intended."
Q8_H = ("**A TLC check, as a new module**, since `Coupling.tla` is cited by digest in an accepted record. One "
        "Thinker, one cell Observer, at least two rounds, and **three separate actions** in place of one `Admit`:")
Q8_A = ("**`UnreadEffectsBounded`**: with an honest Observer, the Thinker's unread `Actuate` and `Report` admits, "
        "summed over all its rounds, never exceed `K`. Mutation **`M_EMITSEQ`**: only `Report` advances the "
        "sequence. It must fail, with a trace of invocations admitted past `K` while the mark stands still. "
        "**`M_EMITSEQ` is the reference before this record.**")
Q8_B = ("**`ConsultNeverCoupled`**: a state predicate using `ENABLED`. With a live lease and the round bound not "
        "reached, `Consult` stays enabled whatever the Observer's state. Mutation `M_COUPLEALL`: `Consult` is "
        "coupled. It must fail.")
Q8_C = ("**`SealCountsEffects`**: at the end of a round the seal equals the number of effect-bearing admits in it. "
        "Mutation `M_ROUNDS`, carried over from `Coupling.tla`, must still fail.")
Q8_D = "**`RoundBoundCountsAll`**: no round admits more than `R` actions of any kind."
# the pending entries on those clauses, as the records mark them
PENDING = [
    (REC42, "A3", "0054", "**Pending:** **A3**, drafted 2026.10.08, dependent on ADR-0054 (Proposed): two more ends "
                          "of a round, at a workflow node and at an applied route (§5), marked inline and not "
                          "applied.",
     "*Pending ⟨A3⟩, not applied. The table gains two rows (ADR-0054 §3, §4, Proposed):*"),
    (REC41, "A4", "0054", "**Pending:** **A4**, drafted 2026.10.08, dependent on ADR-0054 (Proposed): `Route`'s "
                          "envelope and R3 scoped to `orchestrator` (§1)",
     "The Run half of the floor gains two entries, and `R3-observer-live` is scoped to the new kind."),
    (REC39, "A3", "0054", "**A3**, drafted 2026.10.08, dependent on ADR-0054 (Proposed):",
     "*Pending ⟨A3⟩, not applied. **Coverage at a workflow's edge, and the orchestrator coupled** (ADR-0054, "
     "Proposed).*"),
    (REC39, "A4", "0080", "**A4**, drafted 2026.12.02, dependent on ADR-0080 (Proposed):",
     "Condition 3 is to read: `seq(t) − at(o, mark(o, r)) < K`"),
    (REC39, "A5", "0081", "**Pending:** **A5**, drafted 2026.12.02, dependent on ADR-0081 (Proposed):",
     "*Pending ⟨A5⟩, not applied. **Every declared cell Observer** (ADR-0081 §3, Proposed). In the first sentence, "
     "as ⟨A1⟩ has it, \"for at least one cell Observer `o` in its cell\" is to read \"for every cell Observer seat "
     "declared for its cell\"."),
]
DUAL_SAYS = ("Coupling.tla and RunCoupling.tla have one cell Observer, with which \"at least one\" and \"every\" are "
             "one predicate; they are frozen by digest and are not changed.")
INVARIANT_ROUTE = "T-0045-31"
MODULE_QUOTES = ["every admit in the round, of any kind; what R bounds",
                 "what the mechanism counts, and what the watermark is over",
                 "a ghost: the true number of effect-bearing admits in the round",
                 "is Coupling.tla's and is not modeled", "A step, and not an effect",
                 "An invocation advances the sequence and leaves a record at that number.",
                 "The second flag is the refusal ADR-0042 §8 asks to see",
                 "never above what the mechanism's sequence says exists",
                 "The count is over the ghost: what happened, not what the mechanism numbered",
                 "K < R (ADR-0039 §1); MaxRound = 2 for the sums below"]
PROOF_QUOTES = ["it is a state lemma proved by ExpandENABLED and lifted by PTL"]
ELSEWHERE = ["E2", "E6", "G3", "H3"]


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
    expected), every one as the file itself expected; and the file's text, whitespace collapsed. The file's Modules
    line must cite the module at its digest."""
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
    return rows, re.sub(r"\s+", " ", "\n".join(lines))


def build():
    ev = M.evidence(NAME)
    mod, prf = ev["files"]["module"], ev["files"]["proof"]
    res = ev["tlc"]
    rows = res["rows"]
    src = M.text(mod)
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
          f"the module's witnesses {wit} are not the five the results file violates unmutated")
    _need(len(rows) == ROWS == len(EXPECT) + len(WITNESSES), f"{res['file']} no longer has {ROWS} rows")
    cells = M.matrix(res)[2]
    for mt, props in MUST_BREAK.items():
        _need(sorted(p for (k, p), r in cells.items() if k == mt and r["verdict"] == X) == sorted(props),
              f"{mt} breaks other than the diagram records")
        _need(HEADER_SAYS[mt] in hm[mt], f"the header's text for {mt}: re-read {mod}")
        named = [p for p in PROPS if p in HEADER_SAYS[mt]]
        _need(sorted(set(props) - set(named)) == sorted(BEYOND_HEADER.get(mt, [])) and set(named) <= set(props),
              f"what TLC breaks under {mt} beyond the header's sentence is no longer {BEYOND_HEADER.get(mt, [])}")
    not_run = [(mt, p) for mt in MUST_BREAK for p in PROPS if (mt, p) not in cells]
    _need(res["head"].get("expected") == EXPECTED_LINE, f"{res['file']}'s expected: line has changed")
    _need(res["head"].get("jar", "").endswith(CONSTANTS_LINE), f"{res['file']}'s constants have changed")
    _need(res["cite"] == RESULTS_CITE and M.header_comment(mod)[0].strip() == HEADER_LINE1,
          "the results file or the module's header no longer calls ADR-0042 Proposed: re-read the note under Status")
    st = {s["name"]: s for s in ev["statements"]}
    for p in PROPS:
        t = st[f"{p}Always"]
        _need(t["prove"] == f"Spec => []{p}" and sorted(re.findall(r'Mut # "(\w+)"', t["assume"])) ==
              sorted(mt for mt in MUST_BREAK if p in MUST_BREAK[mt]),
              f"{p}Always does not exclude exactly the mutations that break {p} per TLC")
    _need(st["SafeAlways"]["assume"] == 'Mut = "none"', "SafeAlways' hypothesis")
    _need(ev["proof"]["assumptions"] == ASSUMPTIONS, "the proof run's Assumptions line")
    _need("ENABLED Consult" in M.definition(mod, "ConsultNeverCoupled")[1],
          "ConsultNeverCoupled no longer uses ENABLED")
    variables = re.findall(r"\w+", M.definition(mod, "vars")[1].split("==", 1)[1])
    acts = actions(mod)
    _need(acts == ACTIONS, f"the module's actions are {acts}")
    nc = [M.enclosing(mod, i) for i in M.code_lines_with(mod, '"M_NOCOUPLE"')]
    _need(nc == ["Coupled", "GrantT"], f"M_NOCOUPLE acts in {nc}")
    # ---- the premise-corrections rows
    crows, ctext = corrections(mod)
    _need({r["name"]: (r["prop"], r["verdict"]) for r in crows} == {k: v[:2] for k, v in CORR_EXPECT.items()}
          and all(r["mut"] == "none" for r in crows), f"{CORR}'s RunCoupling rows are not the three expected")
    drv = M.text(CORR_DRIVER)
    for k, (p, v, consts) in CORR_EXPECT.items():
        _need(re.search(rf"^row {v}\s+\./runcoupling-run\.sh {k}\s+none {p}\s+{consts}$", drv, re.M),
              f"{CORR_DRIVER} no longer runs {k} at K R MaxRound = {consts}")
    control = [r for r in ws if r["prop"] == "NeverRefusedOnActuates"][0]
    _need("K={}, R={}, MaxRound={};".format(*CORR_EXPECT["pc-rc-k1r4-actuates"][2].split()) in CONSTANTS_LINE,
          "the control row is no longer at the 2026.09.29 run's constants")
    _need(CORR_NOT_RERUN in ctext, f"{CORR}'s 'Not rerun here' paragraph")
    by_name = {r["name"]: r for r in rows}
    _need(by_name["rc-emitseq-seal"]["verdict"] == X and by_name["rc-rounds-seal"]["verdict"] == H,
          "rc-emitseq-seal and rc-rounds-seal")
    # ---- the records
    raw = {r_: M.text(r_) for r_ in (REC42, REC41, REC39, REC46)}
    rec = {r_: re.sub(r"\s+", " ", t) for r_, t in raw.items()}
    for r_, line in ((REC42, STATUS_42), (REC41, STATUS_41), (REC39, STATUS_39)):
        _need(line in raw[r_], f"{r_}'s Status line has changed: re-read it, and the status strip")
    _need(B20_SAYS in rec[REC42] and B25_42 in rec[REC42], "ADR-0042's B20 or B25 row")
    _need(B25_41 in rec[REC41], "ADR-0041's B25 row")
    for rel, sha in CITES.items():
        _need(f"`{sha}`" in rec[REC42] and f"`{sha}`" in rec[REC41] and M.sha16(rel) == sha,
              f"ADR-0042 B25's and ADR-0041 B25's digest of {rel}")
    _need(ev["proof"]["obligations"] == OBLIGATIONS == ev["cert"]["total"], "ADR-0041 B25's 469 obligations")
    _need("469" not in B25_42, "ADR-0042 B25 now gives a count of obligations: re-read the card")
    _need(M.sha16(mod) not in rec[REC42] and M.sha16(mod) not in rec[REC41] and ".lean" not in raw[REC42]
          and ".lean" not in raw[REC41], "ADR-0042 or ADR-0041 now cites RunCoupling.tla's digest, or a Lean file")
    _need(S46_5 in rec[REC46], "ADR-0046 §5's third correction")
    _need(D0042 in rec[REC42], "ADR-0042 §7 on D-0042-1")
    for r_, qs in ((REC39, (Q39_S2, Q39_S2_ONE, Q39_S1)), (REC41, (Q41_S2, Q41_S2B)),
                   (REC42, (Q42_S2, Q42_S2R, Q42_S5, Q42_S5B, Q8_H, Q8_A, Q8_B, Q8_C, Q8_D))):
        for q in qs:
            _need(q in rec[r_], f"{r_} no longer says {q[:50]!r}: re-read the section and the entries pending on it")
    for r_, tag, adr, on_line, inline in PENDING:
        _need(on_line in rec[r_] and inline in rec[r_],
              f"{r_}'s pending mark for {tag} has changed: re-read whether the entry is still pending")
        row = [ln for ln in raw[r_].split("\n") if ln.startswith(f"| {tag} | Amendment (dependent) |")]
        _need(len(row) == 1 and "| **Pending** — drafted" in row[0] and f"ADR-{adr}" in row[0],
              f"{r_}'s History row {tag} is no longer Pending on ADR-{adr}")
        _need(re.search(r"^\*\*Status:\*\* Proposed", M.text(f"decisions/ADR-{adr}.md"), re.M),
              f"ADR-{adr} is no longer Proposed: re-read the pending entries")
    dual = re.sub(r"\s+", " ", " ".join(M.header_comment(DUAL)))
    _need(DUAL_SAYS in dual and "ADR-0081 (Proposed)" in dual, f"{DUAL}'s header")
    der = P.md_rows(P.PREMISES, P.DERIVED_HEAD, ["invariant(RunCoupling)"])
    _need(der[0][1] == INVARIANT_ROUTE and ev["files"]["lean"] is None,
          "the binding's invariant(RunCoupling) row now names another route: re-read the Lean note")

    c = Canvas(ID,
               "`RunCoupling.tla`: in Run the coupling is on effects. No `Actuate` or `Report` without a live cell "
               "Observer, unread effects never above `K`, `Consult` never coupled, the seal counts effects, and `R` "
               "bounds every action. Five invariants, six mutations: checked by TLC, proved by TLAPS",
               "The module ADR-0042 §8 asks for, with the coupling of ADR-0039 §2 read as ADR-0041 §2 reads it, "
               "drawn from its own text and from every results file about it, all read at build time: three actions "
               "where `Coupling.tla` has one `Admit`, and three counters where it has one; the five properties and "
               "the section each states; every mutation by every property beside what the header says must fail; "
               "the witnesses; the rows that run the bound without `K < R`; the records' figures and digests; every "
               "theorem and lemma; and the certified run. **What is checked or proved here is checked or proved of "
               "the module, at its constants or by its proofs, and not of the reference.** ADR-0042, ADR-0041 and "
               "ADR-0039 are Accepted. **The entries pending on the clauses drawn (ADR-0042 A3, ADR-0041 A4, "
               "ADR-0039 A3, A4, A5) are not applied**, and each clause is drawn as the accepted text has it.",
               W,
               f"spec/RunCoupling.tla (its header, every definition); spec/RunCoupling_proof.tla (its header, every "
               f"THEOREM and LEMMA); {res['file']}; {ev['files']['proof_results']}; {ev['files']['cert']}; {CORR} "
               f"(its RunCoupling rows) and {CORR_DRIVER} (their constants); {P.PREMISES} (the five RunCoupling rows "
               f"and invariant(RunCoupling)); ADR-0042 Status, Pending, §2, §5, §7, §8, History B20, B25, A3; "
               f"ADR-0041 Status, Pending, §1 (A4's mark), §2, History B25, A4; ADR-0039 Status, Pending, §1, §2, "
               f"History A3, A4, A5; ADR-0046 §5; the Status lines of ADR-0054, ADR-0080 and ADR-0081; {DUAL} (its "
               f"header); the manifest's titles of {', '.join(ELSEWHERE)}. Every file read at the pin its links "
               f"open, and checked equal to the tree",
               state=STATE_1202)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    y = P.status_strip(c, X0, X1, y, P.status_items(ev, [
        ("ADR-0042", "accepted", "C4; C2 for §6"), ("ADR-0041", "accepted", "C1, C4"),
        ("ADR-0039", "accepted", "C4"),
        ("ADR-0042 A3 · ADR-0041 A4 · ADR-0039 A3, A4, A5", ("Pending · not applied", "amber", "6 4"), ""),
        ("ADR-0054, ADR-0080, ADR-0081", "proposed", "")], tail=[
        ("Lean", ("Not re-encoded in Lean", "grey", "2 3"), "")]))
    y += c.para(X0, y, WW, P.WORDS + f" The module's header and `{res['file'][5:]}` still call ADR-0042 Proposed "
                f"(\"{RESULTS_CITE}\"): both were written on 2026.09.29, before Batch 20 ratified the record on "
                f"2026.09.30.", 14.5, "muted") + 34

    # ---- the picture
    ln = {n_: M.definition(mod, n_)[0] for n_ in ("LiveO", "EffectAllowed", "ConsultAllowed", "GrantT", "Consult",
                                                  "Actuate", "Report", "RefuseEffect", "EndRoundT", "Heartbeat")}
    y = P.band(c, X0, y, "The mechanism, as the module states it: an effect needs the cell Observer live, a read "
                         "does not, and what the watermark is over is what the mechanism counts")
    y = P.flow_picture(
        c, X0, y, WW,
        ("The Thinker asks to act", ["`Consult`, `Actuate` or `Report`: three actions, where `Coupling.tla` has one "
                                     "`Admit`"], "brown"),
        (f"The coupling, on effects only (`LiveO`, line {ln['LiveO']}; `EffectAllowed`, line {ln['EffectAllowed']}; "
         f"`ConsultAllowed`, line {ln['ConsultAllowed']})", [
            "**①** `LiveO`: a live lease, a fresh heartbeat, and `seq - mark[round] < K` (ADR-0039 §1). `M_MARK` "
            "[[red|drops the watermark test]].",
            "**②** `EffectAllowed`: an `Actuate` or a `Report` needs `LiveO` (ADR-0039 §2, as ADR-0041 §2 reads "
            "it). `M_NOCOUPLE` [[red|drops the need]].",
            "**③** `ConsultAllowed`: a `Consult` needs nothing of the Observer (ADR-0041 §2). `M_COUPLEALL` "
            "[[red|couples it too]].",
            "**④** `acts < R`: the round bound counts every action (ADR-0042 §2). `M_BOUNDEFF` [[red|exempts]] "
            "`Consult`.",
            f"**⑤** `GrantT` (line {ln['GrantT']}): round `r+1` is granted only when `mark[round] >= seal[round]` "
            f"(ADR-0039 §2). `M_ROUNDS` and `M_NOCOUPLE` [[red|drop the wait]]."], "teal"),
        (f"An effect refused (`RefuseEffect`, line {ln['RefuseEffect']})", [
            "`~EffectAllowed`: `refused` is set, and `refusedOnActuates` when the Observer is leased and fresh and "
            "the backlog of `K` is invocations alone (`rep = 0`). The module has no refusal of a `Consult`."],
         "red"),
        ("The state: one Thinker's counters, its cell Observer, and two seals a round", "teal", [
            ("Three counters, where `Coupling.tla` has one: `acts`, `seq`, `eff`", [
                "`acts`: \"every admit in the round, of any kind; what R bounds\"",
                "`seq`: \"what the mechanism counts, and what the watermark is over\"",
                "`eff`: \"a ghost: the true number of effect-bearing admits in the round\" (the header). "
                "`M_EMITSEQ` [[red|leaves]] `seq` [[red|still on an]] `Actuate`."], "teal"),
            ("The cell Observer: `oLease`, `fresh`, `mark`", ["its lease, its heartbeat's freshness, and one "
                                                              "watermark per round. The correlator \"is "
                                                              "Coupling.tla's and is not modeled\" (the header)."],
             "pink"),
            ("The seals: `seal`, `effSeal`", [f"the sequence, and the ghost count, when a round ends (`EndRoundT`, "
                                              f"line {ln['EndRoundT']})"], "teal")]),
        ("The flag an effect sets", ["`admittedUnlive`: an `Actuate` or a `Report` went through while `LiveO` was "
                                     "false"], "grey"),
        [("ADR-0039 §2, read on `admittedUnlive`", ["`NoEffectWithoutLiveObserver`"], "record"),
         ("ADR-0042 §2 and §5, read on the counters and the seals", [
             "`UnreadEffectsBounded`: `eff`, `mark` and `effSeal`, the ghost and not the sequence",
             "`SealCountsEffects`: `seal` against `effSeal`", "`RoundBoundCountsAll`: `acts` against `R`"], "state"),
         ("ADR-0041 §2, read on what is enabled", ["`ConsultNeverCoupled`: with a live round and `acts < R`, "
                                                   "`ENABLED Consult`"], "state")],
        {"ask": "asks", "write": "⑥ the counters", "act": "⑦ a flag",
         "end": f"⑧ `EndRoundT`, line {ln['EndRoundT']}: the round seals at its sequence"},
        "**Key.** ① is `live(o)`; ② and ③ are the two tests, one for effects and one for a read; ④ is the round "
        f"bound; ⑤ the grant path's condition; ⑥ an admitted action: `Consult` (line {ln['Consult']}) advances "
        f"`acts` alone, `Actuate` (line {ln['Actuate']}) and `Report` (line {ln['Report']}) advance `acts`, `eff` "
        f"and `seq`; ⑦ what an effect records; ⑧ ends a round. A heartbeat (`Heartbeat`, line {ln['Heartbeat']}) "
        "raises a watermark, never above the sequence. Dotted blue lines show what each property reads; red marks "
        "where each mutation acts. The picture is the diagram's own drawing of the definitions below.") + 50

    # ---- the machine
    y = P.band(c, X0, y, f"The machine: {len(variables)} variables, {len(acts)} actions, three constants besides "
                         f"`Mut` (`RunCoupling.tla`)")
    y = P.machine(c, X0, y, WW, mod, [
        [("Constants, the rounds, the variables by group, and the start",
          ["Rounds", "counters", "observer", "seals", "flags", "Init"],
          [f"`CONSTANTS Mut, K, R, MaxRound` (line {M.line_of(mod, r'^CONSTANTS Mut, K, R, MaxRound')}), with the "
           f"module's note \"K < R (ADR-0039 §1); MaxRound = 2 for the sums below\"",
           f"`VARIABLES` (line {M.line_of(mod, r'^VARIABLES round, tLive, acts')}): {len(variables)}"], "grey"),
         ("Liveness and the two tests: `Coupled`, `LiveO`, `EffectAllowed`, `ConsultAllowed`",
          ["Coupled", "LiveO", "EffectAllowed", "ConsultAllowed"],
          ["`live(o)` of ADR-0039 §1, over the sequence, with the heartbeat's age abstracted to `fresh`."], "teal"),
         (None, ["GrantT"], ["A later round waits until the last was read to its seal. All four counters "
                             "restart."], "teal"),
         (None, ["Consult"], ["\"A step, and not an effect\": it advances `acts` and no other counter."], "teal")],
        [(None, ["Actuate"], ["\"An invocation advances the sequence and leaves a record at that number.\" Under "
                              "`M_EMITSEQ` it does not."], "teal"),
         (None, ["Report"], ["Counted in `rep` too, so that a backlog of invocations alone can be told."], "teal"),
         (None, ["RefuseEffect"], ["\"The second flag is the refusal ADR-0042 §8 asks to see\" (the module's "
                                   "comment)."], "red"),
         (None, ["EndRoundT"], ["Two seals: the sequence, and the ghost."], "teal")],
        [(None, ["Heartbeat"], ["Honest: \"never above what the mechanism's sequence says exists\" (the header)."],
          "pink"),
         ("Staleness, and the Observer's lease", ["Stale", "GrantO", "EndO"], [], "grey"),
         ("What `UnreadEffectsBounded` sums", ["Unread", "PriorUnread"],
          ["\"The count is over the ghost: what happened, not what the mechanism numbered\" (the module's "
           "comment)."], "teal"),
         ("`Next` and `Spec`", ["Next", "Spec"], ["No fairness: safety only."], "grey")],
    ]) + 50

    # ---- the properties
    y = P.band(c, X0, y, "The five properties, the record section each states, and how each is shown")
    y = P.properties(c, X0, y, WW, ev, [(p_, f"ADR-{s_}", w_) for p_, s_, w_ in head_props]) + 50

    # ---- the mutations
    y = P.band(c, X0, y, "The mutations: what each does, where it acts, and what the header says must fail")
    lines = src.split("\n")
    mrows = []
    for mt in MUST_BREAK:
        at = M.code_lines_with(mod, f'"{mt}"')
        _need(at, f"{mt} acts on no line of code")
        lem = [s for s in ev["statements"] if s["kind"] == "LEMMA" and f'Mut = "{mt}"' in (s["assume"] or "")]
        ho = [p for (k, p), r in cells.items() if k == mt and r["verdict"] == H]
        beyond = BEYOND_HEADER.get(mt, [])
        mrows.append({"cells": [
            f"`{mt}`", hm[mt],
            "; ".join(f"`{M.enclosing(mod, i)}`, line {i}: {P.code(lines[i - 1])}" for i in at),
            ", ".join(f"`{p}`" for p in MUST_BREAK[mt]) +
            (f"\n[[red|The header's sentence does not name]] {', '.join(f'`{p}`' for p in beyond)}" if beyond
             else ""),
            ", ".join(f"`{p}`" for p in ho) or "—",
            "; ".join(f"`{s['name']}` (line {s['line']}): `{s['prove']}`" for s in lem) or "—"],
            "accent": "red" if beyond else "grey"})
    y += c.table(X0, y, [("Mutation", 190, {}), ("What it does, and what must fail (the module's header)", 700),
                         ("Where it acts", 900), ("Breaks, per TLC", 420), ("Leaves holding, per TLC", 420),
                         ("Why it must fail (the proof module's lemma; the counterexample is TLC's)", WW - 2630)],
                 mrows, size=13.5, accent="red", anchor="mutations") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The header says must fail", [f"`{mt}`: \"{HEADER_SAYS[mt]}\"" for mt in MUST_BREAK] +
         ["Each compared with TLC's rows at build time. **One differs**: under `M_NOCOUPLE` TLC breaks "
          "`UnreadEffectsBounded` too (row `rc-nocouple-unread`), which the header's sentence does not name. The "
          "results file's expected line names both, and `UnreadEffectsBoundedAlways` excludes `M_NOCOUPLE`."],
         "red", {}),
        ("The results file expects", [f"\"{EXPECTED_LINE}\" (`{res['file'][5:]}`, line 3)"], "grey", {}),
        ("The records say", [f"\"{B20_SAYS}\" (ADR-0042 B20). The module states five: the fifth, "
                             f"`NoEffectWithoutLiveObserver`, is ADR-0039 §2's, and §8 lists four.",
                             f"\"{D0042}\" (ADR-0042 §7); the header, of `M_EMITSEQ`: \"THIS IS THE REFERENCE BEFORE "
                             f"ADR-0042, and it is declared there as D-0042-1.\""], "blue", {}),
        ("The diagram expects, and compares", [
            f"Every cell below against its own literal, both ways: {len(EXPECT)} cells run, every one as expected, "
            f"and {len(not_run)} not run. Each theorem's hypotheses exclude exactly the mutations TLC shows breaking "
            f"its property (compared)."], "grey", {}),
    ], size=13.5) + 50
    _need("THIS IS THE REFERENCE BEFORE ADR-0042, and it is declared there as D-0042-1." in hm["M_EMITSEQ"],
          "the header's words on M_EMITSEQ")

    # ---- the matrix
    y = P.band(c, X0, y, f"Every mutation by every property, read from `{res['file'][5:]}`: {len(EXPECT)} of its "
                         f"{len(rows)} rows")
    y += P.matrix_table(c, X0, y, WW, ev, PROPS, EXPECT, hm) + 14
    by_mut = {mt: [p for m_, p in not_run if m_ == mt] for mt in MUST_BREAK}
    y += c.para(X0, y, WW, f"Constants: \"{res['head']['jar'].split(' · ', 1)[1]}\" (the file's header; "
                f"`{res['head']['jar'].split(' · ')[0]}`). **{len(not_run)} of the {len(MUST_BREAK) * len(PROPS)} "
                f"mutated cells are not run**: " +
                "; ".join(f"`{mt}` on {', '.join(f'`{p}`' for p in ps)}" for mt, ps in by_mut.items() if ps) +
                ". Of `M_BOUNDEFF` the file says \"its other rows are not run: the state space is unbounded\". TLAPS "
                "proves each of those properties under a hypothesis that leaves that mutation in (the proofs, "
                "below). **The file names no digest of the module**: the build checks that `RunCoupling.tla` has not "
                "changed since the file was committed (git, at the pin), which shows order, not which text TLC ran.",
                13.5, "muted") + 50

    # ---- witnesses
    y = P.band(c, X0, y, "Witnesses: each `Never…` property must be violated unmutated, so the coupling is shown "
                         "to refuse an effect while a read goes through")
    y += P.witnesses_table(c, X0, y, WW, ev, {
        "NeverRoundTwo": "A second round is granted, after coverage.",
        "NeverRefused": "The coupling refuses an effect.",
        "NeverRefusedOnActuates": "An effect is refused for a backlog of invocations alone, with a fresh Observer: "
                                  "\"the refusal ADR-0042 §8 asks to see\". This is the witness that needs `K < R` "
                                  "(below).",
        "NeverConsultedWhileStalled": "A `Consult` is admitted while the Observer is not live: a Thinker whose "
                                      "Observer lags can read.",
        "NeverSealedOnActuates": "A round with no `Report` seals above zero: the seal counts invocations.",
    }) + 50

    # ---- the corrections rows
    y = P.band(c, X0, y, f"Without `K < R`, and one corrected entry: the rows of `{CORR[5:]}` that are this module's")
    k_of = {k: v[2].split() for k, v in CORR_EXPECT.items()}
    reading = {
        "pc-rc-k3r2": "The bound holds with `K` above `R`.",
        "pc-rc-k3r2-actuates": "With `K` above `R` no refusal for a backlog of invocations is reachable.",
        "pc-rc-k1r4-actuates": f"The control, at the 2026.09.29 run's constants: the refusal is reachable. That "
                               f"run's `{control['name']}` row is the same property at the same constants "
                               f"({P.n(control['states'])} states found there).",
    }
    half = (WW - 30) / 2
    t1 = c.table(X0, y, [("Row", 230, {}), ("K · R · MaxRound", 170), ("Property", 270), ("TLC, unmutated", 320),
                         ("The file's own verdict", 190), ("What it shows (the diagram's reading)", half - 1180)],
                 [[f"`{r['name']}`", " · ".join(k_of[r["name"]]), f"`{r['prop']}`",
                   ("[[red|COUNTEREXAMPLE]]" if r["verdict"] == X else "**HOLDS**") + f" · {P.n(r['states'])} states",
                   f"expected {r['expected']} · AS EXPECTED", reading[r["name"]]]
                  for r in crows], size=13.5, accent="teal", anchor="corrections")
    hdr = re.sub(r"\s+", " ", " ".join(M.header_comment(prf)))
    seal_note = ("SealCountsEffects breaks under M_EMITSEQ, which lets an actuation count as an effect without "
                 "advancing the sequence, and not under M_ROUNDS, which never touches a seal")
    _need(seal_note in hdr, "the proof module's header on SealCountsEffects")
    body = ["ADR-0042 §2: \"" + Q42_S2R.replace("**", "") + "\" and `K < R` \"is still required\"; the proofs "
            f"assume **{ev['proof']['assumptions']}** and no more, and the binding strikes `K < R` as a premise of "
            f"the bound (its `UnreadEffectsBounded` row, below).",
            f"**The corrected entry.** ADR-0046 §5, correction 3: \"{S46_5}\"",
            f"The file reruns no row for it: \"{CORR_NOT_RERUN}\". Both rows are in the matrix above, and are as it "
            f"says (compared). The proof module's header: \"{seal_note}\".",
            f"The file cites `RunCoupling.tla` at its digest (compared). Each row's constants are read from "
            f"`{CORR_DRIVER[5:]}`, which the row names abbreviate."]
    _need("**`K < R` is still required** (ADR-0039 §1)" in rec[REC42], "ADR-0042 §2 on K < R")
    title = "Why these rows exist: the bound does not rest on `K < R`, and which mutation breaks the seal"
    h2 = c.card(0, 0, half, title, body, draw=False, size=13.5)
    c.card(X0 + half + 30, y, half, title, body, accent="blue", size=13.5, h=max(h2, t1))
    y += max(h2, t1) + 50

    # ---- the records
    y = P.band(c, X0, y, "The records against the module: the clauses it states, as accepted, and the entries "
                         "pending on them", status="accepted")
    dl = {n_: M.definition(mod, n_)[0] for n_ in PROPS}
    crow = [
        {"cells": ["ADR-0039 §1, condition 3, as ⟨A1⟩ has it", f"\"{Q39_S1}\"",
                   f"`LiveO` (line {ln['LiveO']}): `seq - mark[round] < K`, with `seq` advanced by `Actuate` and "
                   f"`Report` and not by `Consult`.",
                   "In force (A1, Batch 20). [[amber|A pending entry exists: ADR-0039 A4]], dependent on ADR-0080 "
                   "(Proposed), would have condition 3 read `seq(t) − at(o, mark(o, r)) < K`. **Not applied.**"],
         "accent": "amber"},
        {"cells": ["ADR-0039 §2, as ⟨A1⟩ has it", f"\"{Q39_S2}\" \"{Q39_S2_ONE}\"",
                   f"`EffectAllowed` (line {ln['EffectAllowed']}), with one cell Observer. "
                   f"`NoEffectWithoutLiveObserver` (line {dl[PROPS[0]]}) reads it on `admittedUnlive`.",
                   "In force. [[amber|Pending entries exist: ADR-0039 A5]], dependent on ADR-0081 (Proposed), would "
                   "have it read \"for every cell Observer seat declared for its cell\"; [[amber|ADR-0039 A3]], "
                   "dependent on ADR-0054 (Proposed), would couple the orchestrator. **Neither is applied.** "
                   f"`{DUAL[5:]}`'s header, of a Proposed record: \"{DUAL_SAYS}\""], "accent": "amber"},
        {"cells": ["ADR-0041 §2", f"\"{Q41_S2}\" \"{Q41_S2B}\"",
                   f"`ConsultAllowed` (line {ln['ConsultAllowed']}): `LiveO` enters only under `M_COUPLEALL`. "
                   f"`ConsultNeverCoupled` (line {dl[PROPS[2]]}) states it with `ENABLED`.",
                   "In force. [[amber|A pending entry exists: ADR-0041 A4]], dependent on ADR-0054 (Proposed), would "
                   "scope `R3-observer-live` to the `orchestrator` kind as well. **Not applied.**"],
         "accent": "amber"},
        ["ADR-0042 §2", f"\"{Q42_S2}\" \"{Q42_S2R}\"",
         f"`Actuate` and `Report` advance `seq`; `Consult` does not. All three need `acts < R`: "
         f"`RoundBoundCountsAll` (line {dl[PROPS[4]]}). `UnreadEffectsBounded` (line {dl[PROPS[1]]}) counts the "
         f"ghost `eff`.", "In force. No entry pending on it."],
        {"cells": ["ADR-0042 §5", f"\"{Q42_S5}\" \"{Q42_S5B}\"",
                   f"`EndRoundT` (line {ln['EndRoundT']}) is the one end of a round the module has. "
                   f"`SealCountsEffects` (line {dl[PROPS[3]]}): `seal[r] = effSeal[r]` for every ended round.",
                   "In force. [[amber|A pending entry exists: ADR-0042 A3]], dependent on ADR-0054 (Proposed), would "
                   "add two ends of a round to §5's table. **Not applied.**"], "accent": "amber"},
        ["ADR-0042 §8", f"\"{Q8_H}\" \"{Q8_A}\"",
         f"Rows `rc-none-unread`, `rc-emitseq-unread`. Constants: \"{CONSTANTS_LINE[11:]}\".",
         "The condition, met at B20 (ADR-0042 B20, quoted above)."],
        ["ADR-0042 §8", f"\"{Q8_B}\"", "Rows `rc-none-consult`, `rc-coupleall-consult`. The definition uses "
                                      "`ENABLED Consult`, as §8 words it.", "The condition, met at B20."],
        {"cells": ["ADR-0042 §8", f"\"{Q8_C}\"",
                   "Rows `rc-none-seal`, `rc-emitseq-seal` and `rc-rounds-seal`: `M_ROUNDS` does fail, on "
                   "`UnreadEffectsBounded` (`rc-rounds-unread`), and `SealCountsEffects` **holds** under it; "
                   "`M_EMITSEQ` breaks the seal.",
                   "The condition, met at B20. §8 names `M_ROUNDS` under this property; ADR-0042 B25 and ADR-0046 "
                   "§5 say which mutation breaks it (left, and above)."], "accent": "red"},
        ["ADR-0042 §8", f"\"{Q8_D}\"", "Rows `rc-none-bound`, `rc-boundeff-bound`. §8 names no mutation for it; the "
                                      "module adds `M_BOUNDEFF`.", "The condition, met at B20."],
    ]
    y += c.table(X0, y, [("Section", 230, {}), ("The accepted text (quoted at the pin)", 1130),
                         ("In the module", 930), ("Standing (compared at build time)", WW - 2290)],
                 crow, size=13.5, accent="blue", anchor="record") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The proofs, as the records have them", [
            f"\"{B25_42}\" (ADR-0042 B25)", f"\"{B25_41}\" (ADR-0041 B25)",
            f"Both digests, and ADR-0041's {OBLIGATIONS} obligations, are compared with the files at build time, "
            f"and agree. ADR-0042 B25 gives no count."], "blue", {}),
        ("Pending, not applied", [
            "**ADR-0042 A3** and **ADR-0041 A4** (with ADR-0054, Proposed), drafted 2026.10.08.",
            "**ADR-0039 A3** (ADR-0054), **A4** (ADR-0080) and **A5** (ADR-0081), all three records Proposed; A4 and "
            "A5 were drafted 2026.12.02.",
            "Each takes force only with its record's ratification (their History rows). The build fails if any "
            "stops being pending."], "amber", {"dash": "6 4"}),
        ("What is owed", [
            f"A digest of the module in the TLC results: `{res['file'][5:]}` names none.",
            f"{len(not_run)} mutated cells TLC did not run (the matrix, above).",
            f"A second derivation: the binding's `invariant(RunCoupling)` holds by {INVARIANT_ROUTE} alone, and no "
            f"Lean file re-encodes the module; ADR-0042 and ADR-0041 name none.",
            "The header's sentence for `M_NOCOUPLE` names one of the two properties it breaks.",
            "The module's header and the TLC results file still call ADR-0042 Proposed."], "red", {}),
    ], size=13.5) + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`, and the run that discharged it")
    y = P.proofs(c, X0, y, WW, ev, {
        "InitShape": "`Shape` (typing and the facts that hold under every mutation) at the start.",
        "QuietActions": "Five actions touch none of the round, the sequence, the ghost, the marks or the seals.",
        "NextShape": "`Shape` is kept by every step, under every mutation.",
        "InitInvS": "`InvS` (the sequence is the effect count; past seals agree) at the start.",
        "NextInvS": "`InvS` is kept unless `M_EMITSEQ`.",
        "InvSSeals": "`InvS` gives `SealCountsEffects`.",
        "SealCountsEffectsAlways": "ADR-0042 §5, for every behaviour, unless `M_EMITSEQ`.",
        "InitInvU": "`InvU`, the inductive strengthening of the bound, at the start.",
        "NextInvU": "`InvU` is kept unless one of the four mutations.",
        "InvUBounded": "`InvU` gives `UnreadEffectsBounded`.",
        "UnreadEffectsBoundedAlways": "ADR-0042 §2's bound, for every behaviour and every `K`, `R`, `MaxRound`, "
                                      "unless one of the four.",
        "NextInvB": "`InvB` is kept unless `M_BOUNDEFF`.",
        "RoundBoundCountsAllAlways": "ADR-0042 §2's round bound, unless `M_BOUNDEFF`.",
        "NextNoEffect": "`NoEffectWithoutLiveObserver` is kept unless `M_NOCOUPLE`.",
        "NoEffectWithoutLiveObserverAlways": "ADR-0039 §2 over effects, unless `M_NOCOUPLE`.",
        "ConsultEnabled": "With a live round and `acts < R`, `Consult` is enabled, unless `M_COUPLEALL`.",
        "ConsultValid": "So `ConsultNeverCoupled` holds in every state: \"a state lemma\" (the header).",
        "ConsultNeverCoupledAlways": "ADR-0041 §2, \"lifted by PTL\" (the header), unless `M_COUPLEALL`.",
        "SafeAlways": "All five, unmutated.",
        "MutNoCoupleAllowsEffects": "Why `M_NOCOUPLE` must fail: every effect is allowed.",
        "MutMarkIgnoresBacklog": "Why `M_MARK` must fail: a leased, fresh Observer is live whatever its backlog.",
        "MutRoundsGrantsUncovered": "Why `M_ROUNDS` must fail: the next round's grant is enabled unread.",
        "MutCoupleAllGatesConsult": "Why `M_COUPLEALL` must fail: a `Consult` waits on the Observer.",
        "MutBoundEffUnboundedConsult": "Why `M_BOUNDEFF` must fail: `Consult` is enabled past the bound.",
        "MutEmitSeqHidesActuate": "Why `M_EMITSEQ` must fail: an `Actuate` is an effect the sequence does not count.",
    }, assumptions_note="the three constants are naturals; `K < R` is not assumed") + 14
    _need("it is a state lemma proved by ExpandENABLED and lifted by PTL" in hdr, "the proof header on ConsultValid")
    y += c.para(X0, y, WW, "\"The proof is Coupling_proof with effects: the sequence equals the effect count under "
                "the specified Actuate, so the unread-effects bound is the unread-sequence bound, and a sealed "
                "round's two seals agree.\" (the proof module's header)", 13.5, "muted") + 50
    _need("The proof is Coupling_proof with effects: the sequence equals the effect count under the specified "
          "Actuate, so the unread-effects bound is the unread-sequence bound, and a sealed round's two seals agree."
          in hdr, "the proof module's header on Coupling_proof")

    # ---- premises
    y = P.band(c, X0, y, "What a theorem about the module rests on")
    y = P.premises(c, X0, y, WW, ev, PROPS, ["invariant(RunCoupling)"],
                   note="`invariant(RunCoupling)` has the one route: there is no Lean encoding of this module, so no "
                        "`enc-faithful` premise.") + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `RunCoupling.tla` is drawn")
    y = P.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    ev["cited"][mod].append(CORR)
    P.digests(c, X0, y, WW, ev, extra=[(rel, sha, "ADR-0042 B25, ADR-0041 B25") for rel, sha in CITES.items()
                                       if rel not in ev["sha"]],
              note="ADR-0042 B25 and ADR-0041 B25 cite the proof module and its results file by digest, compared at "
                   "build time; neither record cites a digest of `RunCoupling.tla` itself.")
    return c
