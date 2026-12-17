"""I21 — `Emergency_live.tla`, the extension of `Emergency.tla` (I19) that states ADR-0039 A2 as an availability
invariant: an emergency call does not wait on an Observer. Two invariants over `ENABLED`, no fairness and no
leads-to. Drawn whole from the module's own text, its row list, the results `live-gen-results.sh` wrote from it, its
proof module's results, and the Lean results that name it.

What it must get right: the two properties are checked by TLC at a round bound of 2 and of 3, proved by TLAPS under
the hypothesis that neither of the module's own two mutations is on, certified with five LS4 steps and two
obligations left to Isabelle, and proved in Lean of the encoding. Each says a call can be admitted, not that it
will be. ADR-0052 is ratified provisional, and ADR-0039 A2 rests on it.

Built on modpage.py's bands (family I), on modules.py's `live_rows` and `live_results`, and on I20's helpers
(d_i20_coupling_live). Every row's verdict, the file's expected line and the records' sentences, figures and digests
are compared with the files at build time.

Amended 2026.12.16 against ToO rev 17, whose §5.5 says that modules other than this one prove invariants of this shape too,
three of them since G12: the sentence drawn from §5.5 is now "none of them is a leads-to", where rev 16 counted five. The
quotation of G12 §8 that counted the same five stays, as G12's."""
import re

import modules as M
import modpage as P
from lib import AMENDED_G13, Canvas, STATE_1202, linked, poster_link
from d_i20_coupling_live import KINDS, all_rows_table, cell, flat, header_entries, live_evidence, quoted

ID, SLUG = "I21", "emergency-live"
NAME = "Emergency_live"
MODULE_FILES = ("spec/Emergency_live.tla", "spec/Emergency_live_proof.tla")
NAME_FILES = ("spec/Emergency.tla",)
W = 3400

REC39, REC52 = "decisions/ADR-0039.md", "decisions/ADR-0052.md"
TOO = "narrative/theory-of-operation.md"
G11 = "checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md"
G12 = "checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md"
PLAN = "derived/topak-liveness-2026.10.07.md"
README = "spec/README.md"
METHOD = "spec/proof-method.md"
LEAN = "spec/lean/TopakSpec/Emergency.lean"
MIRROR = "spec/lean/TopakSpec/Mirror/Emergency.lean"
GRAPH = "spec/lean/GraphCheckEmergency-results-2026.10.07.txt"
H, V = "HOLDS", "VIOLATED"
# every row of the results file, and its verdict
EXPECT_ROWS = {
    "s-none-safe": H, "d-none-deadlock": H, "w-none-w3": V, "e-none-nc": H, "e-none-cwo": H, "e-none-t1": H,
    "m-noquorum-nc": H, "m-noquorum-cwo": H, "m-regrant-nc": H, "m-regrant-cwo": H, "m-renew-nc": H,
    "m-renew-cwo": H, "m-agent-nc": H, "m-agent-cwo": H, "m-x1-nc": H, "m-x1-cwo": H, "m-uncouple-nc": H,
    "m-uncouple-cwo": H, "m-erase-nc": H, "m-erase-cwo": H, "m-emcouple-nc": V, "m-emcouple-cwo": V,
    "m-emcouple-safe": H, "m-emcouple-w3": H, "d-emcouple-deadlock": H, "m-emcouple2-nc": V, "m-emcouple2-cwo": V,
    "m-emcouple2-safe": H, "m-emcouple2-w3": V, "d-emcouple2-deadlock": H, "b-none-nc": H, "b-none-cwo": H}
PROPS = ["EmergencyNeverCoupled", "EmergencyCallsWithoutObserver"]
OWN = ["M_EMCOUPLE", "M_EMCOUPLE2"]
BASE_MUTS = ["M_NOQUORUM", "M_REGRANT", "M_RENEW", "M_AGENT", "M_X1", "M_UNCOUPLE", "M_ERASE"]
W3 = "NeverUnobservedEmergencyCall"
HYP = 'Mut \\notin {"M_EMCOUPLE", "M_EMCOUPLE2"}'
THEOREMS = ["SpecLImpliesSpec", "TypeAlwaysL", "LiveHasRoundAlwaysL", "EmergencyLeaseHasARosterQuorumAlwaysL",
            "EmergencyLeaseIsOneRoundAlwaysL", "NoAgentHoldsAnEmergencySeatAlwaysL", "CallsAreAllowlistedAlwaysL",
            "ThinkerStillCoupledAlwaysL", "ActivationIsForensicAlwaysL", "SafeAlwaysL",
            "EmergencyNeverCoupledAlways", "EnvelopeHasTeAlways", "EnvelopeHasTeAlwaysL",
            "EmergencyCallsWithoutObserverAlways"]
OBLIGATIONS, ROUTES = 160, {"trivial, closed by tlapm with no backend": 97, "SMT, proof accepted by ethos": 56,
                            "Zenon, proof checked by Isabelle": 0, "Isabelle": 2,
                            "LS4, temporal step, NOT certified": 5}
# the Lean theorems that are of Emergency_live.tla, as spec/lean/README.md lists them, and the two of the properties
LEAN_OF_LIVE = ["nextL_next", "SafeLAlways", "nextL_iff_next", "reachL_iff", "EmergencyNeverCoupledValid",
                "EmergencyNeverCoupledAlways", "EmergencyCallsWithoutObserverAlways", "EmergencyNeverCoupledIff",
                "EmergencyCallsWithoutObserverIff"]
LEAN_PROPS = {"EmergencyNeverCoupled": "EmergencyNeverCoupledAlways",
              "EmergencyCallsWithoutObserver": "EmergencyCallsWithoutObserverAlways"}
# the graph check's three lines for the module: (states, edges, NextL steps), then the states where each of the two
# properties is false
GRAPHS = {"none": (25728, 258368, 240320, 0, 0), "M_EMCOUPLE": (16768, 158464, 156672, 4160, 4160),
          "M_EMCOUPLE2": (25728, 246080, 240320, 5120, 5120)}
# G11 §3 cites the two Lean results files by digest
CITES = {M.LEAN_LATER: "d365231c3ae3dd61", GRAPH: "a18bf90ba38eca61"}
SAYS = {
    "a2": "**An emergency seat is not coupled, and the rule above does not change.** The rule is over a Thinker's "
          "lease. A seat of kind `emergency` (ADR-0052) is not a `thinker` seat, so its admits do not require "
          "`live(o)`: a person seated by the break-glass roster's quorum for one round does not wait on an Observer.",
    "b34": "**A2 depends on a record ratified provisional** (ADR-0050 or ADR-0052): the text is in force and subject "
           "to redesign with that record (ADR-0029 A4).",
    "s4": "**`R3-observer-live` does not reach it.** R3 is a forbid on a `thinker` seat (ADR-0039 §2; ADR-0041 "
          "§1), "
          "and an emergency seat is not one.",
    "status52": "**Status:** Accepted (genesis) · provisional · 2026.10.05",
    "too": "**The escape hatch is a property, not only a witness** (2026.10.07). That an emergency call is admitted "
           "with no live Observer had rested on a TLC reachability witness, which shows the call can happen in some "
           "run. `Emergency_live.tla` states it as two invariants over `ENABLED`: while an emergency lease is live, "
           "every tool in its envelope can be admitted, whatever any Observer is doing; and with no live Observer, "
           "some call can still be admitted. Both are proved, through Isabelle, and proved in Lean of the encoding "
           "(§5.5).",
    "too55": "An invariant over `ENABLED` says an action can be taken, not that it will be: none of them is a "
             "leads-to.",
    "g12": "Five `ENABLED` invariants are proved: two for the emergency call, and three in the overlay, under "
           "Proposed records.",
    "method": "| `Emergency_live_proof.tla` (2026.10.07, ADR-0052 provisional) | 160 | 2 `ENABLED` invariants, and "
              "Emergency's six for `SpecL` | `EmergencyNeverCoupled` is a state lemma; "
              "`EmergencyCallsWithoutObserver` adds \"te is in every envelope the seat has had\", with "
              "`LiveHasRound`; the six by `SpecL => Spec` |",
    "plan": "**The gap:** \"an emergency call is admitted with no live Observer\" (ADR-0039 A2). It is the one "
            "escape hatch from the coupling stall, and it rests only on a TLC reachability witness.",
    "plan2": "Restore it, by a route Isabelle can check or in Lean.",
    "readme": "the first proves both its `ENABLED` invariants through Isabelle.",
}
ROLES = {
    "EmAdmitIsEmCall": "`EmAdmit` is `EmCall`'s admit.",
    "EmRefuseIsEmCall": "Refused outside the envelope, as `EmCall` refuses.",
    "EmRefuseIsThinkerCall": "Refused for the coupling: the step is the Thinker's refusal of the same tool, since "
                             "the "
                             "Observer is not live and R3 is in force.",
    "NextLIsNext": "Every `NextL` step is a `Next` step of `Emergency.tla`, under every `Mut`.",
    "EmCallSplits": "Without the two mutations, an `EmCall` is an `EmAdmit` or an `EmRefuse`.",
    "NextIsNextL": "Under `Emergency.tla`'s own mutations, `NextL` is `Next` exactly.",
    "SpecLImpliesSpec": "Every behaviour of `SpecL` is a behaviour of `Emergency.tla`'s `Spec`, under every `Mut`.",
    "TypeAlwaysL": "`Emergency_proof.tla`'s theorem, for `SpecL`.",
    "LiveHasRoundAlwaysL": "The same, for `LiveHasRound`.",
    "EmergencyLeaseHasARosterQuorumAlwaysL": "The same, under the hypothesis it has there.",
    "EmergencyLeaseIsOneRoundAlwaysL": "The same.",
    "NoAgentHoldsAnEmergencySeatAlwaysL": "The same.",
    "CallsAreAllowlistedAlwaysL": "The same.",
    "ThinkerStillCoupledAlwaysL": "The same.",
    "ActivationIsForensicAlwaysL": "The same.",
    "SafeAlwaysL": "All six, unmutated and under each of the two mutations: \"The two mutations break none of the "
                   "six.\"",
    "EmergencyNeverCoupledValid": "The first property holds in every state, reachable or not, under its hypothesis: "
                                  "proved in one step from its expansion, by Isabelle.",
    "EmergencyNeverCoupledAlways": "**The first property, for every behaviour of `SpecL`**, unless `M_EMCOUPLE` or "
                                   "`M_EMCOUPLE2`: the state lemma lifted by PTL.",
    "EnvelopeHasTeNext": "`te` stays in every envelope the seat has had: kept by every step.",
    "EnvelopeHasTeAlways": "The same, for every behaviour of `Spec`.",
    "EnvelopeHasTeAlwaysL": "The same, for `SpecL`.",
    "EmergencyCallsWithoutObserverHolds": "The second property follows from `LiveHasRound` and `EnvelopeHasTe`: "
                                          "proved in one step from its expansion, by Isabelle.",
    "EmergencyCallsWithoutObserverAlways": "**The second property, for every behaviour of `SpecL`**, unless "
                                           "`M_EMCOUPLE` or `M_EMCOUPLE2`.",
    "MutEmCoupleWaits": "What `M_EMCOUPLE` adds: with no live Observer, no emergency call can be admitted.",
    "MutEmCouple2Waits": "What `M_EMCOUPLE2` adds: the same, from the seat's second round on.",
}
ELSEWHERE = ["C11", "E4", "G3", "H3"]


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


_GLINE = re.compile(r"^Emergency_live Mut=(\S+) \| (\d+) states · (\d+) edges · (\d+) NextL steps · 1 initial \| "
                    r"(\S+)$")


def graph_lines():
    """The graph check's lines for Emergency_live: {Mut: (states, edges, NextL steps, verdict, {property: (agrees,
    of, false in)}, edges not steps, steps not edges, Init)}, and the digests its header cites."""
    lines = M.text(GRAPH).split("\n")
    _need(lines[0].startswith("TOPAK — the Emergency encoding checked against TLC's state graphs"),
          f"{GRAPH}: its title")
    head = {ln.split(": ", 1)[0]: ln.split(": ", 1)[1] for ln in lines[1:3]}
    out = {}
    for i, ln in enumerate(lines):
        g = _GLINE.match(ln)
        if not g:
            continue
        d = re.match(r"^  edges not NextL steps: (\d+) · NextL steps not TLC edges: (\d+) · Init (\w+) · (.+)$",
                     lines[i + 1])
        _need(d, f"{GRAPH}: no detail line after {ln[:40]!r}")
        props = {}
        for part in d.group(4).split(" · "):
            pm = re.fullmatch(r"(\w+) agrees on (\d+) of (\d+) states, false in (\d+)", part)
            _need(pm, f"{GRAPH}: {part[:50]!r}")
            props[pm.group(1)] = (int(pm.group(2)), int(pm.group(3)), int(pm.group(4)))
        out[g.group(1)] = (int(g.group(2)), int(g.group(3)), int(g.group(4)), g.group(5), props, int(d.group(1)),
                           int(d.group(2)), d.group(3))
    return out, M._shas(head["Transcribes"], GRAPH, "Transcribes"), M._shas(head["Sources"], GRAPH, "Sources")


def build():
    ev = live_evidence(NAME, ID)
    mod, prf, base = ev["files"]["module"], ev["files"]["proof"], ev["files"]["extends"]
    res, defaults = ev["tlc"], ev["defaults"]
    rows = res["rows"]
    by = {r["name"]: r for r in rows}
    _need(defaults == {"MaxRound": "2"}, "the results file's default constant")

    # no fairness, no leads-to: the module's one specification, and two invariants over ENABLED
    mt = M.text(mod)
    _need(re.findall(r"^(Spec\w*)\s*==", mt, re.M) == ["SpecL"] and
          flat(M.definition(mod, "SpecL")[1]) == "SpecL == Init /\\ [][NextL]_vars", "the module's specification")
    code = re.sub(r"\(\*.*?\*\)|\\\*[^\n]*", " ", mt)
    _need("~>" not in code and "WF_" not in code and "SF_" not in code and "<>" not in code,
          "the module now states fairness or a temporal property: re-read it")
    for p in PROPS:
        _need("ENABLED EmAdmit(t)" in M.definition(mod, p)[1], f"{p} is not over ENABLED EmAdmit")
    _need({r["kind"] for r in rows} == {"INVARIANT", "DEADLOCK"} and {r["spec"] for r in rows} == {"SpecL"},
          "a row that is not an invariant of SpecL")

    # the rows: both properties hold unmutated at both bounds and under each of the base's mutations, and break
    # under the module's two
    base_muts = [m_ for m_, _ in M.header_mutations(base) if m_ != "none"]
    own = dict(M.header_mutations(mod))
    _need(base_muts == BASE_MUTS and list(own) == OWN, "the mutations of the two headers")
    _need(sorted({r["mut"] for r in rows}) == sorted(["none"] + BASE_MUTS + OWN), "the mutations the rows run")
    for p in PROPS:
        for m_ in ["none"] + BASE_MUTS + OWN:
            run = [r for r in rows if r["prop"] == p and r["mut"] == m_]
            _need(len(run) == (2 if m_ == "none" else 1), f"{m_} x {p} is run {len(run)} times")
            _need(all(r["verdict"] == (V if m_ in OWN else H) for r in run), f"{m_} x {p}")
    for m_ in OWN:
        _need("Must break both properties" in own[m_], f"the header's text for {m_}")
    _need([by[n_]["verdict"] for n_ in ("w-none-w3", "m-emcouple-w3", "m-emcouple2-w3")] == [V, H, V],
          "the witness w3 under none and the two mutations")

    # what is proved, and under what
    st = ev["statements"]
    _need([s["name"] for s in st if s["kind"] == "THEOREM"] == THEOREMS, "the proof module's theorems")
    for p in PROPS:
        t = [s for s in st if s["name"] == f"{p}Always"]
        _need(len(t) == 1 and t[0]["kind"] == "THEOREM" and t[0]["assume"] == HYP and
              t[0]["prove"] == f"SpecL => []{p}", f"the theorem for {p}")
    ce = ev["cert"]
    _need(ev["proof"]["obligations"] == OBLIGATIONS and {r_: n_ for r_, n_, _ in ce["routes"]} == ROUTES and
          ce["certified"] and ev["proof"]["assumptions"] == "none",
          "the proof run's 160 obligations, nothing assumed, and the certified run's routes")
    plines = M.text(prf).split("\n")
    ends = [s_["line"] - 1 for s_ in st[1:]] + [len(plines)]
    isa = [s_["name"] for s_, e_ in zip(st, ends)
           if any(ln.startswith("BY ExpandENABLED, Isa ") for ln in plines[s_["line"] - 1:e_])]
    _need(isa == ["EmergencyNeverCoupledValid", "EmergencyCallsWithoutObserverHolds"] and ROUTES["Isabelle"] == 2,
          f"the statements proved by `ExpandENABLED, Isa` are {isa}")

    # Lean: the later results file is the one that names the module; G11 cites it and the graph check by digest
    lr = M.lean_results(M.LEAN_LATER)
    _need(lr["transcribes"].get(mod) == M.sha16(mod) and lr["transcribes"].get(base) == M.sha16(base) and
          lr["sources"].get(LEAN) == M.sha16(LEAN) and lr["sources"].get(MIRROR) == M.sha16(MIRROR),
          f"{M.LEAN_LATER}'s digests of the two modules, the encoding and its mirror")
    _need("Emergency" not in M.lean_results(M.LEAN_RESULTS)["theorems"],
          f"{M.LEAN_RESULTS} now has the Emergency encoding: re-read which file the records cite")
    ax = lr["axioms"]
    for t in LEAN_OF_LIVE:
        _need(f"Topak.Spec.Emergency.{t}" in ax, f"{M.LEAN_LATER} reports no axioms for {t}")
    _need(all(t in lr["theorems"]["Emergency"] for t in list(LEAN_PROPS.values()) + ["SafeLAlways"]),
          "the Lean results' Theorems (Emergency) line")
    lean_readme = flat(M.text("spec/lean/README.md"))
    _need("of `Emergency_live.tla`: " + ", ".join(f"`{t}`" for t in LEAN_OF_LIVE[:4]) in lean_readme,
          "spec/lean/README.md's list of the theorems that are of Emergency_live.tla")
    graphs, gtrans, gsrc = graph_lines()
    _need(gtrans.get(mod) == M.sha16(mod) and gtrans.get(base) == M.sha16(base) and
          gsrc.get(LEAN) == M.sha16(LEAN) and
          gsrc.get(MIRROR) == M.sha16(MIRROR), f"{GRAPH}'s digests")
    _need(list(graphs) == list(GRAPHS), "the graph check's lines for the module")
    for m_, (s_, e_, n_, f1, f2) in GRAPHS.items():
        g = graphs[m_]
        _need(g[:4] == (s_, e_, n_, "MATCH") and g[5:] == (0, 0, "agrees") and
              all(a == o == s_ for a, o, _ in g[4].values()) and
              (g[4][PROPS[0]][2], g[4][PROPS[1]][2]) == (f1, f2), f"the graph check's line for {m_}")
    _need(graphs["none"][0] == by["s-none-safe"]["states"] == by["m-emcouple2-safe"]["states"],
          "the graph check's states are not TLC's")
    g11 = flat(M.text(G11))
    for rel, sha in CITES.items():
        _need(f"`{rel.rsplit('/', 1)[1]}` (`{sha}`)" in g11 and M.sha16(rel) == sha, f"G11's digest of {rel}")
    for rel, sha in CITES.items():
        ev["sha"][rel] = sha
        ev["cited"][rel] = ["G11 §3"]
    for rel in (LEAN, MIRROR):
        ev["sha"][rel] = M.sha16(rel)
        ev["cited"][rel] = [M.LEAN_LATER, GRAPH]
    ev["cited"][mod] += [M.LEAN_LATER, GRAPH]
    ev["cited"][base] += [M.LEAN_LATER, GRAPH, "ADR-0052 §9"]   # the record's digest is compared below

    # the records
    for k, rel in (("a2", REC39), ("b34", REC39), ("s4", REC52), ("status52", REC52), ("too", TOO), ("too55", TOO),
                   ("g12", G12), ("method", METHOD), ("plan", PLAN), ("plan2", PLAN), ("readme", README)):
        quoted(rel, SAYS[k], ID)
    _need(f"| {OBLIGATIONS} |" in SAYS["method"], "proof-method.md's count")
    _need("Emergency_live" not in M.text(REC39) and "Emergency_live" not in M.text(REC52),
          "ADR-0039 or ADR-0052 now names the module: re-read it")
    _need(not [r for r in P.md_table(P.PREMISES, P.PREMISE_HEAD) if "Emergency" in r[1]],
          "the binding now has a row for Emergency or Emergency_live")
    readme_row = [r for r in P.md_table(README, ["Module", "Record", "Driver", "Results", "Cited by digest in"])
                  if r[0] == "`Emergency_live.tla`"]
    _need(len(readme_row) == 1 and readme_row[0][3] == f"`{res['file'][5:]}`" and readme_row[0][4] == "none yet" and
          readme_row[0][1].startswith("ADR-0039 A2; ADR-0052 §9 (provisional, B34); the liveness plan, Tier 0."),
          "spec/README.md's row for the module")
    ents = header_entries(mod, PROPS, ID)
    _need(f"`spec/Emergency.tla` (`{M.sha16(base)}`)" in flat(M.text(REC52)),
          "ADR-0052 §9's digest of Emergency.tla")

    i19 = linked(poster_link("I19"), "I19")
    pr = ev["proof"]
    c = Canvas(ID,
               "`Emergency_live.tla`: an emergency call does not wait on an Observer. Two invariants over `ENABLED`, "
               "with no fairness and no leads-to: **checked by TLC**, **proved by TLAPS** unless one of the module's "
               "two mutations is on, certified with five LS4 steps, and **proved in Lean** of the encoding",
               f"The extension of `Emergency.tla` ({i19} draws the base) that states ADR-0039 A2 as an availability "
               f"invariant, drawn from its own text, its row list and every results file about it, all read at build "
               f"time: the emergency call split into its admit and its refusal, so that `ENABLED` can be asked of "
               f"the "
               f"admit; the two properties and what each rests on; every mutation, the two that couple the seat "
               f"among "
               f"them, one of which only the two properties catch; all {len(rows)} rows; every theorem and lemma, "
               f"and "
               f"why each `ENABLED` goal is proved in one step; the certified run; the Lean theorems and the graph "
               f"check; the records' sentences, compared; and what no record says yet. **An invariant over `ENABLED` "
               f"says a call can be admitted, not that it will be. ADR-0052 is ratified provisional, and ADR-0039 A2 "
               f"rests on it: in force, and subject to redesign. Nothing is said of the running reference.**",
               W,
               f"spec/Emergency_live.tla (its header, every definition); spec/Emergency.tla (its header's mutations, "
               f"the definitions the extension uses); spec/Emergency_live_proof.tla (its header, every THEOREM and "
               f"LEMMA); {ev['files']['rows']}; {res['file']}; spec/live-gen-results.sh; "
               f"{ev['files']['proof_results']}; {ev['files']['cert']}; {M.LEAN_LATER}; {GRAPH}; "
               f"spec/lean/README.md; "
               f"ADR-0039 §2 (A2), B34; ADR-0052 §4, §9; ToO §3.3, §5.5; G11 §3; G12 §8; {PLAN} (Tier 0); "
               f"spec/README.md (the module table; TLAPS proofs); spec/proof-method.md; {P.PREMISES}. Every file "
               f"read "
               f"at the pin its links open, and checked equal to the tree",
               state=STATE_1202, note=AMENDED_G13)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    y = P.status_strip(c, X0, X1, y, [
        ("ADR-0039", "accepted", "C4"), ("ADR-0039 A2", ("Applied (B34) · rests on a provisional record", "blue",
                                                         "4 3"), ""),
        ("ADR-0052", "provisional", "C1, C3, C4"),
        ("`Emergency_live.tla`", (f"Checked by TLC · {len(rows)} rows, {res['summary']['ok']} as expected", "teal",
                                  None), ""),
        ("`Emergency_live_proof.tla`", (f"Proved · {pr['obligations']} obligations · nothing assumed", "blue",
                                        None),
         ""),
        ("The certified run", (f"Certified · {ce['ls4']} obligations on LS4 · {ROUTES['Isabelle']} left to "
                               f"Isabelle",
                               "blue", None), ""),
        ("`Emergency.lean`", ("Proved in Lean, of the re-encoding", "blue", None), ""),
        ("The graph check", ("Checked against TLC's graphs · a test", "teal", "6 4"), ""),
        ("Fairness, leads-to", ("None stated", "grey", "2 3"), "")])
    y += c.para(X0, y, WW, P.WORDS + " **Proved in Lean** is of the Lean re-encoding, not of the frozen TLA+ text "
                "(ADR-0053).", 14.5, "muted") + 34

    # ---- what the extension adds
    y = P.band(c, X0, y, "A witness says the call happens in one run; the claim is that nothing the Observer does "
                         "can "
                         "stop it, in any state")
    h0 = M.header_comment(mod)
    why = flat(" ".join(h0[0:8]))
    _need(why.startswith("ADR-0039 A2 as an availability invariant.") and why.endswith("stated as an invariant over "
                                                                                       "ENABLED:"),
          "the header's first paragraph")
    j0 = next(i for i, ln in enumerate(h0) if ln.strip().startswith("Under its hypothesis EmergencyNeverCoupled"))
    scope = flat(" ".join(h0[j0:j0 + 8]))
    _need(scope.endswith("an activation that waited for a live Observer would pass every check here."),
          "the header's paragraph on what the properties state")
    j1 = next(i for i, ln in enumerate(h0) if ln.strip().startswith("Emergency.tla is cited by digest"))
    split = flat(" ".join(h0[j1:j1 + 5]))
    _need(split.endswith("so NextL is Emergency's Next and the state graph is the same."),
          "the header's paragraph on Next")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("Why (the module's header)", [f"\"{why[:-1]}.\""], "grey", {}),
        ("What the two properties state, and what they do not (the header)", [f"\"{scope}\""], "amber", {}),
        ("The call split in two, and the state graph the same (the header; proved below)", [
            f"\"{split}\"",
            "`Emergency_live_proof.tla` proves it: `NextLIsNext`, `NextIsNextL` and `SpecLImpliesSpec` (#theorems).",
            f"TLC, unmutated: `s-none-safe` finds {P.n(by['s-none-safe']['states'])} distinct states, the count "
            f"the row expects of `Emergency.tla`'s own graph."], "teal", {}),
    ], size=13.5) + 30
    ecl, ecs = M.definition(base, "EmCall")
    specs = [
        (f"`Emergency.tla`'s call, one action with two outcomes (line {ecl}; {i19})",
         P.code_lines(ecs) + P.code_lines(M.definition(base, "X1")[1]) +
         ["\"No Observer is asked for: R3 is over Thinkers\" (its comment)."], "grey", {"bullets": False}),
        ("The admit, open to the coupling", P.code_lines(M.definition(mod, "EmCoupled")[1]) +
         P.code_lines(M.definition(mod, "EmAdmit")[1]) +
         ["The third conjunct is the only place the two mutations act: unmutated, `EmCoupled` is false and the admit "
          "does not read `obsLive`, which it only records."], "teal", {"bullets": False}),
        ("The refusal, `NextL` and the one specification", P.code_lines(M.definition(mod, "EmRefuse")[1]) +
         P.code_lines(M.definition(mod, "NextL")[1]) + P.code_lines(M.definition(mod, "SpecL")[1]) +
         ["**No fairness, and no leads-to**: `SpecL` is the module's only specification, and no definition uses "
          "`~>`, `<>`, `WF_` or `SF_` (checked at build time)."], "teal", {"bullets": False}),
    ]
    y += P.row_cards(c, X0, y, WW, 30, specs, size=13) + 50

    # ---- the two properties
    y = P.band(c, X0, y, "The two properties: what each says, how each is checked, proved, certified and proved in "
                         "Lean")
    prows = []
    for p in PROPS + ["EnvelopeHasT1"]:
        d2 = [r for r in rows if r["prop"] == p and r["mut"] == "none" and r["consts"] == defaults]
        d3 = [r for r in rows if r["prop"] == p and r["mut"] == "none" and r["consts"] != defaults]
        _need(len(d2) == 1, f"{p} at MaxRound = 2")
        if p in PROPS:
            t = next(s for s in st if s["name"] == f"{p}Always")
            lem = "EmergencyNeverCoupledValid" if p == PROPS[0] else "EmergencyCallsWithoutObserverHolds"
            lt = f"Topak.Spec.Emergency.{LEAN_PROPS[p]}"
            prows.append({"cells": [
                f"`{p}`", f"\"{ents[p]}\"", " ".join(P.code_lines(M.definition(mod, p)[1])),
                cell(d2[0], defaults, False), cell(d3[0], defaults, False),
                ", ".join(f"`{m_}`" for m_ in OWN) + " (TLC); held under each of `Emergency.tla`'s seven",
                f"`{t['name']}` (line {t['line']}), under `{t['assume']}`. Its `ENABLED` step is `{lem}`, by "
                f"Isabelle.",
                f"`{LEAN_PROPS[p]}` (`{ax[lt][0]}`, line {ax[lt][1]}): depends on " +
                (", ".join(f"`{a}`" for a in ax[lt][2]) or "no axioms")], "accent": "teal"})
        else:
            _need(not d3 and "\"t1\" \\in em.envelope" in M.definition(mod, p)[1], "EnvelopeHasT1")
            prows.append({"cells": [
                f"`{p}`", "\"" + quoted(mod, "t1 is in every envelope the seat has had: Init puts it in force, no "
                                             "action takes a tool out of force, and Activate's envelope is the "
                                             "tools in force with te.", ID) + "\" A check of the header's reading, "
                "not one of the two.",
                " ".join(P.code_lines(M.definition(mod, p)[1])), cell(d2[0], defaults, False), "[[grey|not run]]",
                "[[grey|not run under a mutation]]",
                "[[grey|No theorem states it.]] The proof uses `EnvelopeHasTe`, of `te`, which the proof module "
                "defines.", "—"], "accent": "grey"})
    y += c.table(X0, y, [("Property", 300, {}), ("The header's words", 520), ("Its definition", 620),
                         ("TLC at MaxRound=2, `Mut` none", 300), ("TLC at MaxRound=3", 300),
                         ("Broken by", 330), ("TLAPS (`Emergency_live_proof.tla`)", 500),
                         (f"Lean (`{M.LEAN_LATER[10:]}`)", WW - 2870)], prows, size=13.5, accent="teal",
                 anchor="properties") + 14
    y += P.row_cards(c, X0, y, WW, 30, [
        ("Checked, proved, certified, and proved in Lean: each only of what ran", [
            f"**Checked**: TLC, {len(rows)} rows, at a round bound of 2 and, for the two properties unmutated, of 3; "
            f"a roster of three with a quorum of two, one person, one agent, four tools (the results file's header).",
            f"**Proved**: TLAPS, for every round bound, under `{HYP}`; nothing assumed.",
            f"**Certified**: every obligation accounted for; {ce['ls4']} temporal steps rest on LS4, and the two "
            f"`ENABLED` steps on Isabelle (#certification).",
            "**Proved in Lean**: of the encoding `Emergency.lean`, which covers both modules; a mirror of it is "
            "evaluated on TLC's state graphs, a test."], "blue", {}),
        ("Can, not will (ToO §5.5)", [
            f"\"{SAYS['too55']}\"",
            "The module states no fairness, so nothing here says the call is ever made; and the properties are of a "
            "live seat's calls, not of the seating: \"an activation that waited for a live Observer would pass every "
            "check here\" (the header)."], "amber", {}),
        ("Neither property rests on `te` alone (the header)", [
            "\"" + quoted(mod, "Neither property rests on te alone, since t1 keeps the envelope non-empty without "
                               "it; "
                               "that te itself can be called is Emergency.tla's witness NeverEmergencyOnlyTool.",
                          ID) + "\"",
            f"`EnvelopeHasT1`: {cell(by['e-none-t1'], defaults, False)}. The TLAPS proof's witness is `te` "
            f"(`EnvelopeHasTe`); \"t1 would serve as well\" (the proof module's header)."], "grey", {}),
    ], size=13.5) + 50

    # ---- the mutations
    y = P.band(c, X0, y, "Every mutation: the seven of `Emergency.tla`, none of which couples the seat, and this "
                         "module's two, which do")
    theirs = dict(M.header_mutations(base))
    cols_ = ["Safe"] + PROPS + [W3]
    mrows = []
    for m_ in BASE_MUTS + OWN:
        r_ = [f"`{m_}`", f"\"{own[m_]}\"" if m_ in own else f"`Emergency.tla`'s header: \"{theirs[m_]}\""]
        for p in cols_:
            hit = [r for r in rows if r["mut"] == m_ and r["prop"] == p and r["kind"] != "DEADLOCK"]
            r_.append("\n".join(cell(r, defaults, False) for r in hit) if hit else "[[grey|not run here]]")
        dl = [r for r in rows if r["mut"] == m_ and r["kind"] == "DEADLOCK"]
        r_.append(cell(dl[0], defaults, False) if dl else "[[grey|not run here]]")
        mrows.append({"cells": r_, "accent": "red" if m_ in OWN else "grey"})
    pw = (WW - 210 - 820) / (len(cols_) + 1)
    y += c.table(X0, y, [("Mutation", 210, {}), ("What it does (the header of the module that defines it)", 820)] +
                 [(f"`{p}`", pw) for p in cols_] + [("TLC's deadlock check, on", pw)], mrows, size=13, accent="red",
                 anchor="mutations") + 14
    y += P.row_cards(c, X0, y, WW, 30, [
        ("`M_EMCOUPLE2` passes every invariant and the witness: only the two properties catch it", [
            f"{cell(by['m-emcouple2-safe'], defaults, False)}: it reaches all of `none`'s states, \"so no invariant "
            f"over the variables can tell M_EMCOUPLE2 from none\" (the row list).",
            f"The witness is still reached, in round one: {cell(by['m-emcouple2-w3'], defaults, False)}.",
            f"Both properties break: {cell(by['m-emcouple2-nc'], defaults, False)}; "
            f"{cell(by['m-emcouple2-cwo'], defaults, False)}. \"Must break both properties, which are the only check "
            f"that catches it\" (the header)."], "red", {}),
        ("`M_EMCOUPLE` is caught twice", [
            f"Both properties break: {cell(by['m-emcouple-nc'], defaults, False)}; "
            f"{cell(by['m-emcouple-cwo'], defaults, False)}.",
            f"The witness is no longer reached: {cell(by['m-emcouple-w3'], defaults, False)}, \"so TLC's witness run "
            f"catches this one too\" (the header)."], "red", {}),
        ("The base's mutations, and its own results", [
            "Under each of the seven, both properties hold on that mutation's own state graph, whose count the row "
            "expects: \"none of them couples the emergency seat\" (the results file's expected line).",
            f"What each of the seven breaks, `Emergency.tla`'s six invariants one by one, and its other witnesses, "
            f"are `Emergency.tla`'s own run: {i19}. Here `Safe` is run under `none` and the two new mutations only."],
         "grey", {}),
    ], size=13.5) + 50

    # ---- every row
    y = P.band(c, X0, y, f"Every row: `{ev['files']['rows'][5:]}`, and the verdict `{res['file'][5:]}` records for "
                         f"it")
    y += all_rows_table(c, X0, y, WW, ev, EXPECT_ROWS, KINDS) + 14
    y += c.para(X0, y, WW, f"**The file's last line:** \"Rows: {res['summary']['rows']} · as expected: "
                f"{res['summary']['ok']} · not as expected: none · ERROR: none\". Each group is led by the row "
                f"list's own comment. Each section's verdict line is compared with TLC's output in the section, with "
                f"its row in the list, and with the diagram's own list of {len(EXPECT_ROWS)} verdicts. Run "
                f"{res['title'].rsplit(', run ', 1)[1]}: TLC {res['tlc']}, {res['java']}; {res['model']}.",
                13.5, "muted") + 10
    y += c.para(X0, y, WW, f"**The file's expected line**, the same as the row list's (compared): \""
                f"{res['expected'][10:]}\"", 13, "muted") + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`, and the run that discharged it")
    y = P.proofs(c, X0, y, WW, ev, ROLES) + 24
    ph = M.header_comment(prf)
    k0_ = next(i for i, ln in enumerate(ph) if ln.strip().startswith("Why one step each."))
    k1_ = next(i for i, ln in enumerate(ph) if ln.strip().startswith("Emergency.tla, Emergency_live.tla and"))
    one = flat(" ".join(ph[k0_:k1_]))
    k2_ = next(i for i, ln in enumerate(ph) if ln.strip().startswith("Emergency_proof.tla records that an ENABLED"))
    dropped = flat(" ".join(ph[k2_:k0_]))
    _need(one.endswith("elsewhere the two properties appear only by name.") and
          dropped.endswith("and that certifies."), "the proof module's header paragraphs")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("Why each `ENABLED` goal is proved in one step (the proof module's header)", [f"\"{one}\""], "red", {}),
        ("The lemma `Emergency_proof.tla` dropped, and the route that certifies (the header)", [f"\"{dropped}\""],
         "blue", {}),
        ("The two steps left to Isabelle", [
            "`EmergencyNeverCoupledValid` and `EmergencyCallsWithoutObserverHolds` are each `BY ExpandENABLED, Isa` "
            "(checked at build time): the certified run's \"Isabelle\" route counts 2.",
            "\"" + quoted(README, "Writing it found a defect in the prover's translation, and a review of the "
                                  "record a second", ID) + "\" (`spec/README.md`): the two known unsound cases of "
            "`tlapm` 7824dab (ADR-0046 A2)."], "grey", {}),
    ], size=13.5) + 50

    # ---- Lean
    y = P.band(c, X0, y, "In Lean: one encoding for both modules, its theorems, and the mirror evaluated on TLC's "
                         "state graphs")
    lean_lines = []
    for t in LEAN_OF_LIVE:
        f_, ln_, axs = ax[f"Topak.Spec.Emergency.{t}"]
        lean_lines.append(f"`{t}` (`{f_}`, line {ln_}): depends on {', '.join(f'`{a}`' for a in axs) or 'no axioms'}")
    words = lr["words"].split("; ")[0]
    y += P.row_cards(c, X0, y, WW, 30, [
        ("`TopakSpec/Emergency.lean`: the theorems that are of `Emergency_live.tla`", lean_lines +
         [f"\"{words}\" (`{M.LEAN_LATER[10:]}`)"], "blue", {}),
        ("What the encoding covers, and how its fidelity is checked", [
            "\"" + quoted(M.LEAN_LATER, "Emergency.lean covers Emergency.tla and Emergency_live.tla, which extends "
                                        "it.", ID) + "\"",
            "`Mirror/Emergency.lean` proves a decidable mirror equal to the encoding: `nextL_iff`, of `NextL`; "
            "`enabled_iff`, of `ENABLED EmAdmit(t)`; and \"" +
            quoted("spec/lean/README.md", "| one `*_iff` per property | each property, as a Boolean, equal to the "
                                          "encoding's |", ID).strip("| ").replace(" | ", ": ") +
            "\" (`spec/lean/README.md`).",
            "`graph-check-emergency.sh` evaluates the mirror on TLC's whole state graph under `none` and the "
            "module's two mutations, at `MaxRound = 2`. **A test, not a proof.**"], "teal", {}),
        ("Which files", [
            f"`{M.LEAN_LATER[10:]}` and `{GRAPH[10:]}`: G11 §3 cites both by digest (compared at build time).",
            f"`{M.LEAN_RESULTS[10:]}`, the file ADR-0053 R6 cites and the other module diagrams draw, has no "
            f"`Emergency` encoding (checked).",
            "The results file binds the encoding to the digests of both modules, compared with the files at the "
            "pin (#digests)."], "grey", {}),
    ], size=13.5) + 24
    grows = []
    for m_, g in graphs.items():
        grows.append([f"`{m_}`", P.n(g[0]), P.n(g[1]), P.n(g[2]), f"{g[5]} · {g[6]}", g[7]] +
                     [f"agrees on {P.n(g[4][p][0])} of {P.n(g[4][p][1])}, false in {P.n(g[4][p][2])}"
                      for p in PROPS] +
                     ["each agrees on every state, false in 0" if all(v[2] == 0 for k_, v in g[4].items()
                                                                      if k_ not in PROPS) else "[[red|see the file]]",
                      f"**{g[3]}**"])
    _need(all(r[-2].startswith("each") for r in grows), "a base invariant is false in a graph of the module")
    y += c.table(X0, y, [("`Mut`", 190, {}), ("States", 120), ("Edges", 130), ("`NextL` steps", 140),
                         ("Edges not `NextL` · `NextL` not edges", 250), ("`Init`", 100),
                         (f"`{PROPS[0]}`, state by state", 560), (f"`{PROPS[1]}`, state by state", 560),
                         ("`Emergency.tla`'s six invariants", WW - 2210), ("Verdict", 160)],
                 grows, size=13.5, accent="teal", anchor="graph") + 14
    y += c.para(X0, y, WW, f"The three lines of `{GRAPH[10:]}` that are of `Emergency_live`, every number compared "
                f"with the diagram's own. The states under `none` and `M_EMCOUPLE2` are TLC's "
                f"{P.n(by['s-none-safe']['states'])} (`s-none-safe`, `m-emcouple2-safe`). The file's other eight "
                f"lines are of `Emergency.tla` ({i19}).", 13.5, "muted") + 50

    # ---- the records
    y = P.band(c, X0, y, "What the records say of it, each sentence compared with its file at build time")
    rrows = [
        ["ADR-0039 §2, A2 (applied, B34)", f"\"{SAYS['a2']}\"",
         "The claim the module states: its header quotes \"" +
         quoted(mod, "A person seated by the break-glass roster's quorum for one round does not wait on an "
                     "Observer.", ID) + "\" (compared). ADR-0039 does not name the module (checked)."],
        ["ADR-0039, B34", f"\"{SAYS['b34']}\"", "Drawn as provisional in the status strip."],
        ["ADR-0052 §4 (provisional)", f"\"{SAYS['s4']}\"",
         "`EmAdmit`'s guard does not read the Observer unless a mutation couples it. ADR-0052 §9 cites "
         "`spec/Emergency.tla` by digest and does not name this module, which is of 2026.10.07 (checked)."],
        ["ToO §3.3", f"\"{SAYS['too']}\"",
         f"`{PROPS[0]}Always` and `{PROPS[1]}Always`, each with one step by Isabelle; the two Lean theorems."],
        ["ToO §5.5", f"\"{SAYS['too55']}\"", "No fairness and no `~>` in the module (checked)."],
        ["G12 §8, what G12 does not claim", f"\"{SAYS['g12']}\"", "The two drawn here."],
        ["`spec/README.md`, the module table", f"\"{readme_row[0][1]}\" Results `{readme_row[0][3][1:-1]}`; cited "
                                               f"by digest in: \"{readme_row[0][4]}\"",
         "The results file drawn here is the one the table names (compared)."],
        ["`spec/README.md`, TLAPS proofs", f"\"{SAYS['readme']}\"",
         f"The certified run: {ROUTES['Isabelle']} obligations by Isabelle (compared)."],
        ["`spec/proof-method.md`", "\"" + " · ".join(x_.strip() for x_ in SAYS["method"].strip("|").split("|")) +
         "\"", f"\"All {pr['obligations']} obligations proved.\" (compared)"],
        ["The liveness plan, Tier 0", f"\"{SAYS['plan']}\" … \"{SAYS['plan2']}\"",
         "Both routes were taken: Isabelle, in one step from the expansion, and Lean."],
        ["G11 §3", "The Lean results " + " and ".join(f"`{rel.rsplit('/', 1)[1]}` (`{sha}`)"
                                                        for rel, sha in CITES.items()),
         "Each digest compared with the file at the pin."],
    ]
    y += c.table(X0, y, [("Where", 330, {}), ("What it says", 1900), ("Against the module and its files", WW - 2230)],
                 rrows, size=13.5, accent="blue", anchor="records") + 50

    # ---- what no record says yet
    y = P.band(c, X0, y, "What rests on what, and what no record says yet")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The rule is in force, and provisional", [
            "ADR-0039 A2 was applied in Batch 34 with ADR-0052, which is ratified provisional: \"in force and "
            "subject to redesign\" (ADR-0052's status note). The module's header cites both.",
            "What is proved is of the module. If ADR-0052 is redesigned, the module states the rule as it was."],
         "blue", {"status": "provisional"}),
        ("No record cites the module or its results by digest", [
            f"`spec/README.md`'s table: \"{readme_row[0][4]}\". Neither ADR-0039 nor ADR-0052 names "
            f"`Emergency_live` (checked at build time).",
            f"`{P.PREMISES[5:]}`'s theorem table has no row whose \"Checked in\" names `Emergency.tla` or "
            f"`Emergency_live.tla` (checked)."], "amber", {}),
        ("Not stated here", [
            "That the call is ever made, or the seat ever activated: no fairness, no leads-to.",
            "The seating: \"an activation that waited for a live Observer would pass every check here\" (the "
            "header).",
            "A round bound above 3 in TLC, and above 2 in the graph check; the TLAPS and Lean theorems are for "
            "every bound."], "grey", {}),
    ], size=13.5) + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `Emergency_live.tla` is drawn")
    y = P.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    P.digests(c, X0, y, WW, ev, note="The results file's header names the module, the module it extends, the driver "
                                     "and the row list by digest; the proof results name all four modules; the Lean "
                                     "results name both modules, the encoding and its mirror; G11 §3 names the two "
                                     "Lean results files.")
    return c
