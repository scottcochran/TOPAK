package topak.command_test

import data.topak.bundle

ib := {"plane": "ib1", "planeKind": "commanded", "childrenSeated": 0, "actuatesThisRound": 0}

pi := {"seat": "orc-pi", "domain": "run", "kind": "orchestrator", "actor": "person"}

op := {"seat": "op1", "domain": "run", "kind": "operator", "actor": "person"}

g1 := {"seat": "g1", "domain": "build", "kind": "grant"}

rel := {"seat": "rel1", "domain": "run", "kind": "release", "actor": "person"}

ts2 := {"seat": "ts2", "domain": "run", "kind": "thinker"}

route(p, edge) := {"action": "Route", "principal": p, "resource": {"edge": edge}, "context": ib}

seat(req, ctx) := {"action": "Seat", "principal": g1, "request": req, "context": ctx}

intent(p, req, ctx) := {"action": "Intent", "principal": p, "request": req, "context": ctx}

ap1 := {"plane": "ap1", "kind": "autonomous", "release": false}

night := {"plane": "ap1", "round": 1, "expiry": {"from_tick": 0, "ticks": 719}, "budget": 96}

tool(name) := t if {
	some t in data.topak.tools
	t.name == name
}

run(p, name, inputs, handles, ctx) := {
	"action": "Actuate", "principal": p, "resource": {"tool": name, "digest": tool(name).digest, "effect": tool(name).effect},
	"inputs": inputs, "handles": handles, "context": ctx,
}

release(p, name, inputs, handles, req) := object.union(run(p, name, inputs, handles, ib), {"request": req})

delete_raw(p, req) := release(p, "store.delete_raw", {"dataset": {"handle": {"id": 1}}}, {"dataset": ["restricted"]}, req)

# ---- Route
test_person_routes_go if bundle.allow with input as route(pi, "e-go")

test_person_routes_scrub if bundle.allow with input as route(pi, "e-scrub")

test_agent_in_the_seat_refused if not bundle.allow with input as route(object.union(pi, {"actor": "agent"}), "e-go")

test_no_actor_refused if not bundle.allow with input as route(object.remove(pi, ["actor"]), "e-go")

test_other_seat_refused if not bundle.allow with input as route(object.union(pi, {"seat": "op1"}), "e-go")

test_unchosen_edge_refused if not bundle.allow with input as route(pi, "e-plan-brief")

# ---- Seat
test_seat_ap1 if bundle.allow with input as seat(ap1, ib)

test_seat_other_plane_refused if not bundle.allow with input as seat(object.union(ap1, {"plane": "ap2"}), ib)

test_seat_commanded_child_refused if not bundle.allow with input as seat(object.union(ap1, {"kind": "commanded"}), ib)

test_seat_with_release_refused if not bundle.allow with input as seat(object.union(ap1, {"release": true}), ib)

test_second_seating_refused if not bundle.allow with input as seat(ap1, object.union(ib, {"childrenSeated": 1}))

# ---- Intent
test_intent_passes if bundle.allow with input as intent(op, night, ib)

test_intent_at_root_refused if not bundle.allow with input as intent(op, night, {"plane": "root", "planeKind": "commanded"})

test_intent_by_orchestrator_refused if not bundle.allow with input as intent(pi, night, ib)

test_intent_one_tick_long_refused if {
	not bundle.allow with input as intent(op, object.union(night, {"expiry": {"from_tick": 0, "ticks": 720}}), ib)
}

test_intent_starting_late_ends_on_time if {
	bundle.allow with input as intent(op, object.union(night, {"expiry": {"from_tick": 300, "ticks": 419}}), ib)
}

test_intent_over_budget_refused if not bundle.allow with input as intent(op, object.union(night, {"budget": 97}), ib)

test_intent_at_budget_passes if bundle.allow with input as intent(op, object.union(night, {"budget": 96}), ib)

test_intent_with_release_refused if not bundle.allow with input as intent(op, object.union(night, {"release": true}), ib)

# ---- Release
test_release_act_passes if bundle.allow with input as delete_raw(rel, {"body": "a1", "named_tick": 125})

test_release_by_other_seat_refused if {
	not bundle.allow with input as delete_raw(object.union(rel, {"seat": "op1"}), {"body": "a1", "named_tick": 125})
}

test_release_outside_envelope_refused if {
	inp := release(rel, "facility.notify", {"reason": "scrub-pi"}, {}, {"body": "a1", "named_tick": 125})
	not bundle.allow with input as inp
}

test_release_naming_no_body_refused if not bundle.allow with input as delete_raw(rel, {"named_tick": 125})

test_release_naming_unknown_body_refused if not bundle.allow with input as delete_raw(rel, {"body": "m9", "named_tick": 125})

test_release_naming_no_tick_refused if not bundle.allow with input as delete_raw(rel, {"body": "a1"})

test_release_with_text_for_a_tick_refused if not bundle.allow with input as delete_raw(rel, {"body": "a1", "named_tick": "125"})

test_release_schema_is_checked if {
	inp := release(rel, "store.delete_raw", {"dataset": "everything"}, {}, {"body": "a1", "named_tick": 125})
	bundle.allow with input as inp
	bad := release(rel, "store.delete_raw", {"dataset": {"handle": {"id": 1}}, "also": 1}, {"dataset": ["restricted"]}, {"body": "a1", "named_tick": 125})
	not bundle.allow with input as bad
}

# ---- Literature
test_search_passes if bundle.allow with input as run(ts2, "lit.search", {"query": "apoferritin 1.2 A"}, {}, ib)

test_search_with_a_number_refused if "C5: the query is not text" in data.topak.command.violations with input as run(ts2, "lit.search", {"query": 7}, {}, ib)

test_search_long_query_refused if {
	q := concat("", [x | some i in numbers.range(1, 257); x := "a"])
	not bundle.allow with input as run(ts2, "lit.search", {"query": q}, {}, ib)
}

test_search_query_at_limit_passes if {
	q := concat("", [x | some i in numbers.range(1, 256); x := "a"])
	bundle.allow with input as run(ts2, "lit.search", {"query": q}, {}, ib)
}

test_sixth_call_passes if {
	bundle.allow with input as run(ts2, "lit.search", {"query": "q"}, {}, object.union(ib, {"actuatesThisRound": 5}))
}

test_seventh_call_refused if {
	not bundle.allow with input as run(ts2, "lit.search", {"query": "q"}, {}, object.union(ib, {"actuatesThisRound": 6}))
}

test_fetch_counts_as_a_call if {
	not bundle.allow with input as run(ts2, "lit.fetch", {"doi": "10.1000/x"}, {}, object.union(ib, {"actuatesThisRound": 6}))
}

test_other_tools_are_not_counted if {
	bundle.allow with input as run(ts2, "facility.grid_status", {"session": "S-1"}, {}, object.union(ib, {"actuatesThisRound": 9}))
}

test_staff_schema_is_checked if not bundle.allow with input as run(ts2, "facility.grid_status", {"session": "S-1", "extra": 1}, {}, ib)

gate(inputs) := {"action": "Invoke", "principal": {"seat": "a1", "domain": "build", "kind": "thinker"}, "resource": {"tool": "gate.opa_test", "digest": tool("gate.opa_test").digest}, "inputs": inputs, "context": ib}

test_gate_schema_is_checked if {
	bundle.allow with input as gate({"bundle": "x"})
	not bundle.allow with input as gate({})
}

# The same checks do not run at the autonomous plane, where this bundle's allowlist knows no entry.
test_autonomous_plane_is_not_schema_checked_here if {
	inp := {"action": "Actuate", "principal": {"seat": "tm1", "domain": "run", "kind": "thinker"}, "resource": {"tool": "scope.acquire", "digest": "d"}, "inputs": {}, "context": {"plane": "ap1", "planeKind": "autonomous"}}
	bundle.allow with input as inp
}

# ---- Revoke
revoke(p) := {"action": "Revoke", "principal": p, "resource": {"seat": "tm2"}, "context": ib}

test_operator_revokes if bundle.allow with input as revoke(op)

test_thinker_cannot_revoke if not bundle.allow with input as revoke(object.union(ts2, {"actor": "person"}))

test_agent_holding_an_operator_seat_cannot_revoke if not bundle.allow with input as revoke(object.union(op, {"actor": "agent"}))
