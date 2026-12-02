"""I20 — `Coupling_live.tla`, the liveness extension of `Coupling.tla` (I16): ADR-0039 §2's claim that the stall
coupling chooses ends, as four leads-to properties under named fairness. Drawn whole from the module's own text, its
row list, the results `live-gen-results.sh` wrote from it, and its proof module's results.

What it must get right: each leads-to property is checked by TLC, under the fair specification its row names, at
small constants, and none is proved; what `Coupling_live_proof.tla` proves, and the certified run certifies, is
safety: `SpecL => Spec`, and with it `Coupling.tla`'s three invariants for `SpecL`.

Built on modpage.py's bands (family I) and on modules.py's `live_rows` and `live_results`. Every row's verdict, the
file's expected line, the fairness each specification carries and the records' sentences are compared with the files
at build time. `live_evidence`, `header_entries`, `all_rows_table` and `quoted` are also I21's."""
import pathlib
import re

import modules as M
import modpage as P
from lib import Canvas, STATE_1202, linked, poster_link

ID, SLUG = "I20", "coupling-live"
NAME = "Coupling_live"
MODULE_FILES = ("spec/Coupling_live.tla", "spec/Coupling_live_proof.tla")
NAME_FILES = ("spec/Coupling.tla",)
W = 3400

REC = "decisions/ADR-0039.md"
TOO = "narrative/theory-of-operation.md"
G12 = "checkpoints/topak-genesis-checkpoint-G12-2026.11.16.md"
PLAN = "derived/topak-liveness-2026.10.07.md"
README = "spec/README.md"
METHOD = "spec/proof-method.md"
H, V = "HOLDS", "VIOLATED"
# every row of the results file, and its verdict
EXPECT_ROWS = {
    "s-none-safe": H, "s-hblive-safe": H, "s-hbcoupled-safe": H, "d-none-deadlock": H, "d-hblive-deadlock": H,
    "w-none-round2": V, "w-hblive-round2": V, "w-hbcoupled-round2": V, "w-none-refused": V, "w-hblive-refused": V,
    "w-none-stale": V, "w-hblive-stale": V, "w-none-backlog": V, "w-hblive-backlog": V, "w-none-read": V,
    "w-hblive-read": V, "w-none-backlogstep": V, "w-hblive-backlogstep": V, "w-none-admitted": V,
    "w-hbcoupled-admitted": H, "w-hbcoupled-read": H, "w-hbcoupled-backlogstep": H, "w-hbcoupled-backlog": H,
    "n-none-full": V, "n-hblive-full": V, "n-hbcoupled-full": V, "n-corr-full": V, "n-mark-full": V, "n-k0-full": V,
    "n-big-full": V, "l-none-admit": H, "l-none-grant": H, "l-none-resume": H, "l-none-next": H, "f-nofair-admit": V,
    "f-nofair-grant": V, "f-noregrant-admit": V, "f-noregrant-grant": V, "f-nokeepup-admit": V,
    "f-nokeepup-grant": V, "f-wfkeepup-admit": V, "f-wfkeepup-grant": V, "f-anybeat-admit": V, "f-anybeat-grant": V,
    "f-wfadmit-resume": V, "f-nogrant-next": V, "f-k0-admit": V, "f-k0-resume": V, "k0-grant": H, "k0-next": H,
    "m-hblive-grant": V, "m-hblive-next": V, "m-hblive-admit": H, "m-hblive-resume": H, "m-hbcoupled-admit": V,
    "m-hbcoupled-grant": H, "m-hbcoupled-next": H, "m-corr-admit": V, "m-corr-grant": H, "m-nocouple-admit": H,
    "m-rounds-grant": H, "m-mark-admit": H, "m-mark-grant": H, "b-none-admit": H, "b-none-grant": H,
    "b-none-resume": H, "b-none-next": H, "b-hblive-grant": V, "b-hblive-next": V}
LEADS = ["AdmitStallEnds", "GrantStallEnds", "AdmitsResume", "NextRoundGranted"]
# the four fairness conditions, as the module defines them
FAIR = {"ObserverRegranted": "WF_vars(GrantO)", "ObserverKeepsUp": "SF_vars(KeepUp)",
        "ThinkerAsks": "SF_vars(Admit)", "GrantsMade": "WF_vars(GrantT)"}
ANY_BEAT = r"SF_vars(\E r \in Rounds, w \in 0..R : HeartbeatL(r, w))"
# every specification the module defines, as the fairness it adds to Init /\ [][NextL]_vars
SPECS = {
    "SpecL": [],
    "SpecA12": ["ObserverRegranted", "ObserverKeepsUp"],
    "SpecResume": ["ObserverRegranted", "ObserverKeepsUp", "ThinkerAsks"],
    "SpecNext": ["ObserverRegranted", "ObserverKeepsUp", "GrantsMade"],
    "SpecFull": ["ObserverRegranted", "ObserverKeepsUp", "ThinkerAsks", "GrantsMade"],
    "SpecNoRegrant": ["ObserverKeepsUp", "ThinkerAsks", "GrantsMade"],
    "SpecNoKeepUp": ["ObserverRegranted", "ThinkerAsks", "GrantsMade"],
    "SpecWFKeepUp": ["ObserverRegranted", "WF_vars(KeepUp)", "ThinkerAsks", "GrantsMade"],
    "SpecAnyBeat": ["ObserverRegranted", "ThinkerAsks", "GrantsMade", ANY_BEAT],
    "SpecWFAdmit": ["ObserverRegranted", "ObserverKeepsUp", "WF_vars(Admit)", "GrantsMade"],
    "SpecNoGrant": ["ObserverRegranted", "ObserverKeepsUp", "ThinkerAsks"]}
# the specification each leads-to property holds under, per TLC, unmutated; under every other one run it is VIOLATED
UNDER = {"AdmitStallEnds": "SpecA12", "GrantStallEnds": "SpecA12", "AdmitsResume": "SpecResume",
         "NextRoundGranted": "SpecNext"}
# what the diagram says of each variant specification, beside its definition
VARIANT = {
    "SpecL": "No fairness: `Coupling.tla`'s `Spec`, open to the two liveness mutations.",
    "SpecA12": "A12 alone.",
    "SpecResume": "A12 with `ThinkerAsks`.",
    "SpecNext": "A12 with `GrantsMade`.",
    "SpecFull": "Every condition.",
    "SpecNoRegrant": "`ObserverRegranted` dropped, the others kept.",
    "SpecNoKeepUp": "`ObserverKeepsUp` dropped, the others kept.",
    "SpecWFKeepUp": "`ObserverKeepsUp` weakened: weak fairness on `KeepUp` in place of strong.",
    "SpecAnyBeat": "`ObserverKeepsUp` replaced: strong fairness on any heartbeat, not on one that keeps up.",
    "SpecWFAdmit": "`ThinkerAsks` weakened: weak fairness on `Admit` in place of strong.",
    "SpecNoGrant": "`GrantsMade` dropped. The same conjuncts as `SpecResume`."}
# which leads-to properties each mutation breaks, per TLC, among the rows run
MUST_BREAK = {"M_HBLIVE": ["GrantStallEnds", "NextRoundGranted"], "M_HBCOUPLED": ["AdmitStallEnds"],
              "M_CORR": ["AdmitStallEnds"], "M_NOCOUPLE": [], "M_ROUNDS": [], "M_MARK": []}
HEADER_SAYS = {
    "M_HBLIVE": "Must break GrantStallEnds and NextRoundGranted, not AdmitStallEnds or AdmitsResume.",
    "M_HBCOUPLED": "Must break AdmitStallEnds.",
    "M_CORR": "Of Coupling's own mutations, M_CORR must break AdmitStallEnds",
    "M_NOCOUPLE": "M_NOCOUPLE removes the stall AdmitStallEnds is about, and M_ROUNDS the one GrantStallEnds is "
                  "about; each holds with no fairness at all."}
THEOREMS = ["SpecLImpliesSpec", "NoAdmitWithoutLiveObserverAlwaysL", "UnreadBoundedAlwaysL",
            "CorrelatorNeverGatesAlwaysL", "SafeAlwaysL"]
OBLIGATIONS, ROUTES = 31, {"trivial, closed by tlapm with no backend": 17, "SMT, proof accepted by ethos": 12,
                           "Zenon, proof checked by Isabelle": 0, "Isabelle": 0,
                           "LS4, temporal step, NOT certified": 2}
NOT_PROVED = ("What is not proved here. The four leads-to properties (AdmitStallEnds, GrantStallEnds, AdmitsResume, "
              "NextRoundGranted), under A12, ThinkerAsks and GrantsMade, are owed, with K >= 1 as a hypothesis of "
              "the "
              "two admit properties.")
# the records' sentences, each compared with the file it is read from
SAYS = {
    "adr": "**The Thinker waits; it is not evicted.** A denied admit is not an eviction. When the Observer catches "
           "up, admits resume within the same round, or the next round is granted ⟨R1⟩.",
    "a12": "**Every Run Thinker's cell Observer keeps up**: heartbeats within `T_obs`, watermark within `K`, "
           "coverage to each seal (ADR-0039). In `Coupling_live.tla` it is fairness on the Observer's grant and on "
           "its keeping up",
    "a18": "**A refused Thinker asks again, and grants are made**: a Thinker refused for its backlog retries its "
           "admit, and the operators or the tally grant a ready round (`Coupling_live.tla`'s `ThinkerAsks` and "
           "`GrantsMade`, beside A12)",
    "too": "**TLC checks them, and nothing proves them.** The fairness they assume is A12, the Observer regranted "
           "and keeping up, and two conditions beside it, now A18: a refused Thinker asks again, and grants are made "
           "(§13).",
    "owed": "**Proving them is owed.** Two of the four properties are quantified and all four have `ENABLED` "
            "premises, which is where the prover's first known unsound case lives (§7.9). A proof in Lean cannot "
            "meet either case. In TLAPS no route for a measure step under the rule that avoids the cases is known "
            "yet (ADR-0046 A2).",
    "g12": "**No liveness is proved.** Leads-to properties are checked by TLC at small constants, for coupling.",
    "readme": "A liveness property also needs a variant and a WF1-shaped proof; for `Coupling_live` it is owed.",
    "method": "| `Coupling_live_proof.tla` (2026.10.07) | 31 | Coupling's three for `SpecL` | none: `SpecL => Spec`, "
              "and `Coupling_proof`'s theorems. The module's four leads-to properties are owed |",
    "plan": "1. **The Run coupling stall resolves** (ADR-0039 §2, assumption A12).",
    "plan2": "Repeat it for `Actuate`/`Report` in `RunCoupling`.",
}
# what each statement of the proof module is for, read from the module's own comments
ROLES = {
    "HeartbeatLIsHeartbeat": "A `HeartbeatL` step is a `Heartbeat` step: it is `Heartbeat` with two conjuncts added.",
    "NextLIsNext": "Every `NextL` step is a `Next` step of `Coupling.tla`, under every `Mut`.",
    "NextIsNextL": "Under every `Mut` but the two liveness mutations, `NextL` is `Next` exactly.",
    "SpecLImpliesSpec": "Every behaviour of `SpecL` is a behaviour of `Coupling.tla`'s `Spec`, under every `Mut`.",
    "NoAdmitWithoutLiveObserverAlwaysL": "`Coupling_proof.tla`'s theorem, for `SpecL`, under the hypothesis it has "
                                         "there.",
    "UnreadBoundedAlwaysL": "The same, for `UnreadBounded`.",
    "CorrelatorNeverGatesAlwaysL": "The same, for `CorrelatorNeverGates`.",
    "SafeAlwaysL": "All three, unmutated and under each liveness mutation: \"The two liveness mutations break none "
                   "of the three.\"",
    "MutHbLiveNoBeatAfterRound": "What `M_HBLIVE` removes: no heartbeat once the Thinker's round has ended.",
    "MutHbCoupledNoBeatUnlive": "What `M_HBCOUPLED` removes: no heartbeat from an Observer that is not live.",
}
ELSEWHERE = ["E2", "E4", "G3", "H3"]


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


def flat(s):
    return re.sub(r"\s+", " ", s).strip()


def code_only(src):
    src = re.sub(r"\(\*.*?\*\)", " ", src, flags=re.S)
    src = re.sub(r"\\\*[^\n]*", " ", src)
    return flat(src)


def quoted(rel, sentence, ident=ID):
    """`sentence`, when the file at the pin holds it (whitespace collapsed, and in a module its comment frames
    dropped); else the build stops."""
    t = M.text(rel)
    if sentence not in flat(re.sub(r"\(\*|\*\)|\\\*", " ", t) if rel.endswith(".tla") else t):
        raise M.CorpusError(f"{ident}: {rel} no longer says {sentence[:70]!r}: re-read it")
    return sentence


def header_text(rel):
    return flat(" ".join(M.header_comment(rel)))


def header_entries(rel, names, ident=ID):
    """{name: words} for the entries a module's header lists as '  Name  words', each joined from its continuation
    lines (those indented deeper than the name)."""
    out, cur, ind = {}, None, 0
    for ln in M.header_comment(rel):
        m = re.match(r"^(\s{2,})([A-Z]\w*)\s{2,}(\S.*)$", ln)
        if m and m.group(2) in names and m.group(2) not in out:
            cur, ind = m.group(2), len(m.group(1))
            out[cur] = m.group(3)
        elif cur and ln.strip() and len(ln) - len(ln.lstrip()) > ind:
            out[cur] += " " + ln.strip()
        else:
            cur = None
    if list(out) != list(names):
        raise M.CorpusError(f"{ident}: {rel}'s header lists {list(out)}, the diagram reads {list(names)}")
    return {k: flat(v) for k, v in out.items()}


def live_evidence(name, ident):
    """modules.evidence(name), with the module's live-gen-results.sh results read and cross-checked: the digests
    the results file's header cites (the module, the module it extends, the driver, the row list) against the files
    at the pin; its expected line against the row list's; every section against its row (the mutation, the
    specification, the kind, the property, the constants, the verdict expected and the state count expected); and
    every row as expected. The proof results' digests of the extended module and its proof module are checked too.
    ev["tlc"] is the results (modules.live_results), ev["rowlist"] the row list (modules.live_rows)."""
    def need(cond, rel, what):
        if not cond:
            raise M.CorpusError(f"{ident}: {rel}: {what}")

    ev = M.evidence(name)
    m = ev["files"]
    base = pathlib.PurePosixPath(m["extends"]).name
    res, rl = M.live_results(m["live"]), M.live_rows(m["rows"])

    def cite(rel, sha, where):
        got = M.sha16(rel)
        need(got == sha, where, f"cites {rel} as {sha}, but it is {got}")
        ev["sha"][rel] = got
        if where not in ev["cited"].setdefault(rel, []):
            ev["cited"][rel].append(where)

    need(res["module"][0] == f"{name}.tla" and list(res["extends"]) == [base], m["live"],
         f"is not a run of {name}.tla extending {base}")
    cite(m["module"], res["module"][1], m["live"])
    cite(m["extends"], res["extends"][base], m["live"])
    cite(f"spec/{res['runner'][0]}", res["runner"][1], m["live"])
    need(f"spec/{res['rowsfile'][0]}" == m["rows"], m["live"], "names another row list")
    cite(m["rows"], res["rowsfile"][1], m["live"])
    need(res["expected"] == rl["expected"], m["live"], "its expected line is not the row list's")
    defaults = dict(kv.split(" = ") for kv in res["defaults"].split(" · "))
    need([r["name"] for r in res["rows"]] == [r["name"] for r in rl["rows"]], m["live"],
         "its sections are not the row list's rows, in order")
    for got, row in zip(res["rows"], rl["rows"]):
        for k in ("mut", "spec", "kind", "prop", "expected"):
            need(got[k] == row[k], m["live"], f"section {got['name']}: {k} is {got[k]}, the row says {row[k]}")
        need(got["consts"] == dict(defaults, **row["consts"]) and got["want"] == row["states"], m["live"],
             f"section {got['name']}: its constants or its expected state count are not the row's")
        need(got["as_expected"], m["live"], f"section {got['name']} is not as expected")
    need(res["summary"] == dict(rows=len(rl["rows"]), ok=len(rl["rows"]), bad=[], errors=[]), m["live"],
         "its last line does not say every row is as expected")
    for f in (m["proof_results"], m["cert"]):
        got = (ev["proof"] if f == m["proof_results"] else ev["cert"])["modules"]
        need(sorted(got) == sorted([f"{name}.tla", f"{name}_proof.tla", base, base.replace(".tla", "_proof.tla")]),
             f, f"names other modules than the four: {sorted(got)}")
        cite(m["extends"], got[base], f)
        cite(m["extends"].replace(".tla", "_proof.tla"), got[base.replace(".tla", "_proof.tla")], f)
    ev["tlc"], ev["rowlist"], ev["defaults"] = res, rl, defaults
    return ev


def consts_text(row, defaults):
    """The constants a row overrides, as the row list writes them; '' at the defaults."""
    return " ".join(f"{k}={v}" for k, v in row["consts"].items() if defaults.get(k) != v)


def cell(row, defaults, spec=True):
    """A live row as a cell: its verdict, its name, the specification it is checked under, its constants where they
    are not the defaults, and the distinct states TLC reports."""
    word = f"[[red|{row['verdict']}]]" if row["verdict"] == V else f"**{row['verdict']}**"
    over = consts_text(row, defaults)
    return (f"{word} · `{row['name']}`" + (f" · under `{row['spec']}`" if spec else "") +
            (f" · {over}" if over else "") +
            (f" · {P.n(row['states'])} states" if row["states"] is not None else ""))


def all_rows_table(c, x, y, w, ev, expect, what):
    """Every row of the results file, in order, each group under the row list's own comment: its mutation, constants,
    specification, kind, property, the verdict the row expects, TLC's verdict, and the states. `expect`: the
    diagram's {row: verdict}, compared both ways. what: {kind: its reading}. Returns the height."""
    res, rl = ev["tlc"], ev["rowlist"]
    got = {r["name"]: r["verdict"] for r in res["rows"]}
    if got != expect:
        raise M.CorpusError(f"{res['file']}: rows {sorted(set(got.items()) ^ set(expect.items()))} are not the "
                            f"diagram's: re-read the file")
    cols = [("Row", 270, {}), ("`Mut`", 190), ("Constants", 240), ("Specification", 190), ("Kind", 290),
            ("Property", 330), ("Expected (the row list)", 150), ("TLC's verdict (the results file)", 260),
            ("Distinct states TLC reports in the section, and the count the row expects", 420),
            ("The row's own comment", w - 2340)]
    groups = []
    for r, row in zip(res["rows"], rl["rows"]):
        if row["before"] or not groups:
            groups.append((" ".join(row["before"]), []))
        want = f"{P.n(r['want'])} expected: as expected" if r["want"] is not None else "no count expected"
        states = f"{P.n(r['states'])} · {want}" if r["states"] is not None else "TLC reports none"
        groups[-1][1].append({
            "cells": [f"`{r['name']}`", f"`{r['mut']}`", " ".join(f"{k}={v}" for k, v in r["consts"].items()),
                      f"`{r['spec']}`", what[r["kind"]], f"`{r['prop']}`", r["expected"],
                      (f"[[red|{r['verdict']}]]" if r["verdict"] == V else f"**{r['verdict']}**") + ": as expected",
                      states, row["comment"] or "—"],
            "accent": "red" if r["verdict"] == V else None})
    y0 = y
    for i, (comment, rows) in enumerate(groups):
        if comment:
            y += c.para(x, y, w, f"**The row list:** \"{comment}\"", 13.5, "muted") + 8
        y += c.table(x, y, cols, rows, size=13, header=i == 0 or bool(comment),
                     anchor="rows" if i == 0 else None) + 18
    return y - 18 - y0


KINDS = {"INVARIANT": "invariant", "PROPERTY": "temporal property, by TLC's liveness checker",
         "DEADLOCK": "the invariant, with TLC's deadlock check on"}


def fairness_of(mod, spec):
    """The fairness a specification adds to SpecL, read from its definition: the named conditions, `A12` and the
    specifications it builds on expanded, any other conjunct as written."""
    body = code_only(M.definition(mod, spec)[1]).split("==", 1)[1]
    out = []
    for part in [p.strip() for p in body.split("/\\")]:
        if part in ("Init", "[][NextL]_vars", "SpecL"):
            continue
        if part == "A12" or (part.startswith("Spec") and re.fullmatch(r"\w+", part)):
            out += fairness_of(mod, part)
        else:
            out.append(part)
    return out


def build():
    ev = live_evidence(NAME, ID)
    mod, prf, base = ev["files"]["module"], ev["files"]["proof"], ev["files"]["extends"]
    res, defaults = ev["tlc"], ev["defaults"]
    rows = res["rows"]
    by = {r["name"]: r for r in rows}
    _need(defaults == {"K": "1", "R": "3", "MaxRound": "2"}, "the results file's default constants")

    # the fairness, and every specification
    for nm, d in FAIR.items():
        _need(code_only(M.definition(mod, nm)[1]) == f"{nm} == {d}", f"the definition of {nm}")
    _need(code_only(M.definition(mod, "A12")[1]) == "A12 == ObserverRegranted /\\ ObserverKeepsUp", "A12")
    defined = re.findall(r"^(Spec\w*)\s*==", M.text(mod), re.M)
    _need(defined == list(SPECS), f"the module defines the specifications {defined}")
    for sp, conds in SPECS.items():
        _need(sorted(fairness_of(mod, sp)) == sorted(conds), f"{sp} carries {fairness_of(mod, sp)}")
    _need(sorted({r["spec"] for r in rows}) == sorted(SPECS), "a specification no row runs, or a row on another")

    # the leads-to properties: where each holds, and where it breaks
    for p in LEADS:
        _need("~>" in M.definition(mod, p)[1], f"{p} is not a leads-to")
        _need(all(r["kind"] == "PROPERTY" for r in rows if r["prop"] == p), f"{p} is not run as a temporal property")
        run = [r for r in rows if r["prop"] == p and r["mut"] == "none" and r["consts"] == defaults]
        _need(len(run) > 1, f"{p} is run unmutated under one specification only")
        holds = sorted({r["spec"] for r in run if r["verdict"] == H})
        _need(holds == [UNDER[p]], f"{p} holds unmutated under {holds}, the diagram says {UNDER[p]}")
        _need(all(r["verdict"] == V for r in run if r["spec"] != UNDER[p]),
              f"{p} holds under a specification other than {UNDER[p]}")
    arrows = re.findall(r"^(\w+)\s*==[^\n]*~>", M.text(mod), re.M)
    _need(arrows == LEADS and all(p in {r["prop"] for r in rows} for p in LEADS),
          f"the module's leads-to properties are {arrows}")
    for mt, props in MUST_BREAK.items():
        broke = sorted({r["prop"] for r in rows if r["mut"] == mt and r["prop"] in LEADS and r["verdict"] == V})
        _need(broke == sorted(props), f"{mt} breaks {broke}, the diagram says {props}")
    head = header_text(mod)
    for mt, s in HEADER_SAYS.items():
        _need(s in head, f"the header's sentence for {mt}")
    _need(sorted({r["mut"] for r in rows}) == sorted(["none"] + list(MUST_BREAK)), "the mutations the rows run")

    # what is proved: safety, and none of the four
    st = ev["statements"]
    _need([s["name"] for s in st if s["kind"] == "THEOREM"] == THEOREMS, "the proof module's theorems")
    proves = " ".join((s["assume"] or "") + " " + s["prove"] for s in st)
    _need(not [p for p in LEADS + list(FAIR) + ["A12", "KeepUp"] if re.search(rf"\b{p}\b", proves)] and
          "~>" not in proves and "WF_" not in proves and "SF_" not in proves,
          "a statement of the proof module names a leads-to property or a fairness condition: re-read it")
    _need(quoted(prf, NOT_PROVED) and quoted(prf, "The two liveness mutations break none of the three."),
          "the proof module's header")
    ce = ev["cert"]
    _need(ev["proof"]["obligations"] == OBLIGATIONS and {r_: n_ for r_, n_, _ in ce["routes"]} == ROUTES and
          ce["certified"], "the proof run's 31 obligations and the certified run's routes")
    for k, rel in (("adr", REC), ("a12", TOO), ("a18", TOO), ("too", TOO), ("owed", TOO), ("g12", G12),
                   ("readme", README), ("method", METHOD), ("plan", PLAN), ("plan2", PLAN)):
        quoted(rel, SAYS[k])
    _need(f"| {OBLIGATIONS} |" in SAYS["method"], "proof-method.md's count")
    _need("Coupling_live" not in M.text(REC), "ADR-0039 now names the module: re-read it")
    _need("A18" not in M.text(mod) and "A18" not in M.text(prf), "the module now names A18: re-read its header")
    _need(M.pin().text("spec/RunCoupling_live.tla") is None, "a RunCoupling_live.tla exists: re-read the plan")
    _need("Coupling_live" not in M.text(M.LEAN_LATER), "the Lean results now name Coupling_live")
    _need(not [r for r in P.md_table(P.PREMISES, P.PREMISE_HEAD) if "Coupling_live" in r[1]],
          "the binding now has a row for Coupling_live")
    readme_row = [r for r in P.md_table(README, ["Module", "Record", "Driver", "Results", "Cited by digest in"])
                  if r[0] == "`Coupling_live.tla`"]
    _need(len(readme_row) == 1 and readme_row[0][3] == f"`{res['file'][5:]}`" and readme_row[0][4] == "none yet",
          "spec/README.md's row for the module")
    ents = header_entries(mod, LEADS + list(FAIR))

    i16 = linked(poster_link("I16"), "I16")
    c = Canvas(ID,
               "`Coupling_live.tla`: the stall coupling chooses ends. Four leads-to properties, each **checked by "
               "TLC** "
               "under the fairness it needs, at small constants, and **none proved**; what is proved and certified "
               "is "
               "that `Coupling.tla`'s three invariants hold of the extension",
               f"The liveness extension of `Coupling.tla` ({i16} draws the base), drawn from its own text, its row "
               f"list and every results file about it, all read at build time: what a safety module cannot say; the "
               f"two stalls and what ends each; the four fairness conditions, whose obligation each is, and the "
               f"assumption of use that carries it; each leads-to property with the specification it is checked "
               f"under; every fairness condition dropped or weakened, and what breaks; the mutations, one of which "
               f"passes every safety check and every witness; all {len(rows)} rows; every theorem and lemma, and the "
               f"certified run; the records' sentences, compared; and what is owed. **A leads-to property here is "
               f"checked at the constants its row names, under the fair specification its row names, and proved by "
               f"nothing. Nothing is said of the running reference.**",
               W,
               f"spec/Coupling_live.tla (its header, every definition); spec/Coupling.tla (its header's mutations, "
               f"the definitions the extension uses); spec/Coupling_live_proof.tla (its header, every THEOREM and "
               f"LEMMA); {ev['files']['rows']}; {res['file']}; spec/live-gen-results.sh; "
               f"{ev['files']['proof_results']}; {ev['files']['cert']}; ADR-0039 §2; ToO §5.5, §13 (A12, A18); "
               f"G12 §8; {PLAN} (Tier 1 item 1); spec/README.md (the module table; Liveness "
               f"(2026.10.07)); spec/proof-method.md; {P.PREMISES}; {M.LEAN_LATER}. Every file read at the pin its "
               f"links open, and checked equal to the tree",
               state=STATE_1202)
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    y = c.y
    pr = ev["proof"]
    y = P.status_strip(c, X0, X1, y, [
        ("ADR-0039", "accepted", "C4"),
        ("`Coupling_live.tla`", (f"Checked by TLC · {len(rows)} rows, {res['summary']['ok']} as expected", "teal",
                                 None), ""),
        ("The four leads-to properties", ("Checked by TLC under fairness · not proved", "red", "6 4"), ""),
        ("`Coupling_live_proof.tla`", (f"Proved · {pr['obligations']} obligations · safety only", "blue", None),
         ""),
        ("The certified run", (f"Certified · {ce['ls4']} obligations on LS4", "blue", None), ""),
        ("Lean", ("Not re-encoded in Lean", "grey", "2 3"), "")])
    y += c.para(X0, y, WW, P.WORDS + " **Under fairness** names the conjuncts a specification adds to `Init /\\ "
                "[][NextL]_vars`: a leads-to property is checked, or would be proved, only of the behaviours that "
                "meet them.", 14.5, "muted") + 34

    # ---- what the extension adds
    y = P.band(c, X0, y, "What a safety module cannot say, and how the extension says it without editing "
                         "`Coupling.tla`")
    h0 = M.header_comment(mod)
    why = flat(" ".join(h0[4:12]))
    _need(why.startswith("Coupling.tla checks the safety half.") and why.endswith("and never edits it. It adds "
                                                                                  "fairness and four leads-to "
                                                                                  "properties:"),
          "the header's second paragraph")
    j0 = next(i for i, ln in enumerate(h0) if ln.strip().startswith("Next is Coupling's, with the heartbeat open"))
    nxt = flat(" ".join(h0[j0:j0 + 4]))
    _need(nxt.endswith("they hold too."), "the header's paragraph on Next")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("Why (the module's header)", [f"\"{why[:-1]}.\""], "grey", {}),
        ("The state graph and the safety results carry over (the header; proved below)", [
            f"\"{nxt}\"",
            "`Coupling_live_proof.tla` proves it: `NextLIsNext`, `NextIsNextL` and `SpecLImpliesSpec` (#theorems).",
            f"TLC, unmutated: `s-none-safe` finds {P.n(by['s-none-safe']['states'])} distinct states, the count the "
            f"row expects of `Coupling.tla`'s own graph."], "teal", {}),
        ("A deadlock check is not a liveness check (`spec/README.md`, Liveness (2026.10.07))", [
            "\"" + quoted(README, "TLC's deadlock check is not a liveness check: in both modules every state has a "
                                  "successor, so it reports nothing even under the mutation that stalls the next "
                                  "round for good.") + "\"",
            f"The rows: {cell(by['d-none-deadlock'], defaults, False)}; "
            f"{cell(by['d-hblive-deadlock'], defaults, False)}."],
         "amber", {}),
    ], size=13.5) + 30
    y = P.machine(c, X0, y, WW, mod, [
        [("The heartbeat, open to the two liveness mutations, and `NextL`", ["HeartbeatL", "NextL"],
          [f"`Heartbeat`, and every other disjunct, is `Coupling.tla`'s (line "
           f"{M.definition(base, 'Heartbeat')[0]}; {i16})."], "teal"),
         ("The heartbeat that keeps up (A12)", ["KeepUp"],
          ["\"" + flat(" ".join(ln.lstrip("\\* ") for ln in M.text(mod).split("\n")[
              M.definition(mod, "KeepUp")[0] - 5:M.definition(mod, "KeepUp")[0] - 1])) + "\""], "teal"),
         ("The fairness: A12, and the two conditions beside it", ["ObserverRegranted", "ObserverKeepsUp", "A12",
                                                                  "ThinkerAsks", "GrantsMade"],
          ["`WF_vars(A)`: a step `A` enabled from some point on is eventually taken. `SF_vars(A)`: one enabled "
           "again and again is eventually taken (weak and strong fairness, as TLA+ defines them)."], "brown")],
    ]) + 50

    # ---- the picture
    y = P.band(c, X0, y, "The two stalls, what ends each, and under which fairness TLC finds that it does")
    cw, sz = 760, 13.5
    gap = (WW - 3 * cw) / 2
    xs = [X0, X0 + cw + gap, X0 + 2 * (cw + gap)]
    lanes = [
        ("grant", [
            ("The stall in a round", [
                "The Thinker's lease is live and it is below its round bound: `tLive /\\ seq < R`.",
                "`Admit` needs `live(o)`, so with the Observer stale, behind or without a lease the mechanism "
                "refuses (`Refuse`), and the Thinker waits (ADR-0039 §2)."], "amber"),
            ("Eventually an admit is possible: `AdmitStallEnds`", [
                "`~tLive \\/ ENABLED Admit`: the Observer is live again, or the round has ended.",
                f"TLC: {cell(by['l-none-admit'], defaults)}.", "[[red|Not proved.]]"], "teal"),
            ("Eventually the Thinker is admitted: `AdmitsResume`", [
                "`~tLive \\/ seq > n`, for every `n`: the sequence moves, or the round has ended.",
                f"TLC: {cell(by['l-none-resume'], defaults)}.", "[[red|Not proved.]]"], "green")],
         ["**A12**: `ObserverRegranted`, weak fairness on `GrantO`, and `ObserverKeepsUp`, strong fairness on "
          "`KeepUp`", "A12, and **`ThinkerAsks`**: strong fairness on `Admit`"]),
        ("next", [
            ("The stall across rounds", [
                "The round has ended and another may follow: `~tLive /\\ round < MaxRound`.",
                "`GrantT` waits until the ended round is read to its seal, `mark[round] >= seal[round]` (ADR-0039 "
                "§2, R1)."], "amber"),
            ("Eventually a grant is possible: `GrantStallEnds`", [
                "`ENABLED GrantT`: coverage has reached the seal.",
                f"TLC: {cell(by['l-none-grant'], defaults)}.", "[[red|Not proved.]]"], "teal"),
            ("Eventually the next round is granted: `NextRoundGranted`", [
                "`round > r`, for every `r`.",
                f"TLC: {cell(by['l-none-next'], defaults)}.", "[[red|Not proved.]]"], "green")],
         ["**A12**, as above", "A12, and **`GrantsMade`**: weak fairness on `GrantT`"])]
    for _, cards, labels in lanes:
        hh = max(c.card(0, 0, cw, t, b, draw=False, size=sz) for t, b, _ in cards)
        top = y + 44
        for xx, (t, b, acc) in zip(xs, cards):
            c.card(xx, top, cw, t, b, accent=acc, size=sz, h=hh)
        for i, lab in enumerate(labels):
            x0_, x1_ = xs[i] + cw, xs[i + 1]
            c.arrow([(x0_, top + hh / 2), (x1_, top + hh / 2)], "brown")
            c.label((x0_ + x1_) / 2, top + hh / 2 - 46, lab, "brown", 13, maxw=gap - 40)
            c.label((x0_ + x1_) / 2, top + hh / 2 + 22, "leads to (`~>`), from the stall", "faint", 12.5,
                    maxw=gap - 40)
        y = top + hh + 30
    y += c.para(X0, y, WW, "**Key.** Each lane is one stall of ADR-0039 §2, read left to right. An arrow is a "
                           "leads-to "
                "from the lane's first card, and the label on it is the fairness of the specification under which "
                "TLC finds the property to hold, at K = 1, R = 3, MaxRound = 2: both properties of a lane start at "
                "the stall, and the second is checked with one condition more. Amber is the stall, teal that a "
                "step is possible, green that it is taken. The picture is the diagram's own drawing of the "
                "definitions and rows below.", 13.5, "muted") + 50

    # ---- the fairness
    y = P.band(c, X0, y, "The four fairness conditions: what each assumes, of whom, and what breaks without it")
    drop = {"ObserverRegranted": ("SpecNoRegrant", None), "ObserverKeepsUp": ("SpecNoKeepUp", ["SpecWFKeepUp",
                                                                                              "SpecAnyBeat"]),
            "ThinkerAsks": (None, ["SpecWFAdmit"]), "GrantsMade": ("SpecNoGrant", None)}
    assume = {"ObserverRegranted": "A12", "ObserverKeepsUp": "A12", "ThinkerAsks": "A18", "GrantsMade": "A18"}
    frows = []
    for nm in FAIR:
        without, weak = drop[nm]
        lines = []
        for sp in ([without] if without else []) + (weak or []):
            _need((nm not in SPECS[sp]), f"{sp} keeps {nm}")
            hit = [r for r in rows if r["spec"] == sp and r["mut"] == "none"]
            _need(hit and all(r["verdict"] == V for r in hit), f"a row under {sp} holds")
            lines.append(("Dropped" if sp == without else "Weakened or replaced") + f" (`{sp}`): " +
                         "; ".join(f"`{r['prop']}` {cell(r, defaults, False)}" for r in hit))
        if nm == "ThinkerAsks":
            lines.append("No row drops it alone: `SpecNoGrant` and `SpecResume` have the same conjuncts.")
        frows.append({"cells": [f"`{nm}`", f"`{FAIR[nm]}`", f"\"{ents[nm]}\"", f"ToO §13, **{assume[nm]}**",
            ", ".join(f"`{p}`" for p in LEADS if nm in SPECS[UNDER[p]]), "\n".join(lines)],
            "accent": "brown"})
    y += c.table(X0, y, [("Condition", 230, {}), ("Its definition", 200), ("What it says, and of whom (the module's "
                                                                           "header)", 1150),
                         ("The assumption of use that carries it", 250),
                         ("In the specification TLC checks", 330), ("Without it, per TLC, unmutated (each row at "
                                                                    "the default "
                                                        "constants)", WW - 2160)],
                 frows, size=13.5, accent="brown", anchor="fairness") + 14
    hb = quoted(mod, "Both are fairness on actions of NextL, so no choice of them can leave a spec with no "
                     "behaviour; NoBehaviour's rows check it of each fair spec under which a row holds.")
    hb2 = quoted(mod, "Every step these conditions name is one the mechanism decides and orders (ADR-0033 §4), so "
                      "each also assumes that the ordering makes progress, which the liveness plan declares (Tier 2) "
                      "and nothing here models.")
    nb = [r for r in rows if r["prop"] == "NoBehaviour"]
    _need(len(nb) == 7 and all(r["verdict"] == V and r["spec"] == "SpecFull" for r in nb), "NoBehaviour's rows")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("A12 and A18 (ToO §13), as the narrative states them", [
            f"**A12.** {SAYS['a12']}.", f"**A18.** {SAYS['a18']}.",
            "The module's header, written on 2026.10.07, names A12 and calls the other two \"one more condition\" "
            "each; it does not name A18, which the narrative added after (checked at build time)."], "brown", {}),
        ("Fairness cannot make a specification empty (the header), and the rows that check it", [
            f"\"{hb}\"",
            f"`NoBehaviour` is `<>FALSE`, violated exactly when a behaviour exists: {len(nb)} rows, all under "
            f"`SpecFull`, all [[red|VIOLATED]] as expected, under `none`, four mutations, K = 0 and the larger "
            f"constants (#rows). Checked by TLC; not proved."], "teal", {}),
        ("What the fairness leaves out (the header)", [
            f"\"{hb2}\"",
            "\"" + quoted(mod, "The two admit properties also need K >= 1: K = 0 is the quarantine hold, which "
                               "admits nothing (ADR-0039 §1). The two grant properties hold at K = 0 as well.") +
            "\""], "red", {}),
    ], size=13.5) + 50

    # ---- the four properties
    y = P.band(c, X0, y, "The four leads-to properties: what each says, the fairness it is checked under, and that "
                         "none is proved")
    prows = []
    for p in LEADS:
        sp = UNDER[p]
        big = [r for r in rows if r["prop"] == p and r["mut"] == "none" and r["consts"]["K"] == "2"]
        k0 = [r for r in rows if r["prop"] == p and r["mut"] == "none" and r["consts"]["K"] == "0"]
        dfl = [r for r in rows if r["prop"] == p and r["mut"] == "none" and r["spec"] == sp
               and r["consts"] == defaults]
        _need(len(big) == 1 and len(k0) == 1 and len(dfl) == 1 and big[0]["verdict"] == H and big[0]["spec"] == sp,
              f"{p}'s rows at the default, the larger and the K = 0 constants")
        prows.append({"cells": [
            f"`{p}`", f"\"{ents[p]}\"", " ".join(P.code_lines(M.definition(mod, p)[1])),
            f"`{sp}`: " + ", ".join(f"`{f_}` (`{FAIR[f_]}`)" for f_ in SPECS[sp]),
            cell(dfl[0], defaults, False), cell(big[0], defaults, False), cell(k0[0], defaults),
            "[[red|Not proved.]] No statement of `Coupling_live_proof.tla` names it."], "accent": "teal"})
    y += c.table(X0, y, [("Property", 210, {}), ("The header's words", 420), ("Its definition", 760),
                         ("Checked under (the specification, and the fairness it adds to `SpecL`)", 620),
                         ("TLC at K=1 R=3 MaxRound=2, `Mut` none", 300),
                         ("TLC at K=2 R=4 MaxRound=3", 300), ("TLC at K=0, the quarantine hold", 330),
                         ("TLAPS", WW - 2940)], prows, size=13.5, accent="teal", anchor="properties") + 14
    y += c.para(X0, y, WW, "At the default constants each property is run, unmutated, under several specifications: "
                           "it "
                "holds under the one named here and is violated under each other one run (compared at build time; "
                "the "
                "next table has every cell). The "
                "row list calls the second set \"" + quoted(ev["files"]["rows"], "Larger constants, where KeepUp's "
                                                         "\"within K\" is not \"to the sequence\".") + "\" TLC's "
                                                                                                       "verdict is "
                                                                                                       "of the "
                                                                                                       "model at "
                                                                                                       "those "
                                                                                                       "constants: "
                                                                                                       "one "
                                                                                                       "Thinker, "
                                                                                                       "its cell "
                                                                                                       "Observer, "
                "one correlator.", 13.5, "muted") + 50

    # ---- the fairness matrix
    y = P.band(c, X0, y, "Every specification the module defines by every leads-to property, unmutated, at the "
                         "default constants")
    mrows = []
    for sp, conds in SPECS.items():
        r_ = [f"`{sp}`", VARIANT[sp] + "\n" + (", ".join(f"`{x_}`" for x_ in conds) or "no fairness")]
        for p in LEADS:
            hit = [r for r in rows if r["spec"] == sp and r["prop"] == p and r["mut"] == "none"
                   and r["consts"] == defaults]
            _need(len(hit) <= 1, f"{sp} x {p} is run twice")
            r_.append(cell(hit[0], defaults, False) if hit else "[[grey|not run]]")
        mrows.append({"cells": r_, "accent": "teal" if sp in UNDER.values() else None})
    pw = (WW - 240 - 900) / 4
    y += c.table(X0, y, [("Specification", 240, {}), ("What it is, and the fairness it carries", 900)] +
                 [(f"`{p}`", pw) for p in LEADS], mrows, size=13.5, anchor="matrix") + 14
    y += c.para(X0, y, WW, "A cell is one row of the results file; \"not run\" is a pair no row checks, and nothing "
                           "is "
                "said of it. `SpecFull` is run unmutated only at K = 0 and for `NoBehaviour`; its rows under the "
                "mutations are in the next table.", 13.5, "muted") + 50

    # ---- the mutations
    y = P.band(c, X0, y, "The mutations: two of this module's, four of `Coupling.tla`'s, and what each breaks")
    own = dict(M.header_mutations(mod))
    cut = own["M_HBCOUPLED"].index("Of Coupling's own mutations")
    tail = own["M_HBCOUPLED"][cut:]
    own["M_HBCOUPLED"] = own["M_HBCOUPLED"][:cut].strip()
    _need(list(own) == ["M_HBLIVE", "M_HBCOUPLED"] and own["M_HBCOUPLED"].endswith("catches this mutation too."),
          "the header's two mutations")
    theirs = dict(M.header_mutations(base))
    cols_ = ["Safe"] + LEADS
    mrows = []
    for mt in MUST_BREAK:
        r_ = [f"`{mt}`", f"\"{own[mt]}\"" if mt in own else f"`Coupling.tla`'s header: \"{theirs[mt]}\""]
        for p in cols_:
            hit = [r for r in rows if r["mut"] == mt and r["prop"] == p and r["kind"] != "DEADLOCK"]
            r_.append("\n".join(cell(r, defaults) for r in hit) if hit else "[[grey|not run]]")
        mrows.append({"cells": r_, "accent": "red" if MUST_BREAK[mt] else "grey"})
    pw = (WW - 210 - 880) / len(cols_)
    y += c.table(X0, y, [("Mutation", 210, {}), ("What it does (the header of the module that defines it)", 880)] +
                 [(f"`{p}`", pw) for p in cols_], mrows, size=13, accent="red", anchor="mutations") + 14
    lost = [r for r in rows if r["mut"] == "M_HBCOUPLED" and r["name"].startswith("w-") and r["verdict"] == H]
    _need(all(r["verdict"] == V for r in rows if r["mut"] == "M_HBLIVE" and r["name"].startswith("w-")) and
          "NeverBacklogRefusal" in [r["prop"] for r in lost], "the witnesses under the two liveness mutations")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("`M_HBLIVE` passes every safety check and every witness", [
            f"{cell(by['s-hblive-safe'], defaults, False)}: `Coupling.tla`'s whole graph, so no invariant over the "
            f"variables tells it from `none` (the row list's comment).",
            "Every witness run under it is reached, as under `none`: " +
            ", ".join(f"`{r['name']}`" for r in rows if r["mut"] == "M_HBLIVE" and r["name"].startswith("w-")) + ".",
            "Only `GrantStallEnds` and `NextRoundGranted` break, at both sets of constants. \"Only a leads-to "
            "property sees it, and that is the case for stating them\" (ToO §5.5)."], "red", {}),
        ("`M_HBCOUPLED` is caught twice", [
            f"{cell(by['m-hbcoupled-admit'], defaults)}: an Observer that starts stale stays stale.",
            f"It admits nothing, so {len(lost)} witnesses are no longer reached: " +
            ", ".join(f"`{r['name']}` (`{r['prop']}`, **HOLDS**)" for r in lost) + ". \"Coupling's own witness run "
            "catches this mutation too\" (the header).",
            "Its two grant rows hold \"only because no grant stall is reachable\" (the results file's expected "
            "line)."], "red", {}),
        ("`Coupling.tla`'s own mutations (the header)", [
            f"\"{tail}\"",
            f"The two that hold with no fairness: {cell(by['m-nocouple-admit'], defaults)}; "
            f"{cell(by['m-rounds-grant'], defaults)}."], "grey", {}),
    ], size=13.5) + 50

    # ---- every row
    y = P.band(c, X0, y, f"Every row: `{ev['files']['rows'][5:]}`, and the verdict `{res['file'][5:]}` records for "
                         f"it")
    y += all_rows_table(c, X0, y, WW, ev, EXPECT_ROWS, KINDS) + 14
    exp_line = res["expected"]
    y += c.para(X0, y, WW, f"**The file's last line:** \"Rows: {res['summary']['rows']} · as expected: "
                f"{res['summary']['ok']} · not as expected: none · ERROR: none\". Each group is led by the row "
                f"list's own comment. Each section's verdict line is compared with TLC's output in the section, "
                f"with its "
                f"row in the list, and with the diagram's own list of {len(EXPECT_ROWS)} verdicts. Run "
                f"{res['title'].rsplit(', run ', 1)[1]}: TLC {res['tlc']}, {res['java']}, one worker and a fixed "
                f"fingerprint function, \"so that a liveness counterexample is the same on every run\" "
                f"(`spec/README.md`).", 13.5, "muted") + 10
    y += c.para(X0, y, WW, f"**The file's expected line**, the same as the row list's (compared): "
                           f"\"{exp_line[10:]}\"",
                13, "muted") + 50

    # ---- witnesses and the definitions the rows use
    y = P.band(c, X0, y, "The witnesses this module adds, and `NoBehaviour`")
    y = P.machine(c, X0, y, WW, mod, [
        [("A round read to its seal and followed", ["NeverRoundTwoAfterReading"],
          [f"{cell(by['w-none-read'], defaults, False)}; {cell(by['w-hblive-read'], defaults, False)}; "
           f"{cell(by['w-hbcoupled-read'], defaults, False)}."], "grey"),
         ("A refusal for the backlog, as a step", ["NeverBacklogRefusalStep"],
          [f"{cell(by['w-none-backlogstep'], defaults, False)}; {cell(by['w-hblive-backlogstep'], defaults, False)}; "
           f"{cell(by['w-hbcoupled-backlogstep'], defaults, False)}."], "grey"),
         ("Something is admitted", ["NeverAdmitted"],
          [f"{cell(by['w-none-admitted'], defaults, False)}; {cell(by['w-hbcoupled-admitted'], defaults, False)}."],
          "grey"),
         ("The specification has a behaviour", ["NoBehaviour"],
          ["\"The spec has a behaviour: violated exactly when its fairness leaves one\" (the module's comment)."],
          "grey")],
    ]) + 14
    y += c.para(X0, y, WW, f"`NeverRoundTwo`, `NeverRefused`, `NeverStaleRefusal` and `NeverBacklogRefusal` are "
                f"`Coupling.tla`'s witnesses ({i16}), run again here under `none`, `M_HBLIVE` and, for two of them, "
                f"`M_HBCOUPLED`. A witness is a property that must be violated: its counterexample is the behaviour "
                f"it says is reachable.", 13.5, "muted") + 50

    # ---- the proofs
    y = P.band(c, X0, y, f"The proofs: every statement of `{prf[5:]}`. They are of safety, for `SpecL`, and use no "
                         f"fairness")
    y = P.proofs(c, X0, y, WW, ev, ROLES,
                 assumptions_note="`Coupling_proof.tla`'s `KNat`, `RNat` and `MaxRoundNat`, restated so that the "
                                  "results file names them: the module's header") + 24
    ph = M.header_comment(prf)
    k0_ = next(i for i, ln in enumerate(ph) if ln.strip().startswith("What is not proved here."))
    k1_ = next(i for i, ln in enumerate(ph) if ln.strip().startswith("Nothing here uses fairness"))
    notp = flat(" ".join(ph[k0_:k1_]))
    nof = flat(" ".join(ph[k1_:k1_ + 2]))
    _need(notp.endswith("(Coupling_live-results-2026.10.07.txt).") and nof.endswith("each adds conjuncts to it."),
          "the proof module's header paragraphs")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("[[red|Not proved]]: the four leads-to properties (the proof module's header)", [f"\"{notp}\""], "red", {}),
        ("What the theorems are of", [
            f"\"{nof}\"",
            "So `SafeAlwaysL` and the three invariants hold of `SpecA12`, `SpecResume`, `SpecNext` and `SpecFull` "
            "as well, each under its hypothesis. No statement of the proof module names a leads-to property, a "
            "fairness condition, `WF_` or "
            "`SF_` (checked at build time).",
            "The two lemmas about `M_HBLIVE` and `M_HBCOUPLED` say what each removes; \"the behaviours that break "
            "the leads-to properties are TLC's\" (the header)."], "blue", {}),
    ], size=13.5) + 50

    # ---- the records
    y = P.band(c, X0, y, "What the records say of it, each sentence compared with its file at build time")
    rrows = [
        ["ADR-0039 §2", f"\"{SAYS['adr']}\"",
         "The claim the module states: its header quotes \"" +
         quoted(mod, "The Thinker waits; it is not evicted. ... When the Observer catches up, admits resume within "
                     "the same round, or the next round is granted.") + "\" (compared). ADR-0039 does not name the "
         "module or cite its results (checked)."],
        ["ToO §13, A12", f"\"{SAYS['a12']}\"", "The header quotes it: \"" +
         quoted(mod, "every Run Thinker's cell Observer keeps up: heartbeats within T_obs, watermark within K, "
                     "coverage to each seal") + "\"; `A12 == ObserverRegranted /\\ ObserverKeepsUp` (compared)."],
        ["ToO §13, A18", f"\"{SAYS['a18']}\"", "`ThinkerAsks` and `GrantsMade`: one property each is checked "
                                              "with it (#properties)."],
        ["ToO §5.5", f"\"{SAYS['too']}\"", "No statement of the proof module names any of the four (checked)."],
        ["ToO §5.5", f"\"{SAYS['owed']}\"", "The proof module's header says the same (above)."],
        ["G12 §8, what G12 does not claim", f"\"{SAYS['g12']}\"", f"The {len(rows)} rows, at K = 1, R = 3, MaxRound "
                                                                  f"= 2 and, "
                                                         f"for some, K = 2, R = 4, MaxRound = 3 or K = 0."],
        ["`spec/README.md`, the module table", f"Results `{readme_row[0][3][1:-1]}`; cited by digest in: \""
                                               f"{readme_row[0][4]}\"",
         "The results file drawn here is the one the table names (compared)."],
        ["`spec/README.md`, the method", f"\"{SAYS['readme']}\"", "Owed (below)."],
        ["`spec/proof-method.md`", "\"" + " · ".join(x_.strip() for x_ in SAYS["method"].strip("|").split("|")) +
         "\"", f"\"All {pr['obligations']} obligations proved.\" (compared)"],
        ["The liveness plan, Tier 1 item 1", f"\"{SAYS['plan']}\" … \"{SAYS['plan2']}\"",
         "No `RunCoupling_live.tla` exists at the pin (checked)."],
    ]
    y += c.table(X0, y, [("Where", 330, {}), ("What it says", 1900), ("Against the module and its files", WW - 2230)],
                 rrows, size=13.5, accent="blue", anchor="records") + 50

    # ---- what is owed
    y = P.band(c, X0, y, "What is owed, and what no file shows")
    y += P.row_cards(c, X0, y, WW, 30, [
        ("Owed: proofs of the four leads-to properties", [
            "\"The four leads-to properties … are owed\" (`Coupling_live_proof.tla`); \"for `Coupling_live` it is "
            "owed\" (`spec/README.md`); \"Proving them is owed\" (ToO §5.5).",
            "Until then each is checked, at the constants of its rows, and nothing more."], "red", {}),
        ("No record cites the results by digest", [
            f"`spec/README.md`'s table: \"{readme_row[0][4]}\". ADR-0039 does not name `Coupling_live` (checked at "
            f"build time).",
            f"`{P.PREMISES[5:]}`'s theorem table has no row whose \"Checked in\" names `Coupling_live` (checked)."],
         "amber", {}),
        ("Not modelled, not re-encoded", [
            f"The plan's \"{SAYS['plan2']}\": no such module at the pin.",
            f"`{M.LEAN_LATER[10:]}` names no `Coupling_live`: the module is not re-encoded in Lean (checked).",
            "That the ordering makes progress (the header; the plan's Tier 2): assumed, and modelled nowhere."],
         "grey", {}),
    ], size=13.5) + 50

    # ---- where else, digests
    y = P.band(c, X0, y, "Where else `Coupling_live.tla` is drawn")
    y = P.elsewhere(c, X0, y, WW, ev, ELSEWHERE) + 50
    y = P.band(c, X0, y, "The digests: every file drawn whose digest is cited, and every place that cites it")
    P.digests(c, X0, y, WW, ev, note="The results file's header names the module, the module it extends, the driver "
                                     "and the row list by digest; the proof results name all four modules.")
    return c
