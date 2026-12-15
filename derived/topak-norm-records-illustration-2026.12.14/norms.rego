# The graded norm table of ADR-0085 over the history ADR-0086 lifts, as one bundle module. AN ILLUSTRATION.
# 2026.12.14 · derived/topak-norm-records-illustration-2026.12.14/ · not promoted · not in policies/
#
# Why this file exists: ADR-0084, ADR-0085 and ADR-0086 (Proposed, drafted 2026.12.14) decide rules that the
# illustration of 2026.12.13 does not have. This module is those rules, written so they can be run. Nothing
# loads it. The reference lifts none of its input.
#
# It contributes `refused`, in the form of policies/bundle.rego, and one set for exposure, `noticed`. It never
# contributes a permission.
#
# Input, beside what the bundle's input holds today (ADR-0086 §1):
#   principal.kind            the seat kind
#   context.norms.grant       the seat's grant ordinal: leases granted since its seating (ADR-0086 §3).
#                             Never context.round, which the request supplies
#   context.norms.flags       the flags raised against this seat, kept to a horizon (ADR-0086 §2, §7). Each:
#                               norm        the norm label
#                               by, class   the seat that raised it and its class (ADR-0084 §4). No rule reads them
#                               record      "finding", "note" or "fact" (ADR-0084 §2, §3, §5)
#                               confidence  the finder's own, where it gave one (ADR-0084 §2)
#                               grant       the bound seat's grant ordinal when the flag was admitted
#                               state       "open", "closed" or "dispensed" (ADR-0086 §5)
#   context.norms.attested    {norm label: grant}, when a strict row's evidence was last recorded (ADR-0086 §6)
#
# Data: data.norms.table, one row a norm label (ADR-0085 §3), and data.norms.horizon (ADR-0086 §7), which no
# rule here reads: the horizon is the fold's.
package illustration.norms

grade_level := {"manners": 1, "norm": 2, "taboo": 3}

table := data.norms.table

hist := input.context.norms

# Run's effects: the two actions that advance the effect sequence. A Consult is not one.
effect_bearing := {"Actuate", "Report"}

# --- Which flags the table holds ----------------------------------------------------------------------------

# A flag is under a row when the table names its norm label and the row binds this seat's kind. Any other
# flag is an unlabelled finding to this module, and refuses nothing here (ADR-0085 §5).
row(f) := r if {
	r := table[f.norm]
	r.binds == input.principal.kind
}

held contains f if {
	some f in hist.flags
	row(f)
}

age(f) := hist.grant - f.grant

# --- When a flag stands (ADR-0086 §2, §5) ---------------------------------------------------------------

# A flag older than its row's decay has lapsed. A row with no decay never lets go, and a taboo row has none.
lapsed(f) if {
	row(f).grade != "taboo"
	age(f) > row(f).decay
}

# A closure is honoured only where the row names a remedy, and a dispensation only where the row is
# dispensable. A taboo row has neither. The fold should never write either state under another row; if it
# does, the flag stands.
closed(f) if {
	f.state == "closed"
	row(f).remedy
}

dispensed(f) if {
	f.state == "dispensed"
	row(f).dispensable == true
	row(f).grade != "taboo"
}

standing contains f if {
	some f in held
	not lapsed(f)
	not closed(f)
	not dispensed(f)
}

# --- The level a standing flag is held at (ADR-0085 §4, §6; ADR-0086 §5) -------------------------------

# A finding is weighed only if it carries a confidence and its row sets a threshold. A missing confidence
# never weakens it.
under_threshold(f) if {
	f.record == "finding"
	row(f).grade != "taboo"
	f.confidence < row(f).threshold
}

soft(f) if f.record == "note"

soft(f) if under_threshold(f)

base(f) := 1 if soft(f)

base(f) := grade_level[row(f).grade] if not soft(f)

# Escalation counts every flag of the norm label raised in the row's window, closed and lapsed ones
# included, and not dispensed ones. It raises the level of the flags that stand and creates none.
repeats(norm) := count([f |
	some f in held
	f.norm == norm
	not dispensed(f)
	age(f) < table[norm].window
])

escalated(norm) if repeats(norm) >= table[norm].escalate_at

default bump(_) := 0

bump(norm) := 1 if escalated(norm)

level(f) := min([3, base(f) + bump(f.norm)])

# --- Strict rows: missing evidence is the breach (ADR-0086 §6) -----------------------------------------

fresh(norm, r) if hist.grant - hist.attested[norm] <= r.strict.fresh

unattested contains norm if {
	some norm, r in table
	r.strict
	r.binds == input.principal.kind
	not fresh(norm, r)
}

# --- The outcome (ADR-0085 §4) --------------------------------------------------------------------------

# Level 2 refuses an effect. Level 3 refuses every action.
reaches(lvl) if {
	lvl >= 2
	input.action in effect_bearing
}

reaches(lvl) if lvl == 3

# An action is refused unless it is the remedy of every standing flag whose level reaches it. Every flag is
# a further condition, so a further flag admits nothing.
refused if {
	some f in standing
	reaches(level(f))
	not row(f).remedy == input.action
}

# A strict row has no remedy the bound seat can perform: the evidence is another's to give.
refused if {
	some norm in unattested
	reaches(grade_level[table[norm].grade])
}

# --- Exposure -------------------------------------------------------------------------------------------

noticed contains {"norm": f.norm, "level": level(f), "by": f.by, "class": f.class, "grant": f.grant} if {
	some f in standing
}

noticed contains {"norm": norm, "level": grade_level[table[norm].grade], "unattested": true} if {
	some norm in unattested
}

levels contains level(f) if some f in standing

levels contains grade_level[table[norm].grade] if some norm in unattested

default worst := 0

worst := max(levels) if count(levels) > 0
