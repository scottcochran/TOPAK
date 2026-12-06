# Deployment cryoem-night-regulated: the overnight cryo-EM campaign, run as a regulated laboratory would have to run it

**2026.12.06** · derived · an illustrative use-case configuration, not a record · against ADR-0054, ADR-0055 and
ADR-0059 to ADR-0068, every one of them **Proposed** · a variant of `../hhmi-cryoem-night-2026.12.06/`, which it does
not revise.

**None of this can run today.** The governor, the charter tree, the watermark, plane ticks, the release seat and the
federation floor stage are unbuilt. No instrument driver of the kind assumed here exists for any body in it. The
institute is invented, and nothing here describes a real facility or satisfies any regulation.

## Why a variant

`../topak-autonomous-lab-article-reading-2026.12.06.md` read one trade article against the first configuration. Four
things in that reading change how the night would be run where results are regulated. This directory makes each one a
file or a rule, so that a simulated run can show what each costs. cryoem-night itself is research and is bound by none
of it. This is "as if".

| The reading | In the first configuration | Here |
|---|---|---|
| §3.1 A fixed procedure is the admissible form | A stack states the count and the dose of each exposure series | One voted procedure, `collect-square-v1`. A request names it and a square. It states no number (CR-12) |
| §3.2 Who qualifies the driver | Nobody | A qualification record, pinned by the tally. Each body is held to its row (I10) |
| §3.3 The driver's reference file is thin | The bundles are the only limit | The drivers' own interlocks are declared in the qualification record. They are below the governor and are not voted |
| §3.4 The record as an audit trail | Nobody reads the record before a dataset leaves | A person signs a review from seat `qa1`, and no dataset is released before it (C7, C8). A dataset is written once (CR-13) |

## The deployment

The planes, the workflows, the bodies and the release seat are the first configuration's. Its README describes them.
What differs:

- **`2-workflows/procedures/collect-square-v1.json`**. The method, as a file: 40 movies at a dose of 50, as six driver
  commands. The plan names its SHA-256, and so does the tally. The driver commands are invented.
- **`3-planes/qualification.s-1206.yaml`**. For each body: the device, the driver's digest, the firmware, who tested it.
  It also lists the interlocks each driver declares.
- **`scope.acquire`** takes `{procedure, slot, square}`. `exposures` and `dose` are no longer inputs, so the copied
  schema check refuses a request that states either.
- **Instrument bundle**: I5 reads the count and the dose from the governor's own copy of the procedure. I10 is new.
- **Campaign bundle**: the exposure and dose rules of CR-3 are gone. CR-12 and CR-13 are new.
- **Command bundle**: C7 and C8 are new, with the entry `facility.record_review`.
- **ib1**: one new seat, `qa1`, kind `reviewer`, a person.

The mesh and the DAG are unchanged. "The stack only starts, monitors and reports" is therefore a statement about what a
request can say, enforced by the schema and CR-12. It is not a change to the workflow.

| Ask | Where |
|---|---|
| OPA policies, one directory per unique bundle | `1-bundles/` (standing, command, instrument) |
| Workflow DAG, mesh and the voted procedure | `2-workflows/` |
| Plane configurations, charters, tally, qualification record | `3-planes/` |
| The campaign's own plan and rules, in Rego | `4-mission/` (the `campaign` bundle) |
| Deployment of applications and mechanism | `5-deployment/` |

## What bounds it

The first configuration's table holds: a tick of 60 s, an intent of 719 ticks, leases of 8 and 60, a budget of 96,
K_up of 160, a watermark every 10 ticks, unattended after 30, 88 planned squares. Added here:

| Bound | Value | Meaning |
|---|---|---|
| Procedure | `collect-square-v1`: 40 exposures, dose 50 | The only way to expose a square |
| Dose range a procedure may state | 40 to 60 | Checked once, before the vote, by this directory's consistency check (Checking it, below). No rule reads it at run time |
| Qualified firmware | microscopes 4.2.1, nodes image-2026.11, archive 7.3.0 | A body at any other version refuses every entry |
| Review | seat `qa1`, a person | Must state the number of leases ib1 can never account for |

## Choices made for you

Each of these is in no record. The overlay declaration lists them under `own_choices`.

- **The governor lifts the digest of its own copy of a procedure**, and the stack only names it. A stack that typed a
  digest could type the right one. So CR-12 catches a copy changed on the body, by anyone.
- **Qualification lives in the instrument bundle**, because it changes with the hardware. A new row is then a new
  bundle, a new tally and a new seating. Nothing lighter was provided.
- **A method cannot change within a night.** C2 seats ap1 once. This follows from the first configuration and was left.
- **What a review must state** is one number: the leases whose body has left the membership without sealing them. That
  is what ib1 can name for itself. The simulation shows how little it is.
- **A review may be signed while the night is running.** The release entry lives on ap1's allowlist, and ap1's intent
  ends with the night, so a review after the night could release nothing.
- **The driver's interlocks are not rules.** They are declared, listed and left below the governor. A request the
  governor admits and the driver blocks has still spent one of the lease's count.
- **The agents at ib1 reach the facility's systems as before.** The article's point that a validated system's own
  controls should govern an agent's access to it (MCP) is not modelled.

## Findings against the corpus

In the simulation's README: `../hhmi-cryoem-night-regulated-simulation-2026.12.06/README.md`.

## Checking it

```
uv run --with pyyaml ../../.claude/skills/use-case-simulator/scripts/check_deployment.py --mutate ../hhmi-cryoem-night-regulated-simulation-2026.12.06
uv run --with pyyaml tools/check_consistency.py
```

The first runs `opa test` on the four bundles (17, 48, 49 and 71 tests), compiles each to Wasm, checks the 12 pins,
parses both workflows in the reference, and deletes each rule in turn to see that a test needs it. The second makes 189
comparisons, among them that the voted procedure's numbers are inside the campaign's and the instrument's ranges and
that the qualification record and I10 agree row for row.

**Real against placeholder.** Bundle revisions, the workflows' digests, the charter and seating digests, the plan's
digest, the procedure's digest and the qualification record's digest are computed from the files. Keys, persona and
confinement digests, tool digests, driver digests, the floor digest and the fences' indices are SHA-256 of a label.

`opa` here was Homebrew's 1.10.1, not the 1.11.1 that `tools/OPA-PIN` names.
