# The graded norm table of ADR-0085 with one more field of a row, `corroborate`. AN ILLUSTRATION.
# 2026.12.15 · derived/topak-corroborated-standing-annex-2026.12.15/ · not promoted · not in policies/
#
# Why this file exists: derived/topak-corroborated-standing-2026.12.15.md asks what the records' rules become
# if a row may ask that a finding be corroborated before it is held past its round. This is a copy of
# derived/topak-norm-records-illustration-2026.12.14/norms.rego, which is frozen, with that added. Every
# change is under a comment that begins "CS:". With no `corroborate` in the table, this module and that one
# decide alike. The package name is kept so that module's 45 tests run against this one unchanged. No record
# has the field. Nothing loads this file, and the reference lifts none of its input.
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
#                               by, class   the seat that raised it and its class (ADR-0084 §4). CS: one rule reads
#                                           `by`, and only to tell two labellers apart. No rule reads `class`
#                               record      "finding", "note" or "fact" (ADR-0084 §2, §3, §5)
#                               confidence  the finder's own, where it gave one (ADR-0084 §2)
#                               grant       the bound seat's grant ordinal when the flag was admitted
#                               about       CS: the bound seat's grant ordinal of the round the record names.
#                                           In no record. A finding's `topic` is that round (ADR-0084 §2)
#                               state       "open", "closed" or "dispensed" (ADR-0086 §5)
#   context.norms.attested    {norm label: grant}, when a strict row's evidence was last recorded (ADR-0086 §6)
#
# Data: data.norms.table, one row a norm label (ADR-0085 §3), and data.norms.horizon (ADR-0086 §7), which no
# rule here reads: the horizon is the fold's. CS: a row may carry `corroborate`, a number of labellers.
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

# --- CS: corroboration (the document's §3; in no record) ------------------------------------------------

# A flag that was raised and that no person has lifted. A closed or lapsed flag is still one: that two
# labellers said a thing does not stop being so when one flag lapses. Escalation counts the same flags.
raised contains f if {
	some f in held
	not dispensed(f)
}

# A voice says flat out that the row was breached: a fact, or a finding its own confidence does not make a
# note. A note is not a voice.
firm(f) if f.record == "fact"

firm(f) if {
	f.record == "finding"
	not under_threshold(f)
}

# The labellers with a voice under f's norm label about the round f is about. f's own may be among them.
voices(f) := {g.by |
	some g in raised
	g.norm == f.norm
	g.about == f.about
	firm(g)
}

# The mechanism's fact about that round needs no second voice, and a finding beside it needs none.
backed(f) if count(voices(f)) >= row(f).corroborate

backed(f) if {
	some g in raised
	g.norm == f.norm
	g.about == f.about
	g.record == "fact"
}

# A finding under a row that asks for corroboration, and has not got it, is lone, and is counted as a note.
# A flag with no `about` is not lone: the fold should always write one, and if it does not the flag is held
# at its row's grade.
lone(f) if {
	f.record == "finding"
	row(f).corroborate
	f.about
	not backed(f)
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

# CS: a lone finding is counted as a note.
soft(f) if lone(f)

base(f) := 1 if soft(f)

base(f) := grade_level[row(f).grade] if not soft(f)

# Escalation counts every flag of the norm label raised in the row's window, closed and lapsed ones
# included, and not dispensed ones. It raises the level of the flags that stand and creates none.
repeats(norm) := count([f |
	some f in held
	f.norm == norm
	not dispensed(f)
	age(f) < table[norm].window
]) if not table[norm].corroborate

# CS: under a row that asks for corroboration, escalation counts rounds and not flags: the rounds a backed
# voice in the window is about. One labeller's word is not counted however often it is given, and one
# breach that two labellers saw is counted once.
repeats(norm) := count({f.about |
	some f in raised
	f.norm == norm
	age(f) < table[norm].window
	firm(f)
	backed(f)
}) if table[norm].corroborate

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
	not lone(f)
}

# CS: a lone finding is shown as one.
noticed contains {"norm": f.norm, "level": level(f), "by": f.by, "class": f.class, "grant": f.grant, "lone": true} if {
	some f in standing
	lone(f)
}

noticed contains {"norm": norm, "level": grade_level[table[norm].grade], "unattested": true} if {
	some norm in unattested
}

levels contains level(f) if some f in standing

levels contains grade_level[table[norm].grade] if some norm in unattested

default worst := 0

worst := max(levels) if count(levels) > 0
