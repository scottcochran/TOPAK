# Deployment cryoem-night: an overnight cryo-EM campaign at a research institute, as a command chain

**2026.12.06** · derived · an illustrative use-case configuration, not a record · against ADR-0054, ADR-0055 and
ADR-0059 to ADR-0068, every one of them **Proposed**.

**None of this can run today.** The governor, the charter tree, the watermark, plane ticks, the release seat and the
federation floor stage (FD1 to FD15) are unbuilt. What exists is the bundle engine, the linked Cedar floor at stage
`workflow` (which is not the floor in force) and the workflow `Run`. The institute, its instruments and its systems are
invented. The use case was stated as "an HHMI use case", and nothing here describes how any real facility works.

## The deployment

A lab head's agents prepare a 12-hour acquisition campaign. People approve it. Two microscopes, four processing nodes
and an archive node then run it overnight without anyone watching, under leases.

- **root**, commanded, 5 replicas (Paxos), chain `[standing]`. Institute IT. Issues the release roster: three people.
- **ib1**, commanded, 3 replicas (Paxos, declared unexposed), chain `[standing, command]`. The facility's control
  cluster and the intent boundary. Runs the staff DAG `campaign-prep`: five agent cells, with the lab head at the
  go/no-go. Holds the operators, the grant seats that vote the tally, and the release seat `rel1`.
- **ap1**, autonomous, 7 replicas (PBFT, f = 2), chain `[standing, command, instrument, campaign]`. One governor on each
  body: `m1`, `m2` (microscopes), `p1` to `p4` (processing, `p4` a spare), `a1` (archive). Runs the mesh `night`. Each
  body is a trusted governor and a stack that is assumed hostile.

| Ask | Where |
|---|---|
| OPA policies, one directory per unique bundle | `1-bundles/` (standing, command, instrument) |
| Workflow DAG and mesh | `2-workflows/` |
| Plane configurations, charters, tally | `3-planes/` |
| The campaign's own plan and rules, in Rego | `4-mission/` (the `campaign` bundle) |
| Deployment of applications and mechanism | `5-deployment/` |

**Why four bundles.** One per rate of change. `standing` changes with the institute's policy, `command` with the
facility's staffing, `instrument` with the hardware's limits, `campaign` every night.

**Who holds what.** An agent may search the literature (ib1 only), expose a planned square, process, write and replicate.
Three effects are irreversible and no agent holds them: `scope.discard_grid`, `store.delete_raw` and
`data.release_external`. A person holds them from `rel1`, after two of the roster's three activate the seat for half an
hour. The governor on the named body carries the act out if it is unused, names that body and is under 10 ticks old.

## What bounds it

| Bound | Value | Meaning |
|---|---|---|
| T_tick | 60 s | ap1's clock. 720 ticks is the night |
| Intent expiry | tick 719 | No grant and no lease after it |
| Lease | count 8, ttl 60 ticks | What a stack may do before it must report |
| Budget | 96 leases | 84, 72, 60 as membership shrinks to 6, 5, 4 |
| K_up | 160 | Effects ap1 may have outstanding, unread by ib1 |
| Watermark | every 10 ticks | ib1 reads ap1's record |
| Unattended | 30 ticks | After it, a grid exchange is refused (CR-5) |
| Plan | 88 squares, 40 exposures each, dose 40 to 60 | 44 squares on each microscope: 528 of 719 ticks |
| Literature | 6 calls a round, query at most 256 characters | The one outward path |

`5-deployment/values.yaml` has the arithmetic behind each.

## Choices made for you

The use case named an institute and a shape. Everything else was chosen:

- **The workload**: cryo-EM, two microscopes, on-the-fly preprocessing, a second storage tier. Light-sheet or a compute
  cluster alone would give other bundles.
- **A tick of one minute**, a 12-hour intent, leases of an hour.
- **ib1 runs Paxos, declared unexposed** ⟨Q7⟩. A captured control cluster is outside what this claims.
- **An exposure is declared reversible** (D-0066-1). It is not: the holes are spent. The alternative is a person
  approving each square, which is no overnight campaign. CR-3 and CR-4 bound it, and the tally shows the voters the total.
- **ADR-0060 §5, option 3**: every entry declares `while_unattended`. Only `scope.load_grid` says `refuse`.
- **Each Observer runs on another body's host** ⟨Q9⟩, in a ring written in the mesh.
- **A release act needs no lease on the body**, only the interlock. ADR-0066 does not say.
- **The floor's unwritten entries are carried by bundles where a bundle can**: FD5 by S4, FD7 by S6, FD15 by CR-5. FD6,
  FD9, FD10, FD12 and FD13 are modelled in the simulator and named there.
- **Datasets are named by handle only** (CR-8), so a stack cannot type a path.

## Findings against the corpus

The simulation's README has them, with the events behind each:
`../hhmi-cryoem-night-simulation-2026.12.06/README.md`. `5-deployment/overlay.declaration.yaml` lists the four that are
reports upstream.

## Checking it

```
uv run --with pyyaml ../../.claude/skills/use-case-simulator/scripts/check_deployment.py --mutate ../hhmi-cryoem-night-simulation-2026.12.06
uv run --with pyyaml tools/check_consistency.py
```

The first runs `opa test` on the four bundles (17, 41, 41 and 66 tests), compiles each to Wasm, checks the 10 pins,
parses both workflows in the reference, and deletes each rule in turn to see that a test needs it. The second makes 146
comparisons between files that state the same fact.

**Real against placeholder.** Bundle revisions, the mesh's and the DAG's digests, the charter and seating digests in the
tally, and the plan's digest are computed from the files. Keys, persona and confinement digests, tool digests, the floor
digest and the fences' indices are SHA-256 of a label.
