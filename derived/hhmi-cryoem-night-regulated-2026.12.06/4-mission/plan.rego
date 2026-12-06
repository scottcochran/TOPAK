# THE NIGHT'S PLAN, session S-1206 · deployment cryoem-night-regulated · promoted with the campaign bundle at ib1
# ILLUSTRATIVE · 2026.12.06 · not promoted. Every number is a placeholder.
#
# One overnight collection on two microscopes, processed as it is recorded. The plan is data the rules
# read: which grids are this session's, how each is exposed, where frames may go.
package topak.campaign.plan

session := "S-1206"

# T_tick is 60 s. The intent is ap1's charter: 720 periods, twelve hours, so its last tick is 719.
intent := {"from_tick": 0, "expiry_tick": 719}

in_intent(t) if {
	t >= intent.from_tick
	t <= intent.expiry_tick
}

# This session's grids, by microscope and cassette slot, with the squares the screening marked usable.
# A cassette holds twelve grids and other sessions' grids sit in the other slots: slot 5 on m2 is
# another lab's. A slot that is not here is not this session's.
grids := {
	"m1": {
		"1": {"sample": "apoferritin-control", "squares": 6},
		"2": {"sample": "target-A", "squares": 14},
		"3": {"sample": "target-A-ligand", "squares": 24},
	},
	"m2": {
		"1": {"sample": "target-B", "squares": 22},
		"2": {"sample": "target-B-mutant", "squares": 22},
	},
}

# The order a microscope works its slots in.
order := {"m1": [1, 2, 3], "m2": [1, 2]}

# The procedures the tally voted, each a file under 2-workflows/procedures/ pinned by its SHA-256. A stack
# names one and supplies only its free inputs. It states no dose and no count: those are the procedure's.
# A change to a procedure is a new file, a new digest here, a new bundle revision and a new tally.
procedures := {"collect-square-v1": {"digest": "b37e6dc0bf7c0fda348e3aabf733dcc255b7e7751d2ffdfb8c822dddf12a38c9", "entry": "scope.acquire", "exposures": 40, "dose": 50}}

# What the campaign allows a voted procedure to say. Electrons per square angstrom, per movie: narrower
# than the instrument's range. No rule reads these at run time. tools/check_consistency.py holds every
# voted procedure to them, which is where a fixed procedure is checked: once, before the vote.
dose_range := {"min": 40, "max": 60}

exposures_max_per_square := 40

stages := {"preprocess"}

write_tier := "project"

replicate_tier := "tier2"

# ADR-0060 §5, third option: after this many of ap1's ticks with no watermark heard, a governor refuses
# every entry that declares `refuse` while unattended. Three missed watermarks.
unattended_after_ticks := 30

sends_per_lease := 60

heartbeats_per_lease := 10

# What a release seat may send outside, and to whom. Raw frames are never in it.
releasable_classes := {"processed"}

recipients := {"empiar-deposit"}

grid(body, slot) := g if {
	is_number(slot)
	g := grids[body][format_int(slot, 10)]
}
