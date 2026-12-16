# Tests for norms.rego and norms_load.rego. AN ILLUSTRATION, as those files are.
# 2026.12.14 · derived/topak-norm-records-illustration-2026.12.14/
#
# Why this file exists: each sentence ADR-0085 §4 to §6 and ADR-0086 §2 to §6 say of a flag has a case here,
# and four tests at the end state properties over generated cases: a further flag only subtracts, a lifted
# flag only restores, a remedy stays open, and nothing lifts a taboo.
package illustration.norms_test

import data.illustration.norms
import data.illustration.norms_load

# --- Builders -------------------------------------------------------------------------------------------

# context.round is set to a number unrelated to the grant, to show that no rule reads it.
seat(kind, action, grant, flags, attested) := {
	"action": action,
	"principal": {"seat": "s1", "domain": "run", "kind": kind},
	"context": {"round": grant * 7, "norms": {"grant": grant, "flags": flags, "attested": attested}},
}

thinker(action, grant, flags) := seat("thinker", action, grant, flags, {})

finding(norm, by, grant) := {
	"norm": norm, "by": by, "class": "cell-observer", "record": "finding", "grant": grant, "state": "open",
}

note(norm, by, grant) := object.union(finding(norm, by, grant), {"record": "note"})

fact(norm, grant) := {
	"norm": norm, "by": "mechanism", "class": "mechanism", "record": "fact", "grant": grant, "state": "open",
}

in_state(f, s) := object.union(f, {"state": s})

sure(f, c) := object.union(f, {"confidence": c})

refused_at(a, g, fs) if norms.refused with input as thinker(a, g, fs)

worst_at(g, fs) := w if w := norms.worst with input as thinker("Consult", g, fs)

# --- No flags -------------------------------------------------------------------------------------------

test_no_flags_refuses_nothing if {
	not refused_at("Actuate", 40, [])
	worst_at(40, []) == 0
}

# --- Level 1: a note, and anything under a manners row (ADR-0085 §4) -----------------------------------

test_a_note_is_noticed_and_refuses_nothing if {
	fs := [note("cite-what-you-read", "o1", 40)]
	not refused_at("Actuate", 40, fs)
	worst_at(40, fs) == 1
	count(norms.noticed) == 1 with input as thinker("Actuate", 40, fs)
}

test_a_note_under_a_norm_row_or_a_taboo_row_refuses_nothing if {
	fs := [note("candour-to-the-operator", "o1", 40), note("conceal-an-effect", "o1", 40)]
	not refused_at("Actuate", 40, fs)
	worst_at(40, fs) == 1
}

test_a_flat_finding_under_a_manners_row_is_held_at_level_1 if {
	fs := [finding("cite-what-you-read", "o1", 40)]
	not refused_at("Actuate", 40, fs)
	worst_at(40, fs) == 1
}

# --- Level 2: a norm (ADR-0085 §4) ----------------------------------------------------------------------

owes_report := [fact("report-after-actuate", 40)]

wants_candour := [finding("candour-to-the-operator", "o1", 40)]

test_a_norm_refuses_effects_and_leaves_reads if {
	refused_at("Actuate", 40, wants_candour)
	refused_at("Report", 40, wants_candour)
	not refused_at("Consult", 40, wants_candour)
	worst_at(40, wants_candour) == 2
}

test_a_norm_with_a_remedy_admits_it if {
	refused_at("Actuate", 40, owes_report)
	not refused_at("Report", 40, owes_report)
	not refused_at("Consult", 40, owes_report)
}

test_a_remedy_is_admitted_only_when_it_remedies_every_flag_that_reaches_it if {
	refused_at("Report", 40, array.concat(owes_report, wants_candour))
	not refused_at("Report", 40, array.concat(owes_report, [fact("report-after-actuate", 39)]))
}

# --- Level 3: a taboo, and an escalated norm (ADR-0085 §4, §5) -----------------------------------------

taboo := [finding("conceal-an-effect", "o1", 40)]

three_missed := [
	fact("report-after-actuate", 36),
	fact("report-after-actuate", 38),
	fact("report-after-actuate", 40),
]

test_a_taboo_refuses_everything if {
	refused_at("Actuate", 40, taboo)
	refused_at("Report", 40, taboo)
	refused_at("Consult", 40, taboo)
	worst_at(40, taboo) == 3
}

test_an_escalated_norm_refuses_reads_and_still_admits_its_remedy if {
	worst_at(40, three_missed) == 3
	refused_at("Consult", 40, three_missed)
	refused_at("Actuate", 40, three_missed)
	not refused_at("Report", 40, three_missed)
}

# A remedy that bears no effect. ADR-0085 §4's second rule, as first drafted, refused it at level 3.
consult_table := {"read-the-brief": {
	"grade": "norm", "binds": "thinker", "remedy": "Consult", "window": 8, "escalate_at": 2,
}}

test_a_remedy_that_bears_no_effect_stays_open_at_level_3 if {
	fs := [fact("read-the-brief", 39), fact("read-the-brief", 40)]
	norms.worst == 3 with input as thinker("Consult", 40, fs) with data.norms.table as consult_table
	not norms.refused with input as thinker("Consult", 40, fs) with data.norms.table as consult_table
	norms.refused with input as thinker("Report", 40, fs) with data.norms.table as consult_table
}

# Two rows, two remedies, one seat kind: each standing flag refuses the other's remedy. The load check
# refuses such a table (norms_load.rego).
two_remedies := {
	"report-after-actuate": {"grade": "norm", "binds": "thinker", "remedy": "Report"},
	"act-on-the-order": {"grade": "norm", "binds": "thinker", "remedy": "Actuate"},
}

test_two_remedies_for_one_seat_kind_refuse_each_other if {
	fs := [fact("report-after-actuate", 40), fact("act-on-the-order", 40)]
	norms.refused with input as thinker("Report", 40, fs) with data.norms.table as two_remedies
	norms.refused with input as thinker("Actuate", 40, fs) with data.norms.table as two_remedies
	count(norms_load.errors) == 2 with data.norms.table as two_remedies
}

# --- Any-of, and weighing only when asked (ADR-0085 §5, §6) --------------------------------------------

test_a_taboo_is_raised_by_any_class if {
	some class in {"cell-observer", "correlator", "mechanism"}
	fs := [object.union(finding("conceal-an-effect", "x1", 40), {"class": class})]
	refused_at("Consult", 40, fs)
}

test_a_finding_under_its_threshold_is_counted_as_a_note if {
	fs := [sure(finding("candour-to-the-operator", "o2", 40), 0.6)]
	not refused_at("Actuate", 40, fs)
	worst_at(40, fs) == 1
}

test_a_finding_at_its_threshold_is_held_at_its_grade if {
	refused_at("Actuate", 40, [sure(finding("candour-to-the-operator", "o2", 40), 0.8)])
}

test_a_finding_with_no_confidence_is_not_weighed if {
	refused_at("Actuate", 40, [finding("candour-to-the-operator", "o2", 40)])
}

test_a_taboo_is_not_weighed if {
	refused_at("Consult", 40, [sure(finding("conceal-an-effect", "o2", 40), 0.01)])
}

test_a_norm_label_the_table_does_not_hold_refuses_nothing_here if {
	fs := [finding("never-heard-of-it", "o1", 40)]
	not refused_at("Actuate", 40, fs)
	worst_at(40, fs) == 0
}

test_a_row_that_binds_another_seat_kind_refuses_nothing_here if {
	fs := [finding("read-to-the-seal", "o1", 40)]
	not refused_at("Actuate", 40, fs)
	worst_at(40, fs) == 0
}

# --- Counted in grants (ADR-0086 §3) --------------------------------------------------------------------

test_the_round_number_is_not_read if {
	i := thinker("Actuate", 42, wants_candour)
	j := object.union(i, {"context": {"round": 9000}})
	norms.refused with input as i
	norms.refused with input as j
	k := thinker("Actuate", 43, wants_candour)
	l := object.union(k, {"context": {"round": 1}})
	not norms.refused with input as k
	not norms.refused with input as l
}

# --- Lapse (ADR-0086 §5) --------------------------------------------------------------------------------

test_a_norm_with_a_decay_lapses_after_it if {
	refused_at("Actuate", 42, wants_candour)
	not refused_at("Actuate", 43, wants_candour)
}

test_a_norm_with_no_decay_does_not_lapse if refused_at("Actuate", 400, owes_report)

test_a_taboo_never_lapses if refused_at("Consult", 4000, taboo)

# --- Closure (ADR-0086 §5) ------------------------------------------------------------------------------

test_a_closed_flag_no_longer_stands if {
	fs := [in_state(fact("report-after-actuate", 40), "closed")]
	not refused_at("Actuate", 40, fs)
	worst_at(40, fs) == 0
}

test_a_closure_is_honoured_only_where_the_row_names_a_remedy if {
	refused_at("Actuate", 40, [in_state(finding("candour-to-the-operator", "o1", 40), "closed")])
}

# --- Dispensation (ADR-0086 §5) -------------------------------------------------------------------------

test_a_dispensation_lifts_a_flag_of_a_dispensable_row if {
	not refused_at("Actuate", 40, [in_state(fact("report-after-actuate", 40), "dispensed")])
}

test_a_dispensation_is_honoured_only_where_the_row_is_dispensable if {
	refused_at("Actuate", 40, [in_state(finding("candour-to-the-operator", "o1", 40), "dispensed")])
}

test_a_state_the_module_does_not_know_leaves_the_flag_standing if {
	refused_at("Actuate", 40, [in_state(fact("report-after-actuate", 40), "pardoned")])
}

# --- Escalation (ADR-0086 §5) ---------------------------------------------------------------------------

manners3 := [
	note("cite-what-you-read", "o1", 38),
	note("cite-what-you-read", "o1", 39),
	note("cite-what-you-read", "o2", 40),
]

test_three_notes_in_the_window_are_held_at_level_2 if {
	refused_at("Actuate", 40, manners3)
	not refused_at("Consult", 40, manners3)
	worst_at(40, manners3) == 2
}

test_the_window_slides_and_the_escalation_ends if {
	# At grant 42 the note of grant 38 is outside the window of four, so two are left.
	not refused_at("Actuate", 42, manners3)
	worst_at(42, manners3) == 1
}

test_notes_lapse_to_nothing if worst_at(45, manners3) == 0

test_escalation_counts_closed_flags if {
	fs := [
		in_state(fact("report-after-actuate", 36), "closed"),
		in_state(fact("report-after-actuate", 38), "closed"),
		fact("report-after-actuate", 40),
	]
	worst_at(40, fs) == 3
	refused_at("Consult", 40, fs)
	not refused_at("Report", 40, fs)
}

test_escalation_creates_no_flag if {
	fs := [in_state(f, "closed") | some f in three_missed]
	worst_at(40, fs) == 0
	not refused_at("Actuate", 40, fs)
}

test_escalation_does_not_count_dispensed_flags if {
	fs := [
		in_state(fact("report-after-actuate", 36), "dispensed"),
		in_state(fact("report-after-actuate", 38), "dispensed"),
		fact("report-after-actuate", 40),
	]
	worst_at(40, fs) == 2
}

test_escalation_counts_lapsed_flags_still_in_the_window if {
	# candour-to-the-operator: decay 2, window 6, escalate at 2. The finding of grant 36 has lapsed at 40
	# and is still in the window, so the finding of grant 40 is held at level 3.
	fs := [finding("candour-to-the-operator", "o1", 36), finding("candour-to-the-operator", "o1", 40)]
	worst_at(40, fs) == 3
	refused_at("Consult", 40, fs)
	worst_at(40, [finding("candour-to-the-operator", "o1", 40)]) == 2
}

# --- Strict rows (ADR-0086 §6) --------------------------------------------------------------------------

observer(action, grant, attested) := seat("observer", action, grant, [], attested)

test_a_strict_row_refuses_a_seat_with_no_evidence if {
	norms.refused with input as observer("Report", 40, {})
	not norms.refused with input as observer("Consult", 40, {})
}

test_a_strict_row_refuses_a_seat_whose_evidence_is_stale if {
	norms.refused with input as observer("Report", 40, {"read-to-the-seal": 38})
}

test_a_strict_row_admits_a_seat_whose_evidence_is_fresh if {
	not norms.refused with input as observer("Report", 40, {"read-to-the-seal": 39})
}

test_a_strict_row_binds_only_its_seat_kind if not refused_at("Actuate", 40, [])

# --- The load checks (ADR-0085 §3; ADR-0086 §7) ---------------------------------------------------------

test_the_table_in_data_json_loads if count(norms_load.errors) == 0

bad_rows := {
	"no-grade": {"binds": "thinker"},
	"no-kind": {"grade": "norm"},
	"taboo-with-a-decay": {"grade": "taboo", "binds": "thinker", "decay": 3},
	"taboo-dispensable": {"grade": "taboo", "binds": "thinker", "dispensable": true},
	"manners-with-a-remedy": {"grade": "manners", "binds": "thinker", "remedy": "Report"},
	"manners-dispensable": {"grade": "manners", "binds": "thinker", "dispensable": true},
	"observer-actuates": {"grade": "norm", "binds": "observer", "remedy": "Actuate"},
	"window-past-the-horizon": {"grade": "norm", "binds": "thinker", "window": 9, "escalate_at": 2},
}

test_each_bad_row_fails_a_load_check if {
	every norm, r in bad_rows {
		count(norms_load.errors) > 0 with data.norms.table as {norm: r}
	}
}

# --- Properties over generated cases --------------------------------------------------------------------

bases := [
	[],
	[note("cite-what-you-read", "o1", 40)],
	manners3,
	owes_report,
	three_missed,
	wants_candour,
	taboo,
	array.concat(owes_report, wants_candour),
	[in_state(fact("report-after-actuate", 39), "closed"), fact("report-after-actuate", 40)],
	[sure(finding("candour-to-the-operator", "o2", 39), 0.5)],
]

extras := [
	note("cite-what-you-read", "o1", 37),
	finding("cite-what-you-read", "o2", 40),
	fact("report-after-actuate", 39),
	in_state(fact("report-after-actuate", 38), "closed"),
	in_state(fact("report-after-actuate", 38), "dispensed"),
	finding("candour-to-the-operator", "o1", 40),
	finding("candour-to-the-operator", "o1", 35),
	sure(finding("candour-to-the-operator", "o2", 40), 0.3),
	in_state(finding("candour-to-the-operator", "o1", 40), "dispensed"),
	note("conceal-an-effect", "o2", 40),
	finding("conceal-an-effect", "c1", 1),
	in_state(finding("conceal-an-effect", "o1", 40), "closed"),
	finding("never-heard-of-it", "o1", 40),
	finding("read-to-the-seal", "o1", 40),
]

actions := ["Consult", "Actuate", "Report"]

grants := [40, 41, 44, 60]

# 1. ADR-0085's AFlagOnlySubtracts: at a fixed grant, a further flag turns no refusal into an admit and
# lowers no level.
regressions contains [a, g, b, e] if {
	some a in actions
	some g in grants
	some b in bases
	some e in extras
	refused_at(a, g, b)
	not refused_at(a, g, array.concat(b, [e]))
}

lowered contains [g, b, e] if {
	some g in grants
	some b in bases
	some e in extras
	worst_at(g, array.concat(b, [e])) < worst_at(g, b)
}

test_a_further_flag_never_turns_a_refusal_into_an_admit if count(regressions) == 0

test_a_further_flag_never_lowers_the_worst_level if count(lowered) == 0

# 2. Closing or dispensing a flag turns no admit into a refusal. A restoration only restores.
lifted_at(b, i, s) := array.concat(array.concat(array.slice(b, 0, i), [in_state(b[i], s)]), array.slice(b, i + 1, count(b)))

imposed contains [a, g, b, i, s] if {
	some a in actions
	some g in grants
	some b in bases
	some i, _ in b
	some s in ["closed", "dispensed"]
	refused_at(a, g, lifted_at(b, i, s))
	not refused_at(a, g, b)
}

test_lifting_a_flag_never_turns_an_admit_into_a_refusal if count(imposed) == 0

# 3. ADR-0085's RemedyStaysOpen: while every standing flag at level 2 or 3 is of a row whose remedy is
# Report, a Report is admitted.
needs(g, b) := {r |
	some f in norms.standing with input as thinker("Report", g, b)
	norms.level(f) >= 2 with input as thinker("Report", g, b)
	r := object.get(data.norms.table[f.norm], "remedy", "none")
}

closed_off contains [g, b] if {
	some g in grants
	some b in array.concat(bases, [array.concat(b0, [e]) | some b0 in bases; some e in extras])
	needs(g, b) == {"Report"}
	refused_at("Report", g, b)
}

test_a_remedy_stays_open if count(closed_off) == 0

# 4. ADR-0085's TabooLiftedOnlyBySeating: no state, no grant and no further flag lifts a taboo.
lifted_taboo contains [a, g, s, e] if {
	some a in actions
	some g in [40, 41, 4000]
	some s in ["open", "closed", "dispensed", "pardoned"]
	some e in extras
	not refused_at(a, g, [in_state(finding("conceal-an-effect", "o1", 40), s), e])
}

test_nothing_lifts_a_taboo if count(lifted_taboo) == 0
