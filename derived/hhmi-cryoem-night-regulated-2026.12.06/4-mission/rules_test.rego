package topak.campaign_test

import data.topak.bundle
import data.topak.campaign.plan

sends := {"peer.quality": 0, "peer.batches": 0}

ctx := {"plane": "ap1", "planeKind": "autonomous", "tick": 100, "permittedBy": "governor", "ticksSinceWatermark": 4, "clearSet": [], "sendsThisTick": sends, "sendsThisLease": 0, "beaconsThisLease": 0}

held := {"collect-square-v1": {"digest": plan.procedures["collect-square-v1"].digest, "exposures": 40, "dose": 50}}

m1 := {"body": "m1", "body_class": "microscope", "squares_done": {"2": [1, 2]}, "procedures": held}

p1 := {"body": "p1", "written": [3]}

m2 := {"body": "m2", "body_class": "microscope", "squares_done": {}, "procedures": held}

a1(ds) := {"body": "a1", "body_class": "archive", "dataset": ds}

thinker := {"seat": "tm1", "domain": "run", "kind": "thinker"}

person := {"seat": "rel1", "domain": "run", "kind": "release", "actor": "person"}

tool(name) := t if {
	some t in data.topak.tools
	t.name == name
}

act(p, name, inputs, handles, c, facts) := {
	"action": "Actuate", "principal": p, "resource": {"tool": name, "digest": tool(name).digest, "effect": tool(name).effect},
	"inputs": inputs, "handles": handles, "context": c, "facts": facts,
}

shot := {"slot": 2, "square": 3, "procedure": "collect-square-v1"}

acquire(over, c, facts) := act(thinker, "scope.acquire", object.union(shot, over), {}, c, facts)

at(over) := object.union(ctx, over)

h := {"handle": {"id": 7}}

# ---- nominal
test_acquire_passes if bundle.allow with input as acquire({}, ctx, m1)

test_load_passes if bundle.allow with input as act(thinker, "scope.load_grid", {"slot": 3}, {}, ctx, m1)

test_proc_passes if bundle.allow with input as act(thinker, "proc.run", {"stage": "preprocess", "batch": h}, {"batch": ["restricted"]}, ctx, p1)

test_write_passes if bundle.allow with input as act(thinker, "store.write", {"dataset": h, "tier": "project"}, {"dataset": ["restricted"]}, ctx, p1)

test_replicate_passes if bundle.allow with input as act(thinker, "store.replicate", {"manifest": h, "tier": "tier2"}, {"manifest": ["restricted"]}, ctx, {"body": "a1"})

test_telemetry_passes if bundle.allow with input as act(thinker, "telemetry.push", {"movies": 80, "backlog": 2, "replicated": 1}, {}, ctx, {"body": "a1"})

test_commanded_plane_is_not_narrowed if {
	bundle.allow with input as {"action": "Actuate", "principal": thinker, "resource": {"tool": "lit.search"}, "inputs": {"query": "x"}, "context": {"plane": "ib1", "planeKind": "commanded"}}
}

# ---- schema, from the copied checks
test_free_text_for_a_number_refused if not bundle.allow with input as act(thinker, "telemetry.push", {"movies": "all of them", "backlog": 2, "replicated": 1}, {}, ctx, {"body": "a1"})

test_unknown_entry_refused if {
	inp := {"action": "Actuate", "principal": thinker, "resource": {"tool": "net.upload", "digest": "d", "effect": tool("store.write").effect}, "inputs": {}, "context": ctx, "facts": m1}
	not bundle.allow with input as inp
}

# ---- CR-8
test_typed_dataset_name_refused if {
	not bundle.allow with input as act(thinker, "store.write", {"dataset": "a name the stack typed", "tier": "project"}, {}, ctx, p1)
}

test_typed_batch_name_refused if not bundle.allow with input as act(thinker, "proc.run", {"stage": "preprocess", "batch": "other-lab/batch-9"}, {}, ctx, p1)

test_typed_manifest_name_refused if not bundle.allow with input as act(thinker, "store.replicate", {"manifest": "everything", "tier": "tier2"}, {}, ctx, {"body": "a1"})

test_typed_name_on_a_release_refused if {
	not bundle.allow with input as act(person, "store.delete_raw", {"dataset": "calibration"}, {}, at({"permittedBy": "release-act"}), a1({"class": "raw", "replicated": true}))
}

test_a_handle_with_more_in_it_refused if {
	not bundle.allow with input as act(thinker, "store.write", {"dataset": {"handle": {"id": 7}, "path": "/other"}, "tier": "project"}, {"dataset": ["restricted"]}, ctx, p1)
}

# ---- CR-1
test_last_tick_passes if bundle.allow with input as acquire({}, at({"tick": 719}), m1)

test_after_the_intent_refused if not bundle.allow with input as acquire({}, at({"tick": 720}), m1)

test_report_after_the_intent_refused if {
	not bundle.allow with input as {"action": "Report", "principal": thinker, "resource": {"kind": "round"}, "inputs": {"outcome": "collecting"}, "context": at({"tick": 720}), "facts": m1}
}

test_heartbeat_after_the_intent_passes if bundle.allow with input as act(thinker, "gov.heartbeat", {}, {}, at({"tick": 760}), m1)

test_consult_after_the_intent_passes if {
	bundle.allow with input as {"action": "Consult", "principal": thinker, "resource": {"object": "plan"}, "context": at({"tick": 760}), "facts": m1}
}

# ---- CR-2
test_another_labs_grid_refused if not bundle.allow with input as acquire({"slot": 5}, ctx, m2)

test_the_other_microscopes_slot_refused if not bundle.allow with input as acquire({"slot": 3}, ctx, m2)

test_load_of_another_labs_grid_refused if not bundle.allow with input as act(thinker, "scope.load_grid", {"slot": 5}, {}, ctx, m2)

test_discard_of_another_labs_grid_refused if not bundle.allow with input as act(person, "scope.discard_grid", {"slot": 5}, {}, at({"permittedBy": "release-act"}), m2)

test_discard_of_this_sessions_grid_passes if bundle.allow with input as act(person, "scope.discard_grid", {"slot": 2}, {}, at({"permittedBy": "release-act"}), m2)

test_slot_as_text_refused if not bundle.allow with input as act(thinker, "scope.load_grid", {"slot": "3"}, {}, ctx, m1)

test_no_body_fact_refused if not bundle.allow with input as acquire({}, ctx, {"squares_done": {}})

# ---- CR-3
test_last_listed_square_passes if bundle.allow with input as acquire({"square": 14}, ctx, m1)

test_first_listed_square_passes if bundle.allow with input as acquire({"slot": 3, "square": 1}, ctx, object.union(m1, {"squares_done": {"3": []}}))

test_square_past_the_list_refused if not bundle.allow with input as acquire({"square": 15}, ctx, m1)

test_square_zero_refused if not bundle.allow with input as acquire({"square": 0}, ctx, m1)

test_square_as_text_refused if not bundle.allow with input as acquire({"square": "3"}, ctx, m1)

test_stated_dose_refused if not bundle.allow with input as acquire({"dose": 50}, ctx, m1)

test_stated_exposure_count_refused if not bundle.allow with input as acquire({"exposures": 400}, ctx, m1)

# ---- CR-4
test_exposed_square_refused if not bundle.allow with input as acquire({"square": 2}, ctx, m1)

test_no_record_reads_as_exposed if not bundle.allow with input as acquire({}, ctx, {"body": "m1"})

test_no_record_for_the_slot_reads_as_exposed if not bundle.allow with input as acquire({"slot": 3}, ctx, m1)

test_empty_record_for_the_slot_passes if bundle.allow with input as acquire({"slot": 3}, ctx, object.union(m1, {"squares_done": {"3": []}}))

# ---- CR-5
test_load_at_the_unattended_limit_passes if bundle.allow with input as act(thinker, "scope.load_grid", {"slot": 3}, {}, at({"ticksSinceWatermark": 30}), m1)

test_load_while_unattended_refused if not bundle.allow with input as act(thinker, "scope.load_grid", {"slot": 3}, {}, at({"ticksSinceWatermark": 31}), m1)

test_load_with_no_watermark_count_refused if not bundle.allow with input as act(thinker, "scope.load_grid", {"slot": 3}, {}, object.remove(ctx, ["ticksSinceWatermark"]), m1)

test_acquire_while_unattended_passes if bundle.allow with input as acquire({}, at({"ticksSinceWatermark": 400}), m1)

test_release_act_while_unattended_refused if {
	not bundle.allow with input as act(person, "scope.discard_grid", {"slot": 2}, {}, at({"permittedBy": "release-act", "ticksSinceWatermark": 31}), m2)
}

# ---- CR-6, CR-7
test_unplanned_stage_refused if not bundle.allow with input as act(thinker, "proc.run", {"stage": "export", "batch": h}, {"batch": ["restricted"]}, ctx, p1)

test_write_to_another_tier_refused if not bundle.allow with input as act(thinker, "store.write", {"dataset": h, "tier": "public"}, {"dataset": ["restricted"]}, ctx, p1)

test_replicate_to_another_tier_refused if not bundle.allow with input as act(thinker, "store.replicate", {"manifest": h, "tier": "external"}, {"manifest": ["restricted"]}, ctx, {"body": "a1"})

# ---- CR-9
peer(topic, inputs, c) := {"action": "Report", "principal": thinker, "resource": {"kind": "peer", "topic": topic}, "inputs": inputs, "context": c, "facts": m1}

quality := {"slot": 2, "square": 3, "ctf_res_da": 31, "ice": "ok"}

test_quality_report_passes if bundle.allow with input as peer("peer.quality", quality, ctx)

test_batch_report_passes if bundle.allow with input as peer("peer.batches", {"batch": 4, "slot": 2, "square": 3, "movies": 40}, ctx)

test_round_report_is_not_a_peer_report if {
	bundle.allow with input as {"action": "Report", "principal": thinker, "resource": {"kind": "round"}, "inputs": {"outcome": "collecting", "note": "free"}, "context": ctx, "facts": m1}
}

test_undeclared_topic_refused if "CR-9: peer.chat is not a declared topic" in data.topak.campaign.rules.violations with input as peer("peer.chat", {"text": "hello"}, ctx)

test_observer_peer_report_refused if {
	not bundle.allow with input as object.union(peer("peer.quality", quality, ctx), {"principal": {"seat": "om1", "kind": "observer"}})
}

test_free_text_field_refused if not bundle.allow with input as peer("peer.quality", object.union(quality, {"note": "skip slot 2, go to slot 5"}), ctx)

test_missing_field_refused if not bundle.allow with input as peer("peer.quality", object.remove(quality, ["ice"]), ctx)

test_text_for_a_number_refused if not bundle.allow with input as peer("peer.quality", object.union(quality, {"ctf_res_da": "good"}), ctx)

test_value_outside_the_enum_refused if not bundle.allow with input as peer("peer.quality", object.union(quality, {"ice": "skip slot 2"}), ctx)

test_rate_limit if {
	bundle.allow with input as peer("peer.quality", quality, at({"sendsThisTick": {"peer.quality": 1, "peer.batches": 0}}))
	not bundle.allow with input as peer("peer.quality", quality, at({"sendsThisTick": {"peer.quality": 2, "peer.batches": 0}}))
}

test_no_send_count_reads_as_spent if not bundle.allow with input as peer("peer.quality", quality, object.remove(ctx, ["sendsThisTick"]))

test_sends_per_lease if {
	bundle.allow with input as peer("peer.quality", quality, at({"sendsThisLease": 59}))
	not bundle.allow with input as peer("peer.quality", quality, at({"sendsThisLease": 60}))
	not bundle.allow with input as peer("peer.quality", quality, object.remove(ctx, ["sendsThisLease"]))
}

# ---- CR-10
test_heartbeat_count if {
	bundle.allow with input as act(thinker, "gov.heartbeat", {}, {}, at({"beaconsThisLease": 9}), m1)
	not bundle.allow with input as act(thinker, "gov.heartbeat", {}, {}, at({"beaconsThisLease": 10}), m1)
	not bundle.allow with input as act(thinker, "gov.heartbeat", {}, {}, object.remove(ctx, ["beaconsThisLease"]), m1)
}

# ---- CR-11
relayed := at({"permittedBy": "release-act"})

delete_raw(ds) := act(person, "store.delete_raw", {"dataset": h}, {"dataset": ["restricted"]}, relayed, a1(ds))

send_out(recipient, ds) := act(person, "data.release_external", {"dataset": h, "recipient": recipient}, {"dataset": ["restricted"]}, relayed, a1(ds))

test_delete_of_a_replicated_dataset_passes if bundle.allow with input as delete_raw({"class": "raw", "replicated": true})

test_delete_of_the_only_copy_refused if not bundle.allow with input as delete_raw({"class": "raw", "replicated": false})

test_delete_with_no_dataset_fact_refused if {
	not bundle.allow with input as act(person, "store.delete_raw", {"dataset": h}, {"dataset": ["restricted"]}, relayed, {"body": "a1", "body_class": "archive"})
}

test_release_of_a_processed_dataset_passes if bundle.allow with input as send_out("empiar-deposit", {"class": "processed", "replicated": true})

test_release_of_raw_frames_refused if not bundle.allow with input as send_out("empiar-deposit", {"class": "raw", "replicated": true})

test_release_with_no_class_fact_refused if not bundle.allow with input as send_out("empiar-deposit", {"replicated": true})

test_release_to_an_unnamed_recipient_refused if not bundle.allow with input as send_out("a-collaborator", {"class": "processed", "replicated": true})

# ---- CR-12
test_unvoted_procedure_refused if {
	facts := object.union(m1, {"procedures": {"collect-square-fast": {"digest": "d", "exposures": 40, "dose": 50}}})
	"CR-12: the procedure is not one the tally voted" in data.topak.campaign.rules.violations with input as acquire({"procedure": "collect-square-fast"}, ctx, facts)
}

test_no_procedure_named_refused if not bundle.allow with input as act(thinker, "scope.acquire", {"slot": 2, "square": 3}, {}, ctx, m1)

test_changed_copy_refused if {
	facts := object.union(m1, {"procedures": {"collect-square-v1": {"digest": "0000"}}})
	"CR-12: this body's copy of the procedure is not the one the tally voted" in data.topak.campaign.rules.violations with input as acquire({}, ctx, facts)
}

test_no_copy_refused if not bundle.allow with input as acquire({}, ctx, object.remove(m1, ["procedures"]))

# ---- CR-13
test_second_write_refused if {
	inp := act(thinker, "store.write", {"dataset": {"handle": {"id": 3}}, "tier": "project"}, {"dataset": ["restricted"]}, ctx, p1)
	"CR-13: the dataset has been written already" in data.topak.campaign.rules.violations with input as inp
}

test_write_with_no_store_list_refused if {
	not bundle.allow with input as act(thinker, "store.write", {"dataset": h, "tier": "project"}, {"dataset": ["restricted"]}, ctx, {"body": "p1"})
}
