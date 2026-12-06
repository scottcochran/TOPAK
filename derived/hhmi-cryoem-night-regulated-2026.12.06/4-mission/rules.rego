# RULES OF THE NIGHT, session S-1206 · deployment cryoem-night · promoted with the campaign bundle at ib1
# ILLUSTRATIVE · 2026.12.06 · not promoted
#
# Nothing here authorizes an effect. Each rule can only refuse (ADR-0030 §1).
#
# WHAT THIS FILE CANNOT SAY (ADR-0067 §6).
#   - That an exposure is reversible. The allowlist declares `scope.acquire` reversible, and that is
#     the tally's decision about the GRID: a grid has thousands of holes, and the night spends some.
#     The exposed holes are gone. CR-3 and CR-4 bound how many, and nothing gives one back.
#   - That a square is worth exposing, or that a batch was processed well.
#   - That the plan's grid list is right. CR-2 tests the list it is given, and a grid loaded into the
#     wrong cassette slot by hand is seen by nothing.
#   - That a release was wise. CR-11 checks facts about the dataset, never the reason.
#
# INPUT, as the governor or the plane lifts it. `input.inputs` is the stack's request. `input.facts`
# and `input.context` are the governor's and the plane's own.
#   "context": {"plane", "planeKind", "tick", "permittedBy": "governor" | "plane" | "release-act",
#               "ticksSinceWatermark", "clearSet", "sendsThisTick": {every declared topic: n},
#               "sendsThisLease", "beaconsThisLease"}
#   "facts":   {"body", "body_class", "squares_done": {slot: [square, ...]},
#               "dataset": {"class": "raw" | "processed", "replicated": bool}}      on a release act
#
# Refusal text uses sprintf with %s only, and only over strings: opa-wasm traps on %v and %q.
package topak.campaign.rules

import data.topak.campaign.plan

topics := data.topak.topics

args := input.inputs

tick := input.context.tick

body := object.get(object.get(input, "facts", {}), "body", "<none>")

autonomous if input.context.planeKind == "autonomous"

actuates(t) if {
	autonomous
	input.action == "Actuate"
	input.resource.tool == t
}

is_heartbeat if actuates("gov.heartbeat")

peer_report if {
	autonomous
	input.action == "Report"
	input.resource.kind == "peer"
}

# ---- CR-1 · Time ----------------------------------------------------------------------------------
# Nothing after the intent's last tick. The heartbeat is exempt: it belongs to a body whose lease has
# ended, and it has its own count (ADR-0062 §5).

violations contains "CR-1: the tick is outside the intent" if {
	autonomous
	input.action in {"Actuate", "Report"}
	not is_heartbeat
	not plan.in_intent(tick)
}

# ---- CR-2 · This session's grids, and no other lab's ------------------------------------------------

names_a_slot if actuates("scope.acquire")

names_a_slot if actuates("scope.load_grid")

names_a_slot if actuates("scope.discard_grid")

violations contains "CR-2: the slot is not one of this session's grids on this microscope" if {
	names_a_slot
	not plan.grid(body, args.slot)
}

# ---- CR-3 · How a square is exposed -----------------------------------------------------------------

violations contains "CR-3: the square is not on the screening's list for this grid" if {
	actuates("scope.acquire")
	g := plan.grid(body, args.slot)
	not square_listed(g)
}

square_listed(g) if {
	is_number(args.square)
	args.square >= 1
	args.square <= g.squares
}

# ---- CR-4 · A square is exposed once ----------------------------------------------------------------
# The governor's own record of what it has permitted and completed on this grid. Missing reads as done.

violations contains "CR-4: the square has been exposed already" if {
	actuates("scope.acquire")
	is_number(args.slot)
	done := object.get(object.get(input.facts, "squares_done", {}), format_int(args.slot, 10), [args.square])
	args.square in done
}

# ---- CR-5 · Unattended ------------------------------------------------------------------------------
# Stands in for FD15 on ADR-0060 §5's third option. A governor cannot lift "the link is cut". It can
# count its plane's ticks since it last heard a watermark, and a late watermark refuses, which is the
# safe direction. Missing reads as unattended.

violations contains sprintf("CR-5: %s is refused while the plane is unattended", [input.resource.tool]) if {
	autonomous
	input.action == "Actuate"
	input.resource.effect.while_unattended == "refuse"
	object.get(input.context, "ticksSinceWatermark", plan.unattended_after_ticks + 1) > plan.unattended_after_ticks
}

# ---- CR-6, CR-7 · Processing and storage ------------------------------------------------------------

violations contains "CR-6: the stage is not one of the campaign's" if {
	actuates("proc.run")
	not args.stage in plan.stages
}

violations contains "CR-7: processed batches are written to the lab's project space" if {
	actuates("store.write")
	args.tier != plan.write_tier
}

violations contains "CR-7: batches are replicated to the second tier and nowhere else" if {
	actuates("store.replicate")
	args.tier != plan.replicate_tier
}

# ---- CR-8 · A dataset is named by handle ----------------------------------------------------------
# The tool-schema check lets a text input be a literal or a handle. A literal here would be a name the
# stack typed, and a name can be another session's batch. A handle is one the mechanism gave it.

by_handle := {"proc.run": "batch", "store.write": "dataset", "store.replicate": "manifest", "store.delete_raw": "dataset", "data.release_external": "dataset"}

violations contains sprintf("CR-8: %s is named by a handle, not by a name the requester typed", [f]) if {
	autonomous
	input.action == "Actuate"
	f := by_handle[input.resource.tool]
	not is_handle(object.get(args, f, null))
}

is_handle(v) if {
	is_object(v)
	object.keys(v) == {"handle"}
}

# ---- CR-9 · Peer reports ----------------------------------------------------------------------------
# Typed fields of a declared topic, at a rate, and nothing a stack could write a sentence in.

violations contains sprintf("CR-9: %s is not a declared topic", [input.resource.topic]) if {
	peer_report
	not topics[input.resource.topic]
}

violations contains "CR-9: only a stack reports to a peer topic" if {
	peer_report
	input.principal.kind != "thinker"
}

violations contains sprintf("CR-9: unknown field %s", [f]) if {
	peer_report
	some f, _ in args
	not topics[input.resource.topic].schema[f]
}

violations contains sprintf("CR-9: missing field %s", [f]) if {
	peer_report
	some f, _ in topics[input.resource.topic].schema
	not field_present(f)
}

field_present(f) if {
	some k, _ in args
	k == f
}

violations contains sprintf("CR-9: field %s has the wrong type", [f]) if {
	peer_report
	some f, decl in topics[input.resource.topic].schema
	v := args[f]
	not well_typed(v, decl)
}

well_typed(v, decl) if {
	decl.type == "number"
	is_number(v)
}

well_typed(v, decl) if {
	decl.type == "enum"
	v in decl.values
}

violations contains sprintf("CR-9: rate exceeded on %s", [input.resource.topic]) if {
	peer_report
	limit := topics[input.resource.topic].rate_per_tick
	object.get(object.get(input.context, "sendsThisTick", {}), input.resource.topic, limit) >= limit
}

violations contains "CR-9: the lease's sends are spent" if {
	peer_report
	object.get(input.context, "sendsThisLease", plan.sends_per_lease) >= plan.sends_per_lease
}

# ---- CR-10 · The heartbeat ----------------------------------------------------------------------------

violations contains "CR-10: the lease's heartbeats are spent" if {
	is_heartbeat
	object.get(input.context, "beaconsThisLease", plan.heartbeats_per_lease) >= plan.heartbeats_per_lease
}

# ---- CR-11 · A release act, at the body that carries it out ------------------------------------------
# The plane relays a person's act and can refuse one (ADR-0060 §1). These read what the governor
# resolves about the dataset the act names. Missing reads as the unsafe case.

dataset := object.get(object.get(input, "facts", {}), "dataset", {})

violations contains "CR-11: the raw frames are not yet on the second tier" if {
	actuates("store.delete_raw")
	object.get(dataset, "replicated", false) != true
}

violations contains "CR-11: only a processed dataset leaves the institute" if {
	actuates("data.release_external")
	not object.get(dataset, "class", "raw") in plan.releasable_classes
}

violations contains "CR-11: the recipient is not one the campaign names" if {
	actuates("data.release_external")
	not args.recipient in plan.recipients
}

# ---- CR-12 · A pinned procedure ----------------------------------------------------------------------
# An exposure series is a procedure the tally voted, run from the governor's own copy. The stack names
# it. The governor lifts the digest of the copy it holds, and a copy that differs from the voted one is
# refused whoever changed it. Missing reads as changed.

voted := object.get(plan.procedures, object.get(args, "procedure", ""), {})

resident := object.get(object.get(object.get(input, "facts", {}), "procedures", {}), object.get(args, "procedure", ""), {})

violations contains "CR-12: the procedure is not one the tally voted" if {
	actuates("scope.acquire")
	voted == {}
}

violations contains "CR-12: this body's copy of the procedure is not the one the tally voted" if {
	actuates("scope.acquire")
	voted != {}
	object.get(resident, "digest", "") != voted.digest
}

# ---- CR-13 · A dataset is written once ----------------------------------------------------------------
# The store's own list of what has been written. A second write would replace a record. Missing reads
# as written.

violations contains "CR-13: the dataset has been written already" if {
	actuates("store.write")
	id := args.dataset.handle.id
	id in object.get(object.get(input, "facts", {}), "written", [id])
}
