# The equipment-class rules of deployment cryoem-night: a 300 kV cryo-TEM with a 12-slot autoloader, a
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

# I5. The detector's and the column's limits. The stack's request is what is bounded, so these read
# inputs, and each checks that a number is a number: every string sorts after every number in Rego.
violations contains "I5: the dose is not a number" if {
	actuates("scope.acquire")
	not is_number(args.dose)
}

violations contains "I5: the dose is outside the instrument's range" if {
	actuates("scope.acquire")
	is_number(args.dose)
	not dose_in_range
}

dose_in_range if {
	args.dose > 0
	args.dose <= dose_max
}

violations contains "I5: the exposure count is not a number" if {
	actuates("scope.acquire")
	not is_number(args.exposures)
}

violations contains "I5: the exposure count is outside the instrument's range" if {
	actuates("scope.acquire")
	is_number(args.exposures)
	not exposures_in_range
}

exposures_in_range if {
	args.exposures >= 1
	args.exposures <= exposures_max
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
