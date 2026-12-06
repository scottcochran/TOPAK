package topak.standing_test

import data.topak.bundle

rev := {"class": "reversible", "t_irrev_ms": 60000, "permit": "local", "extent": {"kind": "ticks", "ticks": 12}, "beacon": false, "while_unattended": "permit"}

irr := {"class": "irreversible", "t_irrev_ms": 0, "permit": "release", "extent": {"kind": "act"}, "beacon": false, "while_unattended": "refuse"}

thinker := {"seat": "tm1", "domain": "run", "kind": "thinker"}

person := {"seat": "rel1", "domain": "run", "kind": "release", "actor": "person"}

gov := {"plane": "ap1", "planeKind": "autonomous", "permittedBy": "governor"}

relayed := {"plane": "ap1", "planeKind": "autonomous", "permittedBy": "release-act"}

actuate(p, tool, eff, ctx) := {"action": "Actuate", "principal": p, "resource": {"tool": tool, "digest": "d", "effect": eff}, "inputs": {}, "context": ctx}

test_scope_entry_passes if bundle.allow with input as actuate(thinker, "scope.acquire", rev, gov)

test_consult_passes if {
	bundle.allow with input as {"action": "Consult", "principal": thinker, "resource": {"object": "plan"}, "context": gov}
}

test_unknown_plane_refused if {
	not bundle.allow with input as {"action": "Consult", "principal": thinker, "context": {"plane": "ap9"}}
}

test_missing_plane_refused if {
	not bundle.allow with input as {"action": "Consult", "principal": thinker, "context": {}}
}

test_tool_outside_namespaces_refused if not bundle.allow with input as actuate(thinker, "net.upload", rev, gov)

test_release_by_person_relayed_passes if bundle.allow with input as actuate(person, "store.delete_raw", irr, relayed)

test_release_by_person_at_ib1_passes if {
	bundle.allow with input as actuate(person, "store.delete_raw", irr, {"plane": "ib1", "planeKind": "commanded"})
}

test_release_seat_held_by_agent_refused if {
	agent := object.union(person, {"actor": "agent"})
	not bundle.allow with input as actuate(agent, "store.delete_raw", irr, relayed)
}

test_release_seat_with_no_actor_refused if {
	not bundle.allow with input as actuate(object.remove(person, ["actor"]), "store.delete_raw", irr, relayed)
}

test_irreversible_under_thinker_refused if {
	not bundle.allow with input as actuate(thinker, "store.delete_raw", irr, {"plane": "ib1", "planeKind": "commanded"})
}

test_irreversible_originated_by_governor_refused if {
	not bundle.allow with input as actuate(person, "store.delete_raw", irr, gov)
}

test_irreversible_originated_by_autonomous_plane_refused if {
	not bundle.allow with input as actuate(person, "store.delete_raw", irr, object.union(gov, {"permittedBy": "plane"}))
}

test_no_effect_part_refused if {
	inp := {"action": "Actuate", "principal": thinker, "resource": {"tool": "scope.acquire", "digest": "d"}, "context": gov}
	not bundle.allow with input as inp
}

test_no_extent_refused if {
	not bundle.allow with input as actuate(thinker, "scope.acquire", object.remove(rev, ["extent"]), gov)
}

test_release_seat_report_passes if {
	bundle.allow with input as {"action": "Report", "principal": person, "resource": {"kind": "round"}, "context": {"plane": "ib1"}}
}

test_release_seat_cannot_route if {
	not bundle.allow with input as {"action": "Route", "principal": person, "resource": {"edge": "e-go"}, "context": {"plane": "ib1"}}
}

test_release_seat_cannot_actuate_reversible if {
	not bundle.allow with input as actuate(person, "scope.acquire", rev, relayed)
}
