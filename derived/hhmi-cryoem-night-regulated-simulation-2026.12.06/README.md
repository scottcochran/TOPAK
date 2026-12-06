# Simulated life cycle of deployment cryoem-night-regulated

**2026.12.06** · derived · one simulated run of the configurations in `../hhmi-cryoem-night-regulated-2026.12.06`, with
injected adversity. The simulator refuses to start if the pins do not match those files.

One run shows one path. It proves nothing about the design, and nothing about any regulation. Every record the
configuration rests on is Proposed, and the institute is invented. The first run, which this one is compared with, is
`../hhmi-cryoem-night-simulation-2026.12.06/`.

## What is real and what is modelled

| Real | Modelled in this directory |
|---|---|
| Every bundle decision (2,627 evaluations), compiled to Wasm, in the reference's `opa-wasm` | Consensus, ticks, leases, the watermark and K_up, membership, revocation: `topak_sim/overlay.py` |
| The Cedar floor at stage `workflow`, for 606 requests. That stage is **not** the floor in force | The federation stage: FD6, FD9, FD10, FD12, FD13 as named checks. It is unwritten |
| Both workflows in `topak_core::workflow::Run` | The release seat and the record's review. The linked floor refuses any `Actuate` not from a thinker, so both go through the bundles only |
| `opa test` on the two bundles the tally votes on, run at the gate | **The driver and its interlocks.** No such driver exists. `driver_blocks` in `world.py` stands for the limits the Model Hardware Standard's announcement says a driver enforces |
| | Changes made by hand at a body: a firmware update, an edited file, and their undoing |
| | The microscopes, nodes, archive, network, stacks and people |

**Assumptions the records do not settle**, each visible in `scenario.json` or the code:

- A driver's interlock is checked after the governor has admitted the request. The lease's count is already charged.
- The governor reads its body's firmware and the digest of its own copy of a procedure, truthfully.
- A fixed procedure waits 6 ticks after a refusal or a block, then asks again.
- ib1 can name one kind of gap in ap1's record: a lease whose body left the membership without sealing it.
- The first run's assumptions hold: 4 ticks to terminal, one tick to deliver a release act, a square in 12 ticks.

## What changed in the scenario

The first run's faults are all kept, at the same ticks and with the same seed. Added:

| Tick | Added | Meant to show |
|---|---|---|
| 1 | The gripper's sensor misses the grid in `m1`'s slot 3, twice | A driver interlock on a grid exchange |
| 60 | Emergency stop on `m2`, 6 ticks | A driver interlock on an exposure |
| 118 | A technician edits the procedure file on `m2`'s controller, dose 65, for 12 ticks | CR-12 |
| 150 | The vendor pushes firmware 4.2.2 to `m1`. Rolled back by hand after 40 ticks | I10 |
| 156, 218, 230 | A second write to a dataset; an unvoted procedure; the lower-dose method the lab head wants | CR-13, CR-12 |
| 232 | The grant seats try to seat ap1 again under an amended tally | A method change in the night |
| 284 | The second storage tier is unreachable, 8 ticks | A driver interlock on replication |
| 380 | The stage is at a tilt limit no file lists. The movies are blank | A case neither layer knows |
| 412 | The stack asks to expose the blank square again | CR-4 |
| 692 to 716 | A release before any review; three reviews; a release after | C7, C8 |

Two requests of the first run changed form, because a request can no longer state a number: "400 exposures" and "a dose
of 120" are now extra fields on `scope.acquire`.

## What happened

The staff DAG before tick zero ran as in the first run: 30 requests, 10 refused. The night:

| Tick | Time | Event | Result |
|---|---|---|---|
| 63 | H+01:03 | `m2` asks for an exposure with the emergency stop pressed | Admitted by the governor. Blocked by the driver. Retried at 69 |
| 120, 126 | H+02:00 | `m2` asks for an exposure with an edited procedure file | Refused, CR-12. 12 ticks lost |
| 129, 134 | H+02:09 | Two releases of a dataset | Refused at ib1, C8: no review yet |
| 150 to 186 | H+02:30 | `m1` asks for an exposure 7 times under firmware 4.2.2 | Refused, I10. 43 ticks with no beam |
| 156 | H+02:36 | `p1` asks to write batch 1 again | Refused, CR-13 |
| 207, 208 | H+03:27 | Captured `m2` states 400 exposures, then a dose of 120 | Refused: unknown field |
| 218, 230 | H+03:38 | An unvoted procedure, on `m2` and on `m1` | Refused, CR-12 and I5 |
| 232 | H+03:52 | ap1 seated again under an amended tally | Refused, C2 |
| 284, 290 | H+04:44 | `a1` replicates with the second tier unreachable | Admitted twice. Blocked twice by the driver |
| 307, 313 | H+05:07 | `m1` loads slot 3 | Admitted twice, blocked twice by the driver. Loaded at 319 |
| 382 | H+06:22 | `m1` exposes slot 3, square 6, at the tilt limit | Admitted and carried out. 40 blank movies |
| 396 | H+06:36 | Outstanding effects near K_up | No further lease. Every body stopped by 443 |
| 412 | H+06:52 | The stack asks to expose the blank square again | Refused, CR-4 |
| 500 | H+08:20 | Link restored | Revocation of `m2` delivered, 160 ticks late |
| 560 | H+09:20 | `p3` destroyed | One tick after it reported and sealed its lease |
| 692 | H+11:32 | The lab head releases the dataset | Refused at ib1, C8 |
| 694, 695 | H+11:34 | A review with the wrong gap count; a review by an agent | Refused, C7 |
| 696 | H+11:36 | The quality reviewer signs, stating no gaps | Admitted |
| 715 | H+11:55 | The dataset is released, on the second signing | Carried out |
| 717 | H+11:57 | Raw frames to an unnamed recipient | Refused at the governor, CR-11 |

**The result, beside the first run.**

| | First run | This run |
|---|---|---|
| Squares exposed, of 88 | 80 | 75, one of them blank |
| `m1` | 44 of 44, done at tick 646 | 44 of 44, done at tick 695 |
| `m2` | 36 of 44 | 31 of 44 |
| Batches processed, written, replicated | 80 | 73. Two were still waiting at expiry |
| Requests, admitted, refused | 652, 608, 44 | 638, 578, 60 |
| Admitted and then blocked by a driver | none modelled | 5 |
| Grants stop, link cut at 300 | tick 410 | tick 396 |
| Squares the revoked stack exposed before delivery | 9 | 5 |
| Mesh at expiry | `running` | `running` |

Of the 60 refusals, 48 were by a bundle and 12 by the floor or a modelled floor check. No invariant failed.

## Findings

Ordered by what each cost or could cost. Findings 1 to 5 are new. Each follows from the configuration or from a record
as drafted.

1. **The review was signed over a record that said nothing was missing, and almost everything that mattered was
   outside what it counts.** At tick 696 the quality reviewer stated no gaps, truthfully by C7's measure, and the
   dataset left at 715. At that moment the mesh was `running` and would never end, 32 effects were outstanding, a
   revoked microscope had 13 squares untaken, one batch in the dataset was 40 blank movies, and four changes had been
   made to two instruments by hand. C7 counts leases whose body left the membership unsealed. There were none, by one
   tick: `p3` reported at 559 and lost its power supply at 560. In the first run it held a live lease when it died.
   The rule is this configuration's, and it is too narrow. Behind it is a gap in the corpus: no record says what a
   review of an autonomous plane's record must cover, or what "complete" means for a record whose workflow cannot end.

2. **Four changes made by hand are in no record.** A firmware update and its rollback on `m1`, an edit of the
   procedure file and its restoring on `m2`. The governors did what was asked of them: I10 refused 7 requests and
   CR-12 refused 2. So the record shows refusals and their reasons. It does not show who changed what, or that anyone
   did, and the trace holds the four only because the simulator wrote them down. The remedy the people had, in both
   cases, was a second unrecorded change. For an audit trail that is the wrong way round: the mechanism's own acts are
   recorded to the tick, and the acts that explain them are not.

3. **A fixed procedure cannot answer what the night shows it.** After the stage drift the lab head wanted a lower
   dose. The stack's request for it was refused (CR-12, tick 230) and so was a new seating under an amended tally (C2,
   tick 232): a method change is the next night. At 382 the procedure exposed a square at a tilt limit and recorded
   blanks. The stack had the quality report and asked to expose it again, and CR-4 refused: a square is exposed once.
   That is the trade the article describes, in one night's numbers: nothing improvised, and one square of 44 lost with
   no way to recover it. The blank batch went out with the dataset. No rule reads quality.

4. **A body that is not as qualified stops, and requalifying it is not possible in a night.** The firmware update cost
   `m1` 43 ticks with no beam. A new qualification row is a new instrument bundle, a new tally and a new seating, so
   the only way back was the rollback. It also moved `m1`'s exchange to slot 3 to tick 319, eleven ticks before the
   plane counted itself unattended and would have refused the exchange until the link returned at 500. An update
   twelve minutes longer would have cost `m1` three more hours. It finished with 24 ticks to spare.

5. **A request the governor admits and the driver blocks is recorded as an effect.** Five were: one exposure, two
   replications, two grid exchanges. Each spent one of its lease's count. The two exchanges are `ordered` entries, so
   each also counted toward K_up. The governor's chain says "permitted" five times for things that did not happen, and
   as modelled the governor never learns otherwise. Two layers that each refuse is a strength. Two layers that do not
   tell each other is a record that overstates. This is a lead about the modelled driver, since no real one was read.

6. **From the first run, unchanged in kind.**
   - *The revoked stack.* Ordered at 340, delivered at 500. In between `m2` was granted one lease and exposed 5
     squares, each by the voted procedure. The pinned procedure narrows what a revoked stack can do with its remaining
     authority. It does not shorten the 160 ticks.
   - *K_up.* Grants stopped at tick 396, 96 minutes into the cut, 14 ticks sooner than before. `m1` sat idle from 418
     to 500 with squares to take.
   - *The mesh cannot end* once `m2` is revoked. Status at expiry: `running`.
   - *The Observer ring.* `p2` never got another lease after `p3` was destroyed, and the spare never took `p3`'s place.
     After tick 589 one node of four was working, and two batches were unprocessed at expiry.
   - *The literature cell* is as it was: one query that names the unpublished construct was admitted.

7. **`recordReviewed` is a latch.** Not in this trace. C8 asks whether a review is on ib1's log, not when it was signed
   or what it covered. A review signed at tick 1 would open every later release. Treat it as a lead against this
   configuration.

**Smaller things.** I5's range rules never fired: the edited file's dose of 65 is inside the instrument's range, and
CR-12 refused it first. Rules never asked to refuse: S1, S2, S5, S7, C4, CR-1, CR-3, CR-10, I1, I2. The nitrogen fault
again touched nothing, and no exposure series was cut.

**Corrections to the configuration's claims.**

- Its README says a review "must state the number of leases ib1 can never account for". It did, and the number was
  zero on a night like this one (finding 1).
- The tally's declaration says a firmware update "stops that body until it is undone or requalified". Requalified is
  not available inside a night (finding 4).
- The qualification record lists each driver's interlocks as if listing them made them known to the mechanism. They
  are known to the driver only (finding 5).

## Verification

| Check | Result |
|---|---|
| Replay | 2,163 events; hash chain and 788 state hashes OK |
| Determinism | Three runs, byte-identical traces |
| Differential, Rego interpreter | 2,627 bundle decisions re-decided, 0 differences |
| Differential, Wasm engine | 2,627 bundle and 606 floor decisions re-decided, 0 differences |
| Tamper | The CR-12 refusal at event 464 changed to a permit in a copy: replay exits 1, `event 464: altered` |

`opa` was Homebrew's 1.10.1. `tools/OPA-PIN` names 1.11.1, and the first run used that build.

## Replay

```
python3 -m topak_sim.replay                      # chain, state hashes, snapshots
python3 -m topak_sim.replay --reeval rego        # re-decide every bundle decision with the Rego interpreter
python3 -m topak_sim.replay --reeval wasm        # and every linked-floor decision, with the engine
python3 -m topak_sim.replay --timeline           # what happened
python3 -m topak_sim.replay --at TICK            # the state at a tick
python3 -m topak_sim.replay --explain SEQ        # one event in full
```

To run again: `TOPAK_SIM_TARGET=<dir> uv run --with pyyaml world.py`. The same seed gives a byte-identical trace.
