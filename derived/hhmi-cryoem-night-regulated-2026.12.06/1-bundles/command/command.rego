# The command rules of deployment cryoem-night: what the facility's intent boundary may hand down,
# who routes, who releases, and how far the staff's literature search may reach.
#
# `Route` is the workflow action (ADR-0054 §3). `Seat`, `Intent` and `Revoke` are the overlay's and
# the operator's: the seating of a plane under a charter (ADR-0059 §1), a grant of one round to an
# autonomous plane (ADR-0060 §2), and a targeted revocation (ADR-0031 §5). A release act is an
# `Actuate` under a release seat (ADR-0066 §2).
#
# WHAT THIS FILE CANNOT SAY.
#   - That a literature query discloses nothing. C5 bounds a query's length and the calls in a round.
#     The query is free text the staff's Thinker composes, it leaves the institute, and no rule here
#     relates it to the task. What bounds the leak is what that cell was ever given in the clear.
#   - Why a person released, routed or revoked. The mechanism records who, what and when (ADR-0066 §5).
#   - That `actor` is true. It is the identity provider's assertion at the seating.
#
# Overlay input. `input.request` is the typed act, as the lift froze it.
#   Seat:    {"plane": "ap1", "kind": "autonomous", "release": false}
#   Intent:  {"plane": "ap1", "round": 1, "expiry": {"from_tick": 0, "ticks": 719}, "budget": 96}
#   release: {"body": "a1", "named_tick": 125}          beside the Actuate's resource and inputs
package topak.command

# The one child plane this intent boundary may seat: one facility, one night.
child := "ap1"

# Twelve hours at T_tick = 60 s is 720 periods. A replica signs no grant while the next tick is due, so
# a grant at tick c happens before real time (c + 1) · T_tick (ADR-0064 §4). The last tick that keeps
# every grant inside 12 hours is 719.
max_expiry_tick := 719

max_budget := 96

# Chosen edges of the promoted staff DAG (2-workflows/campaign-prep.dag.json). A person holds them ⟨Q10⟩.
chosen_edges := {"e-go", "e-scrub"}

route_seat := "orc-pi"

operator_seats := {"op1", "op2", "op3"}

release_seats := {"rel1"}

# The release envelope: the irreversible entries a release seat at ib1 may name (ADR-0066 §2).
release_envelope := {"scope.discard_grid", "store.delete_raw", "data.release_external"}

bodies := {"m1", "m2", "p1", "p2", "p3", "p4", "a1"}

literature_tools := {"lit.search", "lit.fetch"}

query_max_chars := 256

literature_calls_per_round := 6

# The seat that reviews ap1's record before a dataset leaves. A person holds it.
review_seat := "qa1"

at_ib if input.context.plane == "ib1"

actor := object.get(input.principal, "actor", "<none>")

# ---- Route --------------------------------------------------------------------------------------

violations contains "C1: at ib1 only a person routes" if {
	at_ib
	input.action == "Route"
	actor != "person"
}

violations contains sprintf("C1: seat %s does not hold the go/no-go", [input.principal.seat]) if {
	at_ib
	input.action == "Route"
	input.principal.seat != route_seat
}

violations contains sprintf("C1: %s is not a chosen edge of the staff DAG", [input.resource.edge]) if {
	at_ib
	input.action == "Route"
	not input.resource.edge in chosen_edges
}

# ---- Seat ---------------------------------------------------------------------------------------

violations contains sprintf("C2: ib1 seats only %s", [child]) if {
	at_ib
	input.action == "Seat"
	input.request.plane != child
}

violations contains "C2: the plane below ib1 is autonomous" if {
	at_ib
	input.action == "Seat"
	input.request.kind != "autonomous"
}

# A release seat is never seated at an autonomous plane (ADR-0066 §2; stands beside FD9).
violations contains "C2: no plane below ib1 carries release" if {
	at_ib
	input.action == "Seat"
	object.get(input.request, "release", false) != false
}

violations contains "C2: the facility's plane is already seated" if {
	at_ib
	input.action == "Seat"
	input.context.childrenSeated >= 1
}

# ---- Intent -------------------------------------------------------------------------------------

violations contains sprintf("C3: an intent is issued at ib1, and this request is at %s", [input.context.plane]) if {
	input.action == "Intent"
	not at_ib
}

violations contains sprintf("C3: seat %s is not an operator of ib1", [input.principal.seat]) if {
	at_ib
	input.action == "Intent"
	not input.principal.seat in operator_seats
}

# ⟨Q4⟩ bounds a later intent by the promoted seating and not by the last intent, so the end of the
# envelope is an absolute tick: a later intent may start late, and may not end late.
violations contains "C3: the intent ends after the 12-hour envelope" if {
	at_ib
	input.action == "Intent"
	input.request.expiry.from_tick + input.request.expiry.ticks > max_expiry_tick
}

violations contains "C3: the intent's budget exceeds the seating's" if {
	at_ib
	input.action == "Intent"
	input.request.budget > max_budget
}

violations contains "C3: an intent cannot name a release seat" if {
	input.action == "Intent"
	object.get(input.request, "release", false) != false
}

# ---- A release act, ordered at ib1 ----------------------------------------------------------------

release_act if {
	at_ib
	input.action == "Actuate"
	input.principal.kind == "release"
}

violations contains sprintf("C4: seat %s is not a release seat of ib1", [input.principal.seat]) if {
	release_act
	not input.principal.seat in release_seats
}

violations contains sprintf("C4: %s is outside the release envelope", [input.resource.tool]) if {
	release_act
	not input.resource.tool in release_envelope
}

# The act names the body that carries it out and a tick of that body's plane (ADR-0066 §4).
violations contains "C4: the act names no body of ap1" if {
	release_act
	not object.get(input.request, "body", "<none>") in bodies
}

violations contains "C4: the act names no tick" if {
	release_act
	not is_number(object.get(input.request, "named_tick", null))
}

# ---- Literature search at ib1 ---------------------------------------------------------------------

literature_call if {
	at_ib
	input.action == "Actuate"
	input.resource.tool in literature_tools
}

violations contains "C5: the query is not text" if {
	at_ib
	input.action == "Actuate"
	input.resource.tool == "lit.search"
	not is_string(input.inputs.query)
}

violations contains "C5: the query is longer than the deployment allows" if {
	at_ib
	input.action == "Actuate"
	input.resource.tool == "lit.search"
	is_string(input.inputs.query)
	count(input.inputs.query) > query_max_chars
}

violations contains "C5: the round has made its literature calls" if {
	literature_call
	input.context.actuatesThisRound >= literature_calls_per_round
}

# ---- Revoke ---------------------------------------------------------------------------------------

violations contains sprintf("C6: seat %s is not an operator of ib1", [input.principal.seat]) if {
	at_ib
	input.action == "Revoke"
	not input.principal.seat in operator_seats
}

violations contains "C6: an operator is a person" if {
	at_ib
	input.action == "Revoke"
	actor != "person"
}

# ---- The record's review ------------------------------------------------------------------------------
# A choice of this deployment, in no record: before a dataset is released outside, a person reads ap1's
# record as ib1 holds it and signs what is missing from it. `recordGaps` and `recordReviewed` are ib1's
# own facts: the leases its watermarks can never cover, and whether a review of them is on its log.

record_review if {
	at_ib
	input.action == "Actuate"
	input.resource.tool == "facility.record_review"
}

violations contains "C7: the record is reviewed from the quality seat, by a person" if {
	record_review
	not reviewer
}

reviewer if {
	input.principal.seat == review_seat
	actor == "person"
}

violations contains "C7: the review does not state the gaps in the record" if {
	record_review
	object.get(input.inputs, "gaps_acknowledged", -1) != object.get(input.context, "recordGaps", -2)
}

violations contains "C8: no dataset is released before the record is reviewed" if {
	at_ib
	input.action == "Actuate"
	input.resource.tool == "data.release_external"
	object.get(input.context, "recordReviewed", false) != true
}
