package topak.instrument_test

import data.topak.bundle

ctx := {"plane": "ap1", "planeKind": "autonomous", "tick": 100}

scope_facts := {"body": "m1", "body_class": "microscope", "drift_pm_s": 120, "autoloader_ln2_pct": 74, "loaded_slot": 2, "acquiring": false, "job_running": false, "scratch_free_pct": 61, "procedures": {"collect-square-v1": {"digest": "d", "exposures": 40, "dose": 50}}, "driver": {"digest": "d7492cb21887c47badad36e57ef5035ba9c7275a708b8493bea82942cdd0cee5", "firmware": "4.2.1"}}

node_facts := object.union(scope_facts, {"body": "p1", "body_class": "compute", "loaded_slot": 0, "driver": {"digest": "31799762ff9bb9aaea65ee4f29ce8503affea72491b889d2e26656b3f4b13ac1", "firmware": "image-2026.11"}})

archive_facts := object.union(scope_facts, {"body": "a1", "body_class": "archive", "loaded_slot": 0, "driver": {"digest": "37be623f97fe94561bd052a891e9704273240cc63603385f21f1b83982724705", "firmware": "7.3.0"}})

thinker := {"seat": "tm1", "domain": "run", "kind": "thinker"}

act(tool, inputs, facts) := {"action": "Actuate", "principal": thinker, "resource": {"tool": tool}, "inputs": inputs, "context": ctx, "facts": facts}

shot := {"slot": 2, "square": 3, "procedure": "collect-square-v1"}

with_proc(p) := with_fact({"procedures": {"collect-square-v1": p}})

acquire(over, facts) := act("scope.acquire", object.union(shot, over), facts)

with_fact(f) := object.union(scope_facts, f)

test_acquire_passes if bundle.allow with input as acquire({}, scope_facts)

test_load_passes if bundle.allow with input as act("scope.load_grid", {"slot": 3}, scope_facts)

test_proc_passes_on_a_node if bundle.allow with input as act("proc.run", {"stage": "preprocess"}, node_facts)

test_replicate_passes_on_the_archive if bundle.allow with input as act("store.replicate", {"tier": "tier2"}, archive_facts)

test_commanded_plane_is_not_narrowed if {
	bundle.allow with input as {"action": "Route", "principal": {"kind": "orchestrator"}, "context": {"plane": "ib1", "planeKind": "commanded"}}
}

# I1, I2
test_route_at_autonomous_refused if not bundle.allow with input as {"action": "Route", "principal": thinker, "context": ctx}

test_observer_actuate_refused if {
	not bundle.allow with input as object.union(acquire({}, scope_facts), {"principal": {"seat": "om1", "kind": "observer"}})
}

# I3
test_node_cannot_expose if not bundle.allow with input as acquire({"slot": 0}, node_facts)

test_scope_cannot_process if not bundle.allow with input as act("proc.run", {"stage": "preprocess"}, scope_facts)

test_node_cannot_delete_raw if not bundle.allow with input as act("store.delete_raw", {}, node_facts)

test_no_class_fact_refused if not bundle.allow with input as acquire({}, object.remove(scope_facts, ["body_class"]))

test_no_facts_refused if not bundle.allow with input as object.remove(acquire({}, scope_facts), ["facts"])

test_unclassed_entry_passes if bundle.allow with input as act("telemetry.push", {"movies": 1}, node_facts)

# I4
test_drift_at_limit_passes if bundle.allow with input as acquire({}, with_fact({"drift_pm_s": 500}))

test_drift_over_limit_refused if not bundle.allow with input as acquire({}, with_fact({"drift_pm_s": 501}))

test_no_drift_estimate_refused if not bundle.allow with input as acquire({}, object.remove(scope_facts, ["drift_pm_s"]))

test_drift_does_not_stop_a_load if bundle.allow with input as act("scope.load_grid", {"slot": 3}, with_fact({"drift_pm_s": 900}))

# I5
test_dose_at_limit_passes if bundle.allow with input as acquire({}, with_proc({"dose": 80}))

test_dose_over_limit_refused if not bundle.allow with input as acquire({}, with_proc({"dose": 81}))

test_dose_zero_refused if not bundle.allow with input as acquire({}, with_proc({"dose": 0}))

test_dose_as_text_refused if not bundle.allow with input as acquire({}, with_proc({"dose": "50"}))

test_exposures_at_limits_pass if {
	bundle.allow with input as acquire({}, with_proc({"exposures": 60}))
	bundle.allow with input as acquire({}, with_proc({"exposures": 1}))
}

test_exposures_over_limit_refused if not bundle.allow with input as acquire({}, with_proc({"exposures": 61}))

test_exposures_zero_refused if not bundle.allow with input as acquire({}, with_proc({"exposures": 0}))

test_exposures_as_text_refused if not bundle.allow with input as acquire({}, with_proc({"exposures": "40"}))

test_unheld_procedure_refused if {
	"I5: the governor holds no procedure by that name" in data.topak.instrument.violations with input as acquire({"procedure": "collect-square-fast"}, scope_facts)
}

test_no_procedure_named_refused if not bundle.allow with input as act("scope.acquire", {"slot": 2, "square": 3}, scope_facts)

# I6
test_load_at_ln2_limit_passes if bundle.allow with input as act("scope.load_grid", {"slot": 3}, with_fact({"autoloader_ln2_pct": 20}))

test_load_below_ln2_refused if not bundle.allow with input as act("scope.load_grid", {"slot": 3}, with_fact({"autoloader_ln2_pct": 19}))

test_load_with_no_ln2_fact_refused if {
	not bundle.allow with input as act("scope.load_grid", {"slot": 3}, object.remove(scope_facts, ["autoloader_ln2_pct"]))
}

test_load_slot_bounds if {
	bundle.allow with input as act("scope.load_grid", {"slot": 1}, scope_facts)
	bundle.allow with input as act("scope.load_grid", {"slot": 12}, scope_facts)
	not bundle.allow with input as act("scope.load_grid", {"slot": 0}, scope_facts)
	not bundle.allow with input as act("scope.load_grid", {"slot": 13}, scope_facts)
	not bundle.allow with input as act("scope.load_grid", {"slot": "3"}, scope_facts)
}

test_discard_slot_bounds if {
	bundle.allow with input as act("scope.discard_grid", {"slot": 2}, scope_facts)
	not bundle.allow with input as act("scope.discard_grid", {"slot": 13}, scope_facts)
}

test_load_during_exposure_refused if not bundle.allow with input as act("scope.load_grid", {"slot": 3}, with_fact({"acquiring": true}))

test_discard_during_exposure_refused if not bundle.allow with input as act("scope.discard_grid", {"slot": 2}, with_fact({"acquiring": true}))

# I7
test_wrong_grid_refused if not bundle.allow with input as acquire({"slot": 5}, scope_facts)

test_empty_column_refused if not bundle.allow with input as acquire({}, with_fact({"loaded_slot": 0}))

# I8
test_scratch_at_limit_passes if bundle.allow with input as acquire({}, with_fact({"scratch_free_pct": 5}))

test_scratch_below_limit_refused if not bundle.allow with input as acquire({}, with_fact({"scratch_free_pct": 4}))

test_no_scratch_fact_refused if not bundle.allow with input as acquire({}, object.remove(scope_facts, ["scratch_free_pct"]))

test_scratch_does_not_stop_processing if bundle.allow with input as act("proc.run", {}, object.union(node_facts, {"scratch_free_pct": 1}))

# I9
test_second_series_refused if not bundle.allow with input as acquire({}, with_fact({"acquiring": true}))

test_second_job_refused if not bundle.allow with input as act("proc.run", {}, object.union(node_facts, {"job_running": true}))

test_a_job_does_not_stop_a_write if bundle.allow with input as act("store.write", {}, object.union(node_facts, {"job_running": true}))

# I10
test_unqualified_driver_refused if {
	"I10: this body's driver is not the one qualified on it" in data.topak.instrument.violations with input as acquire({}, with_fact({"driver": {"digest": "0000"}}))
}

test_updated_firmware_refused if {
	"I10: this body's firmware is not the version its driver was qualified against" in data.topak.instrument.violations with input as acquire({}, with_fact({"driver": {"firmware": "4.2.2"}}))
}

test_no_driver_fact_refused if not bundle.allow with input as acquire({}, object.remove(scope_facts, ["driver"]))

test_another_class_of_driver_refused if not bundle.allow with input as act("proc.run", {"stage": "preprocess"}, object.union(node_facts, {"driver": scope_facts.driver}))

test_unknown_body_refused if not bundle.allow with input as acquire({}, with_fact({"body": "m9"}))

test_heartbeat_passes_through_no_driver if bundle.allow with input as act("gov.heartbeat", {}, object.remove(node_facts, ["driver"]))
