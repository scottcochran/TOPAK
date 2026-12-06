# The standing rules of deployment cryoem-night: what holds on every plane, for every campaign.
#
# A NARROWING of the floor, not a restatement of it. Two of the rules below, S4 and S6, say what the
# floor's unwritten `federation` stage would say (FD5 and FD7, ADR-0067 §3). They are here because that
# stage does not exist, and a bundle is the only running code this deployment has to say it with. A
# bundle can only refuse, so nothing is lost by saying it twice once the stage is written.
#
# WHAT THIS FILE CANNOT SAY. That an entry declared `reversible` is reversible. An effect class is a
# declaration (ADR-0066 §1, A15). The campaign's allowlist declares an exposure reversible, and an
# exposed hole in a grid is not: see 4-mission/rules.rego.
#
# Input: the frozen, syntactically lifted request (ADR-0030 §4), with the overlay's additions of
# ADR-0067 §4:
#   {
#     "action":    "Actuate" | "Invoke" | "Report" | "Consult" | "Route" | "Seat" | "Intent" | "Revoke",
#     "principal": {"seat": "tm1", "domain": "run", "kind": "thinker" | "release" | ..., "actor": "person" | "agent"},
#     "resource":  {"tool": "...", "digest": "...", "effect": {...lifted from the entry...}},
#     "context":   {"plane": "ap1", "planeKind": "autonomous", "permittedBy": "governor" | "plane" | "release-act", ...}
#   }
package topak.standing

planes := {"root", "ib1", "ap1"}

# Every tool on any allowlist in this deployment sits in one of these namespaces.
namespaces := ["scope.", "proc.", "store.", "telemetry.", "gov.", "data.", "lit.", "facility.", "gate."]

in_namespace(tool) if {
	some p in namespaces
	startswith(tool, p)
}

names_a_tool if input.action in {"Actuate", "Invoke"}

irreversible if {
	input.action == "Actuate"
	input.resource.effect.class == "irreversible"
}

# S1. The plane is one this deployment seats.
violations contains sprintf("S1: unknown plane %s", [plane]) if {
	plane := object.get(input.context, "plane", "<none>")
	not plane in planes
}

# S2. Tools come from the deployment's namespaces.
violations contains sprintf("S2: tool %s is outside the deployment's namespaces", [input.resource.tool]) if {
	names_a_tool
	not in_namespace(input.resource.tool)
}

# S3. A release seat is a person's (ADR-0066 §2). `actor` is what the plane's identity provider
# asserted at the seating. The mechanism cannot tell a person from a program holding the person's key
# (ToO §3.3), so this rule bounds an honest provider's mistake and nothing else.
violations contains "S3: a release seat is held by a person" if {
	input.principal.kind == "release"
	object.get(input.principal, "actor", "<none>") != "person"
}

# S4. An irreversible entry is reachable from a release seat only. Stands in for FD5.
violations contains sprintf("S4: %s is irreversible, and seat kind %s is not release", [input.resource.tool, input.principal.kind]) if {
	irreversible
	input.principal.kind != "release"
}

# S5. Every Run entry declares its effect and its extent (ADR-0062 §3, §4).
violations contains sprintf("S5: %s declares no effect part", [input.resource.tool]) if {
	input.action == "Actuate"
	not input.resource.effect
}

violations contains sprintf("S5: %s declares no extent", [input.resource.tool]) if {
	input.action == "Actuate"
	input.resource.effect
	not input.resource.effect.extent
}

# S6. No governor and no autonomous plane permits an irreversible entry of its own motion. The only
# permit is a person's act, ordered at a commanded plane and relayed. Stands in for FD7.
violations contains sprintf("S6: %s is irreversible, and a %s cannot originate it", [input.resource.tool, by]) if {
	irreversible
	by := object.get(input.context, "permittedBy", "<none>")
	by in {"governor", "plane"}
	input.context.planeKind == "autonomous"
}

# S7. A release seat's alphabet is Actuate on irreversible entries, and Report (ADR-0066 §2).
violations contains sprintf("S7: a release seat does not hold %s", [input.action]) if {
	input.principal.kind == "release"
	not input.action in {"Actuate", "Report"}
}

violations contains sprintf("S7: %s is not irreversible, and a release seat holds nothing else", [input.resource.tool]) if {
	input.principal.kind == "release"
	input.action == "Actuate"
	input.resource.effect.class != "irreversible"
}
