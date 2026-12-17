"""H2 — The decision record map: ADR-0001 to ADR-0086 by area, with status, markers and edges.

Amended 2026.11.17 against G12 and Batch 40: ADR-0056 to ADR-0077 added (every one Proposed), Batches 38 to 40 drawn,
and the tiles the batches and the revisions since G11 moved (0024, 0033, 0045, 0046, 0053, 0054, 0055).

Amended 2026.12.02, after G12 and before the next cut, because the corpus gained four records the map stopped short
of: ADR-0078 to ADR-0081 added as the lowest band (every one Proposed), with what each one's header names (Depends
on, Relates to, Carries a debt against) in a table beside it; the twelve dependent amendments they put on accepted
records marked pending, in amber, on those records' tiles (0003, 0016, 0017, 0024, 0029, 0037, 0038, 0039, 0043,
0045); and the counts of 2026.12.02 stated beside the counts at G12, which stay as drawn. Nothing else is changed:
the tiles of ADR-0035, 0051, 0069 and 0077, revised since 2026.11.17, are as drawn then, and the diagram says so.
What is drawn of the four records is compared with the files at the pin when the diagram is built (`_check`).

Brought to pin 532ea06 the same day: ADR-0080 is at R6 and ADR-0081 at R4; ADR-0081's debts name ADR-0054 and
ADR-0055, each revised in place (R8, R4: a note on three lineages), so six older Proposed records are revised since
G12 and their tiles are as drawn then; and three accepted records gained a row "Revision (to pending An)" (ADR-0024
R3, ADR-0037 R6, ADR-0039 R6). Those three revise amendments already pending and are not amendments: the table
beside the lowest band lists them apart, as REVPENDING_1202, and the count of pending amendments is unchanged.
ADR-0037 A6's entry is in its Pending line's new words, which the table reads from the line.

Amended 2026.12.04, with the family's pin, because the corpus gained two records: ADR-0082 and ADR-0083, both
Proposed, drawn as a band of their own below the band of 2026.12.02, with the counts of 2026.12.04 and each one's
header beside it. Neither puts an entry on another record, so the pending count is unchanged. What the diagram says
of 2026.12.02 stays as drawn, and its counts are now read at that day's pin (lib.PIN_1202); what it says of the two
new records is compared with the files at the pin (`_check`).

Amended 2026.12.06, with the family's pin, for ADR-0082 R4 (pull request #148): the lineage view of §3 and the Persona
drafting of §4, decided and not built. Its header now depends on ADR-0016 and relates to ADR-0035 and ADR-0036
(HEADER_1204), its last revision is R4 (LAST_R), and its row says so. No other record changed.

Amended 2026.12.08, with the family's pin, for ADR-0033 A21: an addendum for the read path and the scripted cell
Observer, drafted that day and pending. It stands alone, dependent on no Proposed record, so the count of pending
amendments, which counts those dependent on one, is unchanged; ADR-0033's tile marks it pending (`ALONE_1208`). No
other record changed.

Amended 2026.12.09, with the family's pin, for ADR-0033 A22 (the Reader's facts, standing alone) and ADR-0037 A7 (§9's
Reader-facts step met, dependent on A22), both drafted that day and pending. Neither depends on a Proposed record, so
the count of pending amendments is unchanged; the two tiles mark them pending. `ALONE_1208` became a list, so that a
record may have more than one, and its check reads an `Amendment (dependent)` row as well. No other record changed.

Amended 2026.12.14, with the family's pin, for Batch 41: ADR-0033 A21 and A22 and ADR-0037 A7 are ratified and applied
inline. The two tiles name them with their batch and no longer in amber, the table of batches gains a row, and the
sentence under it says that this batch changes no record's status either. `ALONE_1208` is empty, and `BATCH_41`
records what the batch did, which `_check` compares with the two records at the pin: no other record may name the
batch, and no other accepted record's Status line may differ from G12's. The count of pending amendments, which counts
those dependent on a Proposed record, is unchanged.

Amended 2026.12.14 again, with the family's pin, for Batch 42: ADR-0078 (at its R11) and ADR-0079 (at its R5) are
ratified together, with no confirmation required and residuals carried, and ADR-0029 A5, ADR-0078's dependent entry,
is ratified and applied inline. It is the first batch since G12 to change a record's status, so the counts at the pin
are 49 Accepted, 31 Proposed and 26 amendments pending (`COUNTS_1214`, `INDEX_COUNTS_1214`); the cards dated
2026.12.02 and 2026.12.04 keep those days' counts, and the table of 2026.12.02 marks A5 as ratified since. The two
tiles are drawn Accepted with no marker, ADR-0029's tile gives A5 its batch, the table of batches gains a row, and
`BATCH_42` and `BATCH_42_ENTRIES` record what the batch did, which `_check` compares with the three records at the
pin: no other record may name the batch.

Amended 2026.12.15, with the family's pin, because the corpus gained three records (pull request #173): ADR-0084,
ADR-0085 and ADR-0086, all Proposed, on the norm hierarchy, drawn as a band of their own below the band of 2026.12.04,
with the counts of 2026.12.15 (`COUNTS_1215`, `INDEX_COUNTS_1215`) and each one's header beside it. None has drafted an
entry on another record, so the pending count is unchanged. What the diagram says of Batch 42 stays as drawn, and its
counts are now read at that batch's commit (lib.PIN_B42); what it says of the three new records is compared with the
files at the pin (`_check`).

Amended 2026.12.15 again, with the family's pin, for the prover's third unsound case (pull request #176): ADR-0046 A4,
drafted that day, and ADR-0045 A7, which depends on it. Neither depends on a Proposed record, so the count of pending
amendments is unchanged; the two tiles mark them pending (`ALONE_1208`), and the counts card says so. ADR-0086 is at
R5, which changes no rule of it. The footer carries lib.AMENDED_1215B.

Amended 2026.12.16, with the family's pin, for ADR-0033 A23, the reference measured at `72fbdda`, drafted that day and
pending. It stands alone, so the count of pending amendments is unchanged; ADR-0033's tile marks it pending
(`ALONE_1208`), and the counts card says so. The footer carries lib.AMENDED_1216B.

Amended 2026.12.16 again, with the family's pin, for Batch 43, which ratified ADR-0033 A23, alone, and applied it inline:
the tile names its batch, the table of batches since G11 gains a row, and A23 leaves `ALONE_1208` and the counts card
(`BATCH_43`). ADR-0046 A4 and ADR-0045 A7 stay pending. The footer carries lib.AMENDED_1216C.

Amended 2026.12.16 against G13 and Theory of Operation rev 17. The state drawn is G13's: one counts card (G13 §1.1) and
its table of what the twenty-eight pending amendments wait on, read from the checkpoint and compared with every
record's Pending line, in place of the cards of 2026.12.02, 2026.12.04 and 2026.12.15, whose counts G13 supersedes
(`COUNTS_G13`; lib.PIN_1202 and lib.PIN_B42 are no longer read). The thirteen amendments drafted since G12 are one table
beside the band of ADR-0080 and ADR-0081, with ADR-0046 A4 and ADR-0045 A7, deferred to an expert review; ADR-0029 A5,
ratified, is in the table of batches alone. The tiles of ADR-0035, 0051, 0054, 0055, 0069 and 0077, left as drawn at
G12, are brought to their last revisions (`REVISED_SAID`), ADR-0057's to the graph rebuilt on 2026.11.17, and the five
Proposed tiles that had no marker (0035, 0036, 0051, 0054, 0055) take the criteria their index rows now give; every
Proposed tile's marker is compared with its row. No edge moved.

Amended 2026.12.17, with the family's pin, for ADR-0077 R3 (pull request #198), later than G13: which build the prover
pin moves to is open again (Q4), and §1 to §4 and §6 run in CI. Its tile and `LAST_R` say so; `REVISED_SAID` stays
G13's own words, which name R1 and R2. No status and no count changed. The footer carries lib.AMENDED_1217."""
import math
import re

import lib
import modules as M
import sources
from lib import Canvas

ID, SLUG = "H2", "adr-map"

# id -> (short title, status, status_extra, relation line, note)
#   status: accepted | provisional | proposed | superseded | tombstone | reserved
R = {
    1: ("Rename the CI domain to `Build`; adopt `Build(Contain) → Run(Contain)`", "accepted", "", "", ""),
    2: ("Apply the membrane in `Build` as well", "accepted", "", "", "A2: the evictability test"),
    3: ("Topic per principal per round, sealed on emit, as the unit of erasure", "accepted", "C1 for A2 only", "",
        "[[amber|A4 pending]] (0080): who reads a round topic"),
    4: ("Separate control-plane facts from cognitive payloads", "accepted", "", "", ""),
    5: ("Kafka is neither the ordering authority nor the system of record", "accepted", "C4", "0003, 0004, 0015",
        "Ratified at R2 in Batch 27, alone; discharges ADR-0033's K-row debt"),
    6: ("Erasure is a privileged, modeled, consensus-ordered event", "accepted", "C1, C4 via 0013", "", ""),
    7: ("Semantic judgment is never a lift", "accepted", "", "", ""),
    8: ("Observer replicas are not colocated with the Thinker", "superseded", "by 0038", "",
        "Colocation rule carried forward by 0038 §4"),
    9: ("Break-glass is a modeled, quorum-witnessed path, not a prohibition", "accepted", "C1, C4 via 0013", "",
        "A1 (B34): an emergency seating; a grant ends with its round"),
    10: ("The verified object: the mechanism, its epoch discipline, a minimal policy floor", "accepted", "", "",
         "Amended by 0026"),
    11: ("Observer placement and fault-domain independence", "tombstone", "", "", "No decision content"),
    12: ("The default-deny bundle is the policy floor: pre-blessed, resident, verified", "accepted", "", "", ""),
    13: ("Exception mechanism for privileged paths through the floor", "accepted", "C1, C4",
          "0010, 0025, 0026, 0028", "A1 (B34): the exception count is 1"),
    14: ("— (the per-class floor question)", "reserved", "", "", "Reserved, no file; narrowed by 0024"),
    15: ("Effects are boundary crossings; every crossing authorized, ordered, auditable", "accepted", "C2", "",
         "Revised by 0025; [[amber|A1 pending]] (0054): `Route` an emission"),
    16: ("The model enters the system as a Persona", "accepted", "", "0002, 0007, 0010",
         "A1, A2 (B34): a person's Persona; the binding `emergency`; [[amber|A3 pending]] (0081)"),
    17: ("Archetype admits only in-house pre-trained Personas", "accepted", "", "0008, 0016",
         "Ordering-primacy clause reversed in effect; supersession unwritten; [[amber|A1 pending]] (0081): three "
         "lineages"),
    18: ("The typed lift splits: decoder in the Persona, validator in the mechanism", "accepted", "",
         "0004, 0007, 0010, 0016", "Reader scope correction reversed in effect by 0037 §3"),
    19: ("Optional decode observability", "accepted", "", "0004, 0006, 0008, 0016", "Narrow form"),
    20: ("Replay scope is boundary events only", "accepted", "", "0003, 0004, 0006", ""),
    21: ("Build emits to the effect stream; Build has an Observer", "accepted", "C4", "", ""),
    22: ("Typed action alphabet for Build principals", "accepted", "§1–§5, §7, §8 only", "",
         "§6 (confinement) stays Proposed; A3 (B34): the entry's form is 0049's"),
    23: ("Degeneracy as the deployment-variation relation; archetype as unique maximum", "accepted", "C3", "",
         "§5 reverses 0008 scoping and 0017 ordering-primacy in effect; A1 (B29): the rung per seat"),
    24: ("Promotion requires a unanimous quorum", "accepted", "bootstrap set", "0007, 0010, 0022, 0025, 0026",
         "Amends 0002; A2 in force; [[blue|A3 provisional]] (B34): a promotion seats; E1 (B38): a citation; "
         "[[amber|A4, A5 pending]] (0054, 0081)"),
    25: ("The trust anchor is a havoc issuer; intent is the sole axiom", "accepted", "bootstrap set", "",
         "Revises 0015; A2 (B34): the two issued lists; [[blue|A3 provisional]]: the provider's key"),
    26: ("The rules floor bounds every anchor issuance", "accepted", "bootstrap set", "0007, 0010, 0025",
         "Amends 0010; A1 (R8) [[grey|withdrawn]] (W1); [[blue|A2 provisional]] (B34): R6's count, R7's subject"),
    27: ("Genesis rules are resident", "accepted", "bootstrap set", "0025, 0026", ""),
    28: ("The forensic floor: authority facts survive erasure and break-glass", "accepted", "C1",
         "0004, 0006, 0010, 0020", "Split from 0013"),
    29: ("Genesis; the custodian ratifies unilaterally; bootstrap on a drafted TLA+ spec", "accepted",
         "for A2 (C3) and A4 only", "0024, 0025, 0026, 0027",
         "A4 (B34): the provisional status; floor fitness. [[blue|A3 provisional]]: the first operators; "
         "A5 (B42, with 0078): a line in §7's ledger for the findings ledger"),
    30: ("Bundles cannot add authority by construction; the floor runs on a verified evaluator", "accepted", "C1",
         "0007, 0010, 0012, 0018, 0023", "A2 (B34): labels in S, a well-formed allowlist; A3: the floor is "
         "genesis-provisional"),
    31: ("The lease is the composite credential, and its grant is the instant", "accepted", "C1; C2 for A1",
         "0003, 0007, 0016, 0022, 0026, 0032", "A3 (B34): who grants and who denies; [[amber|A4 pending]] (0054): a "
         "third grant path"),
    32: ("The clock model: intervals trusted by failure direction", "accepted", "", "0007, 0022, 0031", ""),
    33: ("The mechanism has a reference implementation: evidence, not the verified object", "accepted", "",
         "0010, 0015, 0022, 0024, 0026, 0029, 0032", "A1–A23; A7–A15 in B29, B31–B35; A19, A20 (B40, 2026.11.17): the "
         "reference measured at G12 and after `Paxos.tla`; §7 finding 9 closed; [[amber|A16, A17, A18 pending]] (0054, "
         "0055, 0057); A21, A22 (B41, 2026.12.14): the reference measured with the read path and the scripted cell "
         "Observer, and with the Reader's facts; A23 (B43, 2026.12.16): measured again, at `72fbdda`"),
    34: ("Confinement is attested at lease grant; the archetype rung is a confidential VM", "accepted", "C2, C4",
         "0016, 0017, 0022, 0023, 0024, 0031, 0032, 0033, 0035", "Discharges 0022 §6 for Build; A2, the Run profile "
         "(B30); A3 (B29)"),
    35: ("Persona lineage is a projection of the Build log; independence is an exclusion rule", "proposed",
         "C4; R2 nearest C2", "0015, 0016, 0017, 0022, 0024, 0034", "R1–R10: R8 a workflow's tally; "
         "R9 (0080) the §6 suite's use in Run; R10 (0081) every pair of seats in a cell"),
    36: ("At rung 1 the launcher is the channel: a principal `Mediated` by declaration", "proposed", "C2, C4",
         "0017, 0022, 0031, 0033, 0034", "§6's launcher built; 0033 A7 ratified ahead of it (B29)"),
    37: ("The LTRO decomposes into principals: Thinker and Observer are seats", "accepted", "C3, C4",
         "0002, 0007, 0016, 0018, 0019, 0022, 0024, 0031", "A2–A4 (B34): labels; kinds `emergency`, `operator`; "
         "[[amber|A5 pending]]: `orchestrator`; [[amber|A6 pending]] (0081); A7 (B41), with 0033 A22: §9's "
         "Reader-facts step met"),
    38: ("Observers are per cell; the shared group becomes the correlator", "accepted", "C3, C4",
         "0003, 0004, 0007, 0023, 0031, 0037", "Supersedes 0008; [[amber|A1, A2 pending]] (0080, 0081): `W(p)`'s "
         "read; two Observers a cell"),
    39: ("Observer liveness is progress, not presence", "accepted", "C4",
         "0007, 0022, 0024, 0031, 0032, 0037, 0038", "A2 (B34): an emergency seat is not coupled; [[amber|A3 "
         "pending]]: coverage at an edge; [[amber|A4, A5 pending]] (0080, 0081)"),
    40: ("Run has its own alphabet: `Consult`, `Actuate`, `Report`", "accepted", "C3, C4",
         "0007, 0010, 0015, 0018, 0022, 0031", "Reverses in effect 0022 §5's shared `Read`/`Emit`; A1 (B34): the root's "
         "label; [[amber|A2 pending]]: `Route`"),
    41: ("Policy obligations for Run: one envelope per variant; coupling on effects only", "accepted", "C1, C4",
         "0009, 0013, 0026, 0030, 0037, 0039, 0040", "A1–A3 (B34): `R5`–`R7`; X1 retired; `C1`–`C9`; [[amber|A4 "
         "pending]]: `R8`, `R9`"),
    42: ("Mechanism obligations for Run: effects counted, every `Actuate` recorded", "accepted",
         "C4; C2 for §6", "0003, 0004, 0015, 0018, 0031, 0033, 0039, 0040",
         "Whole: §6 in B30; A1, A2 (B34): labels, opening record, `seatKind`; [[amber|A3 pending]]"),
    43: ("Cell obligations for Run: Listener, seats, what the Observer must read", "accepted", "C4",
         "0018, 0037, 0038, 0039, 0040, 0042", "A1, A2 (B34): four labelled items; the task; [[amber|A3 pending]]: "
         "`input`; [[amber|A4 pending]] (0080)"),
    44: ("A bundle is trusted by its signature, not its file name", "accepted", "C1", "0025, 0030, 0031, 0033",
         "Drafted by the assistant"),
    45: ("The trusted base is declared row by row", "accepted", "C2, C4", "0015, 0023, 0025, 0029, 0031, 0034",
         "A1, A2 (B34); B36: thirty-seven rows; A3, E1 (B37): T-0045-31's two unsound cases; A4 (B39): both reported "
         "upstream; [[amber|A5, A6 pending]] (0057, 0080); [[amber|A7 pending]] (0046 A4): a third case"),
    46: ("The formal layer's method is declared: TLC checks, TLAPS proves, the prover is a trusted-base row",
         "accepted", "C2, C4", "0023, 0026, 0029, 0045", "E2, A1 (B28): certified configuration; A2, E3, E4 (B37): "
         "two unsound cases; A3 (B39, C4): the upstream report made, tlapm #309, #310; [[amber|A4 pending]]: a third "
         "case, and a scan for it"),
    47: ("The Listener labels what it delivers: a label on every item, a handle for what is suppressed", "accepted",
         "C4; C2 for §3", "0007, 0030, 0037, 0040, 0041, 0042, 0043, 0044", "Batch 34; [[amber|A1 pending]] (0054): "
         "the workflow's attributes"),
    48: ("A Thinker learns its tools from the mechanism: the entry carries its interface", "accepted", "C4, C3",
         "0007, 0022, 0031, 0037, 0040, 0043, 0044", "Batch 34; drafted by the assistant"),
    49: ("The allowlist entry has one schema, each field marked checked or claimed", "accepted", "C4; C2 for §5",
         "0022, 0030, 0040, 0044", "Batch 34; drafted by the assistant"),
    50: ("An operator is a principal: seated by promotion, renewing under a lease, denying without one",
         "provisional", "C1, C3, C4", "0016, 0024, 0025, 0026, 0031, 0035, 0037, 0045",
         "Batch 34; a first lease from a quorum not built; no reader"),
    51: ("The correlator computes named folds over facts; a store that never outlives its sources", "proposed", "C4",
         "0003, 0004, 0007, 0037, 0038, 0039, 0042, 0043", "Drafted 10.04; R1–R5; `Correlator.tla` proved; R4 (0080) names "
         "a sixth correlation, `planted-past`; R5 (0081) a note on two correlators; not built"),
    52: ("Break-glass is an emergency seating; the floor's exception for it is retired", "provisional",
         "C1, C3, C4", "0013, 0028, 0031, 0037, 0050", "Batch 34; rests on 0050; X1 retired on this basis"),
    53: ("A second deductive method: Lean re-encodings, code transcriptions, the floor in Cedar's model; the Lean "
         "kernel a trusted-base row", "accepted", "C4 (refines(Seats))", "0030, 0033, 0045, 0046",
         "Batch 36, 10.06; T-0045-37 in Annex A; E1 (B37); dependent entries on 0030, 0032, 0033, 0037, 0039, 0045, "
         "0046; [[amber|A1 pending]] (0057)"),
    54: ("A workflow is a promoted DAG: the promotion seats every cell; an orchestrator only narrows", "proposed",
         "C1, C2, C3, C4",
         "0007, 0024, 0031, 0033, 0037, 0039, 0040–0043, 0047", "Drafted 10.07; R1–R8; R7: `Workflow.tla` proved; R8 "
         "(0081) a note on three lineages; twelve amendments pending; built at the reference (0033 A16, A17); "
         "`Workflow_A1` not yet cited (G13 item 131)"),
    55: ("A workflow may be a mesh: a budget, the activation as the unit, the mechanism as the bus", "proposed", "C1",
         "0005, 0031, 0047, 0054", "Drafted 10.07; R1–R4; widens 0054; R3: `Mesh.tla` proved; R4 (0081) a note on three "
         "lineages; built at the reference (0033 A16); its own dependent entries not drafted"),
    # ---- drafted after G11, all Proposed (G12 §1.1). A Proposed tile's marker is the criterion its Status note claims
    #      on the drafter's reading, not a ratification. "Overlay": an overlay, not the archetype (Status note, ⟨Q11⟩).
    56: ("A call's user scope is downstream: the mechanism binds the subject from the grant; the tool decides nothing",
         "proposed", "C1; C2 for §5", "0007, 0030, 0031, 0040, 0041, 0045, 0049, 0050",
         "Drafted 11.06, after G11; Archetype; not built; carries debts against nine records, 0049 and 0050 first"),
    57: ("The corpus's specifications form a graph: typed edges; a theorem inherited at the grade of its weakest edge",
         "proposed", "C2, C4", "0023, 0033, 0045, 0046, 0053",
         "Drafted 11.06; R1: `specification-graph.json` built; rebuilt 11.17, 529 nodes, 495 edges, 83 of them stale at "
         "G13 (§3, item 111); pending: 0033 A18, 0045 A5, 0053 A1"),
    58: ("A deployment declares its specification graph against the archetype's: keep, replace, add or omit",
         "proposed", "C2", "0023, 0045, 0053, 0057",
         "Drafted 11.06; rests on 0057: ratified together or waits; debt against 0023 §6; not built"),
    59: ("A deployment may be a tree of planes, each seated by its parent's promotion under a charter it can only narrow",
         "proposed", "C1", "0024, 0025, 0026, 0030, 0031, 0033, 0058",
         "Overlay; R1: `Federation.tla` checked and proved; nothing built; C3 would apply on admission to the archetype"),
    60: ("Every effect is admitted at the intent boundary; below it an autonomous plane with no path that changes "
         "authority", "proposed", "C1, C2", "0015, 0050, 0054, 0055, 0058, 0059",
         "Overlay; R1: `Intent.tla` checked and proved; R2: 0032 §4's budget, three options for the custodian; nothing "
         "built"),
    61: ("An autonomous plane is seven replicas under Byzantine agreement; membership shrinks only along a voted "
         "schedule", "proposed", "C1", "0058, 0059, 0060",
         "Overlay; R1: `Membership.tla` checked and proved at five replicas, not seven; PBFT not read; nothing built"),
    62: ("The lease pre-authorizes: a governor on each vehicle permits each entry against an exact count",
         "proposed", "C1, C2", "0031, 0049, 0058, 0059, 0060, 0061, 0064",
         "Overlay; R1: `Alone.tla` checked and proved, with `Intent`, `PlaneClock`, `Release`; R2: `T_irrev` and `K` "
         "said plainly; nothing built"),
    63: ("Revocation below the intent boundary is bounded in effects: watermarks; `K_up` outstanding and no more",
         "proposed", "C1", "0032, 0058, 0059, 0060, 0062",
         "Overlay; R1: `Outstanding.tla` checked and proved; R2: `K_up` against `K`; keeps 0032's first clause, so no "
         "C3; nothing built"),
    64: ("An autonomous plane's clock is its ticks, each signed by a quorum of replicas; an interval is a count of "
         "ticks", "proposed", "", "0032, 0058, 0059, 0060, 0061",
         "Overlay; no criterion on the drafter's reading; R1: `PlaneClock.tla` checked and proved in discrete time "
         "under §4's premise, the Lean arithmetic not; nothing built"),
    65: ("Stacks report to each other on topics promoted with the mesh: a send is permitted, never ordered; nothing a "
         "peer originates enables anything", "proposed", "C2", "0043, 0047, 0055, 0058, 0062",
         "Overlay; R1: `Peer.tla` checked and proved; changes 0055 §7 (Proposed); nothing built"),
    66: ("An irreversible effect is a person's: a `release` seat at a commanded plane is the only kind that reaches it",
         "proposed", "C1", "0013, 0052, 0058, 0059, 0060, 0062, 0064",
         "Overlay; R1: `Release.tla` checked and proved; provisional while 0052 is; C3 would apply on admission (0032 "
         "§4); nothing built"),
    67: ("Rules of engagement in three places: the Cedar floor, a promoted Wasm bundle, judgments nowhere; a "
         "`federation` stage", "proposed", "C1", "0007, 0030, 0058, 0059–0066",
         "Overlay; R1: `FD10` after 0063 R1; R2: `FD15-unattended-declared`; nothing written as policy, gated, "
         "modelled or built"),
    68: ("The overlay declares its adversaries, trusted-base rows and assumptions of use: fourteen, twelve and ten",
         "proposed", "C2", "0045, 0058, 0059–0067",
         "Overlay; nothing modelled, checked or built; no row tested against a vehicle"),
    69: ("The Build-Run pipeline: one ordered path from intake to rollout, keyed by digest; git and GitHub decide "
         "nothing", "proposed", "C1, C2, C3, C4", "0004, 0006, 0015, 0021, 0024, 0025, 0028, 0031, 0035, 0044, 0045, "
         "0047", "Drafted 11.12; R1–R8; stage 4's carrier (`checks`, `results`) passes on `main`, `sources` has never "
         "run (G13 §3); R4 (0077) proofs rerun in CI; R5–R8 (0078) the findings lint; nothing else built; C3: 0016 §1's "
         "promotion key"),
    70: ("The lifecycle is secured at its boundaries: every boundary declares what crosses, its instant, adversary and "
         "owner", "proposed", "C2, C4", "0002, 0007, 0015, 0022, 0024, 0025, 0026, 0027, 0029, 0032, 0034, 0044, 0045",
         "Drafted 11.13; R1 on an adversarial review; companion of 0069 and defers to it; nothing modelled, checked or "
         "built"),
    71: ("User documentation is a derived layer: a document set for every role, read at three levels; it decides "
         "nothing", "proposed", "C2", "0024, 0025, 0029, 0045, 0050",
         "Drafted 11.16; R1: renumbered from 0070; nothing built, no unit written"),
    72: ("The documentation service is a projection that can be rebuilt: every revision by digest; one model, GraphQL "
         "and REST", "proposed", "C2", "0005, 0071",
         "Drafted 11.16; R1: renumbered from 0071; nothing built: no service, no store, no API"),
    73: ("The reference reader is React with Material UI over the public API alone; WCAG 2.2 AA is a dated audit a "
         "person signs", "proposed", "", "0071, 0072",
         "Drafted 11.16; R1: renumbered from 0072; no criterion on the drafter's reading; nothing built: no reader"),
    74: ("The archive of record keeps what the log ordered, a round sealed, a fact cites and a manifest measured, and "
         "originates none of it", "proposed", "C2, C4", "0003, 0004, 0005, 0015, 0028, 0045",
         "Drafted 11.16; R1: renumbered from 0073; nothing built; would discharge 0034's archive debt and give "
         "T-0045-7 content"),
    75: ("Every holding has a line in one retention schedule: facts never erased; a round unit dropped whole; every "
         "absence explained", "proposed", "C1, C2, C4", "0003, 0004, 0006, 0013, 0021, 0028, 0074",
         "Drafted 11.16; R1: renumbered from 0074; R2: reconciled with 0070; nothing built; erasure not implemented "
         "at the reference"),
    76: ("The archive is two stores and an index: a lock that cannot be shortened, a store that can delete, one table "
         "rebuilt from both", "proposed", "C2, C4", "0003, 0004, 0028, 0045, 0074, 0075",
         "Drafted 11.16; R1: renumbered from 0075; nothing built; no product named has been run"),
    77: ("TLA+ checks run in the tla-kit image, pinned by its published digest; the prover pin moves only by its own "
         "pull request", "proposed", "C2, C4", "0045, 0046, 0069",
         "Drafted 11.16; R1: the prover's move is decided; R2: image `v0.4.0`, §1 to §4 and §6 built, run in CI (G13 item "
         "117); R3 (12.15, on main after G13): which build it moves to is open again, Q4; §5 not begun; the pin is still "
         "`7824dab`"),
    # ---- drafted since G12 (G13 §1.1): ADR-0078 and ADR-0079 Accepted in Batch 42, the others Proposed.
    #      Titles are shortened from the index's, which INDEX_1202 holds whole; the note is from each History.
    78: ("Findings are kept in one living ledger: a row under its own identifier, graded at a named commit; only the "
         "custodian dispositions it; every checkpoint measures it", "accepted", "", "0029",
         "Drafted 11.28; R1–R11; ratified with 0079 and 0029 A5 (B42), no confirmation required; G13 §4 measures "
         "`findings/ledger.tsv`: 1,047 rows, 168 carried, 767 undecided; two residuals: what Z-6's rule leaves out, "
         "and a reader who is not the drafter"),
    79: ("A disposition is made at a presentation: a program shows the ledger's rows as they are, the assistant "
         "chooses and groups, the custodian decides on a sheet, each decision checked", "accepted", "",
         "0029, 0078",
         "Drafted 11.29; R1–R5; ratified with 0078, on which it rests (B42, 12.14), no confirmation "
         "required; two residuals carried: a reproduction by someone other than the drafter, and a reader who is "
         "not the drafter; its entry on 0078 is that record's R10"),
    80: ("The mechanism plants records in an Observer's reading and counts the ones it marks past in silence; every "
         "watcher reads through one stage, in one canonical form", "proposed", "C3, C4",
         "0003, 0007, 0038, 0039, 0042, 0043, 0051",
         "Drafted 12.02; R1–R6; Archetype; `Planting.tla` checked (R4) and proved, 829 obligations (R5); "
         "nothing built; five amendments pending"),
    81: ("Every cell has two Observers and every domain two correlators, of three lineages independent pair by pair; "
         "an admit in Run needs every cell Observer live", "proposed", "C3", "0007, 0016, 0017, 0037, 0038, 0039",
         "Drafted 12.02; R1–R4; Archetype; `DualCoupling.tla` checked (R2) and proved, 424 obligations (R3); "
         "nothing built; six amendments pending"),
    # ---- drafted 2026.12.04, both Proposed. Neither index row names a criterion (INDEX_1204).
    82: ("The workflow editor drafts and decides nothing: a React Flow canvas over the files the mechanism loads; "
         "every check run by the program a gate runs; promotion left to the pipeline", "proposed", "",
         "0016, 0030, 0037, 0044, 0054, 0055, 0069",
         "Drafted 12.04; R1–R4; a tool beside the pattern; a first slice built, `editor/` (R2); its "
         "tests run by a workflow, and OPA pinned at the reference (R3); a lineage view and Persona drafting "
         "decided and not built (R4); no criterion on the drafter's reading"),
    83: ("The lease console reads a plane and composes requests an operator signs: a workflow's leases shown "
         "against the promotion that grants them; an operator's adds and denies are ADR-0050's six", "proposed", "",
         "0031, 0050, 0054, 0055",
         "Drafted 12.04; R1, R2; a tool beside the pattern; no console built; the read §6 asks of the "
         "reference is built (R2); no criterion on the drafter's reading, C2 arguable"),
    # ---- drafted 2026.12.14, all Proposed. Only ADR-0086's index row names a criterion (INDEX_1215).
    84: ("A finding names its norm label and the records it is about, and omitting either never weakens it; a note "
         "only counts; a norm label is raised from four places; a model used as a judge never approves", "proposed", "",
         "0007, 0038, 0043",
         "Drafted 12.14; Archetype; nothing modelled, checked, proved or built; whether C4 attaches is "
         "left to ratification"),
    85: ("Norms are held at three grades in one table of the bundle; a labelled finding is held at its row's grade "
         "and never below an unlabelled one; no row takes a watcher's deny away", "proposed", "",
         "0007, 0030, 0038, 0049, 0050",
         "Drafted 12.14; R1–R4; Archetype; a policy compiled and tested (R1); three of §9's five "
         "properties checked (R2) and proved (R3, R4) in 0086's modules; C4 left to ratification"),
    86: ("A seat's norm history reaches the bundle as attributes the mechanism folds and counts in the seat's grants; "
         "a flag is closed, lapsed or lifted only as its row says", "proposed", "C1", "0007, 0030, 0031, 0047, 0050",
         "Drafted 12.14; R1–R5; Archetype; `NormFold.tla` (corrected, R4) and `NormFoldNorms.tla` checked and "
         "proved, 1,283 and 688 obligations (R4); the reference unchanged; C3 and C4 left to ratification"),
}

# ------------------------------------------------------------------------------------------------------------------
# What the diagram expects the files to say of the four records drafted from 2026.11.28 to 12.02, compared both ways in _check().
# A build that stops here names the line to re-read; change a value only after reading it.
NEW_1202 = (78, 79, 80, 81)
# decisions/README.md, the index rows after ADR-0077: (title, status cell)
INDEX_1202 = {
    78: ("Findings are kept in one living ledger: a finding stated in a frozen file gets a row under its own "
         "identifier, how it stands is graded at a named commit, only the custodian dispositions it, and every "
         "checkpoint measures the ledger", "Accepted (genesis) · Batch 42, 2026.12.14 (drafted 2026.11.28)"),
    79: ("A disposition is made at a presentation: a program shows the ledger's rows as they are and says what was "
         "left out, the assistant chooses and groups them and adds nothing to a row, the custodian decides on a "
         "sheet, and each decision is checked before it is written",
         "Accepted (genesis) · Batch 42, 2026.12.14 (drafted 2026.11.29)"),
    80: ("The mechanism plants records in an Observer's reading and counts the ones it marks past in silence; every "
         "watcher reads through one stage, in one canonical form, and reads no round topic itself",
         "Proposed (drafted 2026.12.02); confirmation required: C3, C4"),
    81: ("Every cell has two Observers and every domain two correlators, of three lineages independent pair by pair, "
         "and an admit in Run needs every cell Observer live",
         "Proposed (drafted 2026.12.02); confirmation required: C3"),
}
# the two rows after ADR-0081, added 2026.12.04
NEW_1204 = (82, 83)
INDEX_1204 = {
    82: ("The workflow editor drafts and decides nothing: a React Flow canvas over the files the mechanism loads, "
         "bundle sources and data edited as files, every check run by the program a gate runs, three layers drawn "
         "as the planes they are, and promotion left to the pipeline",
         "Proposed (drafted 2026.12.04); no confirmation criterion on the drafter's reading"),
    83: ("The lease console reads a plane and composes requests an operator signs: a workflow's leases are shown "
         "against the promotion that grants them, an operator's adds and denies are ADR-0050's six and no others, "
         "and below the intent boundary it shows only what has been heard",
         "Proposed (drafted 2026.12.04); no confirmation criterion on the drafter's reading, C2 arguable"),
}
STATUS_1204 = {82: "Proposed · 2026.12.04", 83: "Proposed · 2026.12.04"}
# header fields, struck text left out and a range written out ("ADR-0059 to ADR-0063" is five records)
HEADER_1204 = {
    82: {"Depends on": (16, 30, 37, 44, 54, 55, 69), "Companions": (83,),
         "Relates to": (7, 35, 36, 45, 49, 59, 60, 67, 70, 73), "Carries a debt against": (33,)},
    83: {"Depends on": (31, 50, 54, 55), "Companions": (82,),
         "Relates to": (4, 33, 45, 52, 59, 60, 61, 62, 63, 66), "Carries a debt against": (33,)},
}
OWED_1204 = {
    82: "no entry drafted on another record; owed: an ADR-0033 addendum, \"The addendum is owed and is not drafted.\"",
    83: "no entry drafted on another record; owed: an ADR-0033 addendum, \"The addendum is owed and is not drafted.\"",
}
# the three rows after ADR-0083, added 2026.12.14 and drawn 2026.12.15
NEW_1215 = (84, 85, 86)
INDEX_1215 = {
    84: ("A finding names its norm label and the records it is about, and omitting either never weakens it; a note"
         " is a second record that only counts; a norm label is raised from four places, and a model used as a "
         "judge is a role that never approves",
         "Proposed (drafted 2026.12.14); whether C4 attaches is left to ratification"),
    85: ("Norms are held at three grades in one table of the bundle: a taboo that can be regimented stays in the "
         "floor and the alphabet, a labelled finding is held at its row's grade and never below an unlabelled one,"
         " a seat is refused by the worst flag standing against it, and no row takes a watcher's deny away",
         "Proposed (drafted 2026.12.14); whether C4 attaches is left to ratification"),
    86: ("A seat's norm history reaches the bundle as attributes the mechanism folds and counts in the seat's "
         "grants: its flags to a horizon, the grant each strict row's evidence was last recorded at, and its "
         "dispensations; a flag is closed, lapsed or lifted only as its row says, and no seat supplies the "
         "evidence asked of it",
         "Proposed (drafted 2026.12.14); confirmation required: C1 on the drafter's reading; C3 and C4 "
         "left to ratification"),
}
STATUS_1215 = {n: "Proposed · 2026.12.14" for n in NEW_1215}
HEADER_1215 = {
    84: {"Depends on": (7, 38, 43), "Companions": (85, 86), "Relates to": (35, 39, 47, 50, 51, 54, 62, 80, 81),
         "Carries a debt against": (33, 43, 51, 54, 80)},
    85: {"Depends on": (7, 30, 38, 49, 50), "Companions": (84, 86), "Relates to": (5, 39, 51, 52, 54, 81),
         "Carries a debt against": (30, 33, 38, 49, 51)},
    86: {"Depends on": (7, 30, 31, 47, 50), "Companions": (84, 85), "Relates to": (32, 37, 39, 45, 51, 54),
         "Carries a debt against": (30, 33, 45, 47, 50, 51)},
}
OWED_1215 = "none drafted; every one its debt line names is owed, ADR-0033's \"when the reference follows any of it\""
# what each Status note says of the criteria, struck text left out
CRITERIA_1215 = {84: "Whether **C4** would attach is left to ratification",
                 85: "Whether **C4** would attach is left to ratification",
                 86: "Confirmation would be required under **C1** on the drafter's reading"}
BESIDE_1204 = "A tool beside the pattern, and not part of it."      # how each Deployment position line begins
# each record's own Status line
STATUS_1202 = {78: "Accepted (genesis) · 2026.12.14 ⟨B42⟩", 79: "Accepted (genesis) · 2026.12.14 ⟨B42⟩", 80: "Proposed · 2026.12.02",
               81: "Proposed · 2026.12.02"}
# the records each header field names, struck text left out (the header of each record)
HEADER_1202 = {
    78: {"Depends on": (29,), "Relates to": (69, 70), "Carries a debt against": (29, 69)},
    79: {"Depends on": (29, 78), "Relates to": (20, 24, 30, 45, 47, 48, 50, 69, 70),
         "Carries a debt against": (78,)},
    80: {"Depends on": (3, 7, 38, 39, 42, 43, 51), "Relates to": (10, 35, 37, 45, 46, 48, 81),
         "Carries a debt against": (3, 33, 35, 38, 39, 43, 45, 51)},
    81: {"Depends on": (7, 16, 17, 37, 38, 39), "Relates to": (24, 35, 46, 51, 54, 80),
         "Carries a debt against": (16, 17, 24, 33, 35, 37, 38, 39, 51, 54, 55)},
}
# the amendments pending on accepted records and dependent on one of the four (each accepted record's Pending line)
PENDING_1202 = {
    78: (),       # ADR-0029 A5, ratified in Batch 42 (BATCH_42_ENTRIES)
    79: (),
    80: (("ADR-0003", "A4"), ("ADR-0038", "A1"), ("ADR-0039", "A4"), ("ADR-0043", "A4"), ("ADR-0045", "A6")),
    81: (("ADR-0016", "A3"), ("ADR-0017", "A1"), ("ADR-0024", "A5"), ("ADR-0037", "A6"), ("ADR-0038", "A2"),
         ("ADR-0039", "A5")),
}
# revisions in place on Proposed records and dependent on one of the four (those records' History rows)
INPLACE_1202 = {
    78: (("ADR-0069", "R5"), ("ADR-0069", "R6"), ("ADR-0069", "R7"), ("ADR-0069", "R8")),
    79: (),
    80: (("ADR-0035", "R9"), ("ADR-0051", "R4")),
    81: (("ADR-0035", "R10"), ("ADR-0051", "R5"), ("ADR-0054", "R8"), ("ADR-0055", "R4")),
}
# amendments pending on accepted records that stand alone, dependent on no Proposed record (the record's Pending line
# and its History row): record, amendment, how the Pending line names it
# both put to the custodian in Batch 43, not ratified, and deferred to an expert review (G13 §1, item 127)
ALONE_1208 = [(46, "A4", "**A4**, drafted 2026.12.15: a third known unsound case in the prover's translation"),
              (45, "A7", "**A7**, drafted 2026.12.15, dependent on ADR-0046 A4 (pending)")]
# Batch 41 (2026.12.14): record, the amendments it ratified there, the kind of its B41 row
BATCH_41 = {33: (("A21", "A22"), "Ratification"), 37: (("A7",), "Ratification (dependent entry)")}
# Batch 43 (2026.12.16): record, the amendment it ratified there, alone
BATCH_43 = {33: "A23"}
# the one place a record of Batch 41 names Batch 42, as the cause of another record's pin move: ADR-0033 A23, its row Pins
BATCH_42_NAMED = {33: "`042f700`: Batch 42, for ADR-0029 A5."}
# Batch 42 (2026.12.14): the two records it ratified, whole, each with the revision it was ratified at and how its B42
# row names the batch's contents; ADR-0079's dependent entry, ADR-0078 R10, whose History row is of kind "Revision
# before ratification (dependent on ADR-0079)"; and ADR-0078's, ADR-0029 A5, ratified and applied inline
BATCH_42 = {78: ("R11", "with ADR-0079, which depends on it, and ADR-0029 A5, its dependent entry, at R11, "),
            79: ("R5", "with ADR-0078, on which it depends, and ADR-0029 A5, at R5, ")}
BATCH_42_ENTRY = (78, "R10")
BATCH_42_ENTRIES = {29: (("A5",), "Ratification (dependent entry)")}
# History rows of kind "Revision (to pending An)" on accepted records, where An is one of PENDING_1202's: a revision
# of an amendment already pending, not a new amendment, so it adds nothing to the count of pending. (record, row, An)
REVPENDING_1202 = {
    78: (),
    79: (),
    80: (),
    81: (("ADR-0024", "R3", "A5"), ("ADR-0037", "R6", "A6"), ("ADR-0039", "R6", "A5")),
}
# what each one's "Carries a debt against" line leaves undrafted, in that line's words
OWED_1202 = {
    78: "nothing owed undrafted (Annex A); ADR-0029 A5 ratified and applied in Batch 42",
    79: "drafted on 2026.12.14, in place: ADR-0078 R10 (Annex A), ratified with that record in Batch 42",
    80: "owed: an ADR-0033 addendum, \"when the reference follows any of it\"",
    81: "owed: an ADR-0033 addendum, \"when the reference follows any of it\"",
}
# the last R row of each record's History: the four, and the six older Proposed records revised since 2026.11.17
LAST_R = {35: "R10", 51: "R5", 54: "R8", 55: "R4", 69: "R8", 77: "R3", 78: "R11", 79: "R5", 80: "R6", 81: "R4",
          82: "R4", 83: "R2", 85: "R4", 86: "R5"}      # ADR-0084 has no R row: it is as first drafted
REVISED_SINCE_G12 = (35, 51, 54, 55, 69, 77)    # Proposed records drawn at G12 whose files differ at this pin
# G13 §1.1 on the Proposed records revised since G12, which those six tiles and LAST_R follow, but for ADR-0077's R3,
# which is later than G13
REVISED_SAID = ("ADR-0035 R9 and R10, ADR-0051 R4 and R5, ADR-0054 R8 and ADR-0055 R4 (notes that follow ADR-0080 and "
                "ADR-0081); ADR-0069 R4 to R8; ADR-0077 R1 and R2 (the custodian's answers to its three questions, and "
                "the checks built); and the new records' own: ADR-0080 R6, ADR-0081 R4, ADR-0082 R4, ADR-0083 R2, "
                "ADR-0085 R4, ADR-0086 R5.")
# counts: as stated of G12 with Batch 40 (read at lib.PIN_G12), and at this diagram's pin, where G13 is cut. "pending" is
# of the amendments that wait on a Proposed record; ALONE_1208's are the rest
COUNTS_G12 = {"files": 76, "accepted": 47, "provisional": 2, "proposed": 27, "superseded": 1, "tombstone": 1,
              "pending": 15}
COUNTS_G13 = {"files": 85, "accepted": 49, "provisional": 2, "proposed": 34, "superseded": 1, "tombstone": 1,
              "pending": 26}
# decisions/README.md at the pin: rows in all (ADR-0014 has a row and no file), and Accepted rows with a criterion
INDEX_COUNTS = {"rows": 86, "accepted": 49, "confirmation": 29, "proposed": 34, "after G13": 0}
G13 = "checkpoints/topak-genesis-checkpoint-G13-2026.12.16.md"
# G13 §1.1's status table: the first words of a row, and its count
STATUS_G13 = {"Accepted (genesis)": 20, "Accepted (genesis) · confirmation required": 27,
              "Accepted (genesis) · provisional (confirmation required)": 2, "Proposed": 34, "Superseded": 1,
              "Tombstone": 1, "Reserved, no file": 1}
# G13 §1.1's table of what the pending amendments wait on: its first cell, its count, and the record or None
WAITS_G13 = (("ADR-0054 (A16 also on ADR-0055)", 12, 54), ("ADR-0057", 3, 57), ("ADR-0080", 5, 80), ("ADR-0081", 6, 81),
             ("An expert review", 2, None))
# what G13 says elsewhere that a tile, the batch table or a paragraph repeats
SAID_G13 = (
    "529 nodes, 495 edges, well formed, built at `1988f93`", "**83 at this cut** (item 111)",
    "`checks`, `frozen-files`, `results` and `diagrams` pass on `main` at `536a60f`. `sources` has never run",
    "§1 to §4 and §6 are built and run in CI, which the record does not yet say. Owed: §5's reruns and the move",
    "The record owes a revision that cites it", "still names `7824dab`",
    "The custodian has answered that the prover moves to `ff40755`",
    "The custodian did not confirm the reading A4's condition asks for, and on 2026.12.16 deferred both to a later expert "
    "review", "| **Rows carried** as named debt | **168** |", "| **Rows with no disposition** | **767**, of 1,047 |",
    "No criterion was attached in Batches 40 to 43, the custodian's decision each time",
    "**Nothing here is independently reviewed.**", "`NeverBelowAFinding` and `WeighedOnlyIfAsked` in a module",
    "The editor's first slice is built, with no helper, and the console is not",
)
# the figures ADR-0086's tile quotes (ADR-0086 R4)
PROOFS_1215 = {"NormFold": "1,283", "NormFoldNorms": "688"}
# the figures the two tiles quote (ADR-0080 R4, R5; ADR-0081 R2, R3)
PROOFS_1202 = {80: ("spec/Planting.tla", "spec/Planting_proof.tla", 829),
               81: ("spec/DualCoupling.tla", "spec/DualCoupling_proof.tla", 424)}
# ADR-0081 §9 ⟨R4⟩, on the three rows of REVPENDING_1202, which the paragraph under the table repeats
REVPENDING_SAID = ("ADR-0039 R6 (on ⟨A3⟩'s workflow clause), ADR-0037 R6 (§5's one pair) and ADR-0024 R3 (on ⟨A4⟩'s "
                   "alternation)")
_ALONE = re.compile(r"\*\*(A\d+)\*\*, drafted \d{4}\.\d\d\.\d\d(?:, dependent on ADR-0046 A4 \(pending\))?: (.*?), "
                    r"marked inline and not applied")
_PEND = re.compile(r"\*\*(A\d+)\*\*, drafted \d{4}\.\d\d\.\d\d(?: \([^)]*\))?, dependent on ADR-(\d{4})"
                   r"(?: and ADR-\d{4})? \(Proposed\)(?:: (.*?), marked inline and not applied)?")


def _need(cond, what):
    if not cond:
        raise M.CorpusError(f"{ID}: {what}")


def _flat(s):
    return re.sub(r"\s+", " ", s).strip()


def _records(pin):
    return sorted(f for f in pin.files if re.fullmatch(r"decisions/ADR-\d{4}\.md", f))


def _pending(text, rel):
    """The amendments a record's Pending line names as dependent on a Proposed record: [(id, on, what)]."""
    m = re.search(r"^\*\*Pending:\*\* (.*?)(?=\n\*\*[A-Z]|\n\n)", text, re.S | re.M)
    if not m:
        return []
    return [(a, int(on), what) for a, on, what in _PEND.findall(_flat(m.group(1)))]


def _counts(pin):
    """Counted from each record's Status line and Pending line at a commit."""
    n = {"files": 0, "accepted": 0, "provisional": 0, "proposed": 0, "superseded": 0, "tombstone": 0, "pending": 0}
    for rel in _records(pin):
        t = pin.text(rel)
        m = re.search(r"^\*\*Status:\*\* (.*)$", t, re.M)
        _need(m, f"{rel} has no Status line")
        st = m.group(1)
        kind = st.split()[0].lower()
        _need(kind in n, f"{rel}: a Status line this diagram does not expect, {st[:60]!r}")
        n["files"] += 1
        n[kind] += 1
        n["provisional"] += kind == "accepted" and "· provisional ·" in st
        n["pending"] += len(_pending(t, rel))
    return n


def _header(n):
    """ADR-n's header fields, from its title to the first rule: {field: text}, wrapped lines joined."""
    rel = f"decisions/ADR-{n:04d}.md"
    m = re.search(r"^# ADR-\d{4} — (.*?)\n\n(.*?)\n\n---\n", M.text(rel), re.S | re.M)
    _need(m, f"{rel}: no header between the title and the first rule")
    fields = {k: _flat(v) for k, v in re.findall(r"^\*\*([A-Za-z ]+):\*\* (.*?)(?=\n\*\*[A-Za-z ]+:\*\* |\Z)",
                                                 m.group(2), re.S | re.M)}
    return m.group(1), fields


def _named(field):
    """The records a header field names, struck text left out."""
    return tuple(sorted({int(x) for x in re.findall(r"ADR-(\d{4})", re.sub(r"~~.*?~~", "", field))}))


def _named_ranges(field):
    """As _named, with "ADR-0059 to ADR-0063" read as every record from the first to the second."""
    field = re.sub(r"~~.*?~~", "", field)
    out = {int(x) for x in re.findall(r"ADR-(\d{4})", field)}
    for a, b in re.findall(r"ADR-(\d{4}) to ADR-(\d{4})", field):
        out |= set(range(int(a), int(b) + 1))
    return tuple(sorted(out))


def _check():
    """Compare what is drawn of ADR-0078 to ADR-0086, and the counts, with the files at the pin. Returns what each
    pending amendment would change, in its Pending line's words: {(record, id): text}."""
    pin = M.pin()
    # the index
    idx = M.text("decisions/README.md")
    rows = re.findall(r"^\| \[?ADR-(\d{4})\]?(?:\([^)]*\))? \| (.*?) \| (.*?) \| (.*?)\|$", idx, re.M)
    cells = {int(n): (t, s) for n, t, s, _ in rows}
    _need({n for n in cells if n > 77} == set(INDEX_1202) | set(INDEX_1204) | set(INDEX_1215),
          "decisions/README.md lists records after "
          f"ADR-0077 other than INDEX_1202's, INDEX_1204's and INDEX_1215's: {sorted(n for n in cells if n > 77)}; re-read the index")
    for n, want in INDEX_1204.items():
        _need(cells[n] == want, f"decisions/README.md's row for ADR-{n:04d} is not as recorded: {cells[n]!r}")
        _need(R[n][1] == "proposed" and R[n][2] == "" and "confirmation required" not in want[1]
              and "no confirmation criterion on the drafter's reading" in want[1],
              f"ADR-{n:04d}'s tile has a marker, or its index row now names a criterion")
    for n, want in INDEX_1215.items():
        _need(cells[n] == want, f"decisions/README.md's row for ADR-{n:04d} is not as recorded: {cells[n]!r}")
        named = re.findall(r"confirmation required: (C\d)", want[1])
        _need(R[n][1] == "proposed" and named == ([R[n][2]] if R[n][2] else [])
              and "left to ratification" in want[1] and "left to ratification" in R[n][4],
              f"ADR-{n:04d}'s tile marker {R[n][2]!r} is not what its index row requires, {named}")
    # every Proposed tile's marker names the criteria its row gives, and only those
    for n, (_, st) in cells.items():
        if not st.startswith("Proposed"):
            continue
        m = re.search(r"confirmation required: (.*?)(?: on the drafter's reading.*)?$", st)
        want = sorted(set(re.findall(r"C\d", m.group(1)))) if m else []
        _need(sorted(set(re.findall(r"C\d", R[n][2]))) == want,
              f"ADR-{n:04d}'s tile marker {R[n][2]!r} is not its index row's criteria, {st!r}")
    for n, want in INDEX_1202.items():
        _need(cells[n] == want, f"decisions/README.md's row for ADR-{n:04d} is not as recorded: {cells[n]!r}")
        if n in BATCH_42:
            _need(R[n][1] == "accepted" and R[n][2] == "" and "confirmation required" not in want[1]
                  and want[1].startswith("Accepted (genesis) · Batch 42, 2026.12.14"),
                  f"ADR-{n:04d}'s tile or index row is not Accepted in Batch 42 with no criterion")
            continue
        _need(R[n][1] == "proposed" and want[1].endswith("confirmation required: " + R[n][2]),
              f"ADR-{n:04d}'s tile marker {R[n][2]!r} is not the index row's criteria")
    got = {"rows": len(rows), "accepted": sum(s.startswith("Accepted") for _, s in cells.values()),
           "confirmation": sum(s.startswith("Accepted") and "confirmation required" in s for _, s in cells.values()),
           "proposed": sum(s.startswith("Proposed") for _, s in cells.values()),
           "after G13": sum("after G13" in s for _, s in cells.values())}
    _need(got == INDEX_COUNTS, f"decisions/README.md counts {got}, recorded {INDEX_COUNTS}")
    _need("| Status at G13 |" in idx, "decisions/README.md's status column is no longer headed 'Status at G13'")
    # the files, at G12's pin and at this one
    _need(set(R) - {14} == {int(f[14:18]) for f in _records(pin)}, "the tiles are not the record files at the pin")
    for name, at, want in (("lib.PIN_G12", sources.at(lib.PIN_G12), COUNTS_G12), ("the pin", pin, COUNTS_G13)):
        got = _counts(at)
        _need(got == want, f"Status and Pending lines at {name} count {got}, recorded {want}")
    drawn = {"accepted": 0, "provisional": 0, "proposed": 0, "superseded": 0, "tombstone": 0, "reserved": 0}
    for v in R.values():
        drawn[v[1]] += 1
    _need(drawn["accepted"] + drawn["provisional"] == COUNTS_G13["accepted"]
          and drawn["proposed"] == COUNTS_G13["proposed"], f"the tiles' statuses count {drawn}")
    waits = _check_g13(pin, drawn)
    # the two of 2026.12.04: title, Status line, header fields, how the Deployment position begins
    for n in NEW_1204:
        rel = f"decisions/ADR-{n:04d}.md"
        title, f = _header(n)
        _need(title == INDEX_1204[n][0], f"{rel}: its title is not the index row's")
        _need(f.get("Status") == STATUS_1204[n], f"{rel}: Status line is {f.get('Status')!r}")
        _need(f.get("Pending") == "none.", f"{rel}: Pending line is {f.get('Pending')!r}")
        for field, want in HEADER_1204[n].items():
            _need(_named_ranges(f.get(field, "")) == want,
                  f"{rel}: {field!r} names {_named_ranges(f.get(field, ''))}, recorded {want}")
        _need(tuple(int(x) for x in R[n][3].split(", ")) == HEADER_1204[n]["Depends on"],
              f"ADR-{n:04d}'s tile does not list its Depends on line")
        said = re.search(r'"([^"]+)"', OWED_1204[n]).group(1)
        _need(said in re.sub(r"~~.*?~~", "", f.get("Carries a debt against", "")),
              f"{rel}: 'Carries a debt against' no longer says {said!r}, which OWED_1204 quotes")
        _need(f.get("Deployment position", "").startswith(BESIDE_1204), f"{rel}: Deployment position moved")
        _need("no confirmation criterion attaches" in f.get("Status note", ""), f"{rel}: Status note moved")
    # the three drafted 2026.12.14: title, Status line, header fields, what each says of the criteria, the figures
    for n in NEW_1215:
        rel = f"decisions/ADR-{n:04d}.md"
        title, f = _header(n)
        _need(title == INDEX_1215[n][0], f"{rel}: its title is not the index row's")
        _need(f.get("Status") == STATUS_1215[n], f"{rel}: Status line is {f.get('Status')!r}")
        _need(f.get("Pending") == "none.", f"{rel}: Pending line is {f.get('Pending')!r}")
        for field, want in HEADER_1215[n].items():
            _need(_named_ranges(f.get(field, "")) == want,
                  f"{rel}: {field!r} names {_named_ranges(f.get(field, ''))}, recorded {want}")
        _need(tuple(int(x) for x in R[n][3].split(", ")) == HEADER_1215[n]["Depends on"],
              f"ADR-{n:04d}'s tile does not list its Depends on line")
        said = re.search(r'"([^"]+)"', OWED_1215).group(1)
        _need(said in re.sub(r"~~.*?~~", "", f.get("Carries a debt against", "")),
              f"{rel}: 'Carries a debt against' no longer says {said!r}, which OWED_1215 quotes")
        _need(f.get("Deployment position", "").startswith("Archetype."), f"{rel}: Deployment position is not Archetype")
        _need(CRITERIA_1215[n] in re.sub(r"~~.*?~~", "", f.get("Status note", "")), f"{rel}: Status note moved")
        _need(not re.findall(r"^\| R\d+ \| ", M.text(rel), re.M) or n in LAST_R, f"{rel} has an R row; record it in LAST_R")
    t = _flat(M.text("decisions/ADR-0086.md"))
    for m, obl in PROOFS_1215.items():
        _need(f"`spec/{m}_proof.tla` (" in t and re.search(rf"`spec/{m}-proof-results-[0-9.]+txt` \(`[0-9a-f]+`\): {obl} "
              r"obligations, every one proved", t) and f"spec/{m}_proof.tla" in pin.files,
              f"ADR-0086 §10 does not say spec/{m}_proof.tla proves {obl} obligations, or the module is not tracked")
        _need(f"`{m}.tla`" in R[86][4] and obl in R[86][4], "ADR-0086's tile and PROOFS_1215")
    # each of the four: Status line, header fields, the last revision, the figures
    for n in NEW_1202:
        rel = f"decisions/ADR-{n:04d}.md"
        title, f = _header(n)
        _need(title == INDEX_1202[n][0], f"{rel}: its title is not the index row's")
        _need(f.get("Status") == STATUS_1202[n], f"{rel}: Status line is {f.get('Status')!r}")
        _need(f.get("Pending") == "none.", f"{rel}: Pending line is {f.get('Pending')!r}")
        for field, want in HEADER_1202[n].items():
            _need(_named(f.get(field, "")) == want,
                  f"{rel}: {field!r} names {_named(f.get(field, ''))}, recorded {want}")
        _need(tuple(int(x) for x in R[n][3].split(", ")) == HEADER_1202[n]["Depends on"],
              f"ADR-{n:04d}'s tile does not list its Depends on line")
        said = re.search(r'"([^"]+)"', OWED_1202[n])
        _need(not said or said.group(1) in re.sub(r"~~.*?~~", "", f.get("Carries a debt against", "")),
              f"{rel}: 'Carries a debt against' no longer says {said and said.group(1)!r}, which OWED_1202 quotes")
    for n, (mod, proof, obl) in PROOFS_1202.items():
        t = _flat(M.text(f"decisions/ADR-{n:04d}.md"))
        _need(f"`{mod}`" in t and re.search(rf"`{re.escape(proof)}`, {obl} obligations, all proved", t)
              and mod in pin.files and proof in pin.files,
              f"ADR-{n:04d}'s History does not say {proof} proves {obl} obligations, or a module is not tracked")
        _need(f"{obl} obligations" in R[n][4] and f"`{mod[5:]}`" in R[n][4], f"ADR-{n:04d}'s tile and PROOFS_1202")
    for n in (80, 81):
        _need(_header(n)[1].get("Deployment position", "").startswith("Archetype."),
              f"ADR-{n:04d}: Deployment position is not Archetype")
    for n, want in LAST_R.items():
        rs = re.findall(r"^\| (R\d+) \| ", M.text(f"decisions/ADR-{n:04d}.md"), re.M)
        _need(rs and rs[-1] == want, f"ADR-{n:04d}: the last R row is {rs[-1:]}, recorded {want}")
    # pending amendments and revisions in place, over every record
    pend, inplace, what = ({n: [] for n in NEW_1202 + NEW_1204 + NEW_1215},
                           {n: [] for n in NEW_1202 + NEW_1204 + NEW_1215}, {})
    revpend = []
    for rel in _records(pin):
        t = M.text(rel)
        rec = rel[10:18]
        for a, on, w in _pending(t, rel):
            if on in pend:
                _need(w, f"{rel}: pending {a} does not say what it would change")
                pend[on].append((rec, a))
                what[(rec, a)] = w
                _need(re.search(rf"\[\[amber\|[A0-9, ]*\b{a}\b[A0-9, ]* pending\]\]", R[int(rec[4:])][4]),
                      f"{rec}'s tile does not mark {a} pending")
                _need(re.search(rf"^\| {a} \| Amendment \(dependent\) \| ", t, re.M),
                      f"{rel}: no History row for the pending {a}")
        for r, on in re.findall(r"^\| (R\d+) \| Revision \(dependent on ADR-(\d{4}), Proposed\) \| ", t, re.M):
            if int(on) in inplace:
                inplace[int(on)].append((rec, r))
        for r, a in re.findall(r"^\| (R\d+) \| Revision \(to pending (A\d+)\) \| ", t, re.M):
            revpend.append((rec, r, a))
    for n in NEW_1204 + NEW_1215:
        _need(not pend[n] and not inplace[n], f"ADR-{n:04d} now has an entry on another record: {pend[n]}, "
              f"{inplace[n]}; the diagram says it has none")
    for n in NEW_1202:
        _need(tuple(sorted(pend[n])) == PENDING_1202[n],
              f"pending on ADR-{n:04d}: {sorted(pend[n])}")
        _need(tuple(sorted(inplace[n], key=lambda x: (x[0], int(x[1][1:])))) == INPLACE_1202[n],
              f"revisions in place dependent on ADR-{n:04d}: {sorted(inplace[n])}")
    for n in NEW_1202:
        mine = tuple(x for x in sorted(revpend) if (x[0], x[2]) in PENDING_1202[n])
        _need(mine == REVPENDING_1202[n], f"History rows 'Revision (to pending An)' for an amendment pending on "
              f"ADR-{n:04d} are {mine}, recorded {REVPENDING_1202[n]}: read each row, and say what it is")
    _need(REVPENDING_SAID in _flat(re.sub(r"~~.*?~~", "", M.text("decisions/ADR-0081.md"), flags=re.S)),
          "decisions/ADR-0081.md §9 no longer says of its three revisions to pending entries what H2 repeats")
    _need(sum(len(v) for v in PENDING_1202.values()) == COUNTS_G13["pending"] - COUNTS_G12["pending"],
          "the pending amendments since G12 are not the difference of the two counts")
    # the Proposed records drawn at G12 and revised since, whose tiles follow G13 §1.1
    out = M._git("diff", "--name-only", lib.PIN_G12, pin.commit, "--", "decisions")
    moved = {int(x[14:18]) for x in out.split() if re.fullmatch(r"decisions/ADR-\d{4}\.md", x)}
    _need({n for n in moved if R[n][1] == "proposed" and n not in NEW_1202 + NEW_1204 + NEW_1215} == set(REVISED_SINCE_G12),
          f"Proposed records moved since lib.PIN_G12: {sorted(moved)}")
    g12 = sources.at(lib.PIN_G12)
    for n in sorted(set(R) - {14} - set(NEW_1202) - set(NEW_1204) - set(NEW_1215)):
        rel = f"decisions/ADR-{n:04d}.md"
        a, b = (re.search(r"^\*\*Status:\*\* .*$", x.text(rel), re.M).group(0) for x in (g12, pin))
        if n in BATCH_41 or n in BATCH_42_ENTRIES:
            bn = "41" if n in BATCH_41 else "42"
            tags, kind = (BATCH_41 if n in BATCH_41 else BATCH_42_ENTRIES)[n]
            t = pin.text(rel)
            _need(b == a + f" ⟨B{bn}⟩" + (" ⟨B43⟩" if n in BATCH_43 else ""), f"{rel}: Batch {bn} did more to its Status line than add its mark")
            _need(re.search(rf"^\| B{bn} \| {re.escape(kind)} \| \*\*{' and '.join(tags)} ratified 2026\.12\.14\*\* ",
                            t, re.M), f"{rel}: no B{bn} row of kind {kind!r} ratifying {tags}")
            m = re.search(r"^\*\*Pending:\*\* (.*?)(?=\n\*\*[A-Z]|\n\n)", t, re.S | re.M)
            _need(m and f"ratified 2026.12.14 (Batch {bn})" in _flat(m.group(1))
                  and not any(f"**{x}**" in m.group(1) for x in tags),
                  f"{rel}: its Pending line does not have {tags} ratified in Batch {bn}")
            for x in tags:
                _need(re.search(rf"^\| {x} \| .*\| \*\*Applied\*\* ⟨B{bn}⟩ ", t, re.M), f"{rel}: {x}'s row is not Applied")
            _need(f"(B{bn}" in R[n][4] and not any(f"{x} pending" in R[n][4] for x in tags),
                  f"ADR-{n:04d}'s tile does not give {tags} their batch")
            if bn == "41":
                named = BATCH_42_NAMED.get(n)
                _need(t.count("Batch 42") == (1 if named else 0) and (not named or named in t) and "⟨B42⟩" not in t,
                      f"{rel} names a Batch 42 other than as recorded")
            continue
        _need(a == b, f"{rel}: its Status line changed since lib.PIN_G12, and the diagram says none did but by a batch drawn here")
        _need("Batch 41" not in pin.text(rel) and "⟨B41⟩" not in pin.text(rel),
              f"{rel} names a Batch 41, and the diagram draws that batch on ADR-0033 and ADR-0037 alone")
    # Batch 43: the one amendment it ratified, and no other record
    for n in sorted(set(R) - {14}):
        rel = f"decisions/ADR-{n:04d}.md"
        t = pin.text(rel)
        if n not in BATCH_43:
            _need("Batch 43" not in t and "⟨B43⟩" not in t, f"{rel} names a Batch 43, and the diagram draws that batch on ADR-0033 alone")
            continue
        x = BATCH_43[n]
        _need(re.search(rf"^\| B43 \| Ratification \| \*\*{x} ratified 2026\.12\.16\*\* .*in Batch 43, alone", t, re.M),
              f"{rel}: no B43 row ratifying {x} alone")
        m = re.search(r"^\*\*Pending:\*\* (.*?)(?=\n\*\*[A-Z]|\n\n)", t, re.S | re.M)
        _need(m and "ratified 2026.12.16 (Batch 43), alone" in _flat(m.group(1)) and f"**{x}**" not in m.group(1),
              f"{rel}: its Pending line does not have {x} ratified in Batch 43")
        _need(re.search(rf"^\| {x} \| .*\| \*\*Applied\*\* ⟨B43⟩ ", t, re.M), f"{rel}: {x}'s row is not Applied")
        _need(f"{x} (B43" in R[n][4] and f"{x} pending" not in R[n][4], f"ADR-{n:04d}'s tile does not give {x} its batch")
    # Batch 42: the two records it ratified, their dependent entries, and no other record
    for n, (rev, said) in BATCH_42.items():
        t = pin.text(f"decisions/ADR-{n:04d}.md")
        _need(re.search(r"^\| B42 \| Ratification \| \*\*Ratified 2026\.12\.14\*\* by the genesis custodian "
                        r"\(ADR-0029 §2\), in Batch 42, " + re.escape(said) + r".*\| \*\*Accepted \(genesis\)\*\* \|$",
                        t, re.M), f"ADR-{n:04d}: no B42 row ratifying it at {rev}, {said!r}")
        _need("**No confirmation is required, by the custodian's decision.**" in t
              and "**Two residuals are carried**" in _flat(t), f"ADR-{n:04d}: its Status note moved; re-read it")
    en, er = BATCH_42_ENTRY
    _need(re.search(rf"^\| {er} \| Revision before ratification \(dependent on ADR-0079\) \| ",
                    pin.text(f"decisions/ADR-{en:04d}.md"), re.M), f"ADR-{en:04d}: no row {er} dependent on ADR-0079")
    for n in sorted(set(R) - {14} - set(BATCH_42) - set(BATCH_42_ENTRIES) - set(BATCH_41)):
        _need("Batch 42" not in pin.text(f"decisions/ADR-{n:04d}.md") and "⟨B42⟩" not in pin.text(f"decisions/ADR-{n:04d}.md"),
              f"ADR-{n:04d} names a Batch 42, and the diagram draws that batch on ADR-0078, ADR-0079 and ADR-0029 alone")
    accepted_moved = {n for n in moved if R[n][1] != "proposed"}
    for n, a, said in ALONE_1208:
        rel = f"decisions/ADR-{n:04d}.md"
        t = pin.text(rel)
        m = re.search(r"^\*\*Pending:\*\* (.*?)(?=\n\*\*[A-Z]|\n\n)", t, re.S | re.M)
        _need(m and _flat(said) in _flat(m.group(1)), f"{rel}: its Pending line no longer names {a} as H2 quotes it")
        _need(re.search(rf"^\| {a} \| Amendment( \(dependent\))? \| ", t, re.M), f"{rel}: no History row for the pending {a}")
        _need(re.search(rf"\[\[amber\|{a} pending\]\]", R[n][4]), f"ADR-{n:04d}'s tile does not mark {a} pending")
        w = dict(_ALONE.findall(_flat(m.group(1)))).get(a)
        _need(w, f"{rel}: pending {a} does not say what it would change")
        what[(f"ADR-{n:04d}", a)] = w
        _need(n in accepted_moved, f"{rel} has not moved since lib.PIN_G12, and H2 draws {a} pending on it")
    _need(accepted_moved == {int(r[4:]) for v in PENDING_1202.values() for r, _ in v} | {n for n, _, _ in ALONE_1208}
          | set(BATCH_41) | set(BATCH_42) | set(BATCH_42_ENTRIES) | set(BATCH_43),
          f"accepted records moved since lib.PIN_G12 other than by a pending amendment drawn here: {accepted_moved}")
    return what, waits


def _amendments(cell):
    """The amendments a cell of G13 §1.1 lists: "ADR-0033 A16 and A17" is two. {(record, id)}."""
    out, rec = set(), None
    for x in re.findall(r"ADR-\d{4}|\bA\d+\b", re.sub(r", dependent on.*", "", cell)):
        if x.startswith("ADR"):
            rec = x
        else:
            out.add((rec, x))
    return out


def _check_g13(pin, drawn):
    """G13 against the tiles and the records: §1's batches, §1.1's counts, what each pending amendment waits on, and the
    sentences repeated here. Returns the rows of §1.1's second table, as the checkpoint has them."""
    t = M.text(G13)
    flat = _flat(t)
    for said in SAID_G13 + (REVISED_SAID,):
        _need(said in flat, f"{G13} no longer says {said!r}")
    one = re.search(r"^## 1\. .*?(?=^### 1\.1 )", t, re.S | re.M).group(0)
    _need(re.findall(r"^\| \*\*(\d+) · .*?\*\* \| (\S+) \| ", one, re.M)
          == [("40", "2026.11.17"), ("41", "2026.12.14"), ("42", "2026.12.14"), ("43", "2026.12.16")],
          f"{G13} §1's batches are not the four drawn")
    sec = re.search(r"^### 1\.1 .*?(?=^### 1\.2 )", t, re.S | re.M).group(0)
    rows = [(a.replace("**", ""), int(n.replace("**", "")), _flat(x))
            for a, n, x in re.findall(r"^\| (.*?) \| (\**\d+\**) \| (.*?) \|$", sec, re.M)]
    st, waits = rows[:len(STATUS_G13)], rows[len(STATUS_G13):]
    _need({a: n for a, n, _ in st} == STATUS_G13, f"{G13} §1.1 counts {[(a, n) for a, n, _ in st]}")
    _need(STATUS_G13["Accepted (genesis)"] + STATUS_G13["Accepted (genesis) · confirmation required"] == drawn["accepted"]
          and all(drawn[k] == STATUS_G13[v] for k, v in (
              ("provisional", "Accepted (genesis) · provisional (confirmation required)"), ("proposed", "Proposed"),
              ("superseded", "Superseded"), ("tombstone", "Tombstone"), ("reserved", "Reserved, no file"))),
          f"the tiles' statuses count {drawn}, and {G13} §1.1 has {STATUS_G13}")
    plain = {n for n, v in R.items() if v[1] == "accepted" and not re.search(r"C\d", v[2])}
    _need(plain == {int(x) for x in re.findall(r"\b(\d{4})\b", st[0][2])},
          f"{G13} §1.1 lists other records without a marker than the tiles: {sorted(plain)}")
    _need(tuple((a, n) for a, n, _ in waits) == tuple(w[:2] for w in WAITS_G13),
          f"{G13} §1.1's pending amendments wait on {[(a, n) for a, n, _ in waits]}")
    by = {}
    for rel in _records(pin):
        for a, on, _ in _pending(M.text(rel), rel):
            by.setdefault(on, set()).add((rel[10:18], a))
    by[None] = {(f"ADR-{n:04d}", a) for n, a, _ in ALONE_1208}
    for (_, n, on), (_, _, x) in zip(WAITS_G13, waits):
        _need(_amendments(x) == by.pop(on, None) and len(_amendments(x)) == n,
              f"{G13} §1.1 lists {x!r} as waiting on {on}, and the Pending lines say otherwise")
    _need(not by, f"amendments are pending on records G13 §1.1 does not list: {by}")
    return waits

# rows of regions: (label, accent, ncols, [ids in grid order, None for an empty slot])
ROWS = [
    [("Authority and bootstrap", "brown", 5, [25, 26, 24, 27, 29]),
     ("Deployment variation", "violet", 1, [23]),
     ("Reference, trusted base and method", "teal", 2, [46, 45, 53, 33])],
    [("Domains, membrane and Build alphabet (B1–B3)", "teal", 5, [1, 2, 7, 15, 22]),
     ("Run", "green", 4, [40, 41, 42, 43])],
    [("Policy and floors", "blue", 4, [10, 12, 30, 44, 13, 6, 9, 14]),
     ("Record, transport and erasure", "grey", 3, [4, 3, 20, 28, 21, 5]),
     ("Lease, time and confinement", "amber", 2, [31, 32, 34, 36])],
    [("Seats, cells and detection", "pink", 3, [8, 38, 39, 11, 37, 51]),
     ("Persona and model", "violet", 3, [16, 17, 19, 18, 35, None])],
    [("Ingress: labels, the tool list, the entry", "teal", 3, [47, 48, 49]),
     ("People in seats: operators and break-glass", "brown", 2, [50, 52]),
     ("Workflows (Proposed)", "amber", 2, [54, 55])],
    # drafted after G11 (G12 §1.1): every tile Proposed, none in force
    [("User scope (Proposed)", "amber", 1, [56]),
     ("The specification graph (Proposed)", "amber", 2, [57, 58]),
     ("Pipeline, lifecycle and the prover's image (Proposed)", "amber", 3, [69, 70, 77])],
    [("Command-chain overlay: an overlay, not the archetype (Proposed; each Status note, ⟨Q11⟩)", "amber", 5,
      [59, 60, 61, 62, 63, 64, 65, 66, 67, 68]),
     ("User documentation and the archive of record (Proposed)", "amber", 3, [71, 72, 73, 74, 75, 76])],
    # drafted since G12 (2026.11.28 to 2026.12.02): ADR-0078 and ADR-0079 Accepted in Batch 42, the other two Proposed
    [("The findings ledger and its dispositions (Accepted, Batch 42)", "blue", 2, [78, 79]),
     ("Observers: planted records; two to a cell, three lineages (Proposed)", "amber", 2, [80, 81])],
    # drafted 2026.12.04: both Proposed, neither in force
    [("Tools beside the pattern: the workflow editor, the lease console (Proposed)", "amber", 2,
      [82, 83])],
    # drafted 2026.12.14: all Proposed, none in force
    [("The norm hierarchy: a finding's label, the grades, the history folded (Proposed)", "amber", 3,
      [84, 85, 86])],
]

# edges drawn under a tile row: (src, dst, kind) — kind: dep | sup | rev
UNDER = [
    (26, 25, "dep"), (24, 25, "dep"), (24, 26, "dep"), (27, 25, "dep"), (27, 26, "dep"),
    (29, 24, "dep"), (29, 25, "dep"), (29, 26, "dep"), (29, 27, "dep"), (46, 45, "dep"), (53, 33, "dep"),
    (41, 40, "dep"), (42, 40, "dep"), (43, 40, "dep"), (43, 42, "dep"),
    (30, 10, "dep"), (30, 12, "dep"), (44, 30, "dep"),
    (20, 4, "dep"), (20, 3, "dep"),
    (31, 32, "dep"), (32, 31, "dep"),
    (36, 34, "dep"),
    (38, 8, "sup"), (39, 38, "dep"),
    (17, 16, "dep"), (19, 16, "dep"),
    (37, 18, "rev"),
    (51, 37, "dep"),
    (52, 50, "dep"),
    (55, 54, "dep"),
    # drafted after G11: each record's "Depends on" line, where both sit in the same tile row
    (58, 57, "dep"), (77, 69, "dep"), (72, 71, "dep"), (73, 71, "dep"), (73, 72, "dep"),
    (75, 74, "dep"), (76, 74, "dep"), (76, 75, "dep"),
    (60, 59, "dep"), (61, 59, "dep"), (61, 60, "dep"), (62, 59, "dep"), (62, 60, "dep"), (62, 61, "dep"),
    (63, 59, "dep"), (63, 60, "dep"), (63, 62, "dep"),
    (66, 64, "dep"), (67, 64, "dep"), (67, 65, "dep"), (67, 66, "dep"),
    (68, 64, "dep"), (68, 65, "dep"), (68, 66, "dep"), (68, 67, "dep"),
    # drafted since G12: ADR-0079 depends on ADR-0078; ADR-0080 and ADR-0081 only relate to each other, so no edge;
    # ADR-0082 and ADR-0083 are companions and neither depends on the other, so no edge; nor does any of ADR-0084 to ADR-0086
    (79, 78, "dep"),
]
EDGE = {"dep": ("blue", None, 1.6), "sup": ("grey", None, 3.0), "rev": ("red", "7 5", 2.4)}


def build():
    what, waits = _check()
    c = Canvas(ID, "The decision records, ADR-0001 to ADR-0086, by area",
               "Every record with its status and confirmation markers at G13 (2026.12.16), and its amendments since G9, "
               "pending ones in amber. Solid blue edges are dependencies taken from each record's \"Depends on\" line, drawn "
               "where both records sit in the same row of tiles (every tile lists its full line); the grey edge is the one "
               "supersession; red dashed edges are the reversals in effect (ToO rev 17 §8.3) and ADR-0040's. The "
               "twenty-two records drafted between G11 and G12 are the sixth and seventh bands, and the nine drafted "
               "since G12 the three lowest. Of those thirty-one, ADR-0078 and ADR-0079 are Accepted, by Batch 42, and "
               "the rest are Proposed and not in force.",
               3600, "G13 (What changed), §1 (the Batch table, and what was not ratified), §1.1, §1.2, §2.6, §3, §4, §6, §7 items 111, 113, "
               "117, 125, 126, 127 and 131, §8; FL-0759; decisions/README.md (the index at G13, its rows and its counts); G10 §1, §1.2, "
               "§5, §6; G11 §1, §1.1, §1.2, §4, §6; G12 §0, §1 (Batches 38 and 39), §1.1, §6; ToO rev 17 §0, §8.3, §9; "
               "ADR-0029 A4 (the provisional status); ADR-0026 W1; the Status, Status note, Pending, Depends on, "
               "Supersedes, Amends, Revises, Narrows and Split from lines of every record, and the History tables of every "
               "record amended or drafted since G9; the Deployment position, Companions, Relates to and Carries a debt "
               "against lines of ADR-0078 to ADR-0086; ADR-0033 B40, B41 and B43; ADR-0037 B41; ADR-0029, ADR-0078 and "
               "ADR-0079 B42; ADR-0081 §9; ADR-0085 §9; ADR-0086 §10; ADR-0018 Status note on 0037 §3; ADR-0023 Status note; "
               "ADR-0038 Supersedes; ADR-0040 Status note; and, for what has changed since G12, the Status and Pending "
               f"lines of every record at {lib.PIN_G12[:7]} and at {lib.PIN_LINKS[:7]}")
    c.note = lib.AMENDED_1217
    X0 = c.x0
    tw, ig, rp = 330, 20, 22       # tile width, inner gap, region padding
    rgap, band_gap = 60, 110
    lane = 15
    y = c.y + 30

    def tile_body(i):
        t, st, ex, dep, note = R[i]
        body = []
        if note:
            body.append(note)
        if dep:
            body.append(f"[[faint|Depends on]] {dep}")
        return t, st, ex, body

    def measure(i):
        t, st, ex, body = tile_body(i)
        key = st if st in ("accepted", "provisional", "proposed", "superseded") else None
        return c.card(0, 0, tw, f"ADR-{i:04d}", body, draw=False, sub=t, status=key, status_extra=ex, size=13,
                      bullets=False, tsize=17, pad=13, lead=17.5)
    TH = max(measure(i) for i in R)

    # lanes needed per (band, tile-row)
    pos = {}
    loc = {}
    for b, row in enumerate(ROWS):
        for label, acc, nc, ids in row:
            for k, i in enumerate(ids):
                if i is not None:
                    loc[i] = (b, k // nc)
    lanes_needed = {}
    for s, d, _ in UNDER:
        key = loc[s]
        assert key == loc[d], (s, d)
        lanes_needed[key] = lanes_needed.get(key, 0) + 1

    chx = c.x1 - 26          # the right-hand channel of the long edges

    def right_of(b):
        used = sum(nc * tw + (nc - 1) * ig + 2 * rp for _, _, nc, _ in ROWS[b]) + rgap * len(ROWS[b])
        return X0 + used, chx - 70 - (X0 + used)

    def legend_block(lx, ly, gw):
        """The tile key and the edge legend, right of the band of ADR-0047 to 0055. Returns its bottom."""
        h1 = c.card(lx, ly, gw, "Reading a tile", [
            "Tile colour is status: [[blue|blue]] Accepted (genesis), [[red|red]] Accepted with a confirmation marker "
            "(C1–C4, ADR-0029 §4), [[blue|dashed blue]] Accepted · **provisional** (ADR-0029 A4: in force, subject to "
            "redesign, confirmation required), [[amber|amber]] Proposed, [[grey|grey]] superseded, tombstone or "
            "reserved.",
            "\"bootstrap set\": ADR-0024 to 0027, which cannot carry a marker (ADR-0029 §4); three of them hold a "
            "provisional amendment, which the genesis attestation must name (G11 §1.2; ToO rev 17 §9).",
            "\"§1–§5, §7, §8\": ratified in part; ADR-0022 §6 stays Proposed. ADR-0042 is whole since Batch 30.",
            "On a Proposed tile the marker is the criterion its Status note claims on the drafter's reading, not a "
            "ratification. ADR-0059 to 0068 are an overlay, not the archetype: a deployment with one plane takes "
            "nothing from them (each Status note).",
            "A note names amendments since G9 with their batch (G10 §6, G11 §6, G12 §6, G13 §6). Those marked "
            "[[amber|pending]] are the twenty-eight of G13 §1.1, none of them in force: the accepted text stands. The table "
            "above this card says what each waits on, and the thirteen drafted since G12 are listed beside the band of "
            "ADR-0080 and ADR-0081.",
        ], accent="grey", size=13.5, bullets=True)
        h2 = c.legend(lx, ly + h1 + 18, [("arrow", "blue", "depends on"), ("arrow", "grey", "supersedes"),
                                          ("arrow", "red", "reverses in effect", "7 5")], title="Edges", maxw=gw)
        return ly + h1 + 18 + h2

    # what sits right of a band: G13's counts (band 3), the key (band 4), the batches since G11 (band 5), and what the
    # headers of the records drafted since G12 name (bands 7 to 9)
    SIDE = {4: legend_block, 5: lambda lx, ly, gw: batches_block(c, lx, ly, gw),
            3: lambda lx, ly, gw: counts_block(c, lx, ly, gw, waits),
            7: lambda lx, ly, gw: since_g12_block(c, lx, ly, gw, what),
            8: lambda lx, ly, gw: on_1204_block(c, lx, ly, gw),
            9: lambda lx, ly, gw: on_1215_block(c, lx, ly, gw)}

    band_tops, band_bottoms = [], []
    for b, row in enumerate(ROWS):
        nrows = max(math.ceil(len(ids) / nc) for _, _, nc, ids in row)
        row_y = []
        cy = y + 36
        for r in range(nrows):
            row_y.append(cy)
            cy += TH + (lanes_needed.get((b, r), 0) * lane + 24 if lanes_needed.get((b, r)) else 0) + 22
        bottom = cy + 4
        x = X0
        for label, acc, nc, ids in row:
            rw = nc * tw + (nc - 1) * ig + 2 * rp
            nr = math.ceil(len(ids) / nc)
            c.region(x, y, rw, bottom - y, label, acc, dash=None, sw=2.2, size=15)
            for k, i in enumerate(ids):
                if i is None:
                    continue
                tx = x + rp + (k % nc) * (tw + ig)
                ty = row_y[k // nc]
                pos[i] = (tx, ty)
                t, st, ex, body = tile_body(i)
                if st in ("accepted", "provisional", "proposed", "superseded"):
                    acc_t = {"accepted": "blue", "provisional": "blue", "proposed": "amber",
                             "superseded": "grey"}[st]
                    if st == "accepted" and ex and ex != "bootstrap set" and not ex.startswith("§"):
                        acc_t = "red"
                    if st == "accepted" and ex.startswith("§"):
                        acc_t = "red" if "C" in ex else "blue"
                    c.card(tx, ty, tw, f"ADR-{i:04d}", body, accent=acc_t, h=TH, sub=t, status=st, status_extra=ex,
                           size=13, bullets=False, tsize=17, pad=13, lead=17.5)
                else:
                    lab = "Tombstone" if st == "tombstone" else "Reserved, no file"
                    c.card(tx, ty, tw, f"ADR-{i:04d}", body, accent="grey", h=TH, sub=t, size=13, bullets=False,
                           tsize=17, pad=13, lead=17.5, tint=False, dash="2 3")
                    c.pill(tx + 13 + 90, ty + 12, lab, "grey", 11.5, dash="2 3")
            x += rw + rgap
        band_tops.append(y)
        band_bottoms.append(bottom)
        if b in SIDE:
            # a key or a table sits right of this band and may be taller than it: the next band starts below both
            lx, gw = right_of(b)
            bottom = max(bottom, SIDE[b](lx, y, gw))
        y = bottom + band_gap

    # ---------------------------------------------------------------- edges under tile rows
    ports = {}
    for s, d, _ in UNDER:
        ports[s] = ports.get(s, 0) + 1
        ports[d] = ports.get(d, 0) + 1
    used = {}

    def port(i):
        n = ports[i]
        k = used.get(i, 0)
        used[i] = k + 1
        x0, _ = pos[i]
        return x0 + 40 + (tw - 80) * (k + 0.5) / n

    lane_i = {}
    for s, d, kind in UNDER:
        key = loc[s]
        li = lane_i.get(key, 0)
        lane_i[key] = li + 1
        sx = port(s)
        dx = port(d)
        base = pos[s][1] + TH
        ly = base + 16 + li * lane
        acc, dash, sw = EDGE[kind]
        c.arrow([(sx, base), (sx, ly), (dx, ly), (dx, base + 1)], acc, dash=dash, sw=sw)

    # ---------------------------------------------------------------- long edges
    # 0040 -> 0022, adjacent across the region gap (same band, same tile row)
    x22, y22 = pos[22]
    x40, y40 = pos[40]
    my = y22 + TH * 0.45
    c.arrow([(x40, my), (x22 + tw, my)], "red", dash="7 5", sw=2.4)
    c.label((x40 + x22 + tw) / 2, my - 34, "reverses §5 in effect", "red", 11.5, 80)

    # 0023 -> 0008 and 0023 -> 0017, through the gutters and the right-hand channel
    x23, y23 = pos[23]
    top4 = band_tops[3]
    for n, (dst, xoff) in enumerate([(8, 0.35), (17, 0.65)]):
        sx = x23 + tw * xoff
        gy1 = band_bottoms[0] + 30 + n * 22
        gy2 = top4 - 72 + n * 22
        dx = pos[dst][0] + tw * (0.8 if dst == 8 else 0.5)
        cx = chx - n * 22
        c.arrow([(sx, y23 + TH), (sx, gy1), (cx, gy1), (cx, gy2), (dx, gy2), (dx, pos[dst][1])], "red",
                dash="7 5", sw=2.4)
    c.label(chx - 11, (band_bottoms[0] + top4) / 2, "0023 §5 reverses in effect 0008 scoping and 0017 "
            "ordering-primacy", "red", 12, 170)

    return c


def counts_block(c, lx, ly, gw, waits):
    """Right of the band of seats and Personas: the counts at G13, what the pending amendments wait on (`waits`, the
    checkpoint's rows, read by _check_g13), and the reversals in effect. Returns its bottom."""
    n, o, s = COUNTS_G13, COUNTS_G12, STATUS_G13
    total = n["pending"] + len(ALONE_1208)
    ly += c.card(lx, ly, gw, "Counts at G13 (§1.1)", [
        f"**{n['files']} files**, numbered to 0086: G12's {o['files']} and nine drafted since, ADR-0078 to ADR-0086. One "
        "number, 0014, is reserved and has no file.",
        f"**{n['accepted']} Accepted**: {s['Accepted (genesis)']} with no marker, "
        f"{s['Accepted (genesis) · confirmation required']} confirmation-required, and **{n['provisional']} provisional** "
        "(0050, 0052), which also carry a marker. ADR-0078 and ADR-0079 are the only two to enter force since G12. ADR-0022 "
        "is ratified in part, without its §6. G13 §1.1 also prints \"(in part)\" beside ADR-0018; its record has no such "
        "limit (FL-0759).",
        f"**{n['proposed']} Proposed**, none in force: 0035, 0036, 0051, 0054 to 0077 and 0080 to 0086; and ADR-0022 §6. "
        f"**{n['superseded']} superseded** (0008) · **{n['tombstone']} tombstone** (0011).",
        f"**{total} amendments pending**, marked inline and not applied. Sixteen were pending at G12. One, "
        f"ADR-0033 A19, was ratified in Batch 40; the other {o['pending']} are still pending, and thirteen are new.",
        "**Reversals in effect** (ToO rev 17 §8.3), all by the author alone in genesis: 0008 by 0038 (superseded); "
        "0017's ordering-primacy clause (the superseding record still unwritten); 0018's Reader scope by 0037 §3 (not "
        "superseded). ADR-0069 §7 would reverse ADR-0016 §1's promotion key (its C3): Proposed, not in force, not drawn "
        "as an edge.",
        "**Nothing here is independently reviewed** (G13 §8).",
    ], accent="grey", size=13.5) + 22
    rows = [[f"**{a}**", str(k), x] if on else {"cells": [f"**{a}**", str(k), x], "accent": "red"}
            for (a, k, x), (_, _, on) in zip(waits, WAITS_G13)]
    return ly + c.table(lx, ly, [("The pending amendments wait on", 250, {"bold": True}), ("Count", 60, {}),
                                 ("Amendments (G13 §1.1, the whole table)", gw - 310, {})], rows, size=13, accent="amber")


def batches_block(c, lx, ly, gw):
    """The batches since G11 (G12 §1's table and G13 §1's, each whole), right of the band of
    ADR-0056 to 0058, 0069, 0070 and 0077. Returns its bottom."""
    ly += c.heading(lx, ly, "Batches since G11: 38 and 39 (G12 §1), 40 to 43 (G13 §1)", "ink", 19)
    cw = [136, 62, 236]
    cw.append(gw - sum(cw))
    ly += c.table(lx, ly, [("Batch", cw[0], {"bold": True}), ("Date", cw[1], {}), ("Contents", cw[2], {}),
                           ("Notes", cw[3], {})], [
        ["**38 · A citation**", "11.02", "**ADR-0024 E1**, alone",
         "The human half of correlated review failure is Knight and Leveson's, and the gate's half Moon and Varshney's "
         "(§4.6, Appendix B). Floor fitness has an owner and a time, and no test. No decision text changes. Nothing was "
         "run. ADR-0024 is in the bootstrap set, and no criterion attaches (G12 §1)"],
        ["**39 · The upstream report**", "11.03", "**ADR-0046 A3**; **ADR-0045 A4**, its dependent entry",
         "The two cases are reported upstream as `tlapm` #309 and #310 (2026.10.18). **C4 on A3**, the custodian's "
         "decision. The assistant checked through GitHub's API that the issues exist and are labelled and that a "
         "maintainer opened #314, #315 and #318; the custodian read the issues against §8. ADR-0045's pin moved, and "
         "the premise routes were renewed (`premise-routes-results-2026.11.03.txt`) (G12 §1)"],
        {"cells": ["**40 · The reference at G12, and the consensus log**", "11.17",
                   "**ADR-0033 A19** (as revised at R14) **and A20**, together, applied inline",
                   "A19: `mechanism/` and `policies/` at `d1b72db` by `SHA256SUMS-REF-2026.11.16` (116 entries), the "
                   "reference at G12; 155 tests. A20: at `36269bc` by `SHA256SUMS-REF-2026.11.16b` (116 entries), after "
                   "`spec/Paxos.tla` and `spec/PaxosTrace.tla` were added and pinned (pull request #68); 159 tests. "
                   "§7's finding 9 is closed by the custodian's decision. No decision text changes. **No confirmation "
                   "criterion attaches**, the custodian's decision: both are measurements of the reference (G13 §1; "
                   "ADR-0033 B40)"],
         "accent": "blue"},
        {"cells": ["**41 · The read path and the Reader's facts**", "12.14",
                   "**ADR-0033 A21 and A22**, together, each as drafted; **ADR-0037 A7**, A22's dependent entry; "
                   "applied inline",
                   "A21: `mechanism/` and `policies/` at `c60e431` by `SHA256SUMS-REF-2026.12.08` (125 entries), with "
                   "the read path and the scripted cell Observer; 177 tests. A22: at `1f32ea6` by "
                   "`SHA256SUMS-REF-2026.12.09` (125 entries), with the Reader's facts; 185 tests. ADR-0037 §9's "
                   "Reader-facts step is met, by the custodian's reading; retention remains. The drafter's choices "
                   "are adopted as written. No decision text changes, and neither addendum sets a value. **No "
                   "confirmation criterion attaches**, the custodian's decision. Trace validation of the admit path "
                   "and the Lean replay were not rerun at ratification (G13 §1; ADR-0033 B41; ADR-0037 B41)"],
         "accent": "blue"},
        {"cells": ["**42 · Findings**", "12.14",
                   "**ADR-0078**, at its R11, and **ADR-0079**, at its R5, together; **ADR-0029 A5**, ADR-0078's "
                   "dependent entry, applied inline",
                   "Findings are kept in one living ledger, and a disposition of a row is made at a presentation: "
                   "the custodian decides on a sheet, and each decision is checked before it is written. Each "
                   "record's last revision took a line out of its condition, carried as a residual: for ADR-0078, "
                   "the findings Z-6's rule leaves out; for ADR-0079, a rendering by someone other than the "
                   "drafter, on another machine, to the same bytes. On both, a reader who is not the drafter is not "
                   "met and is named a residual. The custodian read one presentation against the ledger, cell by "
                   "cell, and adopted the drafter's choices as written. **No confirmation criterion attaches** to "
                   "either record or to A5, the custodian's decision; the drafter read C2 on each, and C3 on one "
                   "reading of A5. ADR-0029's pin moved. The ledger's and the presenter's checks were run; the "
                   "premise routes were not renewed (G13 §1, §1.2; ADR-0078 B42; ADR-0079 B42; ADR-0029 B42)"],
         "accent": "blue"},
        {"cells": ["**43 · The reference for this cut**", "12.16",
                   "**ADR-0033 A23**, alone, as drafted, applied inline",
                   "`mechanism/` and `policies/` at `72fbdda` by `SHA256SUMS-REF-2026.12.16` (129 entries), with the Run "
                   "tool host's bounds and a three-replica cluster in containers; 189 tests. No test covers the host's "
                   "deadline or several of its limits, and the batch leaves that said. The drafter's choice, that A23 "
                   "stands alone, is adopted. No decision text changes, and no value is set. **No confirmation "
                   "criterion attaches**, the custodian's decision. **Put to the custodian and not ratified: ADR-0046 A4 "
                   "and ADR-0045 A7.** The custodian did not confirm the reading A4's condition asks for, and on "
                   "2026.12.16 deferred both to a later expert review (G13 §1, item 127; ADR-0033 B43)"],
         "accent": "blue"},
    ], size=13.5)
    ph = c.para(lx, ly + 14, gw, "**Batch 42 is the only one of the six to change a record's status**: ADR-0078 and ADR-0079 "
                "became Accepted (genesis). The others add entries to records already accepted, and none changes a rule of "
                "the archetype (G12 §0; G13, What changed). No criterion was attached in Batches 40 to 43, the "
                "custodian's decision each time (G13 §4).", 13.5, "muted")
    return ly + 14 + ph


def _adrs(ns):
    return ", ".join(f"ADR-{n:04d}" for n in ns)


def _table_from(cols, gw):
    """Column widths: the first in pixels, the rest as fractions of what is left."""
    return [cols[0]] + [(gw - cols[0]) * f for f in cols[1:]]


def since_g12_block(c, lx, ly, gw, what):
    """Right of the band of ADR-0078 to ADR-0081: the thirteen amendments drafted since G12 and pending on accepted
    records, each in its Pending line's words (`what`, read by _check), and what each of the four records' header names.
    Returns its bottom."""
    new = [(rec, a, f"ADR-{k:04d} (Proposed)") for k in NEW_1202 for rec, a in PENDING_1202[k]]
    alone = [(f"ADR-{n:04d}", a, "An expert review" + ("" if n == 46 else ", with ADR-0046 A4")) for n, a, _ in ALONE_1208]
    word = {13: "thirteen"}[len(new) + len(alone)]
    ly += c.heading(lx, ly, f"The {word} amendments drafted since G12 and pending on accepted records (G13 §1.1)", "ink", 19)
    rows = []
    for k, (rec, a, on) in enumerate(new + alone):
        w = what[(rec, a)]
        cells = [f"**{rec} {a}**", on, w[0].upper() + w[1:]]
        rows.append(cells if k < len(new) else {"cells": cells, "accent": "red"})
    ly += c.table(lx, ly, [("Pending, not applied", 170, {"bold": True}), ("Waits on", 250, {}),
                           ("What it would change, in the accepted record's Pending line's words", gw - 420, {})],
                  rows, size=13, accent="amber") + 14
    ly += c.para(lx, ly, gw, "The accepted text is what is in force. ADR-0046 A4 and ADR-0045 A7 were put to the custodian in "
                 "Batch 43 and not ratified: both are deferred to a later expert review. Until then the prover's third "
                 "unsound case is in no record in force, and the pinned prover, `7824dab`, has it (G13 §1, §2.6, item "
                 "127). ADR-0024 R3, ADR-0037 R6 and ADR-0039 R6 are History rows of kind \"Revision (to pending An)\": "
                 "each adds a note to an amendment already pending, on ⟨A4⟩'s alternation, on §5's one pair and on "
                 "⟨A3⟩'s workflow clause (ADR-0081 §9 ⟨R4⟩), and none is a new amendment.", 13.5, "muted") + 26
    cols = _table_from([118, 0.2, 0.28, 0.24, 0.28], gw)
    hrows = []
    for k in NEW_1202:
        h = HEADER_1202[k]
        pend = ", ".join(f"{rec} {a}" for rec, a in PENDING_1202[k])
        inpl = ", ".join(f"{rec} {r}" for rec, r in INPLACE_1202[k])
        ent = []
        if pend:
            ent.append(f"[[amber|pending]]: {pend}")
        if inpl:
            ent.append(f"in place, on Proposed records: {inpl}")
        if REVPENDING_1202[k]:
            ent.append("revisions of those pending entries: "
                       + ", ".join(f"{rec} {r} (to {a})" for rec, r, a in REVPENDING_1202[k]))
        ent.append(OWED_1202[k])
        hrows.append({"cells": [f"**ADR-{k:04d}**", _adrs(h["Depends on"]), _adrs(h["Relates to"]),
                                _adrs(h["Carries a debt against"]), "; ".join(ent)],
                      "accent": "blue" if k in BATCH_42 else "amber"})
    ly += c.table(lx, ly, [("Record", cols[0], {"bold": True}), ("Depends on", cols[1], {}),
                           ("Relates to", cols[2], {}), ("Carries a debt against", cols[3], {}),
                           ("Its dependent entries as drafted (Pending lines; History rows)", cols[4], {})],
                  hrows, size=13, accent="amber")
    ph = c.para(lx, ly + 12, gw, "Each list is the records its header line names, struck text left out; the line "
                "itself gives the sections. ADR-0080 and ADR-0081 name each other under Relates to and neither "
                "depends on the other, so no edge joins them; ADR-0079 depends on ADR-0078, the one edge in the "
                "band. The ledger is drawn on H12 and H13, the disposition loop on H14, planted records and the second "
                "cell Observer on E6.", 13.5, "muted")
    return ly + 12 + ph


def _companions_table(c, lx, ly, gw, recs, header, owed, fracs):
    """One row to a record: what its header names, and its entries on other records. Returns its height."""
    cols = _table_from([118] + fracs, gw)
    hrows = [{"cells": [f"**ADR-{k:04d}**"] + [_adrs(header[k][f]) for f in (
        "Depends on", "Companions", "Relates to", "Carries a debt against")] + [owed[k]], "accent": "amber"} for k in recs]
    return c.table(lx, ly, [("Record", cols[0], {"bold": True}), ("Depends on", cols[1], {}),
                            ("Companions", cols[2], {}), ("Relates to", cols[3], {}),
                            ("Carries a debt against", cols[4], {}),
                            ("Its entries on other records (Pending lines; History rows)", cols[5], {})],
                   hrows, size=13, accent="amber")


def on_1204_block(c, lx, ly, gw):
    """Right of the band of ADR-0082 and ADR-0083: what each of the two records' header names. Returns its bottom."""
    ly += c.heading(lx, ly, "The editor and the console: neither puts an entry on another record", "ink", 19)
    ly += c.para(lx, ly, gw, f"Each Deployment position line begins \"{BESIDE_1204}\" Neither index row names a confirmation "
                 "criterion: each says \"no confirmation criterion on the drafter's reading\", and ADR-0083's adds \"C2 "
                 "arguable\". That is the drafter's reading and not a ratification. The editor's first slice is built, "
                 "in `editor/`, with no helper, and the console is not built (G13 item 125).", 13.5, "muted") + 14
    ly += _companions_table(c, lx, ly, gw, NEW_1204, HEADER_1204, OWED_1204, [0.2, 0.12, 0.3, 0.14, 0.24]) + 12
    return ly + c.para(lx, ly, gw, "Each list is the records its header line names, struck text left out and a range written "
                       "out; the line itself gives the sections. ADR-0082 and ADR-0083 name each other as companions and "
                       "neither depends on the other, so no edge joins them.", 13.5, "muted")


def on_1215_block(c, lx, ly, gw):
    """Right of the band of ADR-0084 to ADR-0086: what is checked and proved of them, and what each of the three records'
    header names. Returns its bottom."""
    ly += c.heading(lx, ly, "The norm records: none has drafted an entry on another record", "ink", 19)
    ly += c.para(lx, ly, gw, "**What is checked and proved is the modules, not code.** `NormFold.tla` and `NormFoldNorms.tla` "
                 "state ADR-0086's fold and the norms it rests on. TLC checks both and TLAPS proves both, "
                 f"{PROOFS_1215['NormFold']} and {PROOFS_1215['NormFoldNorms']} obligations. ADR-0084 has no module, two of "
                 "ADR-0085's five properties are in none, and the reference has none of it (G13 §3, item 126; ADR-0084 "
                 "Status note; ADR-0085 §9; ADR-0086 §10). **One index row names a criterion**: ADR-0086's, C1, \"on the "
                 "drafter's reading\", for the dispensation of its §5. Whether C4 attaches to each of the three, and C3 to "
                 "ADR-0086, is left to ratification.", 13.5, "muted") + 14
    ly += _companions_table(c, lx, ly, gw, NEW_1215, HEADER_1215, {k: OWED_1215 for k in NEW_1215},
                            [0.2, 0.14, 0.26, 0.2, 0.2]) + 12
    return ly + c.para(lx, ly, gw, "Each list is the records its header line names, struck text left out; the line itself "
                       "gives the sections. The three name each other as companions and none depends on another, so no edge "
                       "joins them.", 13.5, "muted")
