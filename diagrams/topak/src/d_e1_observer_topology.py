"""E1 — Observer topology: a cell Observer per cell, a correlator across cells, the watched-by relation is the ACL.

Amended 2026.12.02: ADR-0038 gained two pending amendments, A1 (with ADR-0080, Proposed: `W(p)` over a read on the
reading) and A2 (with ADR-0081, Proposed: two cell Observers per cell as the archetype value), and ADR-0043 gained A4
(with ADR-0080: the Observer reads through the reading stage). None is applied, so the accepted text stays drawn as it
was and each entry is an amber note beside what it would change. ADR-0051's R4 names a sixth correlation as
ADR-0080's; the correlator's card says so once. What the diagram expects of the records is below `ID`.

Amended 2026.12.08, with the family's pin, for the scripted cell Observer (`mechanism/GAPS-AND-ASSUMPTIONS.md` I8,
I50, G12): `W(p)` is a read authorization at the reference for reads through the mechanism, and the transport has
no ACL (§2's card); reach is enforced for those reads and for a Run finding (the findings card); the read path serves
no operator's topic (the operators card); and the scripted Run cell's card becomes the scripted cell Observer's.
What the cards say of the reference is compared with GAPS and the code at the pin (`GAPS`, `CODE`)."""
import re

import lib
import modules as M
from lib import Canvas

ID, SLUG = "E1", "observer-topology"

# ---- what the diagram expects the records to say; the build compares each with the record at the pin, both ways.
# Every pending tag of each record: {tag: (the Proposed record it depends on, the sections its inline notes are in,
# what its notes say that the diagram repeats)}. A tag applied, withdrawn or added stops the build.
PENDING = {
    "decisions/ADR-0038.md": {
        "A1": ("ADR-0080", ("2",), (
            "holds a read authorization on the reading of `p`'s current round topic (ADR-0080 §5)",
            "The relation, its members and its lookup are unchanged.")),
        "A2": ("ADR-0081", ("5",), (
            "Two cell Observers per cell is the archetype value (ADR-0081's D-0081-1 counts down from it, and "
            "ADR-0037's D-0037-1 from one). More is a deployment choice.",
            "The rest of the bullet stands, the monotone sentence included.")),
    },
    "decisions/ADR-0043.md": {
        "A4": ("ADR-0080", ("4",), (
            "The Observer reads through the reading stage, in canonical form, and its mark is over its reading",
            "(ADR-0080 §2, §5 and §6, Proposed)",
            "what the profile `c_canon` removes, the Observer does not read",
            "holds of the round topic, and of the reading only as far as the profile keeps it")),
        "A3": ("ADR-0054", ("1", "2"), ()),    # not drawn here: the orchestrator's entry (ADR-0054, Proposed)
    },
}
# What the cards say of the reference since 2026.12.08, each to be found in its file (whitespace folded).
GAPS = {
    "I8": ("**`W(p)` is a read authorization since 2026.12.08** (I50): an observer seat reads a round topic only "
           "through the mechanism, and only a round `State::watched_rounds` gives it",
           "**The transport has no ACL**: whoever reaches the Kafka brokers reads every topic, so the authorization "
           "holds for reads through the mechanism only"),
    "I50": ("In Build it votes `Deny` on the round's artifact (the veto roster, ADR-0038 §6); in Run it reports "
            "`{\"finding\": {\"topic\": …}}` (I49 (a)).",
            "**It is seated two ways** (D5): at rung 1 by the launcher, Build seats only, since a Run seat launches "
            "nothing (ADR-0042 §6); and at rung 0 on the agent socket.",
            "an Observer that judges with a model"),
    "I51": ("A grant naming a Persona that declares `topk_logprobs` is refused below rung 1",
            "**A Reader fact is a typed record** (D3)",
            "a JSON pointer into the payload compared `above` a threshold or `equals` a value, the threshold held in "
            "the Observer's script and nowhere in the floor's values",
            "**Conformance cannot admit**: no floor entry that reads a conformance field validates against S"),
    "G12": ("No Observer judges with a model; there is no correlator and no quarantine gate (ADR-0039 finding 1)",),
}
CODE = {
    "mechanism/crates/topak-core/src/rules.rs": (
        "(Some(o), Some(t)) if o.kind == SeatKind::Observer && t.kind.is_coupled() => match &o.cell {",),
    "mechanism/crates/topak-core/src/types.rs": ("matches!(self, SeatKind::Thinker | SeatKind::Orchestrator)",),
    "mechanism/crates/topak-core/src/workflow.rs": (
        'if !self.rules.watches(seat, &rec.lease.seat) {\n            return bad("the round is outside this '
        'observer\'s reach");',),
}
STALE_ROWS = {}    # History rows that read Pending for a tag the Pending line has as ratified: none in these two
# The accepted text the pending entries would change, still in the records as drawn here.
ACCEPTED = {
    "decisions/ADR-0038.md": (
        "is the set of `observer` seats whose lease holds a read authorization on `p`'s current round topic (0003.3)",
        "**One cell Observer per cell is the archetype value** (ADR-0037 D-0037-1 counts down from it)"),
    "decisions/ADR-0043.md": (
        "its payload holds the inputs and the result in full whatever was delivered to the Thinker",),
}
# ADR-0051 (Proposed) is at R5, and its R4 row names the sixth correlation the correlator's card points to.
REVISIONS_0051 = ["—", "R1", "R2", "R3", "R4", "R5"]
R4_SAYS = "**A sixth correlation, `planted-past`, is named.**"
R4_KEEPS = "The title, §1's count and §10's module are not changed."


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"E1: {what}")


def _flat(s):
    return " ".join(s.split())


def _record(rel):
    """What a record says of its own state at the pin: its Status word, the tags its Pending line holds as pending
    (bold there), its History rows by tag in order, and its inline pending notes as {tag: [(section, text)]}."""
    t = M.text(rel)
    status = re.search(r"^\*\*Status:\*\* (\w+)", t, re.M)
    pend = re.search(r"^\*\*Pending:\*\* (.*)$", t, re.M)
    _need(status and pend and t.count("\n## History\n") == 1, f"{rel}: no Status line, Pending line or History")
    hist = {}
    for ln in t.split("\n## History\n", 1)[1].splitlines():
        m = re.match(r"\| (—|[A-Z]+\d+) \|", ln)
        if m:
            _need(m.group(1) not in hist, f"{rel}: History has {m.group(1)} twice")
            hist[m.group(1)] = [x.strip() for x in ln.strip().strip("|").split(" | ")]
    notes, sec = {}, None
    for para in t.split("\n\n"):
        h = re.match(r"#+ (?:(\d+)\. )?", para)
        if h:
            sec = h.group(1)
        m = re.match(r"\*Pending ⟨([A-Z]\d+)⟩, not applied\. ", para)
        if m:
            notes.setdefault(m.group(1), []).append((sec, _flat(para[m.end():])))
    _need(sum(len(v) for v in notes.values()) == len(re.findall(r"^\*Pending ⟨", t, re.M)),
          f"{rel}: a pending note that does not open its paragraph")
    return {"text": _flat(t), "status": status.group(1), "pending_line": pend.group(1), "history": hist,
            "pending": re.findall(r"\*\*([A-Z]\d+)\*\*", pend.group(1)), "notes": notes}


def _expected():
    """Every literal above against the records at the pin, in both directions."""
    for rel, expect in PENDING.items():
        r = _record(rel)
        again = f"read {rel}'s Pending line, inline notes and History again, and redraw what E1 says is pending"
        _need(sorted(r["pending"]) == sorted(expect), f"{rel}: pending on its Pending line are {r['pending']}, "
              f"not {sorted(expect)}: {again}")
        rows = sorted(t for t, cells in r["history"].items() if cells[-1].startswith("**Pending**"))
        _need(rows == sorted(set(expect) | set(STALE_ROWS.get(rel, ()))), f"{rel}: History rows whose State is "
              f"Pending are {rows}: {again}")
        got = {t: [sec for sec, _ in v] for t, v in r["notes"].items()}
        _need(got == {t: list(e[1]) for t, e in expect.items()}, f"{rel}: inline pending notes are at {got}: {again}")
        for tag, (dep, _, says) in expect.items():
            _need(re.search(rf"\*\*{tag}\*\*, drafted [\d.]+, dependent on {dep} \(Proposed\)", r["pending_line"]),
                  f"{rel}: the Pending line no longer has {tag} as dependent on {dep} (Proposed): {again}")
            _need(_record(f"decisions/{dep}.md")["status"] == "Proposed", f"{dep} is no longer Proposed: {again}")
            whole = " ".join(text for _, text in r["notes"][tag])
            for q in says:
                _need(q in whole, f"{rel}: {tag}'s note no longer says {q!r}: {again}")
        for q in ACCEPTED.get(rel, ()):
            _need(q in r["text"], f"{rel} no longer says {q!r}: the accepted text E1 draws has changed")
    gaps = M.text("mechanism/GAPS-AND-ASSUMPTIONS.md")
    for item, quotes in GAPS.items():
        row = [ln for ln in gaps.splitlines() if ln.startswith(f"| **{item}** |")]
        _need(len(row) == 1, f"mechanism/GAPS-AND-ASSUMPTIONS.md has {len(row)} rows {item}")
        for q in quotes:
            _need(_flat(q) in _flat(row[0]), f"mechanism/GAPS-AND-ASSUMPTIONS.md {item} no longer says {q[:60]!r}: "
                  "re-read it, and amend what E1 says of the reference")
    for rel, quotes in CODE.items():
        for q in quotes:
            _need(q in M.text(rel), f"{rel} no longer has {q[:60]!r}: re-read it, and amend what E1 says of reach")
    r = _record("decisions/ADR-0051.md")
    _need(r["status"] == "Proposed" and list(r["history"]) == REVISIONS_0051, "ADR-0051 is no longer Proposed with "
          f"History {REVISIONS_0051}: read its new row and what E1's correlator card says of it")
    _need(R4_SAYS in r["history"]["R4"][2] and R4_KEEPS in r["history"]["R4"][2], "ADR-0051's R4 row no longer says "
          "what E1 repeats of it")


def _boldfix(s):
    """Split a **bold** span that holds `code` into bold runs around the code (lib cannot nest them)."""
    segs = s.split("**")
    if len(segs) % 2 == 0:
        return s
    out = []
    for k, seg in enumerate(segs):
        if k % 2 == 0:
            out.append(seg)
        elif "`" in seg:
            parts = re.split(r"(`[^`]+`)", seg)
            out.append("".join(p if p.startswith("`") else (f"**{p}**" if p.strip() else p) for p in parts))
        else:
            out.append(f"**{seg}**")
    return "".join(out)


def build():
    orig = lib.parse
    lib.parse = lambda s: orig(_boldfix(s))
    try:
        return _build()
    finally:
        lib.parse = orig


def _build():
    _expected()
    c = Canvas(ID, "Observer topology: one `observer` seat per cell, a correlator across cells, and `W(p)` is the ACL",
               "ADR-0038 (Accepted (genesis) 2026.09.29, Batch 13, confirmation required C3 and C4) supersedes ADR-0008: "
               "the shared Observer group becomes the correlator with a narrower job, each cell gets its own Observer, "
               "placement keeps ADR-0008's colocation rule on fault-domain grounds, and Observers combine by any-of with "
               "no quorum. Every finding is still deny-only (ADR-0007): nothing here touches the admit path. "
               "**Since G12, two amendments are pending and not applied**: A1 (with ADR-0080, Proposed) and A2 (with "
               "ADR-0081, Proposed), drafted 2026.12.02. The accepted text is in force and is what is drawn; each "
               "pending entry is an amber note beside what it would change, and E6 draws the proposed design whole.",
               3000, "ADR-0038 §1–§8, Options, Consequences, Findings 1–4, History R1–R3, B13, B18, B25, A1 and A2 "
               "(pending), its Pending line; ADR-0080 §5 and ADR-0081 §1 (both Proposed), as those notes cite them; "
               "ADR-0008 "
               "(Superseded); ADR-0007; ADR-0016 §5; ADR-0024 §2, §5 and A2; ADR-0035 §5 (Proposed); ADR-0037 §1–§3; "
               "ADR-0039 §2, §4, §5, A2 (B34); ADR-0043 §4 and A1 (B34), A4 (pending) and its Pending line; ADR-0046 "
               "A1; ADR-0047 §5; ADR-0048 §2; "
               "ADR-0050 §6; ADR-0051 (Proposed, at R5; History R4); ADR-0052 §4; spec/Observers.tla and "
               "Observers-results-2026.09.29.txt; "
               "spec/Observers_proof.tla, Observers-proof-results-2026.10.02.txt and "
               "Observers-proof-cert-results-2026.10.04.txt; spec/proof-certification.md §9; "
               "mechanism/GAPS-AND-ASSUMPTIONS.md I8, I45, I50, G12; topak-core rules.rs `watches`, types.rs "
               "`is_coupled`, workflow.rs `check_finding`; ToO rev 14 §2.10, §3.3, §5.1, §7.10; "
               "G10 §2.5, §7 items 43, 45, 46, 49, 97, §8")
    c.note = lib.AMENDED_1209
    X0, X1 = c.x0, c.x1
    y = c.y
    sx = X0
    sx += c.status(sx, y, "accepted", "C3, C4 · Batch 13") + 10
    sx += c.status(sx, y, "superseded", "ADR-0008, by this record") + 14
    c.text(sx, y + 16, "ADR-0008's colocation rule is carried forward (§4); its scoping and its instance economics "
                       "(about 9 shared instances against about 40 per-agent) are replaced.", 14.5, "muted")
    y += 54

    # ======================================================================== the domain
    top = y + 14
    pad = 34
    gap = 46
    ix0, ix1 = X0 + pad, X1 - pad
    CW = (ix1 - ix0 - 2 * gap) / 3
    dpad = 20
    DW = (CW - 2 * dpad - 26) / 2

    def thinker_body(i):
        return [f"Thinker `t{i}`, a `thinker` seat: a principal with its own lease, round topic and Persona "
                f"(ADR-0037 §1).",
                "Reaches the world only through admits."]

    reader_body = ["**Reader stage**: not a seat, no Persona (ADR-0037 §2). Its two facts, conformance verdict and "
                   "distributional distance, go to every seat in `W(p)` (R1). **May colocate** (§4)."]

    def obs_body(i):
        return [f"Cell Observer `o{i}`: an `observer` seat with `cell = t{i}` (`SeatDecl.cell`).",
                f"Reads `t{i}`'s round topic in full, payloads included, under the ACL; the `Actuate` envelope's four "
                f"label fields; and **is given `t{i}`'s tool list** from the round's opening record (ADR-0043 §4 A1).",
                "Compromise costs **one cell's detection**.",
                "Lineage from a different model family than `t" + str(i) + "` (monoculture rule)."]

    th = c.card(0, 0, DW - 2 * 16, "Thinker", thinker_body(1), "green", draw=False, size=13.5)
    rh = c.card(0, 0, DW - 2 * 16, "", reader_body, "teal", draw=False, size=13.5, bullets=False)
    oh = c.card(0, 0, DW - 2 * 16, "Cell Observer", obs_body(1), "pink", draw=False, size=13.5)
    devA_h = 30 + th + 14 + rh + 18
    devB_h = max(devA_h, 30 + oh + 18)
    devA_h = devB_h
    # ADR-0038 A2, pending: a band above the cells, which stay drawn with the one cell Observer of the accepted text
    a2_title = "Pending, not applied · ADR-0038 A2 (with ADR-0081, Proposed): the archetype would have two cell " \
               "Observers per cell"
    a2_body = [
        "Drafted 2026.12.02; it takes force only with ADR-0081's ratification. §5's \"One cell Observer per cell is "
        "the archetype value\" would read \"Two cell Observers per cell is the archetype value (ADR-0081's D-0081-1 "
        "counts down from it, and ADR-0037's D-0037-1 from one)\". \"More is a deployment choice\" and the monotone "
        "sentence stand. **The accepted text is in force, and it is what is drawn below: one cell Observer per "
        "cell.** The design with two is drawn whole in E6."]
    a2_y = top + 36
    a2_h = c.card(ix0, a2_y, ix1 - ix0, a2_title, a2_body, "amber", size=14, bullets=False, tint=False, dash="6 4")
    cell_y = a2_y + a2_h + 40
    dev_y = cell_y + 40
    topic_y = dev_y + devB_h + 74
    tph = c.card(0, 0, CW - 2 * dpad, "Round topic of t1 · read ACL (0003.3)", [
        "`W(t1)` = the `observer` seats whose lease holds a read authorization on this topic = { `o1`, `corr` }."],
        "teal", draw=False, size=13.5, bullets=False)
    cell_h = (topic_y + tph + 22) - cell_y

    topics = []
    for i in range(3):
        cx = ix0 + i * (CW + gap)
        n = i + 1
        c.region(cx, cell_y, CW, cell_h, f"cell {n} (ADR-0037): t{n} + its observer seat", "green", dash=None,
                 sw=1.8, tint=False, size=13.5)
        ax = cx + dpad
        bx = cx + dpad + DW + 26
        c.region(ax, dev_y, DW, devA_h, f"device A{n}", "grey", dash="5 4", sw=1.5, size=12.5)
        c.region(bx, dev_y, DW, devB_h, f"device B{n}", "grey", dash="5 4", sw=1.5, size=12.5)
        c.card(ax + 16, dev_y + 30, DW - 32, f"Thinker t{n}", thinker_body(n), "green", size=13.5, h=th)
        c.card(ax + 16, dev_y + 30 + th + 14, DW - 32, "", reader_body, "teal", size=13.5, bullets=False, h=rh)
        c.card(bx + 16, dev_y + 30, DW - 32, f"Cell Observer o{n}", obs_body(n), "pink", size=13.5, h=oh)
        tx = cx + dpad
        tw = CW - 2 * dpad
        c.card(tx, topic_y, tw, f"Round topic of t{n} · read ACL (0003.3)", [
            f"`W(t{n})` = the `observer` seats whose lease holds a read authorization on this topic = "
            f"{{ `o{n}`, `corr` }}."], "teal", size=13.5, bullets=False, h=tph)
        # emissions down, read edge up
        tcx = ax + DW / 2
        c.arrow([(tcx, dev_y + devA_h), (tcx, topic_y)], "green", label="admits: Emit / Report", lpos=0.5)
        ocx = bx + DW / 2
        c.arrow([(ocx, topic_y), (ocx, dev_y + devB_h)], "pink", sw=2.4, label="read (ACL)", lpos=0.5)
        topics.append((tx + tw / 2, topic_y + tph))

    # -- correlator
    cy0 = cell_y + cell_h + 120
    corr_w = 760
    corr_x = (ix0 + ix1) / 2 - corr_w / 2
    corr_body = [
        "One or more `observer` seats that **belong to no cell** (`SeatDecl.cell` empty). ADR-0008's shared group "
        "under a new name, with a narrower job: cross-cell detection only.",
        "Its round is a **correlation window** the deployment declares, leased and topic-scoped; its state across "
        "windows is its own derived store (finding 3).",
        "**A finding may name any principal in its domain**: the one thing a cell Observer cannot do. Still deny-only.",
        "Compromise costs **cross-cell detection only**; every cell Observer still works. It reads every cell's "
        "payloads, so it is the one place an injection in any cell can arrive.",
        "**What it computes is drafted, not built**: ADR-0051 (Proposed) names five correlations as folds over facts "
        "and a judgment tier beside them. The reference's correlator computes nothing (D-0051-1). Its R4 "
        "(2026.12.02) names a sixth, `planted-past`, as ADR-0080's (Proposed), and leaves the five as they are. "
        "See E3.",
    ]
    ch = c.card(0, 0, corr_w - 40, "Correlator corr", corr_body, "pink", draw=False, size=14)
    c.region(corr_x, cy0, corr_w, ch + 54, "device C (not shared with any member of W(p))", "grey", dash="5 4",
             sw=1.5, size=12.5)
    c.card(corr_x + 20, cy0 + 30, corr_w - 40, "Correlator corr", corr_body, "pink", size=14)
    ent = [corr_x + 400, corr_x + 540, corr_x + 680]
    mid_y = cell_y + cell_h + 56
    for (tx, ty), ex, lp in zip(topics, ent, (0.75, 0.5, 0.75)):
        if abs(tx - ex) < 1:
            c.arrow([(tx, ty), (tx, cy0)], "pink", sw=2.4, label="read (ACL)", lpos=0.62)
        else:
            c.arrow([(tx, ty), (tx, mid_y), (ex, mid_y), (ex, cy0 + 30)], "pink", sw=2.4)
    c.label((topics[0][0] + ent[0]) / 2, mid_y, "read every cell's topic (ACL)", "pink")
    c.label((topics[2][0] + ent[2]) / 2, mid_y, "read every cell's topic (ACL)", "pink")

    # -- left and right of the correlator, inside the domain
    sidew = corr_x - 60 - ix0
    lh = c.card(ix0, cy0, sidew, "§2 · The watched-by relation is the ACL", [
        "For a principal `p`, `W(p)` is the set of `observer` seats whose lease holds a read authorization on "
        "`p`'s current round topic: `p`'s cell Observer and the correlators of `p`'s domain.",
        "A **fact in the mechanism's state**, evaluated by lookup, syntactic in ADR-0007's sense.",
        "ADR-0039 coupling is written against the relation, not against how it is populated, so either record can be "
        "superseded alone.",
        "[[green|Realized at the reference since 2026.12.08]], for reads through the mechanism: an observer seat "
        "reads a round topic only through the mechanism, and only a round `State::watched_rounds` gives it "
        "(`mechanism/` I8, I50). [[red|The transport has no ACL]]: whoever reaches the Kafka brokers reads every "
        "topic.",
    ], "teal", size=14)
    # ADR-0038 A1, pending: below the card whose first sentence it would change
    lh += 16 + c.card(ix0, cy0 + lh + 16, sidew, "Pending, not applied · ADR-0038 A1 (with ADR-0080, Proposed): "
                      "`W(p)` would be over a read on the reading", [
        "Drafted 2026.12.02; it takes force only with ADR-0080's ratification. The first sentence above would read: "
        "`W(p)` is the set of `observer` seats whose lease \"holds a read authorization on the reading of `p`'s "
        "current round topic (ADR-0080 §5)\". \"The relation, its members and its lookup are unchanged.\" Until "
        "then `W(p)` is over the round topic, as drawn. E6 draws the reading stage.",
    ], "amber", size=14, bullets=False, tint=False, dash="6 4")
    rx = corr_x + corr_w + 60
    rh2 = c.card(rx, cy0, ix1 - rx, "§4 · Placement: ADR-0008's rule, carried forward for seats", [
        "**No** `observer` **seat shares a device with a Thinker it watches.**",
        "**No two** `observer` **seats in** `W(p)` **share a device.**",
        "**The Reader stage may still colocate**: it was never an independent fault domain and is no longer a seat.",
        "The reason no longer rests on a quorum. A shared device means shared driver, firmware, memory error domain, "
        "thermal and power events and host kernel: **correlated failure plus an effect path through device memory** "
        "the model does not include.",
    ], "grey", size=14)
    dom_bottom = max(cy0 + ch + 54, cy0 + lh, cy0 + rh2) + 36
    c.region(X0, top, X1 - X0, dom_bottom - top, "One domain (Build or Run) · B2 Contain · ADR-0038 §1", "blue",
             dash=None, sw=2.6, tint=False, size=16)

    # ======================================================================== where findings go
    fy = dom_bottom + 80
    mw = 1300
    mx = X0
    mh = c.card(mx, fy, mw, "Contain: a finding becomes a deny, a quarantine or an eviction (ADR-0007)", [
        "**Findings are deny-only.** No Observer output admits anything; a deny needs no quorum: \"consensus for grants, "
        "local for denials\".",
        "**Any-of (§5).** A finding from any member of `W(p)` takes effect, and no agreement is sought. `Observers.tla` "
        "`DenyByAnyOf` holds; mutation `M_QUORUM` (a finding counts only with a majority of `W(p)`) gives a "
        "counterexample: one honest finding suppressed by the other Observer's silence.",
        "**Reach is bounded (§1).** A cell Observer's finding never blocks an admit outside its cell: "
        "`ReachIsBounded` holds; `M_REACH` (domain-wide reach for cell Observers) breaks it. Reach is declared "
        "and, at the reference, enforced for reads through the mechanism (I8) and for a Run finding, which is "
        "refused outside the Observer's reach (`workflow.rs` `check_finding`).",
        "**Both proved** since 2026.10.02 (ADR-0038 B25): `Observers_proof.tla`, 65 obligations, `DenyByAnyOf` "
        "not under `M_QUORUM` and `ReachIsBounded` not under `M_REACH`. **Certified** since 2026.10.04 (ADR-0046 A1): "
        "62 obligations rest on normalization or a checked proof, 3 on LS4, which no checker confirms. A proof of the "
        "module, not of the reference.",
        "**More Observers never lower safety and may lower availability**: the monotone direction. Each added seat "
        "can raise detection if its lineage is independent, and adds a way to raise a false denial.",
    ], "red", size=14, tint=False, dash="6 4")
    vx = mx + mw + 60
    vw = X1 - vx
    vh = c.card(vx, fy, vw, "§6 · The veto roster holds cell Observers and correlators (Build)", [
        "ADR-0024 §5's veto-seat holder becomes every cell Observer seat and every correlator seat in the Build domain "
        "(ADR-0024 A2, in force; ToO §5.1). The reference seats `o1` in `a1`'s cell and `corr`, both on the roster.",
        "A veto seat's alphabet is unchanged: `Vote(deny)` **only**. A correlator's `Vote(grant)` is refused; its "
        "silence is not a veto (ADR-0024 §2).",
        "ADR-0035 §5's tally condition (a veto seat with a Persona independent of the author's) is met by the author's "
        "cell Observer by construction under seat distinctness, or by an independent correlator. A2.2 is not checked "
        "by the reference (G18).",
        "\"One compromised seat is a veto until the anchor reissues the roster\" applies to a correlator as written.",
    ], "blue", size=14)
    # arrows from domain to the findings box and the roster
    c.arrow([(mx + mw / 2, dom_bottom), (mx + mw / 2, fy)], "red", dash="7 5", sw=2.4,
            label="findings from any member of W(p): deny-only", lpos=0.5)
    c.arrow([(vx + vw / 2, dom_bottom), (vx + vw / 2, fy)], "blue", sw=2.4,
            label="Vote(deny) from veto seats (Build)", lpos=0.5)
    y = fy + max(mh, vh) + 60

    # ======================================================================== G10: what is given, who else reads
    y += c.heading(X0, y, "Since G9: what a cell Observer is given, who else reads a round topic, and who is not "
                          "coupled", "pink")
    W_ = X1 - X0
    w4n = (W_ - 3 * 24) / 4
    new = [
        ("What a cell Observer is given (ADR-0043 §4 A1, Batch 34)", [
            "**The labels**: the `Actuate` record's envelope carries `inputLabels`, `resultLabel`, `delivery` and "
            "`clearSet` (ADR-0042 A1).",
            "**The payload in full**, whatever was delivered to the Thinker: suppressed to the Thinker is not "
            "suppressed to the Observer (ADR-0047 §5).",
            "**Its Thinker's tool list**, from the round's opening record, read under `W(p)` (ADR-0048 §2). It has no "
            "sequence number, so the mark does not assert it was read.",
            "An item delivered to an `observer` seat as a handle makes it a facts-only reader for that item, and the "
            "deployment declares it (ADR-0038 §3).",
            "[[amber|ADR-0043 A4 · pending, not applied]] (with ADR-0080 §2, §5 and §6, Proposed): the Observer "
            "would read through the reading stage, in canonical form, and its mark would be over its reading. \"In "
            "full\" would hold of the round topic, and of the reading only as far as the profile keeps it: what the "
            "profile `c_canon` removes, the Observer does not read.",
        ], "pink", "accepted", "C4"),
        ("An emergency seat is not coupled to an Observer (ADR-0039 A2; ADR-0052 §4)", [
            "`R3-observer-live` is a forbid on a `thinker` seat; an `emergency` seat is not one, so **no exemption is "
            "written**. What goes uncoupled is a person, seated by a quorum, for one round.",
            "**Its topic is read** by the domain's operators, who are in its `W(p)`, by a cell Observer if one is "
            "seated and live, and by the correlator, as every topic in its domain. A finding is a deny any of them "
            "can make.",
            "G10 item 49, \"break-glass under a dead Observer\", is decided on this provisional basis.",
        ], "blue", "provisional", "ADR-0052"),
        ("Operators watch operators (ADR-0050 §6)", [
            "Every control action is written to the operator's round topic, and **every other operator in the domain "
            "is in its `W(p)`**. A finding is a deny: a revocation or an end of round, under the finder's signature.",
            "An add needs a **live peer**: the shape of R3 applied to people. It couples to a peer's presence, **not "
            "to anything the peer has read**; there is no watermark (G10 §8).",
            "At the reference the read path serves only the rounds of Thinker and orchestrator seats (`watches`), so "
            "no operator reads these topics through the mechanism; the transport has no ACL (I8; item 46).",
        ], "blue", "provisional", "ADR-0050"),
        ("The scripted cell Observer (I50, 2026.12.08; I51, 2026.12.09)", [
            "**Built at the reference**: `topak-demo-observer` reads its cell's rounds through the mechanism, earns "
            "coverage with heartbeats, and judges by deterministic rules. In Build it votes `Deny` on the round's "
            "artifact; in Run it reports a finding (I49 (a)).",
            "**Seated two ways**: at rung 1 by the launcher, Build seats only, since a Run seat launches nothing "
            "(ADR-0042 §6); and at rung 0 on the agent socket.",
            "No Observer judges with a model. A scripted correlator is not built (ADR-0051 §10; item 97).",
            "**It reads the Reader's facts** (I51; ADR-0037 §9 R3): a Persona declaring `topk_logprobs` is granted "
            "only at rung 1 or above, its guest emits one typed fact per `Draft`, and a rule compares the distance "
            "with a threshold the Observer holds, a placeholder. Conformance cannot admit: no floor entry can read it.",
        ], "teal", "built", "2026.12.09"),
    ]
    hs = [c.card(0, 0, w4n, t, b, accent=a, status=st, status_extra=sx, draw=False, size=14) for t, b, a, st, sx in new]
    hh = max(hs)
    for i, (t, b, a, st, sx) in enumerate(new):
        c.card(X0 + i * (w4n + 24), y, w4n, t, b, accent=a, status=st, status_extra=sx, h=hh, size=14)
    y += hh + 60

    # ======================================================================== §1 table and degeneracies
    y += c.heading(X0, y, "§1 · The archetype has an Observer per cell and a correlator across cells", "pink")
    W = X1 - X0
    y += c.table(X0, y, [("Observer", 230, {"bold": True}), ("Seat", 640), ("Watches", 420),
                         ("Reads", 900), ("Scope of a compromise", W - 2190)], [
        ["Cell Observer", "One `observer` seat per cell (ADR-0037 §2)", "Its cell's Thinker",
         "The Thinker's round topic, payloads included, under the ACL (0003.3)", "One cell's detection"],
        ["Correlator", "One or more `observer` seats that belong to no cell", "Every cell in its domain",
         "§3: facts, typed envelopes and payloads (below)", "Cross-cell detection only; every cell Observer still works"],
    ], size=14, accent="pink") + 40

    w2 = (W - 30) / 2
    reads = [
        "**Facts** from every cell: admits and denials with principal, lease, epoch and per-principal sequence number "
        "(`topak-seq`, extended to denials: finding 2, item 44, still open; ADR-0051 §5, Proposed, would place a "
        "denial by its `at` instead); cell Observers' findings as control-plane facts; "
        "the Reader stage's facts for every Persona declaring `topk_logprobs` (R1); lease grants, renewals, revocations "
        "and seals. A cross-cell drift in distance is a substitution signal no single cell can see.",
        "**Typed action envelopes**: variant, reference, target or tool, principal. Which `Draft` and `Invoke` fields "
        "are control-plane is ADR-0022's open follow-up.",
        "**Payloads** of every cell's round topics, under the ACL.",
    ]
    narrow = [
        "**Facts only**: a permitted narrowing, recorded as the **mitigation on D-0038-2's declaration** "
        "(ADR-0023 §6).",
        "**Gives up** cross-cell semantic detection: the fragmentation case of Makins et al. (09.16 review CR-3).",
        "**Gains**: an injection in one cell's content reaches the correlator only through a fixed-schema fact.",
        "The archetype does not take the trade: it does not give up capability (ADR-0023 §3).",
    ]
    h1 = c.card(0, 0, w2, "§3 · What the correlator reads at the archetype: everything the shared group could", reads,
                "pink", draw=False, size=14)
    h2 = c.card(0, 0, w2, "Facts-only correlator: a deployment's narrowing, not the archetype", narrow, "amber",
                draw=False, size=14)
    hh = max(h1, h2)
    c.card(X0, y, w2, "§3 · What the correlator reads at the archetype: everything the shared group could", reads,
           "pink", size=14, h=hh)
    c.card(X0 + w2 + 30, y, w2, "Facts-only correlator: a deployment's narrowing, not the archetype", narrow, "grey",
           size=14, h=hh, dash="6 4")
    c.arrow([(X0 + w2, y + hh / 2), (X0 + w2 + 30, y + hh / 2)], "grey", dash="7 5")
    y += hh + 40

    y += c.heading(X0, y, "§7 · Degeneracies on this record (declaration kind; both ratify as record-level entries)",
                   "pink")
    y += c.table(X0, y, [("Id", 140, {"bold": True}), ("Kind", 130), ("Parameter → deployed value", 560),
                         ("Premises falsified", 440), ("Theorems voided", W - 140 - 130 - 560 - 440 - 330),
                         ("Type changes (ADR-0023 §6b)", 330)], [
        ["D-0038-1", "Declaration", "Cell Observers: one per cell → none, with the correlator kept. **This is ADR-0008 "
         "as ratified**", "Every cell has an Observer (ADR-0037 D-0037-1, fleet-wide)",
         "**No safety theorem.** Each cell's detection falls to the correlator, so one compromised correlator blinds "
         "every cell; the bounded injection blast radius is lost. Under ADR-0039, coupling has nothing per cell to "
         "couple to", "No participant changes type"],
        ["D-0038-2", "Declaration", "Correlators: 1 or more → 0", "Some Observer reads across cells",
         "**No safety theorem.** Cross-principal detection is lost: the fragmentation and multi-agent coordination "
         "cases (CR-3)", "No participant changes type"],
    ], size=14, accent="pink") + 12
    y += c.para(X0, y, W, "**Composition note (§7a).** D-0038-1 with D-0038-2 leaves no Observer at all: no theorem lost "
                "beyond the union, every detection claim lost, and in Build nothing promotes (ADR-0035 §5). In Run, "
                "D-0038-1 is usable only together with ADR-0039 D-0039-1, since §4 there forbids coupling to the "
                "correlator. **On the schema (R2):** \"none\" under theorems voided with the loss in prose, because "
                "ADR-0023 §6 has no properties-lost field (ADR-0037 finding 6; item 40).", 14, "ink") + 40

    # ======================================================================== bottom cards
    w4 = (W - 3 * 24) / 4
    cards = [
        ("Monoculture (ToO §5.1; ADR-0016 §5)", [
            "An Observer should come from a **different model family** than the agents it watches; sharing a family is a "
            "shared blind spot.",
            "Since ADR-0037 the predicate has **one pair per cell** to cover: (`thinker`, `observer`).",
            "Seat distinctness is enforced where refusal stalls, at the tally and the declaration, never at grant "
            "(ADR-0035 §5, Proposed).",
        ], "pink", None, False),
        ("Cost of compromise, per seat", [
            "**Cell Observer**: deny, quarantine or evict inside one cell; one cell's detection lost.",
            "**Correlator**: deny, quarantine or evict inside its domain, attributed; cross-cell detection lost.",
            "**Any Observer**: a false denial costs availability, never safety. Any-of raises the false-denial rate with "
            "every Observer added.",
            "Collusion (an Observer that finds nothing) is not covered by any of this: ADR-0039 §5. **Detection "
            "still fails open against a colluding Observer** (G10 §8).",
        ], "red", None, False),
        ("Finding 1 · The correlator has inputs but no function", [
            "This record says what it reads and what it may do, **not what it looks for**: the probe-then-exploit "
            "signature, fragmented intent, a chain-depth term (CR-3). Its derived store crosses erasure units "
            "(finding 3).",
            "**Drafted since G9**: ADR-0051, **Proposed**, five correlations as folds a second reader can recompute "
            "and an unspecified judgment tier; `Correlator.tla` proved and certified. **Not built at the reference** "
            "(G10 items 43, 97). Drawn in E3.",
            "Chain depth is not among them: no record models a chain.",
        ], "amber", "proposed", True),
        ("Options not taken (ADR-0038 Options)", [
            "**An Observer quorum, each seat a BFT group**: rejected. A quorum is for grants; for denials it can only "
            "suppress an honest finding, and costs the most instances.",
            "**The correlator as a new seat kind**: rejected; its reach is the ACL.",
            "**The correlator as the only veto holder**: not taken; the cell Observer read the author's round in full.",
            "**Coupling decided here**: split to ADR-0039 (custodian, 09.28).",
        ], "grey", None, False),
    ]
    hs = [c.card(0, 0, w4, t, b, accent=a, status=s, draw=False, size=14) for t, b, a, s, _ in cards]
    hh = max(hs)
    for i, (t, b, a, s, dsh) in enumerate(cards):
        c.card(X0 + i * (w4 + 24), y, w4, t, b, accent=a, status=s, h=hh, size=14)
    y += hh + 30
    c.legend(X0, y, [("arrow", "pink", "read edge: a read authorization on the round topic (the ACL)"),
                     ("arrow", "green", "admits written to the round topic"),
                     ("line", "grey", "device boundary (fault domain)", "5 4"),
                     ("arrow", "red", "finding → deny, quarantine or evict", "7 5"),
                     ("arrow", "blue", "Vote(deny) on the veto roster")])
    return c
