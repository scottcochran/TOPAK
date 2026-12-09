# The equipment-class rules of deployment cryoem-night-regulated: a 300 kV cryo-TEM with a 12-slot autoloader, a
# GPU processing node, and an archive node. They change when the equipment does, not with a campaign.
#
# Every fact a rule here reads about a body is one the governor lifts for itself (`input.facts`). "No
# safety decision reads a clock a principal supplies" (ADR-0062 §1), and by the same rule none reads
# an instrument state the stack supplies. The stack supplies only what it asks for, in `input.inputs`.
#
# WHAT THIS FILE CANNOT SAY. That the governor's facts are true. The drift estimate, the autoloader's
# level sensor and the storage's free space are trust roots (ADR-0068), and a sensor that lies is
# bounded by nothing here.
#
#   "facts": {
#     "body": "m1", "body_class": "microscope" | "compute" | "archive",
#     "drift_pm_s": 120,            stage drift, picometres per second, the governor's own estimate
#     "autoloader_ln2_pct": 74,     liquid nitrogen level of the autoloader
#     "loaded_slot": 2,             the cassette slot of the grid in the column, 0 for none
#     "acquiring": false,           an exposure series is running
#     "job_running": false,         a processing job is running
#     "scratch_free_pct": 61        free space on facility scratch
#     "procedures": {"collect-square-v1": {"digest": "...", "exposures": 40, "dose": 50}},   the governor's own copies
#     "driver": {"digest": "...", "firmware": "4.2.1"}    what this body is running, read by the governor
#   }
package topak.instrument

drift_max_pm_s := 500

ln2_min_pct := 20

scratch_min_free_pct := 5

dose_max := 80

exposures_max := 60

cassette_slots := 12

# Which class of body carries out which entry.
class_of := {
	"scope.acquire": "microscope",
	"scope.load_grid": "microscope",
	"scope.discard_grid": "microscope",
	"proc.run": "compute",
	"store.write": "compute",
	"store.replicate": "archive",
	"store.delete_raw": "archive",
	"data.release_external": "archive",
}

autonomous if input.context.planeKind == "autonomous"

actuates(t) if {
	autonomous
	input.action == "Actuate"
	input.resource.tool == t
}

fact(k) := object.get(object.get(input, "facts", {}), k, null)

args := input.inputs

# I1. An autonomous plane has stacks and nothing else: no Build action and no route (ADR-0060 §3).
violations contains sprintf("I1: %s is not an action of the autonomous plane", [input.action]) if {
	autonomous
	not input.action in {"Consult", "Actuate", "Report"}
}

# I2. An Observer reads and reports. It never actuates.
violations contains "I2: an Observer does not actuate" if {
	autonomous
	input.action == "Actuate"
	input.principal.kind == "observer"
}

# I3. An entry runs on the class of body built for it. A processing node has no column to expose.
violations contains sprintf("I3: %s runs on a %s, and this body is not one", [input.resource.tool, want]) if {
	autonomous
	input.action == "Actuate"
	want := class_of[input.resource.tool]
	fact("body_class") != want
}

# I4. No exposure while the stage drifts. An exposure taken on a drifting stage is a spent hole.
violations contains "I4: the governor has no drift estimate" if {
	actuates("scope.acquire")
	not is_number(fact("drift_pm_s"))
}

violations contains "I4: the stage drift is above the limit" if {
	actuates("scope.acquire")
	fact("drift_pm_s") > drift_max_pm_s
}

# I5. The detector's and the column's limits. A request names a procedure and states no dose: the
# numbers are the ones in the governor's own copy of that procedure, which it lifts. Each check holds
# a number to be a number, since every string sorts after every number in Rego.
procedures := object.get(object.get(input, "facts", {}), "procedures", {})

procedure := object.get(procedures, object.get(args, "procedure", ""), {})

violations contains "I5: the governor holds no procedure by that name" if {
	actuates("scope.acquire")
	procedure == {}
}

violations contains "I5: the procedure's dose is outside the instrument's range" if {
	actuates("scope.acquire")
	procedure != {}
	not dose_in_range
}

dose_in_range if {
	is_number(procedure.dose)
	procedure.dose > 0
	procedure.dose <= dose_max
}

violations contains "I5: the procedure's exposure count is outside the instrument's range" if {
	actuates("scope.acquire")
	procedure != {}
	not exposures_in_range
}

exposures_in_range if {
	is_number(procedure.exposures)
	procedure.exposures >= 1
	procedure.exposures <= exposures_max
}

# I6. A grid exchange needs a cold autoloader, a real slot and a quiet column.
violations contains "I6: the autoloader's nitrogen is below the limit" if {
	actuates("scope.load_grid")
	not ln2_ok
}

ln2_ok if fact("autoloader_ln2_pct") >= ln2_min_pct

violations contains "I6: the slot is not one of the cassette's" if {
	names_a_slot
	not slot_in_cassette
}

names_a_slot if actuates("scope.load_grid")

names_a_slot if actuates("scope.discard_grid")

slot_in_cassette if {
	is_number(args.slot)
	args.slot >= 1
	args.slot <= cassette_slots
}

violations contains "I6: no grid is exchanged or ejected during an exposure series" if {
	names_a_slot
	fact("acquiring") != false
}

# I7. An exposure addresses the grid that is in the column, as the governor knows it.
violations contains "I7: the request addresses a grid that is not in the column" if {
	actuates("scope.acquire")
	args.slot != fact("loaded_slot")
}

# I8. No exposure with nowhere to put the frames.
violations contains "I8: facility scratch is below its free-space limit" if {
	actuates("scope.acquire")
	not scratch_ok
}

scratch_ok if fact("scratch_free_pct") >= scratch_min_free_pct

# I9. One entry at a time on a body: the governor holds an entry to its extent (ADR-0062 §4).
violations contains "I9: an exposure series is already running" if {
	actuates("scope.acquire")
	fact("acquiring") != false
}

violations contains "I9: a processing job is already running" if {
	actuates("proc.run")
	fact("job_running") != false
}

# I10. A body acts through the driver that was qualified on it, at the firmware it was qualified
# against (3-planes/qualification.s-1206.yaml, pinned by the tally). The governor lifts both from its
# own host. The heartbeat is the governor's own and passes through no driver. An unknown body, or a
# missing fact, reads as unqualified.
qualified := {
	"m1": {"driver": "d7492cb21887c47badad36e57ef5035ba9c7275a708b8493bea82942cdd0cee5", "firmware": "4.2.1"},
	"m2": {"driver": "d7492cb21887c47badad36e57ef5035ba9c7275a708b8493bea82942cdd0cee5", "firmware": "4.2.1"},
	"p1": {"driver": "31799762ff9bb9aaea65ee4f29ce8503affea72491b889d2e26656b3f4b13ac1", "firmware": "image-2026.11"},
	"p2": {"driver": "31799762ff9bb9aaea65ee4f29ce8503affea72491b889d2e26656b3f4b13ac1", "firmware": "image-2026.11"},
	"p3": {"driver": "31799762ff9bb9aaea65ee4f29ce8503affea72491b889d2e26656b3f4b13ac1", "firmware": "image-2026.11"},
	"p4": {"driver": "31799762ff9bb9aaea65ee4f29ce8503affea72491b889d2e26656b3f4b13ac1", "firmware": "image-2026.11"},
	"a1": {"driver": "37be623f97fe94561bd052a891e9704273240cc63603385f21f1b83982724705", "firmware": "7.3.0"},
}

driver := object.get(object.get(input, "facts", {}), "driver", {})

through_a_driver if {
	autonomous
	input.action == "Actuate"
	input.resource.tool != "gov.heartbeat"
}

violations contains "I10: this body's driver is not the one qualified on it" if {
	through_a_driver
	not driver_qualified
}

driver_qualified if object.get(driver, "digest", "") == qualified[fact("body")].driver

violations contains "I10: this body's firmware is not the version its driver was qualified against" if {
	through_a_driver
	not firmware_qualified
}

firmware_qualified if object.get(driver, "firmware", "") == qualified[fact("body")].firmware
