"""I15 — `Observers.tla`, the module ADR-0038 §8 asks for: a finding from any member of `W(t)` blocks `t`'s next admit
(§5), and a cell Observer's finding never names a principal outside its cell (§1). Drawn whole from the module's own
text and every results file about it: two properties, two mutations, each breaking its own property and no other,
four witnesses; checked by TLC, proved and certified by TLAPS, and proved again in Lean.

Built on modpage.py's bands (family I). Every row's verdict, the header's "must fail" lists and ADR-0038's figures
and digests are compared with the files at build time. ADR-0038 is Accepted; its entries A1 and A2 (drafted
2026.12.02, dependent on ADR-0080 and ADR-0081, both Proposed) are pending and are drawn as pending, never as in
force."""
import re

import modules as M
import modpage as P
from lib import Canvas, STATE_1202

ID, SLUG = "I15", "observers"
NAME = "Observers"
MODULE_FILES = ("spec/Observers.tla", "spec/Observers_proof.tla")
W = 3400

REC = "decisions/ADR-0038.md"
ENC_HEAD = ["Premise", "Kind", "What it says"]

# ---- what the diagram expects the files to say; the build compares each with its file, in both directions
H, X = "HOLDS", "COUNTEREXAMPLE"
PROPS = ["DenyByAnyOf", "ReachIsBounded"]
SECTION = {"DenyByAnyOf": "§5", "ReachIsBounded": "§1"}
EXPECT = {("none", PROPS[0]): H, ("none", PROPS[1]): H,
          ("M_QUORUM", PROPS[0]): X, ("M_QUORUM", PROPS[1]): H,
          ("M_REACH", PROPS[1]): X, ("M_REACH", PROPS[0]): H}
# the header's "must fail" clause for each mutation, and the property that clause's section is
MUST_BREAK = {"M_QUORUM": ["DenyByAnyOf"], "M_REACH": ["ReachIsBounded"]}
HEADER_SAYS = {"M_QUORUM": "§5 must fail", "M_REACH": "§1 must fail"}
WITNESSES = ["NeverFound", "NeverRefused", "CorrelatorNeverFinds", "NeverRefusedOnOne"]
ROWS = 10
EXPECTED_LINE = "none HOLDS on both; M_QUORUM breaks §5 only; M_REACH breaks §1 only; witnesses VIOLATED"
CELLS = {"t1": "c1", "t2": "c2", "o1": "c1", "o2": "c2", "corr": "none"}
THEOREM_OF = {"DenyByAnyOf": ("DenyByAnyOfAlways", 'Mut # "M_QUORUM"'),
              "ReachIsBounded": ("ReachIsBoundedAlways", 'Mut # "M_REACH"'),
              "Safe": ("SafeAlways", 'Mut = "none"')}
# ADR-0038's Status line, and its History rows R3 (the run) and B25 (the proofs), as the record has them
STATUS_LINE = "**Status:** Accepted (genesis) · 2026.09.29 · confirmation required (ADR-0029 C3, C4) ⟨B13⟩ ⟨B25⟩"
R3_SAYS = ("`DenyByAnyOf` and `ReachIsBounded` hold; `M_QUORUM` breaks only §5, with the counterexample one honest "
           "finding suppressed by the other Observer's silence; `M_REACH` breaks only §1; four witnesses reachable, "
           "including a refusal on one Observer's finding alone (`spec/Observers-results-2026.09.29.txt`)")
B25_SAYS = ("`spec/Observers_proof.tla` (`f70c3246962b1837`, 65 obligations) proves `DenyByAnyOf` unless `M_QUORUM` "
            "and `ReachIsBounded` unless `M_REACH`; results `spec/Observers-proof-results-2026.10.02.txt` "
            "(`796da867bdbdd686`), checked by T-0045-31 (ADR-0046)")
CITES = {"spec/Observers_proof.tla": "f70c3246962b1837",
         "spec/Observers-proof-results-2026.10.02.txt": "796da867bdbdd686"}
OBLIGATIONS = 65
NOT_REALIZED = "**Not realized:** `W(p)` as a topic read ACL (§2)"
# the clauses of ADR-0038 the module states, as the accepted text has them (whitespace collapsed)
Q_S1 = ("**A correlator finding may name any principal in its domain.** That is the one thing it can do that a cell "
        "Observer cannot, and it is still deny-only.")
Q_S2 = ("For a principal `p`, **`W(p)`** is the set of `observer` seats whose lease holds a read authorization on "
        "`p`'s current round topic (0003.3).")
Q_S5 = ("**several Observers watching one principal combine by any-of**: a finding from any member of `W(p)` takes "
        "effect, and no agreement is sought.")
Q_S5B = "**One cell Observer per cell is the archetype value** (ADR-0037 D-0037-1 counts down from it)."
Q_S8A = ("**`DenyByAnyOf`**: a finding from any member of `W(p)` blocks `p`'s next admit. Mutation `M_QUORUM`: a "
         "finding takes effect only with a majority of `W(p)`. It must fail, and the failure shows that a quorum "
         "lets one compromised majority suppress an honest finding.")
Q_S8B = ("**`ReachIsBounded`**: a cell Observer's finding never blocks an admit outside its cell. Mutation "
         "`M_REACH`: cell Observers get domain-wide reach. It must fail.")
Q_S8C = "**A TLC check**, as a module with small constants (two cells, one correlator):"
# the pending entries, as the record marks them: on the Pending line, inline, and in History
PENDING_LINE = ("**Pending:** **A1**, drafted 2026.12.02, dependent on ADR-0080 (Proposed): `W(p)` over a read on "
                "the reading of a round topic (§2), marked inline and not applied. **A2**, drafted 2026.12.02, "
                "dependent on ADR-0081 (Proposed): two cell Observers per cell as the archetype value (§5), marked "
                "inline and not applied.")
P_A1 = ("*Pending ⟨A1⟩, not applied. **`W(p)` is over a read on the reading** (ADR-0080 §5, Proposed). The first "
        "sentence is to read: For a principal `p`, **`W(p)`** is the set of `observer` seats whose lease holds a "
        "read authorization on the reading of `p`'s current round topic (ADR-0080 §5).")
P_A2 = ("*Pending ⟨A2⟩, not applied. **Two cell Observers per cell is the archetype value** (ADR-0081 §1, Proposed).")
HIST_PENDING = ["| A1 | Amendment (dependent) | **`W(p)` is over a read on the reading.**",
                "| A2 | Amendment (dependent) | **Two cell Observers per cell is the archetype value.**"]
HIST_STATE = ("**Pending** — drafted 2026.12.02 by the assistant at the custodian's direction, not reviewed. Takes "
              "force only with ADR-00")
NO_GRAPH = "no graph check yet"
MODULE_QUOTES = ["§2. W(t): the Observer seats authorized on t's round topic.",
                 "One Observer's finding alone is enough (§5)", "never names a principal outside its cell",
                 "reachability witnesses: each must be VIOLATED",
                 "it blocks the target's next admit and nothing else (ADR-0007)"]
PROOF_QUOTES = ["No constants beyond Mut, so no model assumptions"]
ELSEWHERE = ["E1", "G3", "H3", "H7"]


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
    wit = witness_names(mod)
    _need(wit == WITNESSES, f"the module's witnesses are {wit}: re-read {mod}")
    wrows = [r for r in rows if r["prop"] in wit]
    _need([r["prop"] for r in wrows] == WITNESSES and all(r["mut"] == "none" and r["verdict"] == X for r in wrows),
          f"the witness rows of {res['file']} are not the module's four, each violated unmutated")
    # one witness, `CorrelatorNeverFinds`, is not named Never…: the bands read the results without the witnesses
    evm = dict(ev, tlc=dict(res, rows=[r for r in rows if r["prop"] not in wit]))
    _need([m for m, _ in head_muts] == ["none"] + list(MUST_BREAK) == ["none"] + M.mutations(evm["tlc"]),
          "the header's mutations are not the results file's, in order")
    head_props = M.header_properties(mod)
    _need([(p, s) for p, s, _ in head_props] == [(p, SECTION[p]) for p in PROPS],
          "the header's properties or their sections are not the diagram's")
    _need(len(rows) == ROWS and len(rows) == len(EXPECT) + len(WITNESSES), f"{res['file']} no longer has {ROWS} rows")
    for mt, props in MUST_BREAK.items():
        run = {r["prop"]: r["verdict"] for r in evm["tlc"]["rows"] if r["mut"] == mt}
        _need(sorted(run) == sorted(PROPS), f"{mt} is not run on both properties")
        _need(sorted(p for p, v in run.items() if v == X) == sorted(props), f"{mt} breaks other than the header says")
        _need(HEADER_SAYS[mt] in hm[mt] and all(SECTION[p] in HEADER_SAYS[mt] for p in props),
              f"the header's text for {mt}: re-read {mod}")
    _need(res["head"].get("expected") == EXPECTED_LINE, f"{res['file']}'s expected: line has changed")
    thinkers, observers = (re.findall(r'"(\w+)"', M.definition(mod, n_)[1]) for n_ in ("Thinkers", "Observers"))
    acts = actions(mod)
    _need(sorted(thinkers + observers) == sorted(CELLS) and acts == ["Admit", "Refuse", "EndRound", "Finding"],
          f"the module's principals {thinkers + observers} or actions {acts}")
    cell_of = dict(re.findall(r'(\w+) \|-> "(\w+)"', M.definition(mod, "CellOf")[1]))
    _need(cell_of == CELLS, f"CellOf is {cell_of}")
    st = {s["name"]: s for s in ev["statements"]}
    for p, (thm, hyp) in THEOREM_OF.items():
        _need(st[thm]["assume"] == hyp and st[thm]["prove"] == f"Spec => []{p}",
              f"{thm} is not `{hyp}` ⊢ `Spec => []{p}`")
    # ---- the record
    raw = M.text(REC)
    rec = re.sub(r"\s+", " ", raw)
    _need(STATUS_LINE in raw, "ADR-0038's Status line has changed: re-read it, and the status strip")
    _need(R3_SAYS in rec, "ADR-0038's R3 row no longer says what the diagram quotes")
    _need(B25_SAYS in rec, "ADR-0038's B25 row no longer says what the diagram quotes")
    for rel, sha in CITES.items():
        _need(f"`{sha}`" in rec and M.sha16(rel) == sha, f"ADR-0038 B25's digest of {rel}")
    _need(ev["proof"]["obligations"] == OBLIGATIONS == ev["cert"]["total"], "ADR-0038 B25's 65 obligations")
    _need(NOT_REALIZED in rec, "ADR-0038 R3's 'Not realized' clause")
    _need(M.sha16(mod) not in rec, "ADR-0038 now cites a digest of Observers.tla: re-read the digests band's note")
    for q in (Q_S1, Q_S2, Q_S5, Q_S5B, Q_S8A, Q_S8B, Q_S8C):
        _need(q in rec, f"ADR-0038 no longer says {q[:50]!r}: re-read the section and the entries pending on it")
    _need(PENDING_LINE in rec, "ADR-0038's Pending line has changed: A1 or A2 may have been applied or withdrawn")
    for q in (P_A1, P_A2):
        _need(q in rec, f"ADR-0038's inline mark {q[:32]!r} has changed: re-read whether the entry is still pending")
    for h_ in HIST_PENDING:
        row = [ln for ln in raw.split("\n") if ln.startswith(h_)]
        _need(len(row) == 1 and HIST_STATE in row[0], f"ADR-0038's History row {h_[:6]!r} is no longer Pending")
    for adr in ("0080", "0081"):
        _need(re.search(r"^\*\*Status:\*\* Proposed", M.text(f"decisions/ADR-{adr}.md"), re.M),
              f"ADR-{adr} is no longer Proposed: re-read ADR-0038's pending entries")
    enc = P.md_rows(P.PREMISES, ENC_HEAD, ["enc-faithful(Observers)"])
    _need(NO_GRAPH in enc[0][2] and not ev["files"]["graph"], "the binding's enc-faithful(Observers) row")
    _need("**declared, not enforced**" in P.md_rows(P.PREMISES, P.PREMISE_HEAD, ["ReachIsBounded"])[0][6],
          "the binding's ReachIsBounded row, at the reference")

    c = Canvas(ID,
               "`Observers.tla`: a finding from any Observer that watches a Thinker blocks its next admit, with no "
               "quorum, and a cell Observer's finding stays in its cell. Two invariants, each broken by its own "
               "mutation: checked by TLC, proved by TLAPS and in Lean",
               "The module ADR-0038 §8 asks for, drawn from its own text and from every results file about it, all "
               "read at build time: two cells and a correlator, the watched-by relation `W(t)` and an Observer's "
               "reach, the two properties and the section each states, every mutation by every property beside what "
               "the header says must fail, the four witnesses, ADR-0038's figures and digests, every theorem and "
               "lemma, the certified run and the Lean re-encoding. **What is checked or proved here is checked or "
               "proved of the module, at its constants or by its proofs, and not of the reference.** ADR-0038 is "
               "Accepted. **Its entries A1 and A2, drafted 2026.12.02, are pending and not applied**: the clauses "
               "they would change are drawn as the accepted text has them, each marked.",
               W,
               f"spec/Observers.tla (its header, every definition); spec/Observers_proof.tla (every THEOREM and "
               f"LEMMA); {res['file']}; {ev['files']['proof_results']}; {ev['files']['cert']}; {M.LEAN_RESULTS} "
               f"(compared with {M.LEAN_LATER[10:]}); spec/lean/TopakSpec/Observers.lean; {P.PREMISES} (the two "
               f"Observers rows, invariant(Observers) and enc-faithful(Observers)); ADR-0038 Status, Pending, §1, "
               f"§2, §5, §8, History R3, B13, B25, A1, A2; the Status lines of ADR-0080 and ADR-0081; the manifest's "
               f"titles of {', '.join(ELSEWHERE)}. Every file read at the pin its links open, and checked equal to "
               f"the tree",
               state=STATE_1202)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    y = P.status_strip(c, X0, X1, y, P.status_items(ev, [
        ("ADR-0038", "accepted", "C3, C4"),
        ("ADR-0038 A1, A2", ("Pending · not applied", "amber", "6 4"), ""),
        ("ADR-0080, ADR-0081", "proposed", "")]))
    y += c.para(X0, y, WW, P.WORDS, 14.5, "muted") + 34

    # ---- the picture
    fl, al, rl, el = (M.definition(mod, n_)[0] for n_ in ("Finding", "Admit", "Refuse", "EndRound"))
    bl, wl, hl, cl = (M.definition(mod, n_)[0] for n_ in ("Blocked", "W", "Reach", "CellOf"))
    y = P.band(c, X0, y, "The mechanism, as the module states it: an Observer finds within its reach, and a Thinker "
                         "with a finding from any Observer that watches it is refused")
    cells = sorted(set(CELLS.values()) - {"none"})
    cell_cards = []
    for k in cells:
        ts = [s for s, v in CELLS.items() if v == k and s.startswith("t")]
        os_ = [s for s, v in CELLS.items() if v == k and not s.startswith("t")]
        cell_cards.append((f"Cell `{k}`", [f"Thinker `{ts[0]}`, watched by its cell Observer `{os_[0]}` and by the "
                                           f"correlator: `W({ts[0]})` has two members"], "teal"))
    cell_cards.append(("The correlator `corr`, in no cell", [
        "`CellOf` gives it `none`: it is in `W(t)` of both Thinkers, and it reaches both"], "pink"))
    y = P.flow_picture(
        c, X0, y, WW,
        ("An Observer's finding", ["`Finding(o, t)`: any of the three Observers, against a Thinker"], "pink"),
        (f"A finding, and the next admit (`Finding`, line {fl}; `Admit`, line {al})", [
            f"**①** `t \\in Reach(o)` (line {hl}): a cell Observer finds only in its own cell, the correlator "
            f"anywhere (ADR-0038 §1). `M_REACH` [[red|lets a cell Observer reach every Thinker]].",
            "**②** the finding is recorded: `findings` gains `[obs |-> o, target |-> t]`. It is deny-only: \"it "
            "blocks the target's next admit and nothing else (ADR-0007)\" (the header).",
            f"**③** `Blocked(t)` (line {bl}): some member of `W(t)` has found against `t` (ADR-0038 §5). `M_QUORUM` "
            f"[[red|asks for more than half of]] `W(t)`.",
            "**④** `Admit(t)` goes through only when `t` is not blocked, and records whether a member of `W(t)` had "
            "found against it."], "teal"),
        (f"Refused, at ③ (`Refuse`, line {rl})", ["`Blocked(t)`: `t` joins `refused`, and nothing else changes."],
         "red"),
        (f"Two cells and one correlator (`CellOf`, line {cl}; `W`, line {wl})", "teal", cell_cards),
        ("What the properties read", ["`findings`: every finding standing, with who found and against whom",
                                      "`admittedOverFinding`: set by an admit that went through over a finding"],
         "grey"),
        [("ADR-0038 §5, read on `admittedOverFinding`", ["`DenyByAnyOf`: no admit went through while a member of "
                                                         "`W(t)` had found against `t`"], "record"),
         ("ADR-0038 §1, read on `findings`", ["`ReachIsBounded`: a cell Observer's finding names only a principal "
                                              "in its own cell"], "record")],
        {"ask": "finds", "write": "who watches whom", "act": "⑤ an admit, or a finding",
         "end": f"⑥ `EndRound(t)`, line {el}: the findings against `t` clear with its round"},
        "**Key.** ① and ② are `Finding`'s conjuncts; ③ is the test `Admit` and `Refuse` share, one enabled when it "
        "is false and the other when it is true; ④ is what an admit records; ⑤ is what the two properties read; ⑥ "
        "ends a round. Dotted blue lines show what each property reads; red marks where each mutation acts. The "
        "picture is the diagram's own drawing of the definitions below.") + 50

    # ---- the machine
    y = P.band(c, X0, y, f"The machine: {len(thinkers)} Thinkers, {len(observers)} Observers, {len(acts)} actions "
                         f"(`Observers.tla`)")
    y = P.machine(c, X0, y, WW, mod, [
        [("Constants: the principals and their cells", ["Thinkers", "Observers", "CellOf"],
          [f"`CONSTANTS Mut` (line {M.line_of(mod, r'^CONSTANTS Mut$')}): `none`, `M_QUORUM` or `M_REACH`, the only "
           f"constant"], "grey"),
         (None, ["W"], ["The watched-by relation (ADR-0038 §2): the cell Observer of `t`'s cell, and the correlator. "
                        "The module fixes it by `CellOf`; it models no topic and no lease."], "teal"),
         (None, ["Reach"], ["Whom an Observer may find against (ADR-0038 §1). Under `M_REACH` a cell Observer "
                            "reaches everyone."], "teal"),
         ("State: three variables, and the start", ["vars", "Init"],
          [f"`VARIABLES findings, admittedOverFinding, refused` (line "
           f"{M.line_of(mod, r'^VARIABLES findings, admittedOverFinding, refused$')})"], "grey")],
        [(None, ["Finding"], ["Recorded only within the Observer's reach."], "teal"),
         ("`Found` and `Blocked`: any-of, or a majority under `M_QUORUM`", ["Found", "Blocked"], [], "teal"),
         ("`Admit` and `Refuse`", ["Admit", "Refuse"], ["One of the two is enabled for each Thinker, by "
                                                        "`Blocked(t)`."], "teal"),
         ("The end of a round, `Next` and `Spec`", ["EndRound", "Next", "Spec"], ["No fairness: safety only."],
          "grey")],
    ]) + 50

    # ---- the properties
    y = P.band(c, X0, y, "The two properties, the section of ADR-0038 each states, and how each is shown")
    y = P.properties(c, X0, y, WW, evm, [(p_, f"ADR-0038 {s_}", w_) for p_, s_, w_ in head_props]) + 50

    # ---- the mutations
    y = P.band(c, X0, y, "The mutations: what each does, where it acts, and what it must break")
    y = P.mutations(c, X0, y, WW, evm, head_muts) + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The header says must fail", [f"`{mt}`: \"{HEADER_SAYS[mt]}\", which is "
                                       f"{', '.join(f'`{p}`' for p in MUST_BREAK[mt])}" for mt in MUST_BREAK] +
         ["Each compared with TLC's rows at build time: each mutation breaks that property and leaves the other "
          "holding."], "red", {}),
        ("The results file expects", [f"\"{EXPECTED_LINE}\" (`{res['file'][5:]}`, line 3)"], "grey", {}),
        ("The record says", [f"\"{R3_SAYS}\" (ADR-0038 R3)"], "blue", {}),
        ("The diagram expects, and compares", [
            f"Every cell below against its own literal, both ways: {len(EXPECT)} cells, every one as expected. A "
            f"file that changes a verdict, adds a row or drops one fails the build."], "grey", {}),
    ], size=13.5) + 50

    # ---- the matrix
    y = P.band(c, X0, y, f"Every mutation by every property, read from `{res['file'][5:]}`: {len(EXPECT)} of its "
                         f"{len(rows)} rows, one cell each")
    y += P.matrix_table(c, X0, y, WW, evm, PROPS, EXPECT, hm) + 14
    y += c.para(X0, y, WW, f"Constants: \"{res['head']['jar'].split(' · ', 1)[1]}\" (the file's header; "
                f"`{res['head']['jar'].split(' · ')[0]}`). Every mutation is run on both properties. **The file "
                f"names no digest of the module**: the build checks that `Observers.tla` has not changed since the "
                f"file was committed (git, at the pin), which shows order, not which text TLC ran.",
                13.5, "muted") + 50

    # ---- witnesses
    y = P.band(c, X0, y, "Witnesses: each must be violated unmutated, so what the two properties forbid is not "
                         "forbidden vacuously")
    readings = {
        "NeverFound": "A finding is recorded: `ReachIsBounded` ranges over a non-empty `findings`.",
        "NeverRefused": "A Thinker is refused: a finding does block.",
        "CorrelatorNeverFinds": "The correlator finds against a Thinker: the reach across cells that "
                                "`ReachIsBounded` allows it is used.",
        "NeverRefusedOnOne": "A Thinker is refused while only one member of `W(t)` has found against it: the "
                             "module's comment, \"One Observer's finding alone is enough (§5)\".",
    }
    _need(list(readings) == WITNESSES, "the witnesses' readings")
    wt = []
    for r in wrows:
        wt.append([f"`{r['prop']}`", " ".join(P.code_lines(M.definition(mod, r["prop"])[1])), readings[r["prop"]],
                   P.verdict(r)])
    y += c.table(X0, y, [("Witness", 300, {}), (f"Its definition (`{mod[5:]}`)", 1000),
                         ("What its violation shows reachable (the diagram's reading)", 900),
                         ("TLC, unmutated", WW - 2200)], wt, size=13.5, anchor="witnesses") + 14
    y += c.para(X0, y, WW, f"The four properties the module defines under its line \"reachability witnesses: each "
                f"must be VIOLATED\" (line {M.line_of(mod, r'reachability witnesses: each must be VIOLATED')}), read "
                f"from the module and compared with the file's rows. `CorrelatorNeverFinds` is a witness though its "
                f"name does not begin `Never`.", 13.5, "muted") + 50

    # ---- the record
    y = P.band(c, X0, y, "ADR-0038 against the module: the clauses it states, as accepted, and the entries pending "
                         "on them", status="accepted", extra="C3, C4")
    crow = [
        ["§1", f"\"{Q_S1}\"", f"`Reach` (line {hl}): the correlator's reach is `Thinkers`; a cell Observer's is its "
                              f"own cell's Thinker. `ReachIsBounded` reads it on `findings`.", "In force. No entry "
                                                                                              "pending on it."],
        {"cells": ["§2", f"\"{Q_S2}\"", f"`W` (line {wl}), whose comment reads \"§2. W(t): the Observer seats "
                                        f"authorized on t's round topic.\" The module fixes `W(t)` by `CellOf` and "
                                        f"models no topic, lease or ACL.",
                   "In force as quoted. [[amber|A pending entry exists: A1]], dependent on ADR-0080 (Proposed), "
                   "would make the sentence read \"a read authorization on the reading of `p`'s current round "
                   "topic\". **Not applied.** Its own words: \"The relation, its members and its lookup are "
                   "unchanged.\""],
         "accent": "amber"},
        ["§5", f"\"{Q_S5}\"", f"`Blocked` (line {bl}): `Found(t) \\cap W(t) # {{}}`. `DenyByAnyOf` reads it on "
                              f"`admittedOverFinding`.", "In force. No entry pending on this sentence."],
        {"cells": ["§5, first bullet", f"\"{Q_S5B}\"",
                   f"`CellOf` (line {cl}): each of the two cells has one cell Observer, so each `W(t)` has two "
                   f"members, a cell Observer and the correlator.",
                   "In force as quoted. [[amber|A pending entry exists: A2]], dependent on ADR-0081 (Proposed), "
                   "would make two cell Observers per cell the archetype value. **Not applied**, and the frozen "
                   "module is not a module of two."], "accent": "amber"},
        ["§8", f"\"{Q_S8C}\" \"{Q_S8A}\"", f"`DenyByAnyOf` (line {M.definition(mod, 'DenyByAnyOf')[0]}) and "
                                          f"`M_QUORUM`: rows `o-none-anyof` and `o-mquorum-anyof`, compared above.",
         "The condition, met at B13 (ADR-0038 B13: \"`Observers.tla` holds with both mutations caught\")."],
        ["§8", f"\"{Q_S8B}\"", f"`ReachIsBounded` (line {M.definition(mod, 'ReachIsBounded')[0]}) and `M_REACH`: "
                               f"rows `o-none-reach` and `o-mreach-reach`. The module states it on the findings "
                               f"recorded, not on the admits blocked (its header: \"never names a principal outside "
                               f"its cell\").", "The condition, met at B13."],
    ]
    _need("`Observers.tla` holds with both mutations caught" in rec and "The relation, its members and its lookup "
          "are unchanged." in rec, "ADR-0038 B13's or A1's words")
    y += c.table(X0, y, [("Section", 170, {}), ("ADR-0038, the accepted text (quoted at the pin)", 1100),
                         ("In the module", 1000), ("Standing (compared at build time)", WW - 2270)],
                 crow, size=13.5, accent="blue", anchor="record") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The run, as the record has it", [f"\"{R3_SAYS}\" (ADR-0038 R3): {ROWS} rows, {len(WITNESSES)} of them "
                                           f"witnesses, counted from the file."], "blue", {}),
        ("The proofs, as the record has them", [
            f"\"{B25_SAYS}\" (ADR-0038 B25).",
            f"Both digests and the {OBLIGATIONS} obligations are compared with the files at build time, and agree."],
         "blue", {}),
        ("Pending, not applied", [
            "**A1** (with ADR-0080, Proposed): §2's `W(p)` over a read on the reading of a round topic.",
            "**A2** (with ADR-0081, Proposed): §5's archetype value, two cell Observers per cell.",
            "Both were drafted on 2026.12.02 and \"not reviewed\" (their History rows). Each takes force only with "
            "its record's ratification. The build fails if either stops being pending."], "amber", {"dash": "6 4"}),
        ("What is owed", [
            f"A digest of the module in the TLC results: `{res['file'][5:]}` names none.",
            f"A graph check of the Lean encoding: \"{NO_GRAPH}\" (the binding's `enc-faithful(Observers)` row, "
            f"below).",
            f"At the reference, `W(p)` as a topic read ACL: \"{NOT_REALIZED}\" (ADR-0038 R3); `ReachIsBounded` is "
            f"\"declared, not enforced\" there (the binding, below)."], "red", {}),
    ], size=13.5) + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`, and the run that discharged it")
    y = P.proofs(c, X0, y, WW, ev, {
        "InitSafe": "Both properties, at the start.",
        "NextDeny": "`DenyByAnyOf` is kept by every step unless `M_QUORUM`: an admit needs no finding from a "
                    "watcher.",
        "DenyByAnyOfAlways": "ADR-0038 §5, for every behaviour, unless `M_QUORUM`.",
        "NextReach": "`ReachIsBounded` is kept unless `M_REACH`: a finding is recorded only within reach.",
        "ReachIsBoundedAlways": "ADR-0038 §1, for every behaviour, unless `M_REACH`.",
        "SafeAlways": "Both, unmutated.",
        "MutReachIsEverything": "Why `M_REACH` must fail: every Observer reaches every Thinker.",
        "MutQuorumAdmitsOneOfTwo": "Why `M_QUORUM` must fail: one finding of two watchers does not block.",
    }, assumptions_note="\"No constants beyond Mut, so no model assumptions\": the proof module's header") + 50

    # ---- Lean
    y = P.band(c, X0, y, "In Lean: the module re-encoded and its theorems proved again")
    y = P.lean(c, X0, y, WW, ev, "Topak.Spec.Observers",
               extra_card="No graph check of this encoding against TLC's state graphs: the binding's "
                          f"`enc-faithful(Observers)` row says \"{NO_GRAPH}\".") + 50

    # ---- premises
    y = P.band(c, X0, y, "What a theorem about the module rests on")
    y = P.premises(c, X0, y, WW, ev, PROPS, ["invariant(Observers)"]) + 14
    y += c.table(X0, y, [(ENC_HEAD[0], 290, {}), (ENC_HEAD[1], 420), (ENC_HEAD[2], WW - 710)], enc, size=13.5,
                 accent="blue") + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `Observers.tla` is drawn")
    y = P.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    P.digests(c, X0, y, WW, ev, extra=[(rel, sha, "ADR-0038 B25") for rel, sha in CITES.items()
                                       if rel not in ev["sha"]],
              note="ADR-0038 B25 cites the proof module and its results file by digest, compared at build time; it "
                   "cites no digest of `Observers.tla` itself.")
    return c
