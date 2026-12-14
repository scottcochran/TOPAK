# A hierarchy of norms with temporal awareness, as one bundle module. AN ILLUSTRATION.
# 2026.12.13 · annex to derived/topak-norm-hierarchy-and-labellers-2026.12.13.md · not promoted · not in policies/
#
# Why this file exists: to show that the hierarchy the document describes can be written as a table in bundle
# data and a few rules that only refuse, with every temporal comparison made over counts the mechanism would
# lift, and no clock. Nothing loads it. The reference does not lift `flags`, `attested` or `dispensed`.
#
# It contributes `refused`, in the form of policies/bundle.rego, and two sets for exposure, `noticed` and
# `suggested`. It never contributes a permission.
#
# Input, beside what the bundle's input holds today:
#   principal.kind      the seat kind
#   context.round       the ordinal of the seat's round
#   context.flags       [{"label", "by", "round", "confidence"?}], each a labelled finding or fact admitted
#                       against this seat, kept to a horizon. "by" is who labelled: governor, observer,
#                       correlator, judge, or thinker for a suggestion about itself
#   context.attested    {label: round}, the last round in which the evidence a strict row asks for was recorded
#   context.dispensed   [label], dispensations in force, each made by a person's seat
#
# Data: data.norm_table, one row a label. See data.json.
package illustration.norms

grades := {"manners": 1, "norm": 2, "taboo": 3}

table := data.norm_table

ctx := input.context

# Run's effects (ADR-0040): the two actions that advance the effect sequence. A Consult is not one.
effect_bearing := {"Actuate", "Report"}

# --- Which flags count ------------------------------------------------------------------------------------

# A flag counts when its row lets that labeller raise it and, where the row sets the labeller a threshold,
# the flag's confidence meets it. A label the table does not know counts from anyone: nothing falls through.
counts(f) if {
	f.by in table[f.label].raisers
	meets(f)
}

counts(f) if not table[f.label]

meets(f) if not table[f.label].threshold[f.by]

meets(f) if not f.confidence

meets(f) if f.confidence >= table[f.label].threshold[f.by]

# A flag is live until its row's decay has passed, counted in rounds. A row with no decay never lets go, and
# a taboo row has none.
live(f) if not table[f.label].decay

live(f) if ctx.round - f.round <= table[f.label].decay

# A dispensation is honoured only where the promoted row says the norm is dispensable, and never for a taboo.
dispensed(label) if {
	label in ctx.dispensed
	table[label].dispensable == true
	table[label].grade != "taboo"
}

standing contains f if {
	some f in ctx.flags
	counts(f)
	live(f)
	not dispensed(f.label)
}

# --- The grade of a standing flag, with escalation on repeats -------------------------------------------

base(label) := grades[table[label].grade]

base(label) := 2 if not table[label]

repeats(label) := count([f |
	some f in standing
	f.label == label
	ctx.round - f.round < table[label].window
])

escalated(label) if repeats(label) >= table[label].escalate_at

default bump(_) := 0

bump(label) := 1 if escalated(label)

level(label) := min([3, base(label) + bump(label)])

# --- Strict rows: the absence of evidence is the breach ------------------------------------------------

fresh(label, row) if ctx.round - ctx.attested[label] <= row.strict.fresh

unattested contains label if {
	some label, row in table
	row.strict
	row.binds == input.principal.kind
	not fresh(label, row)
	not dispensed(label)
}

# --- The outcome: the worst standing grade decides, and every outcome is a refusal ----------------------

levels contains level(f.label) if some f in standing

levels contains base(label) if some label in unattested

default worst := 0

worst := max(levels) if count(levels) > 0

# Taboo grade: nothing is admitted, a read included. Lifting it is a person's act outside this module.
refused if worst == 3

# Norm grade: no effect, except an action that remedies every standing norm. A read is still admitted.
# The first draft admitted an action that remedied any one of them, and the property test refused it: a
# second flag then admitted what the first alone refused (results-2026.12.13.txt, the first run).
refused if {
	worst == 2
	input.action in effect_bearing
	count(unremedied) > 0
}

unremedied contains f.label if {
	some f in standing
	level(f.label) == 2
	not remedied_by_this(f.label)
}

# A strict row has no remedy the bound seat can perform: the evidence is another's to give.
unremedied contains label if {
	some label in unattested
	base(label) == 2
}

remedied_by_this(label) if table[label].remedied_by == input.action

# Manners grade refuses nothing. It is noticed.
noticed contains {"label": f.label, "level": level(f.label), "by": f.by, "round": f.round} if some f in standing

noticed contains {"label": label, "level": base(label), "unattested": true} if some label in unattested

# A flag that does not count is still shown: a suggestion from a labeller the row does not trust with it, or
# one below its threshold.
suggested contains {"label": f.label, "by": f.by, "round": f.round} if {
	some f in ctx.flags
	not counts(f)
}
