"""I19 — `Emergency.tla`, break-glass as an emergency seating: ADR-0052's ratification condition (§9), drawn whole
from the module's own text and every results file about it. Six properties; seven mutations, each run against all
six and breaking exactly what the header says; eight witnesses; checked by TLC, proved and certified by TLAPS.

ADR-0052 is Accepted (genesis) and provisional (Batch 34, 2026.10.05): in force and subject to redesign. The
module's header, written the day before, calls it Proposed. `Emergency_live.tla` extends this module and is drawn
as I21; here it is a pointer only.

The module is re-encoded in Lean (`spec/lean/TopakSpec/Emergency.lean`, 2026.10.07, with a mirror and a graph check
of its own series). Those results are later than the file ADR-0053 R6 cites, so modules.evidence does not read them:
this diagram reads them itself (G11 §3 cites both by digest) and draws ADR-0053's stale open obligation as a finding.

Built on modpage.py's bands (family I). Every row's verdict, the header's "must break" lists, the hypotheses of the
proof module's theorems, ADR-0052 §9's figures and digests, and the graph check's states and falsified properties
are compared with the files at build time."""
import re

import lib
import modules as M
import modpage as P
from lib import Canvas, linked, poster_link

ID, SLUG = "I19", "emergency"
NAME = "Emergency"
MODULE_FILES = ("spec/Emergency.tla", "spec/Emergency_proof.tla")
W = 3400

REC = "decisions/ADR-0052.md"
LIVE = "spec/Emergency_live.tla"
H, X = "HOLDS", "COUNTEREXAMPLE"
# the record's Status line and the tags of its History, as read on 2026.12.02
STATUS_LINE = ("**Status:** Accepted (genesis) · provisional · 2026.10.05 · confirmation required (ADR-0029 C1, C3, "
               "C4; provisional under A4) ⟨B34⟩")
HISTORY = ["—", "R1", "R2", "R3", "R4", "R5", "R6", "B34"]
HISTORY_HEAD = ["Tag", "Kind", "Change", "Source", "State"]
PROPS = ["EmergencyLeaseHasARosterQuorum", "EmergencyLeaseIsOneRound", "NoAgentHoldsAnEmergencySeat",
         "CallsAreAllowlisted", "ThinkerStillCoupled", "ActivationIsForensic"]
# what the module's header says each mutation must break
MUST_BREAK = {
    "M_NOQUORUM": ["EmergencyLeaseHasARosterQuorum"],
    "M_REGRANT": ["EmergencyLeaseHasARosterQuorum", "EmergencyLeaseIsOneRound", "ActivationIsForensic"],
    "M_RENEW": ["EmergencyLeaseIsOneRound"], "M_AGENT": ["NoAgentHoldsAnEmergencySeat"],
    "M_X1": ["CallsAreAllowlisted"], "M_UNCOUPLE": ["ThinkerStillCoupled"], "M_ERASE": ["ActivationIsForensic"]}
ONLY = ["M_NOQUORUM", "M_RENEW", "M_AGENT", "M_X1", "M_UNCOUPLE", "M_ERASE"]   # the header ends these "only."
ROWS, WITNESSES = 51, 8
# ADR-0052 §9 ⟨R2⟩, as the record cites the files
CITES = {"spec/Emergency.tla": "1abae9beb82b00fa", "spec/Emergency-results-2026.10.04.txt": "82d514605f596c93",
         "spec/Emergency_proof.tla": "a1e5a82ad625496b",
         "spec/Emergency-proof-results-2026.10.04.txt": "8af654cbe791140c",
         "spec/Emergency-proof-cert-results-2026.10.04.txt": "6b5327debcb5f943"}
MET_SAYS = ("51 rows: six properties hold; the full table of seven mutations against six properties was run, and "
            "each mutation breaks exactly the properties the module says and no other; eight witnesses are reached, "
            "an emergency call with no live Observer and a second round on a second quorum among them")
PROVED_SAYS = "**Proved**: `spec/Emergency_proof.tla` (`a1e5a82ad625496b`), 373 obligations, nothing assumed"
CERT_SAYS = "234 trivial, 130 by SMT with a proof the checker accepted, 9 LS4 steps"
NAMES_SAYS = ("It names the properties a little differently from the list below: `CallsAreAllowlisted` covers both "
              "seats, so that X1 left in the floor is caught whichever seat uses it, and `ThinkerStillCoupled` is "
              "added to show R3 is untouched.")
OUTSIDE_SAYS = ("**Outside it**: the label forbids, the task, the drill as a distinct seating, more than one domain, "
                "and the successors `BreakGlass.tla` and `NonComposition.tla` owe.")
ASKED = ("`EmergencyLeaseHasARosterQuorum`; `EmergencyLeaseIsOneRound` (no successor, no renewal); "
         "`NoAgentHoldsAnEmergencySeat` over ghost truth; `EmergencyCallsAreAllowlisted` (no admit by an exception); "
         "`ActivationIsForensic`. Mutations: an activation with no quorum; a regrant of an emergency seat; X1 left "
         "in the floor.")
PROVISIONAL_SAYS = ("**This record is ratified provisional** ⟨R6⟩ (the custodian's decision, 2026.10.05; ADR-0029 "
                    "A4): in force, and **subject to redesign**.")
EXIT_SAYS = ("It stops being provisional when ADR-0050 does, the seating is prepared by promotion at the reference, "
             "the two questions are answered here, and a reader has reviewed it.")
DROPPED_SAYS = ("One auxiliary lemma was dropped from the proof because only Zenon proved it and Isabelle could not "
                "check the script; TLC's witness carries the fact.")
DROPPED_PROOF = ("That an emergency call is admitted with no live Observer is a behaviour, and is TLC's witness w3. "
                 "An ENABLED lemma for it was dropped: only Zenon proved it, and Isabelle could not check Zenon's "
                 "script, so it could not be certified. No theorem used it.")
OWED = "rows for `spec/Emergency.tla` and the two successors in `spec/theorem-premise-binding`"
QUORUM_LEFT = "`BreakGlass_A1.tla` leaves the roster's quorum to `Emergency.tla`"
# the proof module's lemmas after SafeAlways: "the lemmas at the end say what each mutation admits" (its header)
AT_THE_END = ["MutX1AdmitsAnything", "NoneHasNoException", "NoneNeverContinues", "NoneNeverErases"]
AT_THE_END_SAYS = "the lemmas at the end say what each mutation admits."
LIVE_SAYS = "Emergency.tla is cited by digest and not edited; this module extends it."
# where the section each property states is read from (the header names none): ADR-0052 §9's list, and its Met line
SECTION = {
    "EmergencyLeaseHasARosterQuorum": "ADR-0052 §9, named in the condition",
    "EmergencyLeaseIsOneRound": "ADR-0052 §9, named in the condition: \"no successor, no renewal\"",
    "NoAgentHoldsAnEmergencySeat": "ADR-0052 §9, named in the condition: \"over ghost truth\"",
    "CallsAreAllowlisted": "ADR-0052 §9 names `EmergencyCallsAreAllowlisted`; the module's \"covers both "
                           "seats\" ⟨R2⟩",
    "ThinkerStillCoupled": "Not in the condition's list: \"added to show R3 is untouched\" (ADR-0052 §9 ⟨R2⟩)",
    "ActivationIsForensic": "ADR-0052 §9, named in the condition"}
# The Lean re-encoding (2026.10.07). ADR-0053 R6 cites the -10.06b results, which have no Emergency unit; the files
# that do are the later ones, which G11 §3 cites by digest. The graph check of Emergency is a series of its own.
LEAN_FILE = M.LEAN_LATER
GRAPH_FILE = "spec/lean/GraphCheckEmergency-results-2026.10.07.txt"
LEAN_SRC, MIRROR_SRC = "spec/lean/TopakSpec/Emergency.lean", "spec/lean/TopakSpec/Mirror/Emergency.lean"
G11 = "checkpoints/topak-genesis-checkpoint-G11-2026.10.09.md"
LEAN_CITES = {LEAN_FILE: "d365231c3ae3dd61", GRAPH_FILE: "a18bf90ba38eca61"}
LEAN_OWN = ["LiveHasRoundAlways", "EmergencyLeaseHasARosterQuorumAlways", "EmergencyLeaseIsOneRoundAlways",
            "NoAgentHoldsAnEmergencySeatAlways", "CallsAreAllowlistedAlways", "ThinkerStillCoupledAlways",
            "ActivationIsForensicAlways", "SafeAlways", "UnobservedEmergencyCallEnabledAlways"]
LEAN_LIVE = ["SafeLAlways", "EmergencyNeverCoupledAlways", "EmergencyCallsWithoutObserverAlways"]   # I21's
MIRROR = ["eqC_iff", "next_iff", "nextL_iff", "init_iff", "elhq_iff", "elo_iff", "nah_iff", "caa_iff", "tsc_iff",
          "aif_iff", "enabled_iff", "enc_iff", "ecwo_iff"]
LEAN_PROVES_SAYS = ("`spec/Emergency_proof.tla`'s theorems, by induction on reachable states with its inductive "
                    "invariants `LiveHasRound` and `HolderIsPerson` and with the same hypotheses on `Mut`: the six "
                    "invariants, `LiveHasRoundAlways` and `SafeAlways`. `TypeOK` has no counterpart. Nothing is "
                    "assumed of `MaxRound`.")
LEAN_ENABLED_SAYS = ("In every state its `Spec` reaches with the seat live and no live Observer, some `EmCall` step "
                     "admits a call of a tool in the envelope, recorded as not observed. It holds under every `Mut` "
                     "and every `MaxRound`: `EmCall`'s guard does not read the Observer.")
LEAN_WORDS = "A theorem holds of the Lean re-encoding, not of the frozen TLA+ text"
LEAN_MIRROR_WORDS = "Emergency's at MaxRound = 2, and also to Emergency_live's NextL"
G11_SAYS = ("`TopakSpec-results-2026.10.07.txt` (`d365231c3ae3dd61`)", "`-10.07` adds `Emergency`",
            "`GraphCheckEmergency-results-2026.10.07.txt` (`a18bf90ba38eca61`)")
NOT_ENCODED_SAYS = ("**The modules not yet encoded**: `RunCoupling`, `RunConfinement`, `Labels`, `ToolList`, "
                    "`Operators`, `Correlator`, `Emergency`, `BreakGlass_A1`, `NonComposition_A1`.")
GRAPHS, GRAPHS_LIVE = 8, 3
ELSEWHERE = ["C1", "C2", "C11", "D4", "D5", "E4", "G3", "H3"]


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


def _para(hc, start, stop=None):
    """The header's paragraph that starts with `start`, joined, up to the empty line (or the sentence `stop`)."""
    i0 = [i for i, ln in enumerate(hc) if ln.strip().startswith(start)]
    _need(len(i0) == 1, f"the header's paragraph {start!r}: re-read spec/Emergency.tla's header")
    out = []
    for ln in hc[i0[0]:]:
        if not ln.strip():
            break
        out.append(ln.strip())
    s = " ".join(out)
    if stop:
        _need(stop in s, f"the header's paragraph {start!r} no longer says {stop!r}")
    return s


def _graph():
    """The Emergency rows of the graph check (a series of its own, with a title modules.graph_results does not
    read): (transcribes, sources, rows in modules.graph_results' shape, the count of Emergency_live rows)."""
    lines = M.text(GRAPH_FILE).split("\n")
    _need(lines[0].startswith("TOPAK — the Emergency encoding checked against TLC's state graphs"),
          f"{GRAPH_FILE}: line 1 is not the Emergency graph-check title")
    tr = [M._shas(ln[len("Transcribes: "):], GRAPH_FILE, "Transcribes") for ln in lines
          if ln.startswith("Transcribes: ")]
    so = [M._shas(ln[len("Sources: "):], GRAPH_FILE, "Sources") for ln in lines if ln.startswith("Sources: ")]
    _need(len(tr) == 1 and len(so) == 1, f"{GRAPH_FILE}: not one Transcribes and one Sources line")
    rows = []
    for i, ln in enumerate(lines):
        g = M._GRAPH.match(ln)
        if not g:
            continue
        _need(g.group(1) == "Emergency", f"{GRAPH_FILE}: a Next row of {g.group(1)}")
        d = M._GDETAIL.match(lines[i + 1])
        _need(d, f"{GRAPH_FILE}: no detail line after {ln[:40]!r}")
        props = [M._GPROP.fullmatch(p_) for p_ in d.group(4).split(" · ")]
        _need(all(props), f"{GRAPH_FILE}: a property clause does not parse")
        rows.append(dict(module=g.group(1), mut=g.group(2), states=int(g.group(3)), edges=int(g.group(4)),
                         steps=int(g.group(5)), initial=int(g.group(6)), verdict=g.group(7),
                         not_next=int(d.group(1)), not_edge=int(d.group(2)), init=d.group(3),
                         props=[(m_.group(1), int(m_.group(2)), int(m_.group(3)), int(m_.group(4))) for m_ in props]))
    live = len([ln for ln in lines if ln.startswith("Emergency_live Mut=")])
    return tr[0], so[0], rows, live


def build():
    ev = M.evidence(NAME)
    mod, prf = ev["files"]["module"], ev["files"]["proof"]
    res = ev["tlc"]
    rows = res["rows"]
    # ---- the module against its results
    head_muts = M.header_mutations(mod)
    hm = dict(head_muts)
    _need([m for m, _ in head_muts][1:] == list(MUST_BREAK) == M.mutations(res),
          "the mutations: the header's, the results file's and MUST_BREAK differ")
    _need(hm["none"] == "ADR-0052 as revised at R1.", "the header's line for Mut = none")
    hp = M.header_properties(mod)
    _need([p for p, _, _ in hp] == PROPS == list(SECTION), "the header's properties: re-read the header and SECTION")
    for mt, props in MUST_BREAK.items():
        run = {r["prop"]: r["verdict"] for r in rows if r["mut"] == mt}
        _need(sorted(run) == sorted(PROPS), f"{mt} is not run on every property")
        _need(sorted(p for p, v in run.items() if v == X) == sorted(props), f"{mt} breaks other than MUST_BREAK says")
        _need(all(p in hm[mt] for p in props) and not [p for p in PROPS if p in hm[mt] and p not in props],
              f"the header's text for {mt} names other properties than MUST_BREAK")
        _need(hm[mt].endswith(" only.") == (mt in ONLY), f"the header's \"only\" for {mt}")
    _need([(r["mut"], r["verdict"]) for r in rows if r["prop"] == "Safe"] == [("none", H)], "Safe, unmutated")
    ws = M.witnesses(res)
    _need(len(rows) == ROWS and len(ws) == WITNESSES and all(r["verdict"] == X for r in ws),
          f"{ROWS} rows, {WITNESSES} witnesses reached")
    _need(len(rows) == 1 + len(MUST_BREAK) * len(PROPS) + len(ws), "a row that is neither Safe, a cell nor a witness")
    _need("MaxRound = 2" in res["head"][2] and "emergency-gen-results.sh" in res["head"][2], "the file's Runner line")
    # ---- the proof module's hypotheses: each theorem excludes exactly the mutations that break its property
    for p in PROPS:
        t = P.theorem_for(ev, p)
        _need(t is not None, f"no theorem states {p}")
        _need(sorted(re.findall(r'"(M_\w+)"', t["assume"] or "")) == sorted(m for m in MUST_BREAK
                                                                            if p in MUST_BREAK[m]),
              f"{t['name']}'s hypothesis does not exclude exactly the mutations that break {p}")
    prf_text = re.sub(r"\s*\*\)\n\(\*\s*", " ", M.text(prf))
    _need(DROPPED_PROOF in prf_text, "the proof module's closing comment on the dropped lemma")
    names = [s["name"] for s in ev["statements"]]
    _need(AT_THE_END_SAYS in prf_text and names[names.index("SafeAlways") + 1:] == AT_THE_END,
          "the proof module's lemmas after SafeAlways")
    w3 = [r for r in rows if r["name"] == "w3"]
    _need(len(w3) == 1 and w3[0]["prop"] == "NeverUnobservedEmergencyCall", "w3 is not NeverUnobservedEmergencyCall")
    # ---- the record
    raw = M.text(REC)
    rec = re.sub(r"\s+", " ", raw)
    _need(STATUS_LINE in raw.split("\n"), "ADR-0052's Status line moved: re-read it, and this diagram's status pills")
    _need([r[0] for r in P.md_table(REC, HISTORY_HEAD)] == HISTORY, "ADR-0052's History gained or lost a row")
    for says, what in ((MET_SAYS, "Met line"), (PROVED_SAYS, "Proved line"), (CERT_SAYS, "Certified line"),
                       (NAMES_SAYS, "sentence on the names"), (OUTSIDE_SAYS, "Outside it"), (ASKED, "list asked for"),
                       (PROVISIONAL_SAYS, "provisional item"), (EXIT_SAYS, "exit from provisional"),
                       (DROPPED_SAYS, "R2 row on the dropped lemma"), (OWED, "open obligation for binding rows"),
                       (QUORUM_LEFT, "sentence on BreakGlass_A1.tla"),
                       ("The module found no fault in the record.", "no fault")):
        _need(says in rec, f"ADR-0052 no longer says its {what} as drawn: re-read §9")
    for rel, sha in CITES.items():
        _need(f"`{sha}`" in rec and M.sha16(rel) == sha, f"ADR-0052 §9's digest of {rel}")
    ce = ev["cert"]
    counts = {r_: n_ for r_, n_, _ in ce["routes"]}
    _need(ev["proof"]["obligations"] == 373 and ev["proof"]["assumptions"] == "none" and
          counts.get("trivial, closed by tlapm with no backend") == 234 and
          counts.get("SMT, proof accepted by ethos") == 130 and ce["ls4"] == 9 and
          counts.get("Zenon, proof checked by Isabelle") == 0, "ADR-0052 §9's counts of the proof and certified runs")
    _need(not [r for r in P.md_table(P.PREMISES, P.PREMISE_HEAD) if "Emergency" in r[1]],
          "the binding now has rows for this module")
    hc = M.header_comment(mod)
    _need("ADR-0052 (Proposed)" in hc[0] and "ADR-0052 (Proposed)" in res["head"][0],
          "the module's header or the results file no longer calls ADR-0052 Proposed")
    tools = _para(hc, "The domain has two tools")
    roster = _para(hc, "The roster has three members", "Not modelled:")
    roster, notm = roster.split(" Not modelled: ")
    ghost = _para(hc, "The mechanism sees keys, approvals and leases.")
    live = re.sub(r"\s*\*\)\n\(\*\s*", " ", M.text(LIVE))
    _need(re.search(r"^EXTENDS Emergency$", M.text(LIVE), re.M) and LIVE_SAYS in live,
          "spec/Emergency_live.tla no longer extends this module as drawn")

    # ---- the Lean re-encoding, and the graph check
    lr = M.lean_results(LEAN_FILE)
    _need("Emergency" not in M.lean_results(M.LEAN_RESULTS)["theorems"],
          f"{M.LEAN_RESULTS} now has an Emergency unit: draw the file ADR-0053 cites")
    _need(lr["theorems"].get("Emergency") == LEAN_OWN + LEAN_LIVE
          and lr["theorems"].get("Mirror/Emergency") == MIRROR,
          f"{LEAN_FILE}: the Emergency unit's or its mirror's theorems")
    _need(lr["transcribes"].get(mod) == CITES[mod] and lr["sources"].get(LEAN_SRC) == M.sha16(LEAN_SRC)
          and lr["sources"].get(MIRROR_SRC) == M.sha16(MIRROR_SRC), f"{LEAN_FILE}: a digest it cites")
    _need(LEAN_WORDS in lr["words"] and LEAN_MIRROR_WORDS in lr["words"], f"{LEAN_FILE}: its words line")
    gtr, gso, grows, glive = _graph()
    _need(gtr.get(mod) == CITES[mod] and gso.get(LEAN_SRC) == M.sha16(LEAN_SRC)
          and gso.get(MIRROR_SRC) == M.sha16(MIRROR_SRC), f"{GRAPH_FILE}: a digest it cites")
    _need([g["mut"] for g in grows] == ["none"] + list(MUST_BREAK) and len(grows) == GRAPHS and glive == GRAPHS_LIVE,
          f"{GRAPH_FILE}: its rows are not this module under none and each mutation, and three of Emergency_live")
    for g in grows:
        full = max(r["states"] for r in rows if r["mut"] == g["mut"] and not r["prop"].startswith("Never"))
        _need(g["verdict"] == "MATCH" and g["not_next"] == 0 and g["not_edge"] == 0 and g["init"] == "agrees"
              and g["states"] == full, f"{GRAPH_FILE}: {g['mut']} does not match, or is not TLC's graph of {full}")
        _need([p for p, _, _, _ in g["props"]] == PROPS and all(a == o == g["states"] for _, a, o, _ in g["props"])
              and sorted(p for p, _, _, f in g["props"] if f) == sorted(MUST_BREAK.get(g["mut"], [])),
              f"{GRAPH_FILE}: under {g['mut']} the properties false in some state are not MUST_BREAK's")
    ev["cited"][mod] = ev["cited"][mod] + [LEAN_FILE, GRAPH_FILE]   # each compared just above
    for rel, sha in LEAN_CITES.items():
        _need(M.sha16(rel) == sha, f"G11 §3's digest of {rel}")
    g11 = M.text(G11)
    _need(all(x in g11 for x in G11_SAYS), "G11 §3's rows for the re-encodings and the graph checks")
    lean_head = re.sub(r"\s+", " ", M.text(LEAN_SRC))
    _need(LEAN_PROVES_SAYS in lean_head and LEAN_ENABLED_SAYS in lean_head, f"{LEAN_SRC}: its header as drawn")
    _need(NOT_ENCODED_SAYS in re.sub(r"\s+", " ", M.text("decisions/ADR-0053.md")),
          "ADR-0053's open obligation on the modules not yet encoded: re-read it, and the finding drawn")

    c = Canvas(ID,
               "`Emergency.tla`: break-glass is a seating. A quorum of the roster seats a named person for one "
               "round, the seat's calls are admitted by the ordinary allowlist over an envelope fixed at activation, "
               "and the floor carries no exception. Six properties, seven mutations, each breaking exactly what the "
               "header says: checked by TLC, proved and certified by TLAPS",
               "The module ADR-0052 §9 asks for, drawn from its own text and from every results file about it, all "
               "read at build time: the roster's approvals, the activation, the lease and its envelope, the two "
               "seats' calls; the six properties, two of them over ghost state the mechanism never reads (whether "
               "the holder is a person, whether a quorum stood behind a lease); every property by every mutation, "
               "beside what the header says each must break; the witnesses; ADR-0052 §9's figures and digests, "
               "compared; every theorem and lemma; the certified run; and the Lean re-encoding with its graph "
               "check. **What is checked or proved here is of the "
               "module, for every `MaxRound` in the proofs and at `MaxRound = 2` in TLC, and not of the reference.** "
               "ADR-0052 was ratified **provisional** on 2026.10.05 in Batch 34: in force, and subject to redesign. "
               "The module's header, written the day before, calls it Proposed.",
               W,
               f"spec/Emergency.tla (its header, every definition); spec/Emergency_proof.tla (every THEOREM and "
               f"LEMMA, its closing comment); {res['file']}; {ev['files']['proof_results']}; {ev['files']['cert']}; "
               f"{LEAN_FILE}, {GRAPH_FILE}, {LEAN_SRC} (its header); G11 §3; ADR-0053, Open obligations; "
               f"{P.PREMISES} (its theorem table); {LIVE} (its header and EXTENDS line, as a pointer); ADR-0052 "
               f"Status, §1 to §5, §9 (R2, R5, R6), Open obligations, History; ADR-0029 A4. Every file read at the "
               f"pin its links open, and checked equal to the tree",
               state=lib.STATE_1202)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    ev_lean = dict(ev, lean=lr, lean_unit="Emergency", graph=dict(rows=grows))
    y = P.status_strip(c, X0, X1, y, P.status_items(ev_lean, [("ADR-0052", "provisional", "C1, C3, C4")], tail=[
        ("Rows in the premise binding", ("Owed · ADR-0052, Open obligations", "red", "6 4"), "")]))
    y += c.para(X0, y, WW, P.WORDS, 14.5, "muted") + 34

    # ---- the picture
    al, el, tl, dl = (M.definition(mod, n_)[0] for n_ in ("Activate", "EmCall", "ThinkerCall", "EndEm"))
    y = P.band(c, X0, y, "The mechanism, as the module states it: the roster's quorum activates one lease for one "
                         "round, and both seats' calls are decided by an allowlist")
    y = P.flow_picture(
        c, X0, y, WW,
        ("The break-glass roster", ["three members, and a quorum is two: `Approve`, `Quorate`"], "brown"),
        (f"The activation (`Activate`, line {al})", [
            "**①** a quorum of the roster has approved. `M_NOQUORUM` [[red|activates on fewer]].",
            "**②** the holder named is a person. `M_AGENT` [[red|lets an agent be seated]].",
            "**③** the envelope is the domain's tools as they then stand, with `te`, fixed for the round (ADR-0052 "
            "§2, R1), and the activation is recorded.",
            "**④** another round is another quorum. `M_REGRANT` and `M_RENEW` [[red|let an operator continue the "
            "seat]]."], "teal"),
        None,
        ("The emergency seat's lease, and the Thinker beside it", "teal", [
            ("The lease: `em`", ["`live`, `round`, `holder`, `envelope`; and, with what was true when it was "
                                 "granted, `quorate`, `by`, `renewed`"], "teal"),
            ("The activation records: `records`", ["one for each round, on the forensic floor (F5). `M_ERASE` "
                                                   "[[red|lets erasure remove one]]."], "brown"),
            ("The Thinker: `thinkerAllow`, `obsLive`", ["an agent's seat, its allowlist narrowed from the domain's, "
                                                        "and whether its cell Observer is live"], "pink")]),
        ("The calls: `calls`, `refused`", [
            f"**⑤** the emergency seat's call (`EmCall`, line {el}) is admitted when its tool is in the envelope; no "
            f"Observer is asked for.",
            f"the Thinker's (`ThinkerCall`, line {tl}) needs its allowlist and a live Observer (R3). `M_UNCOUPLE` "
            f"[[red|drops R3]]; `M_X1` [[red|admits any tool for any seat under a quorum's approvals]]."], "grey"),
        [("ADR-0052 §2 and §4, read on the calls", ["`CallsAreAllowlisted`, `ThinkerStillCoupled`"], "record"),
         ("ADR-0052 §1 to §3 and §5, read on the lease and the records", [
             "`EmergencyLeaseHasARosterQuorum`, `EmergencyLeaseIsOneRound`, `NoAgentHoldsAnEmergencySeat`, "
             "`ActivationIsForensic`"], "state")],
        {"ask": "approves", "write": "a lease", "act": "⑤ a call",
         "end": f"the lease ends (`EndEm`, line {dl}): the round bound, its ttl, a revocation or a fence"},
        "**Key.** ① to ④ are the activation; ⑤ a call. Red marks where each mutation acts. The section numbers on "
        "the blue cards are the diagram's reading of where ADR-0052 decides each: the module's header names §9 and "
        "no other section. The picture is the diagram's own drawing of the definitions below.") + 24
    y += P.row_cards(c, X0, y, WW, 30, [
        ("Ghost state (the header)", [ghost], "teal", {}),
        ("The tools, and the two seats (the header)", [tools], "brown", {}),
        ("The roster, and how a lease ends (the header)", [roster], "brown", {}),
        ("Not modelled (the header)", [notm], "red", {}),
    ], size=13.5) + 50

    # ---- the machine
    y = P.band(c, X0, y, "The machine: approvals, the activation, the lease's end, and the two seats' calls "
                         "(`Emergency.tla`)")
    y = P.machine(c, X0, y, WW, mod, [
        [("The roster, the holders and the tools", ["Roster", "Persons", "Agents", "Holders", "Domain", "Tools",
                                                    "Quorate", "NoEm"],
          [f"`CONSTANTS Mut, MaxRound` (line {M.line_of(mod, r'^CONSTANTS Mut, MaxRound$')})"], "grey"),
         ("The start", ["Init"], [], "blue"),
         ("A promotion, and an approval", ["Promote", "Approve"], [], "teal"),
         ("The activation, and the lease's end", ["Activate", "EndEm"], [], "teal")],
        [("Under a mutation only: an operator continues the seat; X1", ["Regrant", "Renew", "X1"], [], "red"),
         (None, ["EmCall"], [], "teal"),
         (None, ["ThinkerCall"], [], "teal"),
         ("The Observer, erasure (under a mutation only), and `Next`", ["ObsToggle", "Erase", "Next", "Spec"],
          ["No fairness: safety only."], "grey")],
    ]) + 50

    # ---- the properties
    y = P.band(c, X0, y, "The six properties, and how each is shown")
    y = P.properties(c, X0, y, WW, ev, [(p, SECTION[p], w) for p, _, w in hp]) + 14
    y += c.para(X0, y, WW, "The header names no section for any property, only \"its ratification condition (§9)\"; "
                "the second column is read from ADR-0052 §9, which asks for \"at least\": " + ASKED, 13.5,
                "muted") + 50

    # ---- the mutations
    y = P.band(c, X0, y, "The mutations: what each does, and what the header says it must break")
    lines = M.text(mod).split("\n")
    mrows = []
    for mt in MUST_BREAK:
        at = M.code_lines_with(mod, f'"{mt}"')
        _need(at, f"{mt} acts on no line of code")
        lem = [s for s in ev["statements"] if s["kind"] == "LEMMA" and f'"{mt}"' in (s["assume"] or "") + s["prove"]]
        mrows.append([f"`{mt}`", hm[mt], "; ".join(f"`{M.enclosing(mod, ln)}`, line {ln}: {P.code(lines[ln - 1])}"
                                                   for ln in at),
                      ", ".join(f"`{p}`" for p in MUST_BREAK[mt]), "; ".join(f"`{s['name']}`" for s in lem) or "—"])
    y += c.table(X0, y, [("Mutation", 200, {}), ("What it does (the module's header)", 800), ("Where it acts", 940),
                         ("Must break (the header), and does (TLC)", 560),
                         ("The proof module's lemmas that name it", WW - 2500)],
                 mrows, size=13, accent="red", anchor="mutations") + 50

    # ---- the matrix
    y = P.band(c, X0, y, f"Every property by every mutation, read from `{res['file'][5:]}`")
    cols = ["none"] + list(MUST_BREAK)
    mrows = []
    for p in ["Safe"] + PROPS:
        r_ = [f"`{p}`"]
        for mt in cols:
            h_ = [r for r in rows if r["mut"] == mt and r["prop"] == p]
            if not h_:
                r_.append("[[grey|—]]")
                continue
            r = h_[0]
            v = "[[red|COUNTEREXAMPLE]]" if r["verdict"] == X else "**HOLDS**"
            mark = "must break" if p in MUST_BREAK.get(mt, []) else ("must hold" if mt != "none" else "")
            r_.append(f"{v}\n`{r['name']}` · {P.n(r['states'])}" + (f"\n{mark}" if mark else ""))
        mrows.append(r_)
    cw = (WW - 370) / len(cols)
    y += c.table(X0, y, [("Property", 370, {})] + [(f"`{m}`", cw) for m in cols], mrows, size=13,
                 anchor="matrix") + 14
    y += c.para(X0, y, WW, f"Every mutation is run on every property, and breaks exactly the ones the header names "
                f"(compared at build time): ADR-0052 §9's \"{MET_SAYS}\". Unmutated, the six are run as their "
                f"conjunction `Safe`. The number in a cell is TLC's distinct states.", 13.5, "muted") + 50

    # ---- witnesses
    y = P.band(c, X0, y, "Witnesses: each `Never…` property must be violated unmutated")
    y += P.witnesses_table(c, X0, y, WW, ev, {
        "NeverActivated": "The seat is activated.",
        "NeverSecondRound": "It has a second round, which unmutated only a second activation gives.",
        "NeverUnobservedEmergencyCall": "The emergency seat's call is admitted with no live Observer: it does not "
                                        "wait on one. The proof module names this row for the lemma it dropped.",
        "NeverEmergencyOnlyTool": "A call of the emergency-only tool, `te`, is admitted.",
        "NeverNewToolInEnvelope": "A live round's envelope holds `t2`, which is not in force at the start: a tool "
                                  "promoted before an activation is in its envelope.",
        "NeverStaleEnvelope": "`t2` is in force and not in a live round's envelope: a promotion during a round "
                              "does not reach it.",
        "NeverRefused": "A call is refused. The property reads `refused`, which either seat's refusal sets.",
        "NeverThinkerCall": "A Thinker's call is admitted.",
    }) + 14
    y += c.para(X0, y, WW, "The module's comment over `NeverRefused` reads \"A call outside the envelope is refused, "
                "tx among them\", and over `NeverThinkerCall` \"The Thinker is refused what the emergency seat may "
                "do: nothing elevates the agent\". What each violation shows is in the third column: `refused` does "
                "not say which seat or which tool, and `NeverThinkerCall` is violated by an admitted call.", 13.5,
                "muted") + 50

    # ---- the record against the files
    y = P.band(c, X0, y, "ADR-0052 §9 against the files, and what is owed", status="provisional")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("What §9 says is met ⟨R2⟩", [
            f"\"{MET_SAYS}.\"",
            "\"**Proved**: `spec/Emergency_proof.tla` (`a1e5a82ad625496b`), 373 obligations, nothing assumed\"; "
            f"\"**Certified** (`6b5327debcb5f943`): {CERT_SAYS}.\"",
            "\"The module found no fault in the record.\"",
            "Each figure and each of the five digests is compared with the files at build time."], "blue", {}),
        ("The names, and what is outside the module", [
            f"\"{NAMES_SAYS}\"",
            f"\"{OUTSIDE_SAYS}\"",
            "The successors are `BreakGlass_A1.tla` and `NonComposition_A1.tla`, written at R5 and not drawn here: "
            f"\"{QUORUM_LEFT}\" (ADR-0052 §9 ⟨R5⟩)."], "teal", {}),
        ("The lemma that was dropped", [
            f"\"{DROPPED_SAYS}\" (ADR-0052, History, R2).",
            f"The proof module's closing comment: \"{DROPPED_PROOF}\"",
            f"Row `w3` is `NeverUnobservedEmergencyCall`: {P.verdict(w3[0])}. The certified run counts 0 obligations "
            f"by Zenon."], "amber", {}),
        ("Ratified provisional, and what is owed", [
            f"\"{PROVISIONAL_SAYS}\" (ADR-0052 §9).",
            f"\"{EXIT_SAYS}\"",
            f"[[red|Owed]] (ADR-0052, Open obligations): \"{OWED}\". The binding's theorem table has no row whose "
            f"\"Checked in\" names `Emergency.tla` (checked at build time).",
            "[[red|Not reviewed]] by a reader other than the drafter: \"Carried by the provisional status\" ⟨R6⟩."],
         "red", {"dash": "4 3"}),
    ], size=13.5) + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`, and the run that discharged it")
    roles = {s["name"]: P.form_role(s) for s in ev["statements"]}
    for nm in AT_THE_END:
        _need(roles.get(nm) in ("A lemma the proof uses.", "Why `M_X1` must fail."), f"{nm} is not a closing lemma")
        roles[nm] = "What a mutation admits, or what its absence rules out: one of \"the lemmas at the end\"."
    y = P.proofs(c, X0, y, WW, ev, roles, assumptions_note="nothing is assumed of `MaxRound`: the proofs hold for "
                                                          "every round bound, where TLC ran at 2") + 14
    y += c.para(X0, y, WW, "Each property's theorem takes as hypothesis exactly the mutations that break it, \"which "
                "is the full table TLC ran\" (the proof module's header): compared with the header's lists at build "
                "time. `NoAgentHoldsAnEmergencySeat` is proved from `HolderIsPerson`, a statement over every lease "
                "the seat has had. The last column is read from each statement's form, except the four after "
                f"`SafeAlways`, which the proof module's header describes: \"{AT_THE_END_SAYS}\"", 13.5, "muted") + 50

    # ---- Lean
    y = P.band(c, X0, y, "Lean: the re-encoding `TopakSpec/Emergency.lean`, its mirror, and the graph check "
                         "(2026.10.07)")

    def axioms(prefix, names):
        out = []
        for t in names:
            _need(f"{prefix}.{t}" in lr["axioms"], f"{LEAN_FILE}: no axiom report for {t}")
            _, ln_, axs = lr["axioms"][f"{prefix}.{t}"]
            out.append(f"`{t}` (line {ln_}): depends on {', '.join(f'`{a}`' for a in axs) or 'no axioms'}")
        return out

    y += P.row_cards(c, X0, y, WW, 30, [
        ("The re-encoding's theorems of this module, by induction on reachable states",
         axioms("Topak.Spec.Emergency", LEAN_OWN) + [
             f"What it proves, in its header's words: \"{LEAN_PROVES_SAYS}\"",
             f"\"{LEAN_WORDS}\" (`{LEAN_FILE[10:]}`). The kernel replay is accepted."], "blue", {}),
        ("In place of the lemma the TLAPS proof dropped", [
            f"`UnobservedEmergencyCallEnabledAlways`, \"stated of the frozen module's own `Next`. "
            f"{LEAN_ENABLED_SAYS}\" (`{LEAN_SRC[10:]}`, its header).",
            "A theorem of the encoding, in Lean; TLAPS proves no such statement, and TLC's row `w3` shows the one "
            "behaviour."], "amber", {}),
        ("The mirror, proved equal to the encoding", axioms("Topak.Spec.Emergency.Mirror", MIRROR) + [
            f"The results file's words: the mirror is proved equal to the encoding's `Next` \"{LEAN_MIRROR_WORDS}\". "
            f"The file lists thirteen, for both modules the unit covers."], "blue", {}),
        ("Which files, and who cites them", [
            f"`{LEAN_FILE[10:]}` (`{LEAN_CITES[LEAN_FILE]}`) and `{GRAPH_FILE[10:]}` (`{LEAN_CITES[GRAPH_FILE]}`), "
            f"both cited by G11 §3: \"{G11_SAYS[1]}\".",
            f"ADR-0053 R6 cites `{M.LEAN_RESULTS[10:]}`, which has no `Emergency` unit (checked at build time).",
            f"[[red|A finding.]] ADR-0053's open obligations still read \"{NOT_ENCODED_SAYS}\"",
            f"The unit also holds {', '.join(f'`{t}`' for t in LEAN_LIVE)}, of `Emergency_live.tla`, and the graph "
            f"check {GRAPHS_LIVE} rows of it: not drawn here."], "grey", {}),
    ], size=13.5) + 24
    y += P.graph_table(c, X0, y, WW, ev_lean) + 14
    y += c.para(X0, y, WW, f"`{GRAPH_FILE[10:]}`, its {GRAPHS} rows of this module, every number: TLC's state graph "
                "under each `Mut` at `MaxRound = 2`, with the mirror evaluated on it. **A test, not a proof.** "
                "Compared at build time: each graph has the states TLC's results file reports for that `Mut`, and "
                "the properties false in some state are exactly the ones the header says the mutation must break.",
                13.5, "muted") + 50

    # ---- premises, and the module that extends this one
    y = P.band(c, X0, y, "What a theorem about the module rests on, and the module that extends it")
    i21 = linked(poster_link("I21"), "**I21**")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("The premise binding", [
            f"`{P.PREMISES[5:]}`'s theorem table has no row whose \"Checked in\" names `Emergency.tla` (checked at "
            f"build time). ADR-0052 lists them as owed, among its open obligations: \"{OWED}\"."], "red", {}),
        ("`Emergency_live.tla` extends this module: a pointer", [
            f"Its header: \"{LIVE_SAYS}\" It states, as invariants over `ENABLED`, what this module shows as one "
            f"behaviour (row `w3`). It is drawn as {i21}, not here; nothing of it is checked or proved by the files "
            f"on this diagram."], "grey", {}),
    ], size=14) + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `Emergency.tla` is drawn")
    y = P.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    both = f"`{LEAN_FILE}`, `{GRAPH_FILE}`"
    P.digests(c, X0, y, WW, ev, extra=[(rel, CITES[rel], "ADR-0052 §9 ⟨R2⟩") for rel in CITES
                                       if rel.endswith(".txt")] +
              [(LEAN_SRC, M.sha16(LEAN_SRC), both), (MIRROR_SRC, M.sha16(MIRROR_SRC), both)] +
              [(rel, sha, "G11 §3") for rel, sha in LEAN_CITES.items()],
              note="ADR-0052 §9 cites each of the five files by digest, compared at build time.")
    return c
