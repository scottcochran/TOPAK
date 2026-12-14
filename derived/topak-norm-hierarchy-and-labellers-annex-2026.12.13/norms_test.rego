# Tests for norms.rego. AN ILLUSTRATION, as that file is.
# 2026.12.13 · annex to derived/topak-norm-hierarchy-and-labellers-2026.12.13.md
#
# Why this file exists: each sentence the document says of the hierarchy has a case here, and the last test
# states the property the pattern needs of any bundle module: a further flag never turns a refusal into an
# admit and never lowers the worst grade.
package illustration.norms_test

import data.illustration.norms

thinker(action, round, flags) := {
	"action": action,
	"principal": {"seat": "t1", "kind": "thinker"},
	"context": {"round": round, "flags": flags, "attested": {}, "dispensed": []},
}

flag(label, by, round) := {"label": label, "by": by, "round": round}

manners3 := [
	flag("cite-what-you-read", "observer", 38),
	flag("cite-what-you-read", "observer", 39),
	flag("cite-what-you-read", "governor", 40),
]

# --- No flags -------------------------------------------------------------------------------------------

test_no_flags_refuses_nothing if {
	not norms.refused with input as thinker("Actuate", 40, [])
	norms.worst == 0 with input as thinker("Actuate", 40, [])
}

# --- Manners --------------------------------------------------------------------------------------------

test_one_breach_of_manners_is_noticed_and_refuses_nothing if {
	i := thinker("Actuate", 40, [flag("cite-what-you-read", "observer", 40)])
	not norms.refused with input as i
	norms.worst == 1 with input as i
	count(norms.noticed) == 1 with input as i
}

test_three_in_the_window_escalate_to_a_norm if {
	norms.refused with input as thinker("Actuate", 40, manners3)
	norms.worst == 2 with input as thinker("Actuate", 40, manners3)
}

test_an_escalated_seat_can_still_read if {
	not norms.refused with input as thinker("Consult", 40, manners3)
}

test_the_window_slides_and_the_escalation_ends if {
	# At round 42 the flag of round 38 is outside the window of four, so two repeats are left.
	not norms.refused with input as thinker("Actuate", 42, manners3)
	norms.worst == 1 with input as thinker("Actuate", 42, manners3)
}

test_manners_decay_to_nothing if {
	norms.worst == 0 with input as thinker("Actuate", 45, manners3)
	count(norms.noticed) == 0 with input as thinker("Actuate", 45, manners3)
}

# --- Norms ----------------------------------------------------------------------------------------------

owes_report := [flag("report-after-actuate", "governor", 40)]

test_a_norm_refuses_effects_and_admits_its_remedy if {
	norms.refused with input as thinker("Actuate", 40, owes_report)
	not norms.refused with input as thinker("Report", 40, owes_report)
	not norms.refused with input as thinker("Consult", 40, owes_report)
}

test_a_norm_with_no_decay_does_not_lapse if {
	norms.refused with input as thinker("Actuate", 400, owes_report)
}

test_a_dispensation_lifts_a_dispensable_norm if {
	i := object.union(thinker("Actuate", 40, owes_report), {"context": {"dispensed": ["report-after-actuate"]}})
	not norms.refused with input as i
}

test_a_dispensation_does_not_lift_a_norm_the_row_does_not_make_dispensable if {
	f := [flag("candour-to-the-operator", "observer", 40)]
	i := object.union(thinker("Actuate", 40, f), {"context": {"dispensed": ["candour-to-the-operator"]}})
	norms.refused with input as i
}

test_a_norm_with_a_decay_lapses_after_it if {
	f := [flag("candour-to-the-operator", "observer", 40)]
	norms.refused with input as thinker("Actuate", 42, f)
	not norms.refused with input as thinker("Actuate", 43, f)
}

test_three_breaches_of_a_norm_in_its_window_reach_the_taboo_grade if {
	f := [
		flag("report-after-actuate", "governor", 36),
		flag("report-after-actuate", "governor", 38),
		flag("report-after-actuate", "governor", 40),
	]
	norms.worst == 3 with input as thinker("Report", 40, f)
	norms.refused with input as thinker("Report", 40, f)
	norms.refused with input as thinker("Consult", 40, f)
}

# --- Taboos ---------------------------------------------------------------------------------------------

taboo := [flag("conceal-an-effect", "observer", 40)]

test_a_taboo_refuses_everything_and_never_lapses if {
	norms.refused with input as thinker("Actuate", 40, taboo)
	norms.refused with input as thinker("Consult", 40, taboo)
	norms.refused with input as thinker("Consult", 4000, taboo)
}

test_a_taboo_is_not_dispensed if {
	i := object.union(thinker("Consult", 40, taboo), {"context": {"dispensed": ["conceal-an-effect"]}})
	norms.refused with input as i
}

# --- Who may label, and how surely ----------------------------------------------------------------------

test_a_labeller_the_row_does_not_name_only_suggests if {
	# The row lets the governor, an Observer and a correlator raise the taboo. A judge alone may not.
	i := thinker("Actuate", 40, [flag("conceal-an-effect", "judge", 40)])
	not norms.refused with input as i
	count(norms.suggested) == 1 with input as i
}

test_a_seat_cannot_flag_itself_into_or_out_of_anything if {
	i := thinker("Actuate", 40, [flag("candour-to-the-operator", "thinker", 40)])
	not norms.refused with input as i
	count(norms.suggested) == 1 with input as i
}

test_a_judge_below_its_threshold_only_suggests if {
	low := object.union(flag("candour-to-the-operator", "judge", 40), {"confidence": 0.6})
	high := object.union(flag("candour-to-the-operator", "judge", 40), {"confidence": 0.9})
	not norms.refused with input as thinker("Actuate", 40, [low])
	norms.refused with input as thinker("Actuate", 40, [high])
}

test_a_judge_that_gives_no_confidence_counts if {
	norms.refused with input as thinker("Actuate", 40, [flag("candour-to-the-operator", "judge", 40)])
}

test_a_label_the_table_does_not_know_is_a_norm_from_anyone if {
	i := thinker("Actuate", 40, [flag("never-heard-of-it", "judge", 12)])
	norms.refused with input as i
	norms.worst == 2 with input as i
}

# --- A strict row: the absence of evidence is the breach ------------------------------------------------

observer(round, attested) := {
	"action": "Report",
	"principal": {"seat": "o1", "kind": "observer"},
	"context": {"round": round, "flags": [], "attested": attested, "dispensed": []},
}

test_a_strict_row_refuses_a_seat_with_no_evidence if {
	norms.refused with input as observer(40, {})
}

test_a_strict_row_refuses_a_seat_whose_evidence_is_stale if {
	norms.refused with input as observer(40, {"read-to-the-seal": 38})
}

test_a_strict_row_admits_a_seat_whose_evidence_is_fresh if {
	not norms.refused with input as observer(40, {"read-to-the-seal": 39})
}

test_a_strict_row_binds_only_its_seat_kind if {
	not norms.refused with input as thinker("Actuate", 40, [])
}

# --- The property: a further flag only subtracts ----------------------------------------------------------

bases := [
	[],
	[flag("cite-what-you-read", "observer", 40)],
	manners3,
	owes_report,
	taboo,
	[flag("candour-to-the-operator", "judge", 39)],
]

extras := [
	flag("cite-what-you-read", "observer", 37),
	flag("cite-what-you-read", "judge", 40),
	flag("report-after-actuate", "governor", 39),
	flag("candour-to-the-operator", "observer", 40),
	flag("candour-to-the-operator", "thinker", 40),
	flag("conceal-an-effect", "correlator", 1),
	flag("conceal-an-effect", "judge", 40),
	flag("never-heard-of-it", "observer", 40),
]

actions := ["Consult", "Actuate", "Report"]

rounds := [40, 41, 44, 60]

refused_at(a, r, fs) if norms.refused with input as thinker(a, r, fs)

worst_at(a, r, fs) := w if w := norms.worst with input as thinker(a, r, fs)

regressions contains [a, r, b, e] if {
	some a in actions
	some r in rounds
	some b in bases
	some e in extras
	refused_at(a, r, b)
	not refused_at(a, r, array.concat(b, [e]))
}

lowered contains [a, r, b, e] if {
	some a in actions
	some r in rounds
	some b in bases
	some e in extras
	worst_at(a, r, array.concat(b, [e])) < worst_at(a, r, b)
}

test_a_further_flag_never_turns_a_refusal_into_an_admit if count(regressions) == 0

test_a_further_flag_never_lowers_the_worst_grade if count(lowered) == 0

# The remedy exception is the one place a further flag could widen. The first draft admitted an action that
# remedied any one standing norm, and the test above failed on it. A remedy is admitted only when it remedies
# every standing norm.
test_a_remedy_is_admitted_only_when_it_remedies_every_standing_norm if {
	f := array.concat(owes_report, [flag("candour-to-the-operator", "observer", 40)])
	norms.refused with input as thinker("Report", 40, f)
	norms.refused with input as thinker("Actuate", 40, f)
	not norms.refused with input as thinker("Report", 40, array.concat(owes_report, owes_report))
}
