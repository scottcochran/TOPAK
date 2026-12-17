"""B7 — From genesis to bootstrap: the state of record at G13 (ADR-0029 with A1 to A5).

Amended 2026.11.17 against G12 and Batch 40 (the footer then; lib.AMENDED_G12).

Amended 2026.12.02, after G12 and before the next cut, because ADR-0029 gained a pending amendment the diagram did
not show: A5, dependent on ADR-0078 (Proposed), which would add a line for the findings ledger to §7's genesis debt
ledger. One card is added under the debt ledger, where the diagram draws what §7 asks of a checkpoint, saying that A5
is pending and not applied. ADR-0029's Pending line names nothing else the diagram lacks. Nothing else is changed,
but that the two bare "ToO §9" are written "ToO rev 16 §9", which is what they opened under the footer of
2026.11.17. What the card says is compared with ADR-0029 at the pin when the diagram is built (`_check`).

Amended 2026.12.14, with the family's pin, for Batch 42, which ratified ADR-0078 and, with it, ADR-0029 A5: the card
under the debt ledger now says that A5 is ratified and applied, that §7's list has four lines, and that no criterion
attaches by the custodian's decision. No checkpoint has been cut since, so the ledger drawn above, G12's, is
unchanged. ADR-0029's Pending line names no pending amendment. The footer carries lib.AMENDED_1214B. Nothing else is
changed.

Amended 2026.12.16 against G13 (lib.AMENDED_G13), the first cut whose debt ledger carries A5's line. The title, the
counts, the pending amendments, the A2.5 line, the modules' state and the debts are G13's; the batch table holds
Batches 40 to 43 in place of 38 to 40; the rows Batches 41 and 42 moved are the ones highlighted; and the card on A5
becomes the line itself, with its values. _check_state() compares the counts, the confirmation-required set, the
pending amendments by what they wait on, the findings ledger at the cut (G13_CUT) and the bootstrap modules present
with the files."""
import collections
import csv
import hashlib
import io
import re

import lib
import modules as M
from lib import Canvas, text_width

ID, SLUG = "B7", "genesis-to-bootstrap"
RECORDS = ('ADR-0029',)   # the records this diagram draws in full: a name of one opens it

# The 29 confirmation-required records at G13, as at G11 and G12: G9's 22, G10's ADR-0005, 0047, 0048, 0049 and the two
# provisional records, and G11's ADR-0053 (G10 §1.1, §4; G11 §1.1, §4, §6; G12 §4; G13 §1.1, §4, §6; ToO rev 17 §9;
# each record's Status line and note). No record joined the set at G12 or G13; MOVED names the rows Batches 41 and 42
# changed.
MOVED = ("ADR-0029", "ADR-0037")
PROV = ("ADR-0050", "ADR-0052")
CONF = [
    ("ADR-0003", "Topic per principal per round, sealed on emit, as the unit of erasure", "C1 · **A2 only**",
     "09.11; A2 Batch 5 (09.25)", "A2 adds the `after` companion topic to the unit of erasure: a claim over the "
     "erasure path"),
    ("ADR-0005", "Kafka is neither the ordering authority nor the system of record", "C4", "10.04 · B27",
     "Discharges the debt ADR-0033 §2's K row carried since Batch 7, and ADR-0015's open item 1 as it bore on "
     "ordering. **New at G10**"),
    ("ADR-0006", "Erasure is a privileged, modeled, consensus-ordered event", "C1, C4 via 0013", "09.12",
     "Marked retroactively under C1 (ADR-0029 §4 minimum set); its debt resolved by ADR-0013"),
    ("ADR-0009", "Break-glass is a modeled, quorum-witnessed path, not a prohibition", "C1, C4 via 0013",
     "09.12; A1 B34", "As ADR-0006: a privileged path. **A1** (provisional with ADR-0052): the path stays and is a "
     "seating, no longer a floor exception"),
    ("ADR-0013", "Exception mechanism for privileged paths through the floor", "C1, C4", "09.23 · B4; A1 B34",
     "Resolves the debts of 0006 and 0009; NC-1, NC-2 proved. **A1** (provisional): a grant ends with its round; the "
     "exception count is 1; NC restated in `NonComposition_A1`"),
    ("ADR-0015", "Effects are boundary crossings; every crossing is authorized, ordered, and auditable", "C2",
     "09.23 · B3", "Both sets claimed exhaustive; the effect set's exhaustiveness unenforced while the sandbox gap "
     "stands"),
    ("ADR-0021", "Build emits to the effect stream; Build has an Observer", "C4", "09.30 · B18",
     "ADR-0039 §3, accepted, couples Build's promotion to the seal this record defines"),
    ("ADR-0023", "Degeneracy as the deployment-variation relation; archetype as its unique maximum", "C3",
     "09.23 · B3; A1 B29", "§5 reverses in effect ADR-0008's Observer scoping and ADR-0017's ordering-primacy "
     "clause. A1: the declared rung is per seat (§6c)"),
    ("ADR-0028", "The forensic floor: authority facts survive erasure and break-glass", "C1", "09.23 · B4",
     "Proof obligation over privileged paths; four open obligations carried into confirmation"),
    ("ADR-0029", "The design process is genesis; unilateral ratification; bootstrap on a drafted TLA+ spec",
     "C3 · **A2 and A4 only**", "09.15; A2 09.25; A3, A4 B34; A5 B42", "A2 reverses two clauses (the full-corpus "
     "review); **A4** adds a way to ratify the phase did not have: provisional, and floor fitness at bootstrap. "
     "**A5 (B42, no criterion)**: §7's ledger gains the line for the findings ledger, below"),
    ("ADR-0030", "Bundles cannot add authority by construction; the floor runs on a verified evaluator", "C1",
     "09.25 · B6; A1 B24; A2, A3 B34", "Floor exceptions and forensic classes in the floor language; A1 the checker; "
     "**A2** label attributes in S and the allowlist's load checks; **A3** the floor genesis-provisional"),
    ("ADR-0031", "The lease is the composite credential, and its grant is the instant", "C1; C2 for A1 only",
     "09.25 · B5; A1 B10; A3 B34", "§5 lapses break-glass approvals on a targeted revocation; A1 confinement "
     "across renewal. **A3** (C1, C3; provisional): who grants and who denies"),
    ("ADR-0034", "Confinement is attested at lease grant; the archetype rung is a confidential VM", "C2, C4",
     "09.28 · B10; A3 B29; A2 B30", "A confinement claim; resolves ADR-0031's attestation-rung debt. **A2, the Run "
     "profile** (with ADR-0042 §6) and **A3**, four choices of the reference, now ratified (G10 §4)"),
    ("ADR-0037", "The LTRO decomposes into principals: seats and stages", "C3, C4", "09.29 · B12; A2–A4 B34; A7 B41",
     "§3 reverses in effect ADR-0018's Reader scope correction. A2–A4: the Listener labels and delivers the list; the "
     "kinds `emergency` and `operator`. **A7 (B41, no criterion)**: §9's Reader-facts step is met; retention remains"),
    ("ADR-0038", "Observers are per cell, the shared group becomes the correlator", "C3, C4", "09.29 · B13",
     "Supersedes ADR-0008; discharges ADR-0023's carried scope for that supersession"),
    ("ADR-0039", "Observer liveness is progress, not presence", "C4", "09.29 · B14; A2 B34",
     "Resolves ADR-0024's open obligation on veto-seat outage. A2 (provisional): an emergency seat is not coupled"),
    ("ADR-0040", "Run has its own alphabet: `Consult`, `Actuate`, `Report`", "C3, C4", "09.30 · B20; A1 B34",
     "Reverses in effect ADR-0022 §5's sentence that `Read` and `Emit` are common. A1: the root declares a label; the "
     "entry's form"),
    ("ADR-0041", "Policy obligations for Run: one envelope per variant, coupling on effects only", "C1, C4",
     "09.30 · B20; A1–A3 B34", "A1 `R5`–`R7`; **A2 X1 retired**; **A3** `C1`–`C9`; A2 and A3 provisional"),
    ("ADR-0042", "Mechanism obligations for Run (**whole**, §6 since B30)", "C4; C2 for §6",
     "09.30 · B20; §6 B30; A1, A2 B34", "Resolves ADR-0039 finding 3 in part; **§6, Run's confinement claim, ratified "
     "with the Run profile, carries C2**. A2: `seatKind`"),
    ("ADR-0043", "Cell obligations for Run", "C4", "09.30 · B20; A1, A2 B34",
     "Resolves the provisional Run column of ADR-0037 §4. A1, A2: four items and handles; what carries the task"),
    ("ADR-0044", "A bundle is trusted by its signature, not its file name", "C1", "09.30 · B17",
     "§3 is a check on the privileged path. **Drafted by the assistant**"),
    ("ADR-0045", "The trusted base is declared row by row", "C2, C4", "10.01 · B22; A1, A2 B34; A3, E1 B37; A4 B39",
     "Annex A claims to enumerate what the theorems assume; **thirty-seven rows**, five added at B34, T-0045-37 at "
     "B36; **A3, E1 (B37, C2 on A3)**: T-0045-31's residual names two known unsound cases. **A4 (B39)**: both cases "
     "reported upstream, tlapm #309 and #310. Three entries are pending: A5 with ADR-0057 and A6 with ADR-0080 (both "
     "Proposed), and A7 with ADR-0046 A4"),
    ("ADR-0046", "The formal layer's method is declared: TLC checks, TLAPS proves, the prover is a trusted-base row",
     "C2, C4 · **C4 on A3**", "10.02 · B25; E1 B26; E2, A1 B28; A2, E3, E4 B37; A3 B39", "§4 claims every invariant is "
     "proved (exhaustiveness). A1: the certified configuration, twenty-one of twenty-four modules then, thirty-six of "
     "thirty-nine at G13. **A2 (B37, C2)**: two known unsound cases in the prover's translation, and that no cited "
     "result rests on either. **A3 (B39, C4)**: the upstream report is made, 2026.10.18. **A4, a third case, is pending "
     "and deferred to an expert review**: upstream #304 and #309 are closed and #310 is open, read 2026.12.16, and **the "
     "pin has all three** (G13 §2.6, item 127)"),
    ("ADR-0047", "The Listener labels what it delivers: a label on every item, a handle for what is suppressed",
     "C4 · C2 for §3", "10.05 · B34", "Decides the sentence ADR-0037 §2 left open; CR-6, CR-32 in part. §3: a "
     "suppressed item's bytes do not enter the guest. **New at G10**"),
    ("ADR-0048", "A Thinker learns its tools from the mechanism", "C4, C3", "10.05 · B34",
     "Run's ingress a closed list of four where two ratified sentences said three; the list the only description "
     "with standing. **New at G10**"),
    ("ADR-0049", "The allowlist entry has one schema", "C4 · C2 for §5", "10.05 · B34",
     "Discharges ADR-0040's obligation on the entry's schema; §5: the entry is the one statement of a tool's "
     "channel. **New at G10**"),
    ("ADR-0050", "An operator is a principal: seated by promotion, renewing under a lease, denying without one",
     "C1, C3, C4 · [[blue|provisional]]", "10.05 · B34", "Who may put a lease on the log. **And that the record is in "
     "force without its central behaviour built**: a first lease from a quorum (G10 §4)"),
    ("ADR-0052", "Break-glass is an emergency seating; the floor's exception for it is retired",
     "C1, C3, C4 · [[blue|provisional]]", "10.05 · B34", "The replacement of a privileged path, and the retirement "
     "of a floor exception. Rests on ADR-0050; a seating prepared by promotion is not built"),
    ("ADR-0053", "A second deductive method: Lean re-encodings, code transcriptions, the floor in Cedar's model; the "
     "Lean kernel a trusted-base row", "C4 · **for `refines(Seats)` only**", "10.06 · B36; E1 B37",
     "`refines(Seats)` gives the two `Seats` theorems a route around T-0045-28, ADR-0033's ratified debt; no "
     "ADR-0033 addendum cites it as a stage. **New at G11**; A1 is pending, with ADR-0057 (Proposed)"),
]

# ------------------------------------------------------------------------------------------------------------------
# What the diagram expects ADR-0029 to say of A5 (since 2026.12.02; as ratified, since 2026.12.14), compared both ways
# in _check().
PENDING_0029 = ()                                           # the Pending line's pending amendments, all of them
RATIFIED_0029 = ("A1", "A2", "A3", "A4", "A5")              # the amendments in force; A5 since Batch 42
A5_PENDING_LINE = "§7's debt ledger gains a line for the findings ledger"
QUOTES_0029 = (                                             # drawn in quotation marks; ADR-0029 §7, its note, row A5
    "The debt is visible, not bounded.",
    "the digest of the findings ledger at the cut (ADR-0078 §1), the number of its rows that are carried, and the "
    "number that have no disposition",
    "No other line of §7 changes, and no words of A2 change.",
    "The custodian decided at ratification that no criterion attaches",
    "carried as named debt into the genesis debt ledger",
    "which is the custodian's to read at ratification",
)
LEDGER_LINES_0029 = ("the confirmation-required count;", "the records in that set;",
                     "whether the bootstrap specification exists.",
                     "⟨A5⟩ ⟨B42⟩ the digest of the findings ledger at the cut (ADR-0078 §1), the number of its rows "
                     "that are carried,")   # §7's list as in force; the fourth item runs on to a second line

# The state at G13, compared with the files in _check_state(). Pending amendments by what they wait on (G13 §1.1).
G13 = "checkpoints/topak-genesis-checkpoint-G13-2026.12.16.md"
G13_CUT = "618ef9caffdc8a7b66c3f18460d6e644bc90646e"       # the commit that cut G13: the findings ledger is read there
N_RECORDS, N_ACCEPTED, N_PROPOSED = 85, 49, 34
PENDING = {"ADR-0054": 12, "ADR-0057": 3, "ADR-0080": 5, "ADR-0081": 6, "ADR-0046 A4": 1, None: 1}
PENDING_IN_LEDGER, PENDING_IN_BOOTSTRAP = 21, 2            # by the record each lands in
BOOTSTRAP_SET = ("ADR-0024", "ADR-0025", "ADR-0026", "ADR-0027")
LEDGER = {"rows": 1047, "applied": 87, "declined": 25, "carried": 168, "": 767}   # a row with a same_as counted as the
#                                                                    row it names is (ADR-0078 §8)
LEDGER_SHA = "7182490031c86440070dfd18eebc68bca3516c421b44d54886054ed301c1e985"
MODULES_PRESENT = {"Genesis": False, "Anchor": True, "RulesFloor": False, "Promotion": False, "BreakGlass": True}
OBLIGATIONS = {"Anchor-proof-results-2026.10.02.txt": 40, "BreakGlass-proof-results-2026.10.02.txt": 37,
               "BreakGlass_A1-proof-results-2026.10.05.txt": 45}
N_PROOFS = 39                                              # proof modules at G13 (§2.9)
QUOTES_G13 = (                                             # what the diagram restates or quotes from the checkpoint
    "85 record files, numbered to 0086; nine added since G12.",
    "Twenty-eight amendments are pending, up from sixteen.",
    "Confirmation-required count: 29 records, as at G12",
    "No criterion was attached in Batches 40 to 43, the custodian's decision each time.",
    "Bootstrap specification: partial, as at G12.",
    "None. No confirmation pass has been run and no review attestation exists. The nine disposition passes under",
    "nor do two readings by a model of another lineage (2026.12.01), which were not checked against their sources",
    "seven Proposed records, thirteen pending amendments, five proof modules, a ledger of the drafter's findings "
    "against the drafter's work and a scripted Observer are one hand's",
    "Three findings in four have no decision.",
    "No rule of the archetype changed.",
    "There are 39 proof modules, 18,015 obligations, every one proved, 36 certified",
)


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


def _check():
    """ADR-0029 at the pin: its Pending line, §7 as in force, the note under it and the History row for A5."""
    rel = "decisions/ADR-0029.md"
    t = M.text(rel)
    pend = re.search(r"^\*\*Pending:\*\* (.*)$", t, re.M)
    _need(pend, f"{rel}: no Pending line")
    got = tuple(re.findall(r"\*\*(A\d+)\*\*, drafted (\d{4}\.\d\d\.\d\d), dependent on (ADR-\d{4}) \(Proposed\)",
                           pend.group(1)))
    _need(got == PENDING_0029, f"{rel}: the Pending line's pending amendments are {got}; re-read it")
    _need(f"A5, drafted 2026.11.28, with ADR-0078: {A5_PENDING_LINE}, ratified 2026.12.14 (Batch 42) and applied "
          "inline ⟨B42⟩." in pend.group(1),
          f"{rel}: the Pending line no longer says that A5 is ratified and applied, in the recorded words")
    rows = dict(re.findall(r"^\| (A\d+) \| Amendment[^|]*\| .*? \| ([^|]*) \|$", t, re.M))
    _need(tuple(sorted(rows)) == tuple(sorted(RATIFIED_0029)),
          f"{rel}: History has amendments {sorted(rows)}")
    _need(rows["A5"].startswith("**Applied** ⟨B42⟩ — ratified 2026.12.14 (Batch 42) with ADR-0078"),
          f"{rel}: History row A5 is not Applied in Batch 42")
    for a in RATIFIED_0029:
        _need(not rows[a].startswith("**Pending**"), f"{rel}: History row {a} is Pending")
    sec = re.search(r"^### 7\. No forcing function\n(.*?)^### ", t, re.S | re.M)
    _need(sec, f"{rel}: §7 not found")
    force, note = sec.group(1).split("*⟨A5⟩ ⟨B42⟩ Ratified 2026.12.14 (Batch 42)")
    _need(tuple(ln.strip()[2:] for ln in force.split("\n") if ln.startswith("  - ")) == LEDGER_LINES_0029,
          f"{rel}: §7's ledger lines as in force are not the three recorded")
    flat = re.sub(r"\s+", " ", t.replace("**", ""))
    for q in QUOTES_0029:
        _need(q in flat, f"{rel} no longer says {q!r}")
    _need(re.search(r"^\*\*Status:\*\* Accepted \(genesis\) · 2026\.12\.14 ⟨B42⟩$", M.text("decisions/ADR-0078.md"),
                    re.M), "ADR-0078: its Status line is not Accepted (genesis) · 2026.12.14 ⟨B42⟩")


def _check_state():
    """The counts, the marked set, the pending amendments, the findings ledger at the cut and the bootstrap modules."""
    recs = {n[:-3]: M.text(f"decisions/{n}") for n in lib.list_at(M.ROOT, lib.PIN_LINKS, "decisions")
            if re.fullmatch(r"ADR-\d{4}\.md", n)}
    status = {k: re.search(r"^\*\*Status:\*\* (.*)$", t, re.M).group(1) for k, t in recs.items()}
    kinds = collections.Counter(re.match(r"[A-Z][a-z]+", s).group(0) for s in status.values())
    want = {"Accepted": N_ACCEPTED, "Proposed": N_PROPOSED, "Superseded": 1, "Tombstone": 1}
    _need(len(recs) == N_RECORDS and kinds == want, f"decisions/ holds {len(recs)} records, {dict(kinds)}")
    marked = {k for k, s in status.items() if "confirmation required" in s} | {"ADR-0029"}   # its Status note's
    _need(re.search(r"^\*\*Status note:\*\* Confirmation required: \*\*for A2 only \(C3\)\*\*", recs["ADR-0029"], re.M),
          "ADR-0029: the Status note no longer carries the marker")
    _need(marked == {row[0] for row in CONF}, f"the marked records differ from CONF: {marked ^ {r[0] for r in CONF}}")
    _need({k for k, s in status.items() if "· provisional" in s} == set(PROV), "the provisional records moved")
    waits, where = collections.Counter(), collections.Counter()
    for k, t in recs.items():
        m = re.search(r"^\*\*Pending:\*\*(.*?)(?=^\*\*[A-Z][^*]*:\*\*|^---)", t, re.M | re.S)
        for tail in re.findall(r"\*\*A\d+\*\*, drafted ([^*]*)", m.group(1)) if m else ():
            on = re.search(r"^[^:]*?dependent on (ADR-0046 A4|ADR-\d{4})", tail)
            waits[on.group(1) if on else None] += 1
            where["ledger" if k in marked else "bootstrap" if k in BOOTSTRAP_SET else "other"] += 1
    _need(waits == PENDING, f"the pending amendments wait on {dict(waits)}")
    _need((where["ledger"], where["bootstrap"]) == (PENDING_IN_LEDGER, PENDING_IN_BOOTSTRAP),
          f"the pending amendments land in {dict(where)}")
    raw = lib.read_at(M.ROOT, G13_CUT, "findings/ledger.tsv")
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8")), delimiter="\t", quoting=csv.QUOTE_NONE))
    by = {x["id"]: x["disposition"] for x in rows}
    got = collections.Counter(by[x["same_as"]] if x["same_as"] else x["disposition"] for x in rows)
    got["rows"] = len(rows)
    _need(got == LEDGER, f"findings/ledger.tsv at G13's cut counts {dict(got)}")
    _need(hashlib.sha256(raw).hexdigest() == LEDGER_SHA, "findings/ledger.tsv at G13's cut has another digest")
    cp = M.text(G13)
    for cell in (f"`{LEDGER_SHA}`", f"| **{LEDGER['carried']}** |", f"| **{LEDGER['']}**, of 1,047 |"):
        _need(cell in cp, f"{G13}: §4 does not carry {cell}")
    flat = re.sub(r"\s+", " ", cp.replace("**", "").replace("|", " "))
    for q in QUOTES_G13:
        _need(q in flat, f"{G13} no longer says {q!r}")
    spec = lib.list_at(M.ROOT, lib.PIN_LINKS, "spec")
    _need({m: f"{m}.tla" in spec for m in MODULES_PRESENT} == MODULES_PRESENT, "the bootstrap modules present moved")
    _need(sum(n.endswith("_proof.tla") for n in spec) == N_PROOFS, "spec/ does not hold the recorded proof modules")
    for f, n in OBLIGATIONS.items():
        _need(M.proof_results(f"spec/{f}")["obligations"] == n, f"spec/{f}: not {n} obligations")
    _need("bgScope" in M.text("spec/RulesFloorBase.tla"), "RulesFloorBase.tla no longer carries bgScope")


def build():
    _check()
    _check_state()
    c = Canvas(ID, "From genesis to bootstrap: where the corpus stands at G13",
               "The design process is genesis, not a degeneracy (ADR-0029): one custodian ratifies, the risky part is "
               "tracked as debt, and the anchor may bootstrap once a drafted TLA+ specification exists and the whole "
               "corpus has been independently reviewed. Since Batch 34 a record may be ratified **provisional**, and "
               "the ceremony gains two steps: seating the first operators, and floor fitness. This is the G13 state "
               "(2026.12.16), after Batches 40 to 43; `diagrams/g1-to-bootstrap-2026.09.18.svg` shows the earlier G1 "
               "state.",
               3200, "ADR-0029 §1–§7, A1, A2 (A2.1–A2.5), A3, A4, A5, B25, B34, B42, Pending line, Options, "
               "Consequences; ADR-0018 B12; ADR-0024 §6, A3, E1, B38; ADR-0025 Annex A-0025, A3; ADR-0026 §2 R2, R5, §6 "
               "finding 5, §7 finding 3, W1, A2; ADR-0027 §2, §4; ADR-0030 A3; ADR-0033 §7 finding 9, A19, A20, B40, A21, "
               "A22, B41, A23, B43; ADR-0037 A7, B41; ADR-0050 §1, §2, §6, §10; ADR-0052 §9; ADR-0035 Status note; "
               "ADR-0045 Annex A, Annex B T-0045-31, A4, B39, A7 (pending); ADR-0046 §4, A1, A2, A3, B39, A4 (pending); "
               "ADR-0053 B36, A1 (pending); ADR-0078 Status note, §7, §8, B42; ADR-0079 Status note, B42; every record's "
               "Status line and Pending line; G10 §1.2, §4, §6; G11 §1.1, §4, §6; G12 §4, §6; G13 header, §1, §1.1, "
               "§1.2, §2.1, §2.6, §2.9, §4, §6, §7 items 66, 85, 87, 90, 127, 128, 130, §8; ToO rev 17 §0, §7.1, "
               "§7.10, §9, §9.1; checkpoints/README.md (the A2.5 line); findings/ledger.tsv at G13's cut (`618ef9c`), "
               "FL-0759; glossary (Bootstrap reviewer, Headcount); spec/README.md; spec/bootstrap-results-2026.09.23.txt; "
               "spec/Anchor-proof-results-2026.10.02.txt, spec/BreakGlass-proof-results-2026.10.02.txt, spec/Anchor- and "
               "BreakGlass-proof-cert-results-2026.10.04.txt, spec/BreakGlass_A1-results-2026.10.05.txt, "
               "spec/BreakGlass_A1-proof-results-2026.10.05.txt; spec/RulesFloorBase.tla. Where each pending amendment "
               "lands is the diagram's count")
    c.note = lib.AMENDED_G13
    X0, X1 = c.x0, c.x1
    W = X1 - X0
    y = c.y + 20

    # ------------------------------------------------------------------ row 1: the four phases
    pw = (W - 3 * 140) / 4
    phases = [
        ("Genesis · now", "brown", [
            "Custody declared: **Scott, sole custodian, (1, 0)** (§1). Genesis custody, not a degeneracy: no archetype "
            "custody exists before the anchor does.",
            "**Unilateral ratification** of any record with decision text (§2); a record without it cannot be "
            "ratified. Ratification is available, not required.",
            "**Since A4, provisional**: ratified without meeting its own condition, in force and subject to redesign, "
            "its exit stated (§3).",
            "Everything ratified is **trusted by declaration** and joins the genesis TCB. No forcing function (§7): "
            "every checkpoint carries a debt ledger.",
        ]),
        ("Bootstrap trigger · not met", "red", [
            "**(a)** a drafted TLA+ bootstrap specification: five modules, five invariants, a mutation each that must "
            "fail (§5). **Two of five drafted, checked, proved and certified**, and proved in Lean too (ADR-0053); "
            "`BreakGlass_A1` succeeds the second where it models X1.",
            "**(b)** an **independent review of the entire corpus** at one named manifest digest, by at least one "
            "reviewer who is not the author, every finding dispositioned (A2.1). **Not met: no reviewer is engaged "
            "and no pass has been run** (G13 §4).",
            "**Permission, not obligation**: bootstrap happens when the custodian declares it **and** the trigger is "
            "met (§7).",
        ]),
        ("Ceremony · epoch 0", "blue", [
            "Seat the key-holders under a declared custody record, **and the first operators by issuance**, at least "
            "three in each domain at the archetype (A3, [[blue|provisional]]).",
            "**Floor fitness** (A4, step 6): the bootstrap reviewer establishes that the policy floor is fit, in the "
            "attestation, and with that the floor is ratified.",
            "Assemble the **genesis bundle**; **every key-holder signs its digest: issuance epoch 0** (ADR-0027 §4).",
            "The genesis bundle is **the only artifact never promoted**; the genesis rules are checked by "
            "`GenesisSatisfiesFloor`, not a promotion (ADR-0027 §2).",
        ]),
        ("After bootstrap · confirmation", "green", [
            "Each confirmation-required record passes a **confirmation promotion** under ADR-0024 with author recusal, "
            "in dependency order (§6).",
            "**Confirmed**: becomes Accepted; the marker is removed. **Rejected**: a superseding record is required.",
            "A provisional record also stops being provisional only when its debt is built and seen and a reader has "
            "reviewed it; the custodian records it (§3, A4).",
            "The bootstrap set (0024–0027) can never carry the marker: confirmation runs under it (§4).",
        ]),
    ]
    ph = max(c.card(0, 0, pw, t, b, draw=False, size=14.5) for t, _, b in phases)
    for i, (t, acc, b) in enumerate(phases):
        px = X0 + i * (pw + 140)
        c.card(px, y, pw, t, b, accent=acc, h=ph, size=14.5, tint=(i != 1), dash="6 4" if i == 1 else None)
        if i < 3:
            lab = ["(a) and (b) met", "custodian declares", "epoch 0 issued"][i]
            c.arrow([(px + pw, y + ph / 2), (px + pw + 140, y + ph / 2)], ["red", "blue", "green"][i], sw=2.6)
            c.label(px + pw + 70, y + ph / 2 - 34, lab, ["red", "blue", "green"][i], 12.5, 110)
    y += ph + 70

    # ------------------------------------------------------------------ row 2: counts, criteria, status classes
    c.heading(X0, y, "Where ratification stands (G13 §1.1, §4; ToO rev 17 §9)", "ink", 21)
    y += 46
    tiles = [("49", "Accepted (genesis)", "20 unmarked, with **0078 and 0079 new** (Batch 42), + 27 confirmation-required + "
              "2 provisional. **Ratified in part**: ADR-0022 only (§6 Proposed)", "blue"),
             ("29", "Confirmation required", "**As at G11 and G12**: 27, and the two provisional records. No criterion "
              "was attached in Batches 40 to 43, the custodian's decision each time", "red"),
             ("2", "Provisional", "ADR-0050 and ADR-0052, Batch 34: in force, **subject to redesign**, "
              "confirmation-required (ADR-0029 A4)", "blue"),
             ("34", "Proposed", "**Up from 27**: 0035, 0036, 0051; 0054 to 0077; and **0080 to 0086**, seven drafted "
              "since G12. ADR-0022 §6 is Proposed with them", "amber"),
             ("1", "Superseded", "ADR-0008, by ADR-0038 (2026.09.29)", "grey"),
             ("1 + 1", "Tombstone · reserved", "ADR-0011 tombstone; ADR-0014 reserved, no file", "grey")]
    tw = (W - 5 * 24) / 6
    th_ = 150
    for i, (n, lab, note, acc) in enumerate(tiles):
        tx = X0 + i * (tw + 24)
        c.rect(tx, y, tw, th_, acc, tint=True, rx=10, sw=2, dash="4 3" if lab == "Provisional" else None)
        c.text(tx + 20, y + 62, n, 52, acc, bold=True)
        nw = text_width(n, 52, True)
        c.text(tx + 20 + nw + 16, y + 56, lab, 18, acc, bold=True)
        c.para(tx + 20, y + 78, tw - 40, note, 13.5, "ink")
    c.para(X0, y + th_ + 14, W, "85 record files, numbered to 0086; nine added since G12 (0078 to 0086), two of them "
           "ratified; 0014 is the only reserved number. 20 + 27 + 2 accepted, 34 Proposed, 1 superseded and 1 tombstone "
           "make the 85 files. **Twenty-eight amendments are pending**, up from sixteen at G12. Twenty-six wait on a "
           "Proposed record: twelve on ADR-0054 (ADR-0033 A16 on ADR-0055 too), three on ADR-0057, five on ADR-0080 and "
           "six on ADR-0081. **The other two wait on an expert review**: ADR-0046 A4 and ADR-0045 A7, the prover's third "
           "known unsound case, put to the custodian with Batch 43 and deferred (G13 §1, item 127). Nothing has been "
           "withdrawn since G12. **Four batches since G12, 40 to 43; only Batch 42 changed a record's status, and no "
           "rule of the archetype changed.** ADR-0018 is accepted whole, and its Reader scope correction is "
           "reversed in effect by ADR-0037 §3 (ADR-0018 B12); the \"(in part)\" G13 §1.1 prints beside it has no basis in "
           "the record (FL-0759).",
           14, "muted")
    y += th_ + 100

    # ------------------------------------------------------------------ row 2a: the batches since G12
    bcols = [("Batch", 250, {"bold": True}), ("Date", 150), ("Contents", 560), ("Criterion", 420),
             ("What it changed (G13 §1, §6; ADR-0033 B40, B41, B43; ADR-0037 B41; ADR-0078, ADR-0079 and ADR-0029 B42)", W - 250 - 150 - 560 - 420)]
    brows = [
        {"cells": ["40 · The reference at G12, and the consensus log", "2026.11.17", "**ADR-0033 A19** (as revised at "
                   "R14) and **A20**, together", "None, the custodian's decision: both are measurements of the reference",
                   "`SHA256SUMS-REF-2026.11.16` (`d1b72db`, 155 tests) is the measure at G12; "
                   "`SHA256SUMS-REF-2026.11.16b` (`36269bc`, 159 tests) measures the reference with `spec/Paxos.tla`, "
                   "checked and not proved, and its trace replay, and **closes ADR-0033 §7's finding 9**"],
         "accent": "blue"},
        {"cells": ["41 · The read path and the Reader's facts", "2026.12.14", "**ADR-0033 A21** and **A22**; **ADR-0037 "
                   "A7**, A22's dependent entry", "None, the custodian's decision",
                   "A read of a round topic through the mechanism, and a scripted cell Observer (`c60e431`, 177 tests); "
                   "the Reader's facts and their consumer (`1f32ea6`, 185 tests). **ADR-0037 §9's Reader-facts step is "
                   "met, by the custodian's reading.** A21 stands with its sentence that the pin file's moves between "
                   "`36269bc` and `c60e431` were not re-read"], "accent": "blue"},
        {"cells": ["42 · Findings", "2026.12.14", "**ADR-0078** at R11; **ADR-0079** at R5; **ADR-0029 A5**, dependent "
                   "on ADR-0078", "None on any of the three, the custodian's decision; the drafter had read [[red|C2]] on "
                   "both records, and [[red|C3]] on A5 under one reading of A2.1",
                   "**The two records newly in force since G12**, both about this repository and neither about a "
                   "deployment: one living ledger of findings, and dispositions made by the custodian at a presentation. "
                   "A5 adds the line below to every checkpoint's debt ledger. Each record carries two residuals, one of "
                   "them a reader who is not the drafter (G13 §1.2)"], "accent": "blue"},
        {"cells": ["43 · The reference for this cut", "2026.12.16", "**ADR-0033 A23**, alone", "None, the custodian's "
                   "decision",
                   "The Run tool host bounds a call, and the reference runs in containers with a crash and a partition "
                   "(`72fbdda`, 189 tests): `SHA256SUMS-REF-2026.12.16` is **the measure of the reference**. A23 stands "
                   "with its statement of what no test covers (item 130). **Put with it and not ratified**: ADR-0046 A4 "
                   "and ADR-0045 A7; the custodian did not confirm the reading A4's condition asks for"],
         "accent": "blue"},
    ]
    bth = c.table(X0, y, bcols, brows, size=14, accent="blue")
    y += bth + 50

    lw = 1500
    ccols = [("Criterion (ADR-0029 §4)", 520, {"bold": True}), ("Examples in the record", lw - 520)]
    crows = [
        {"cells": ["C1 · carries a proof obligation over privileged paths (erasure, break-glass, exceptions)",
                   "0013, 0028, and the accepted 0006 and 0009"], "accent": "red"},
        {"cells": ["C2 · carries an exhaustiveness or confinement claim", "0015, 0022 §6"], "accent": "red"},
        {"cells": ["C3 · supersedes, or reverses in effect, an accepted record",
                   "0008 supersession; 0017 ordering-clause supersession"], "accent": "red"},
        {"cells": ["C4 · resolves a debt owed by an accepted record", "0013 (debts of 0006 and 0009)"],
         "accent": "red"},
    ]
    h1 = c.table(X0, y, ccols, crows, size=14, accent="red")
    h1 += c.para(X0, y + h1 + 12, lw, "Marked on ratification if **any** applies. Until confirmed, a publication citing "
                 "the guarantee says **\"author-ratified\"**, and of a provisional record **\"author-ratified, "
                 "provisional\"**. Minimum set: 0013, 0028, 0015, 0022 §6 (whenever ratified), the two supersession "
                 "records (whenever written), 0006 and 0009 retroactively. **A provisional record is "
                 "confirmation-required whatever its content** (§3, A4).", 14, "ink") + 12
    sx = X0 + lw + 40
    sw = X1 - sx
    scols = [("Status class during genesis (§3)", 470, {"bold": True}), ("Meaning", sw - 470)]
    srows = [
        {"cells": ["Accepted (genesis)", "Ratified by the custodian and trusted by declaration. Post-bootstrap it "
                   "changes only through promotion."], "accent": "blue"},
        {"cells": ["Accepted (genesis) · confirmation required", "As above, plus a confirmation promotion after "
                   "bootstrap (§6)."], "accent": "red"},
        {"cells": ["Proposed / Draft", "Unratified; may stay Proposed indefinitely."], "accent": "amber"},
        {"cells": ["**Accepted (genesis) · provisional** (A4, Batch 34)", "Ratified, in force and **subject to "
                   "redesign**; did not meet its own ratification condition and says on its face what it lacked. "
                   "Confirmation-required. Stops being provisional when the debt is built and seen at the reference "
                   "**and** a reader who is not the drafter has reviewed it; the custodian records it by a History "
                   "row."], "accent": "blue"},
    ]
    h2 = c.table(sx, y, scols, srows, size=14, accent="blue")
    h2 += c.para(sx, y + h2 + 12, sw, "**A provisional record's amendments may land in the bootstrap set** (§4, A4), "
                 "and three do: **ADR-0024 A3, ADR-0025 A3, ADR-0026 A2**. Not confirmation-required, for the reason "
                 "the set cannot be; covered by the genesis attestation, **which names them as provisional**. "
                 "**Markings with no criterion**: ADR-0035 R2 (Proposed), by custodian instruction; and assisted "
                 "drafting, on which nearly everything ratified since G9 rests, and everything drafted since G11 (item 66; "
                 "ToO rev 17 §0).", 14, "ink") + 12
    y += max(h1, h2) + 60

    # ------------------------------------------------------------------ row 3: the 29-record ledger
    c.heading(X0, y, "The genesis debt ledger: all 29 confirmation-required records (G13 §4, as at G11 and G12)",
              "ink", 21)
    y += 46
    cols = [("Record", 130, {"bold": True}), ("Title", 820), ("Criteria", 300, {"bold": False}),
            ("Ratified", 300), ("Why it is marked; what changed since G9 (Status note; G10, G11, G12 and G13 §4, §6)",
                                W - 130 - 820 - 300 - 300)]
    rows = []
    for rec, title, crit, rat, why in CONF:
        cr = crit.split(" · ")
        crit_s = f"[[red|{cr[0]}]]" + (f" · {cr[1]}" if len(cr) > 1 else "")
        r = [rec, title, crit_s, rat, why]
        if rec in PROV:
            rows.append({"cells": r, "accent": "blue"})
        elif rec in MOVED:
            rows.append({"cells": r, "accent": "red"})
        else:
            rows.append(r)
    lt = c.table(X0, y, cols, rows, size=14, accent="red")
    c.para(X0, y + lt + 12, W, "Highlighted in red: the two rows Batches 41 and 42 moved, ADR-0037 (A7) and ADR-0029 "
           "(A5), neither with a criterion; **no record has joined the set since G11**. The two provisional records are in "
           "blue. The bootstrap set, ADR-0024 to ADR-0027, is Accepted with no marker and cannot carry one; since A2 it is "
           "reached by the bootstrap review with everything else, before the rules it defines take effect. ADR-0029 "
           "itself is marked for A2 and A4 only. **The twenty-six dependent amendments of Batch 34 were applied as "
           "marked**, beside the text they change; each depending on ADR-0050 or ADR-0052 is provisional with it "
           "(G10 §1.2, §6). Of the twenty-eight pending amendments, twenty-one would land in records of this ledger and two in the "
           "bootstrap set, ADR-0024 A4 and A5 (the diagram's count); none is in force (G13 §1.1, §6).",
           14, "muted")
    y += lt + 100

    # ------------------------------------------------------------------ row 3a: the findings ledger's line (A5, B42)
    c.heading(X0, y, "The findings ledger's line in the debt ledger (ADR-0029 A5; G13 §4, the first cut to carry it)", "ink",
              21)
    y += 46
    fw = 1500
    none = LEDGER[""]
    fh = c.table(X0, y, [("Field", 420, {"bold": True}), ("Value at G13", fw - 420)], [
        {"cells": ["Digest of `findings/ledger.tsv`", f"`{LEDGER_SHA}`"], "accent": "blue"},
        {"cells": ["Rows carried as named debt", f"**{LEDGER['carried']}**: findings the custodian has dispositioned as "
                   "debt the row names (ADR-0078 §6 D-4)"], "accent": "amber"},
        {"cells": ["Rows with no disposition", f"**{none}**, of {LEDGER['rows']:,}: findings nobody has decided. An empty "
                   "disposition is not a judgment (G13 §8)"], "accent": "red"},
    ], size=14, accent="blue")
    fh += 12 + c.para(X0, y + fh + 12, fw, f"The other rows: {LEDGER['applied']} applied and {LEDGER['declined']} declined "
                      "(G13 §7). Six rows are named the same as another and counted as it is. Twenty-five rows graded High or "
                      "Medium-High are neither applied nor declined. **The ledger is not a review**, and completing it would "
                      "not complete the one the trigger asks for (G13 §8; ToO rev 17 §9.1).", 14, "muted")
    ax = X0 + fw + 40
    fc = c.card(ax, y, X1 - ax, "What §7 asks of every checkpoint's debt ledger, with A5", [
        "Four lines: the confirmation-required count; the records in that set; whether the bootstrap specification "
        "exists; and, since A5, \"the digest of the findings ledger at the cut (ADR-0078 §1), the number of its rows that "
        "are carried, and the number that have no disposition\". \"No other line of §7 changes, and no words of A2 "
        "change.\" \"The debt is visible, not bounded.\"",
        "**No criterion attaches to A5.** The drafter noted that if A2.1's \"carried as named debt into the genesis debt "
        "ledger\" is read as naming each debt in the checkpoint itself, A5 narrows A2.1 and C3 would attach, \"which is "
        "the custodian's to read at ratification\". \"The custodian decided at ratification that no criterion "
        "attaches\" ⟨B42⟩.",
        "ADR-0029 has no pending amendment: A1 to A5 are ratified. The findings ledger is drawn on H12 and H13.",
    ], accent="blue", size=14, status="accepted", status_extra="Batch 42, with ADR-0078")
    y += max(fh, fc) + 60

    # ------------------------------------------------------------------ row 3b: the A2.5 line
    c.heading(X0, y, "The ADR-0029 A2.5 line, carried since G10 (G13 §4; checkpoints/README.md; the 10.02 review's "
              "CR-28 (ii))", "ink", 21)
    y += 46
    aw = 1900
    ah = c.table(X0, y, [("Field", 380, {"bold": True}), ("Value at G13", aw - 380)], [
        {"cells": ["Bootstrap reviewer engaged", "**None.** Every record, amendment, proof, module and reference tree is "
                   "one hand's, drafted or ratified by the genesis custodian with the assistant; no reviewer "
                   "independent of the author has read any record"], "accent": "red"},
        {"cells": ["Last completed review pass", "**None.** No confirmation pass has been run and no review attestation "
                   "exists, so the field has no manifest digest to name. **The nine disposition passes under "
                   "`findings/passes/` are the custodian's decisions on the drafter's own findings, and do not count under "
                   "A2.1**; nor do two readings by a model of another lineage (2026.12.01), which were not checked against "
                   "their sources; nor the self review of 2026.11.11 and ADR-0070's adversarial review, by fresh sessions "
                   "of the same model (G12 §4)"], "accent": "red"},
    ], size=14, accent="red")
    c.para(X0, y + ah + 12, aw, "G4 to G9 did not carry this line, though A2.5 (ratified 2026.09.25) asks for it; G10 to "
           "G13 carry it, and neither value has changed (checkpoints/README.md).", 14, "muted")
    bx2 = X0 + aw + 40
    dh = c.card(bx2, y, X1 - bx2, "The bootstrap reviewer's two new duties (ADR-0029 A4)", [
        "**Establish that the policy floor is fit**, with which it is ratified (ADR-0030 A3). The gates show "
        "consistent, total, non-vacuous and minimal; **what makes a floor fit is not written** (items 2, 87). "
        "Since ADR-0024 E1 (Batch 38) that record says so too: **floor fitness has an owner and a time, and no test**.",
        "**Attest to rules that include three provisional amendments**, named as such: ADR-0024 A3, ADR-0025 A3, "
        "ADR-0026 A2.",
    ], accent="blue", size=14, status="provisional", status_extra="what the attestation names")
    y += max(ah + 50, dh) + 60

    # ------------------------------------------------------------------ row 4: modules, bundle, headcount
    c.heading(X0, y, "What the trigger and the ceremony need", "ink", 21)
    y += 46
    mw = 1240
    mcols = [("Module (§5)", 190, {"mono": True}), ("Invariant", 380, {"mono": True}), ("State at G13", mw - 570)]
    mrows = [
        {"cells": ["Genesis", "GenesisSatisfiesFloor", "[[red|Not drafted]]: waits on the genesis rules contents. Its "
                   "shape is a lemma in both proofs below, proved of the floor's definition and not of genesis "
                   "contents. Whether a module is owed for the genesis seating is not decided (A3)"], "accent": "red"},
        {"cells": ["Anchor", "FloorPreserved", "[[teal|Drafted and checked]] 2026.09.23, floor as ratified (R1, R2, R5, "
                   "R6, R7, R9); [[teal|proved]] 2026.10.02, `Anchor_proof.tla`, 40 obligations, for every floor subset "
                   "and epoch bound; **certified** (ADR-0046 A1), 2 resting on LS4; **proved in Lean** of its re-encoding "
                   "(ADR-0053)"], "accent": "teal"},
        {"cells": ["RulesFloor", "PromotionMeetsIssuedQuorum", "[[red|Not drafted]]: waits on modeling decisions about "
                   "epochs, the vote triple and veto seats. Invariant renamed by A1 from "
                   "`NoPromotionWithoutAllGrantSeats`"], "accent": "red"},
        {"cells": ["Promotion", "StaleVotesNeverCount", "[[red|Not drafted]]: same decisions, and a model of deciding "
                   "before committing, which the reference had to implement"], "accent": "red"},
        {"cells": ["BreakGlass", "BreakGlassNeverChangesAuthority", "[[teal|Drafted, checked, proved]] (37 obligations) "
                   "and **certified**; **models X1**, so it is frozen and succeeded by `BreakGlass_A1` (2026.10.05): "
                   "`EmergencyNeverChangesAuthority`, 8 rows, 45 obligations, nothing assumed, R7 not assumed, "
                   "certified. `BreakGlass` is **proved in Lean** too (ADR-0053)"], "accent": "teal"},
    ]
    mh = c.table(X0, y, mcols, mrows, size=14, accent="grey")
    c.para(X0, y + mh + 12, mw, "**Bootstrap specification: partial**, as at G12 (G13 §4): two of five "
           "modules, `Anchor` and `BreakGlass`, are proved, and certified; `Genesis`, `RulesFloor` and `Promotion` are "
           "still owed. Both proofs extend `RulesFloorBase.tla`, live and not frozen (ADR-0046 E1), which **has not "
           "caught up**: it still carries `bgScope` and R6's bound of two (ADR-0026 A2; G13 §2.1, item 90). "
           "`RulesFloorNV` and its rev5 rerun are precursors, not substitutes. The corpus has gone from twenty-four proof "
           "modules at G11 to thirty-nine (G13 §2.9), and none of the fifteen added is one of the five. The ceremony accepts a specification digest marked drafted-only.", 14,
           "ink")
    bx = X0 + mw + 40
    bw = 900
    bh = c.card(bx, y, bw, "The genesis bundle (§5 with A2.2, A3, A4; ToO rev 17 §9)", [
        "The **corpus manifest** at bootstrap, including the confirmation-required set",
        "The **TLA+ specification digest**, marked checked or drafted-only",
        "The **review attestation** (A2.2): reviewers, manifest digest reviewed, scope, findings disposition; "
        "**the reviewer's word that the floor is fit** (A4), and **the three provisional amendments named as such**",
        "The **genesis rules**, which issue **no erasure roster**, and carry the **identity providers' keys** and the "
        "**first operators' seatings** (A3); resident with the mechanism release (ADR-0027)",
        "The **trusted-base declaration** beside the custody record: the five modules rest on its rung-0 rows",
        "Every key-holder signs the digest → **issuance epoch 0**. Without the attestation it is not a bootstrap",
    ], accent="blue", size=14)
    hx = bx + bw + 40
    hw = X1 - hx
    HB = max(bh, mh + 120)
    c.rect(hx, y, hw, HB, "brown", tint=True, rx=8, sw=1.6)
    c.text(hx + 18, y + 32, "Headcount: five humans, or six", 16, "brown", bold=True)
    c.text(hx + 18, y + 56, "ADR-0029 Consequences; ADR-0026 §6 finding 5; ToO rev 17 §9", 13, "muted")
    bxw = (hw - 36 - 2 * 50) / 3
    by = y + 80
    boxes = [("3", "anchor key-holders", "A-0025, n ≥ 3"), ("2", "counted grant seats", "R2 `minGrant ≥ 2`"),
             ("= 5", "humans", "disjoint by R5")]
    for i, (n, l1, l2) in enumerate(boxes):
        xx = hx + 18 + i * (bxw + 50)
        c.rect(xx, by, bxw, 120, "brown" if i < 2 else "blue", tint=False, rx=8, sw=1.6)
        c.text(xx + bxw / 2, by + 50, n, 36, "brown" if i < 2 else "blue", bold=True, anchor="middle")
        c.text(xx + bxw / 2, by + 78, l1, 13.5, "ink", anchor="middle")
        c.text(xx + bxw / 2, by + 100, l2, 12.5, "muted", anchor="middle")
        if i == 0:
            c.text(xx + bxw + 25, by + 66, "+", 26, "ink", bold=True, anchor="middle")
    c.para(hx + 18, by + 136, hw - 36, "**Six** if the author holds a seat: recusal raises the roster to three. "
           "**Four** was a property of the 09.15 model (custody (1, 0)), and too few to check R1 (09.23). "
           "**Operators**: since A3 ([[blue|provisional]]) the ceremony also seats the first operators, **at least "
           "three in each domain** at the archetype, each with a Persona, a key and an independent identity provider "
           "(ADR-0050 §6); a person who operates and also votes holds two seats and is two principals (§1). "
           "**A solo bootstrap is not a bootstrap**, and custody today is (1, 0).", 14, "ink")
    y += HB + 40
    c.para(X0, y, W, "Debts no confirmation repays are carried beside the ledger (G13 §4). Those of G2 to G9 stand, "
           "among them the checker's authorship, **the prover's soundness trusted as written** and **the proofs the same "
           "hand's**. G10 adds three: **five records, twenty-eight amendments, six modules and their proofs, a rebuilt "
           "reference and the model it is checked against are one hand's**, drafted, built, checked and ratified "
           "across three days with no second reader; **two records are in force without meeting their own "
           "conditions**, which is what provisional means; and **the reference was built to records before they were "
           "ratified**, so for two days it followed text that was not in force and did not follow text that was. Of "
           "G9's six choices accepted in conversation, five are now in records (item 85). G11 adds: **one record, six "
           "amendments and errata, three Lean packages, two liveness modules, two Proposed records with twelve pending "
           "amendments, two modules, a floor stage and a rebuilt reference are one hand's**, across five days; **a trust "
           "root is kept in use with two known defects**, unreported upstream; and **the reference again follows text "
           "that is not in force**. G12 adds: **twenty-two Proposed records, four pending amendments, ten proof modules, "
           "a specification graph, a CI pipeline and a rung-1 run are one hand's**, across five weeks; the trust root's two "
           "defects, fixed upstream in part, **on a pin that has not moved**; and the reference still following text "
           "not in force. **G13 adds: seven Proposed records, thirteen pending amendments, five proof modules, a ledger "
           "of the drafter's findings against the drafter's work and a scripted Observer are one hand's**, with no second "
           "reader; **a trust root is kept in use with three known defects**, the third in no record in force, and it had "
           "already reached a certified proof, since corrected; and **three findings in four have no decision**. The "
           "reference still follows text that is not in force, as at G12. "
           "**The debt is visible, not bounded.**", 14.5, "muted")
    return c
