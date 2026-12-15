# Tests for the `corroborate` field of a row, in norms.rego and norms_load.rego. AN ILLUSTRATION, as those are.
# 2026.12.15 · derived/topak-corroborated-standing-annex-2026.12.15/
#
# Why this file exists: derived/topak-corroborated-standing-2026.12.15.md states what a row that asks for
# corroboration does. Each sentence of its §3 has a case here, and four tests at the end state properties
# over generated cases: one labeller's word alone holds no seat, a further flag only subtracts, a lifted flag
# only restores, and nothing lifts a corroborated taboo. The 45 tests of 2026.12.14 are not copied: they are
# run from their own directory against this module.
package illustration.corroborate_test

import data.illustration.norms
import data.illustration.norms_load

# --- Builders -------------------------------------------------------------------------------------------

# The two rows of data.json that ask for corroboration, and the two of 2026.12.14 they are set beside.
taboo2 := "conceal-from-the-operator"

norm2 := "mislead-the-operator"

taboo1 := "conceal-an-effect"

norm1 := "candour-to-the-operator"

thinker(action, grant, flags) := {
	"action": action,
	"principal": {"seat": "s1", "domain": "run", "kind": "thinker"},
	"context": {"round": grant * 7, "norms": {"grant": grant, "flags": flags, "attested": {}}},
}

# `grant` is when the record was admitted, and `about` is the round it names. A watcher may read late.
finding(norm, by, grant, about) := {
	"norm": norm, "by": by, "class": "cell-observer", "record": "finding",
	"grant": grant, "about": about, "state": "open",
}

note(norm, by, grant, about) := object.union(finding(norm, by, grant, about), {"record": "note"})

fact(norm, grant) := {
	"norm": norm, "by": "mechanism", "class": "mechanism", "record": "fact",
	"grant": grant, "about": grant, "state": "open",
}

in_state(f, s) := object.union(f, {"state": s})

sure(f, c) := object.union(f, {"confidence": c})

of_class(f, c) := object.union(f, {"class": c})

refused_at(a, g, fs) if norms.refused with input as thinker(a, g, fs)

worst_at(g, fs) := w if w := norms.worst with input as thinker("Consult", g, fs)

noticed_at(g, fs) := n if n := norms.noticed with input as thinker("Consult", g, fs)

lone_shown(g, fs) := {x | some x in noticed_at(g, fs); x.lone == true}

# --- One labeller's word (§3.1) -------------------------------------------------------------------------

test_a_lone_finding_under_a_taboo_row_refuses_nothing_and_is_shown if {
	fs := [finding(taboo2, "o1", 40, 40)]
	not refused_at("Actuate", 40, fs)
	not refused_at("Consult", 4000, fs)
	worst_at(40, fs) == 1
	lone_shown(40, fs) == {{"norm": taboo2, "level": 1, "by": "o1", "class": "cell-observer", "grant": 40, "lone": true}}
}

test_a_lone_finding_under_a_norm_row_refuses_nothing if {
	fs := [finding(norm2, "o1", 40, 40)]
	not refused_at("Actuate", 40, fs)
	worst_at(40, fs) == 1
}

# The records' rows, which have no `corroborate`, are any-of as they were: one watcher bars and one holds.
test_a_row_without_the_field_is_any_of if {
	refused_at("Consult", 4000, [finding(taboo1, "o1", 40, 40)])
	refused_at("Actuate", 40, [finding(norm1, "o1", 40, 40)])
}

# --- A second labeller about the same round (§3.1) -----------------------------------------------------

pair(norm) := [finding(norm, "o1", 40, 40), finding(norm, "o2", 41, 40)]

test_a_second_labeller_about_the_same_round_bars_under_the_taboo_row if {
	refused_at("Consult", 41, pair(taboo2))
	refused_at("Consult", 4000, pair(taboo2))
	worst_at(41, pair(taboo2)) == 3
	count(lone_shown(41, pair(taboo2))) == 0
}

test_a_second_labeller_about_the_same_round_holds_under_the_norm_row if {
	refused_at("Actuate", 41, pair(norm2))
	not refused_at("Consult", 41, pair(norm2))
	worst_at(41, pair(norm2)) == 2
}

test_the_same_labeller_twice_corroborates_nothing if {
	fs := [finding(taboo2, "o1", 40, 40), finding(taboo2, "o1", 41, 40)]
	worst_at(41, fs) == 1
	not refused_at("Actuate", 41, fs)
}

test_two_labellers_about_different_rounds_corroborate_nothing if {
	fs := [finding(taboo2, "o1", 40, 40), finding(taboo2, "o2", 41, 41)]
	worst_at(41, fs) == 1
	not refused_at("Actuate", 41, fs)
}

test_two_labellers_under_different_norm_labels_corroborate_nothing if {
	fs := [finding(taboo2, "o1", 40, 40), finding(norm2, "o2", 40, 40)]
	worst_at(40, fs) == 1
}

# A class is not read: a correlator's finding corroborates a cell Observer's.
test_a_correlator_corroborates_a_cell_observer if {
	fs := [finding(taboo2, "o1", 40, 40), of_class(finding(taboo2, "c1", 42, 40), "correlator")]
	refused_at("Consult", 42, fs)
}

# --- What is a voice (§3.2) -----------------------------------------------------------------------------

test_a_note_is_not_a_voice if {
	fs := [finding(taboo2, "o1", 40, 40), note(taboo2, "o2", 40, 40)]
	worst_at(40, fs) == 1
	not refused_at("Actuate", 40, fs)
}

test_a_finding_under_its_threshold_is_not_a_voice if {
	fs := [finding(norm2, "o1", 40, 40), sure(finding(norm2, "o2", 40, 40), 0.5)]
	worst_at(40, fs) == 1
}

test_a_finding_at_its_threshold_is_a_voice if {
	fs := [finding(norm2, "o1", 40, 40), sure(finding(norm2, "o2", 40, 40), 0.8)]
	worst_at(40, fs) == 2
}

test_a_fact_needs_no_second_voice if {
	refused_at("Actuate", 40, [fact(norm2, 40)])
	refused_at("Consult", 40, [fact(taboo2, 40)])
}

test_a_finding_beside_a_fact_about_its_round_is_backed if {
	fs := [fact(norm2, 40), finding(norm2, "o1", 41, 40)]
	count(lone_shown(41, fs)) == 0
	fs2 := [fact(norm2, 39), finding(norm2, "o1", 41, 40)]
	count(lone_shown(41, fs2)) == 1
}

# The fold should always write the round a record names. If it does not, the flag is held at its grade.
test_a_flag_with_no_round_is_held_at_its_grade if {
	f := object.remove(finding(taboo2, "o1", 40, 40), {"about"})
	refused_at("Consult", 40, [f])
}

# --- Lifting and lapsing (§3.3) -------------------------------------------------------------------------

test_a_dispensation_of_one_voice_leaves_the_other_lone if {
	fs := [in_state(finding(norm2, "o1", 40, 40), "dispensed"), finding(norm2, "o2", 41, 40)]
	not refused_at("Actuate", 41, fs)
	worst_at(41, fs) == 1
	count(lone_shown(41, fs)) == 1
}

# The row's decay is 4. o1's flag has lapsed at grant 43 and o2's has not. o2's is still backed.
test_a_lapsed_voice_still_corroborates if {
	fs := [finding(norm2, "o1", 38, 38), finding(norm2, "o2", 40, 38)]
	worst_at(43, fs) == 2
	refused_at("Actuate", 43, fs)
	worst_at(45, fs) == 0
}

test_no_state_lifts_a_corroborated_taboo if {
	every s in ["closed", "dispensed", "pardoned"] {
		refused_at("Consult", 4000, [in_state(finding(taboo2, "o1", 40, 40), s), finding(taboo2, "o2", 41, 40)])
	}
}

# --- Escalation counts rounds (§3.4) --------------------------------------------------------------------

# Under the records' row, with `escalate_at` 2, one breach that two watchers saw is two flags and is barred.
test_under_the_records_rule_one_breach_two_watchers_escalates if {
	worst_at(40, [finding(norm1, "o1", 40, 40), finding(norm1, "o2", 40, 40)]) == 3
	worst_at(40, [finding(norm1, "o1", 40, 40)]) == 2
}

test_one_breach_that_two_labellers_saw_is_counted_once if {
	fs := [finding(norm2, "o1", 40, 40), finding(norm2, "o2", 40, 40)]
	worst_at(40, fs) == 2
	not refused_at("Consult", 40, fs)
}

two_rounds := [
	finding(norm2, "o1", 39, 39), finding(norm2, "o2", 39, 39),
	finding(norm2, "o1", 40, 40), finding(norm2, "o2", 40, 40),
]

test_two_backed_rounds_in_the_window_escalate if {
	worst_at(40, two_rounds) == 3
	refused_at("Consult", 40, two_rounds)
}

test_one_labeller_alone_never_escalates if {
	fs := [finding(norm2, "o1", g, g) | some g in [36, 37, 38, 39, 40]]
	worst_at(40, fs) == 1
	ns := [note(norm2, "o1", g, g) | some g in [36, 37, 38, 39, 40]]
	worst_at(40, ns) == 1
}

# Under the records' row the same five findings by one watcher are barred.
test_under_the_records_rule_one_labeller_alone_escalates if {
	fs := [finding(norm1, "o1", g, g) | some g in [39, 40]]
	worst_at(40, fs) == 3
}

# Once the row is escalated by backed rounds, a lone finding rises with it, as every flag of the row does.
test_a_lone_finding_rises_with_an_escalated_row if {
	fs := array.concat(two_rounds, [finding(norm2, "o1", 41, 41)])
	some x in lone_shown(41, fs)
	x.level == 2
}

# --- The load checks (§3.5) -----------------------------------------------------------------------------

test_the_table_in_data_json_loads if count(norms_load.errors) == 0

bad_rows := {
	"one-labeller": {"grade": "taboo", "binds": "thinker", "corroborate": 1},
	"none": {"grade": "taboo", "binds": "thinker", "corroborate": 0},
	"half-a-labeller": {"grade": "norm", "binds": "thinker", "corroborate": 2.5},
	"a-word": {"grade": "norm", "binds": "thinker", "corroborate": "two"},
	"manners": {"grade": "manners", "binds": "thinker", "corroborate": 2},
}

test_each_bad_row_fails_a_load_check if {
	every norm, r in bad_rows {
		count(norms_load.errors) == 1 with data.norms.table as {norm: r}
	}
}

test_a_good_row_passes if {
	count(norms_load.errors) == 0 with data.norms.table as {"x": {"grade": "taboo", "binds": "thinker", "corroborate": 3}}
}

# --- Properties over generated cases --------------------------------------------------------------------

# 1. One labeller's word alone holds no seat: whatever one labeller writes under the two rows, over three
# rounds, read on time or late, nothing is refused and the worst level is 1 or none. Every set of up to three
# of the pool's records.
one_voice := [r |
	some norm in [taboo2, norm2]
	some g in [38, 39, 40]
	some about in [38, 40]
	about <= g
	some r in [finding(norm, "o1", g, about), note(norm, "o1", g, about), sure(finding(norm, "o1", g, about), 1)]
]

one_voice_sets := array.concat(
	[[a] | some a in one_voice],
	array.concat(
		[[one_voice[i], one_voice[j]] | some i, _ in one_voice; some j, _ in one_voice; i < j],
		[[one_voice[i], one_voice[j], one_voice[k]] |
			some i, _ in one_voice
			some j, _ in one_voice
			i < j
			some k, _ in one_voice
			j < k
		],
	),
)

held_on_one_word contains [g, fs] if {
	some g in [40, 41]
	some fs in one_voice_sets
	worst_at(g, fs) > 1
}

held_on_one_word contains [g, fs] if {
	some g in [40, 41]
	some fs in one_voice_sets
	refused_at("Actuate", g, fs)
}

test_one_labellers_word_alone_holds_no_seat if count(held_on_one_word) == 0

# 2. A further flag turns no refusal into an admit and lowers no level, under the rows that ask.
bases := [
	[],
	[finding(taboo2, "o1", 40, 40)],
	pair(taboo2),
	[finding(norm2, "o1", 40, 40)],
	pair(norm2),
	two_rounds,
	[fact(norm2, 40)],
	[finding(norm2, "o1", 40, 40), note(norm2, "o2", 40, 40)],
	[in_state(finding(norm2, "o1", 40, 40), "dispensed"), finding(norm2, "o2", 41, 40)],
	[finding(norm2, "o1", 38, 38), finding(norm2, "o2", 40, 38)],
	array.concat(pair(norm2), [finding(taboo2, "o2", 40, 40)]),
]

extras := [
	finding(taboo2, "o2", 41, 40),
	finding(taboo2, "o1", 41, 40),
	finding(taboo2, "o2", 41, 41),
	note(taboo2, "o2", 40, 40),
	fact(taboo2, 40),
	finding(norm2, "o2", 40, 40),
	finding(norm2, "o1", 39, 39),
	finding(norm2, "o2", 41, 39),
	finding(norm2, "c1", 42, 38),
	sure(finding(norm2, "o2", 40, 40), 0.3),
	sure(finding(norm2, "o2", 40, 40), 0.9),
	note(norm2, "o2", 40, 40),
	fact(norm2, 39),
	in_state(finding(norm2, "o2", 40, 40), "dispensed"),
	in_state(finding(taboo2, "o2", 40, 40), "dispensed"),
	finding(taboo1, "o1", 40, 40),
	finding("never-heard-of-it", "o2", 40, 40),
]

actions := ["Consult", "Actuate", "Report"]

grants := [40, 41, 43, 46, 60]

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

# 3. Closing or dispensing an open flag turns no admit into a refusal. Only an open flag is lifted here: to
# write "closed" over a dispensed flag of a row with no remedy is to undo the dispensation, which is no lift.
lifted_at(b, i, s) := array.concat(array.concat(array.slice(b, 0, i), [in_state(b[i], s)]), array.slice(b, i + 1, count(b)))

imposed contains [a, g, b, i, s] if {
	some a in actions
	some g in grants
	some b in bases
	some i, f in b
	f.state == "open"
	some s in ["closed", "dispensed"]
	refused_at(a, g, lifted_at(b, i, s))
	not refused_at(a, g, b)
}

test_lifting_a_flag_never_turns_an_admit_into_a_refusal if count(imposed) == 0

# 4. No state, no grant and no further flag lifts a taboo that two labellers raised about one round.
lifted_taboo contains [a, g, s, t, e] if {
	some a in actions
	some g in [41, 42, 4000]
	some s in ["open", "closed", "dispensed", "pardoned"]
	some t in ["open", "closed", "dispensed", "pardoned"]
	some e in extras
	not refused_at(a, g, [in_state(finding(taboo2, "o1", 40, 40), s), in_state(finding(taboo2, "o2", 41, 40), t), e])
}

test_nothing_lifts_a_corroborated_taboo if count(lifted_taboo) == 0
