# What a bundle's loader would refuse of a norm table, written in Rego so it can be run. AN ILLUSTRATION.
# 2026.12.15 · derived/topak-corroborated-standing-annex-2026.12.15/ · a copy of the file of 2026.12.14 in
# derived/topak-norm-records-illustration-2026.12.14/, with two checks added at the end under "CS:"
#
# Why this file exists: ADR-0085 §3 and ADR-0086 §7 say a bundle whose table fails a check does not load. The
# records put the check in the mechanism's loader, beside the allowlist's. Here each check is a rule, so the
# table in data.json can be shown to pass and a bad row to fail. `errors` is empty for a table that loads.
package illustration.norms_load

table := data.norms.table

# Run's alphabets by seat kind (ADR-0043 §2).
alphabet := {
	"thinker": {"Consult", "Actuate", "Report"},
	"observer": {"Consult", "Report"},
}

# ADR-0085 §3: every row has a grade and a seat kind.
graded(r) if r.grade in {"manners", "norm", "taboo"}

errors contains [norm, "no grade"] if {
	some norm, r in table
	not graded(r)
}

errors contains [norm, "no seat kind"] if {
	some norm, r in table
	not r.binds
}

# ADR-0085 §3: a taboo row has no remedy, no decay, no threshold, no window and is not dispensable.
errors contains [norm, "a taboo row is not weighed, remedied or lapsed"] if {
	some norm, r in table
	r.grade == "taboo"
	some field in {"remedy", "decay", "threshold", "window"}
	r[field]
}

errors contains [norm, "a taboo row is not dispensable"] if {
	some norm, r in table
	r.grade == "taboo"
	r.dispensable == true
}

# ADR-0085 §3: a manners row has no remedy and is not dispensable.
errors contains [norm, "a manners row has no remedy"] if {
	some norm, r in table
	r.grade == "manners"
	r.remedy
}

errors contains [norm, "a manners row is not dispensable"] if {
	some norm, r in table
	r.grade == "manners"
	r.dispensable == true
}

# ADR-0085 §3: a remedy is in the alphabet of the seat kind the row binds.
errors contains [norm, "the remedy is outside the bound seat's alphabet"] if {
	some norm, r in table
	r.remedy
	not r.remedy in alphabet[r.binds]
}

# ADR-0086 §7: the horizon is at least every row's window and decay.
errors contains [norm, "the horizon is shorter than this row's window or decay"] if {
	some norm, r in table
	some field in {"window", "decay"}
	r[field] > data.norms.horizon
}

# Found by this illustration, and in neither record's first draft: two standing flags whose remedies differ
# can each refuse the other's remedy. One remedy among the rows that bind one seat kind rules it out.
errors contains [norm, "another row that binds this seat kind names another remedy"] if {
	some norm, r in table
	some other, s in table
	other != norm
	r.binds == s.binds
	r.remedy != s.remedy
}

# CS: `corroborate` is a whole number of labellers, two or more. One is any-of, which a row has by leaving
# the field out. In no record.
asks(r) := n if {
	n := object.get(r, "corroborate", null)
	n != null
}

two_or_more(n) if {
	is_number(n)
	n >= 2
	floor(n) == n
}

errors contains [norm, "corroborate is a whole number of labellers, two or more"] if {
	some norm, r in table
	n := asks(r)
	not two_or_more(n)
}

# CS: a manners row asks for no corroboration: a flat finding under one is held at level 1 already.
errors contains [norm, "a manners row asks for no corroboration"] if {
	some norm, r in table
	r.grade == "manners"
	asks(r)
}
