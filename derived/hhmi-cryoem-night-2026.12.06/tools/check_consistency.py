#!/usr/bin/env python3
"""Cross-file consistency checks for deployment cryoem-night.

Each check compares two files that state the same fact, or recomputes a fact one file derives. It
says nothing about whether a value is right, and it does not run the mechanism.

    uv run --with pyyaml tools/check_consistency.py      (from this directory)

Needs `opa` on PATH, which it uses to read constants out of the Rego. Exits 1 if any check fails.
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
OPA = shutil.which("opa") or "/opt/homebrew/bin/opa"
failures, passed = [], 0


def check(name, ok, detail=""):
    global passed
    if ok:
        passed += 1
    else:
        failures.append(name)
        print(f"FAIL  {name}  {detail}")


def eq(name, a, b):
    check(name, a == b, f"{a!r} != {b!r}")


def load(p):
    return yaml.safe_load((ROOT / p).read_text())


def jload(p):
    return json.loads((ROOT / p).read_text())


def sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def rego(directory, query):
    out = subprocess.run([OPA, "eval", "-d", str(ROOT / directory), "-f", "json", query], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)["result"][0]["expressions"][0]["value"]


V = load("5-deployment/values.yaml")["declared"]
root, ib_c, ib_p = load("3-planes/root.plane.yaml"), load("3-planes/ib1.charter.yaml"), load("3-planes/ib1.plane.yaml")
ap_c, ap_p, tally = load("3-planes/ap1.charter.yaml"), load("3-planes/ap1.plane.yaml"), load("3-planes/tally.s-1206.yaml")
mesh, dag = jload("2-workflows/night.mesh.json"), jload("2-workflows/campaign-prep.dag.json")
tools = {t["name"]: t for t in jload("4-mission/data.json")["topak"]["tools"].values()}
staff_tools = {t["name"]: t for t in jload("1-bundles/command/data.json")["topak"]["tools"].values()}
plan = rego("4-mission", "data.topak.campaign.plan")
cmd = {k: rego("1-bundles/command", f"data.topak.command.{k}") for k in
       ("max_expiry_tick", "max_budget", "chosen_edges", "route_seat", "operator_seats", "release_seats", "release_envelope", "bodies", "query_max_chars", "literature_calls_per_round")}
bodies = [m["id"] for m in ap_c["replicas"]["members"]]

# ---- time ----
T = V["time"]
eq("tick period: values and ap1's charter", T["T_tick_ms"], ap_c["tick"]["period_ms"])
eq("intent expiry: values and ap1's charter", T["intent_expiry_tick"], ap_c["expiry"]["from_tick"] + ap_c["expiry"]["ticks"])
eq("intent expiry: values and the command bundle", T["intent_expiry_tick"], cmd["max_expiry_tick"])
eq("intent expiry: values and the plan", T["intent_expiry_tick"], plan["intent"]["expiry_tick"])
check("the intent is inside 12 hours", (T["intent_expiry_tick"] + 1) * T["T_tick_ms"] <= 12 * 3600 * 1000)
eq("lease ttl: values and ap1's ttlMax", T["lease_ttl_ticks"], ap_c["ttlMax"]["reversible"])
eq("drop-silent: values and ap1's charter", T["drop_silent_after_ticks"], ap_c["membership"]["drop_silent_after_ticks"])
eq("watermark segment: values and ib1's plane", T["watermark_segment_ticks"], ib_p["watermark"]["segment_ticks"])
eq("unattended: values and the plan", T["unattended_after_ticks"], plan["unattended_after_ticks"])
check("unattended is a whole number of watermark segments", T["unattended_after_ticks"] % T["watermark_segment_ticks"] == 0)
eq("release round: values and ib1's plane", T["release_round_ticks"], ib_p["release"]["round_ticks"])
eq("release freshness: values and ap1's seating", T["release_fresh_ticks"], ap_p["seating"]["release_interlock"]["fresh_ticks"])
eq("drain: values and ap1's plane", T["drain_ticks_after_expiry"], ap_p["runtime"]["drain_ticks_after_expiry"])

# ---- counts and budgets ----
C, B = V["counts"], V["budget"]
eq("K: values and the root's floor values", C["K"], root["floor_values"]["K"])
eq("K: values and ap1's countMax", C["K"], ap_c["countMax"]["reversible"])
eq("K_up: values and ap1's charter", C["K_up"], ap_c["kUp"])
check("K_up is above every body holding a live lease and a sealed one", C["K_up"] > 2 * C["K"] * len(bodies))
eq("sends per lease: values and the plan", C["sends_per_lease"], plan["sends_per_lease"])
eq("heartbeats per lease: values and the plan", C["heartbeats_per_lease"], plan["heartbeats_per_lease"])
eq("literature calls: values and the command bundle", C["literature_calls_per_round"], cmd["literature_calls_per_round"])
eq("query length: values and the command bundle", C["literature_query_max_chars"], cmd["query_max_chars"])
eq("root budget", B["root"], root["limits"]["budget"])
eq("ib1 budget", B["ib1"], ib_c["budget"])
eq("ap1 budget: values and the charter", B["ap1"], ap_c["budget"])
eq("ap1 budget: the charter and the mesh", ap_c["budget"], mesh["budget"]["n"])
eq("ap1 budget: the charter and the command bundle", ap_c["budget"], cmd["max_budget"])
eq("ap1 budget: the charter and the tally's evidence", ap_c["budget"], tally["gate_evidence"]["reachable_activations_within_budget"])
eq("budget by membership", {int(k): v for k, v in B["ap1_by_membership"].items()}, {int(k): v for k, v in ap_c["membership"]["budgets"].items()})
eq("the full membership's budget is the charter's", ap_c["membership"]["budgets"][ap_c["replicas"]["n"]], ap_c["budget"])
check("ib1's budget covers ap1's", ib_c["budget"] >= ap_c["budget"])
check("the root's budget covers ib1's", B["root"] >= ib_c["budget"])
check("every node has a ceiling", set(mesh["budget"]["per_node"]) == set(mesh["nodes"]))

# ---- the mesh against the seating ----
for name, nd in mesh["nodes"].items():
    check(f"{name}: lease count within K", nd["lease"]["count"] <= C["K"])
    check(f"{name}: lease ttl within ttlMax", nd["lease"]["ttl_ticks"] <= T["lease_ttl_ticks"])
    seat = ap_p["seats"].get(nd["seat"])
    check(f"{name}: its seat is seated", seat is not None and seat["kind"] == "thinker")
    obs = ap_p["seats"].get(nd["observer"]["seat"])
    check(f"{name}: its Observer is seated on the host the mesh names", obs is not None and obs["body"] == nd["observer"]["host"])
    check(f"{name}: its Observer is on another body", seat is not None and nd["observer"]["host"] != seat["body"])
eq("the seating's bodies are the charter's replicas", sorted(ap_p["seating"]["bodies"]), sorted(bodies))
eq("the command bundle's bodies are the charter's replicas", sorted(cmd["bodies"]), sorted(bodies))
eq("membership schedule starts at n", ap_c["membership"]["schedule"][0], ap_c["replicas"]["n"])

# ---- the plan ----
P = V["plan"]
eq("squares: values and the plan", P["squares"], sum(g["squares"] for m in plan["grids"].values() for g in m.values()))
eq("exposures per square", P["exposures_per_square"], plan["exposures_per_square"])
for name, ticks in P["extent_ticks"].items():
    eq(f"extent of {name}", ticks, tools[name]["effect"]["extent"]["ticks"])
for m, slots in plan["grids"].items():
    check(f"{m} is a microscope", ap_p["seating"]["bodies"][m]["class"] == "microscope")
    eq(f"{m}: the order lists its grids", sorted(plan["order"][m]), sorted(int(s) for s in slots))
    need = sum(g["squares"] for g in slots.values()) * P["extent_ticks"]["scope.acquire"]
    check(f"{m}: its squares fit the night", need <= T["intent_expiry_tick"], f"{need} ticks")

# ---- the release path ----
R = V["release"]
irreversible = sorted(n for n, t in tools.items() if t["effect"]["class"] == "irreversible")
eq("release envelope: values and ib1's plane", sorted(R["envelope"]), sorted(ib_p["release"]["envelope"]))
eq("release envelope: ib1's plane and the command bundle", sorted(ib_p["release"]["envelope"]), sorted(cmd["release_envelope"]))
eq("release envelope: ib1's plane and ap1's release entries", sorted(ib_p["release"]["envelope"]), sorted(e.split("@")[0] for e in ap_c["alphabet"]["release_entries"]))
eq("release envelope: every irreversible entry, and no other", sorted(R["envelope"]), irreversible)
eq("release seat: ib1's plane and the command bundle", [ib_p["release"]["seat"]], sorted(cmd["release_seats"]))
check("the release seat is a person's", ib_p["rules"]["seats"][ib_p["release"]["seat"]].get("actor") == "person")
eq("roster quorum: values and ib1's plane", R["roster_quorum"], ib_p["release"]["roster_quorum"])
check("ib1 carries release, ap1 does not", ib_c["release"] is True and ap_c["release"] is False)
check("ap1's charter gives no irreversible count or ttl", ap_c["countMax"]["irreversible"] == 0 and ap_c["ttlMax"]["irreversible"] == 0)

# ---- people ----
seats = ib_p["rules"]["seats"]
eq("operators: ib1's plane and the command bundle", sorted(s for s, v in seats.items() if v["kind"] == "operator"), sorted(cmd["operator_seats"]))
check("every operator is a person", all(v.get("actor") == "person" for v in seats.values() if v["kind"] == "operator"))
eq("the route seat is the DAG's orchestrator", cmd["route_seat"], dag["orchestrator"]["seat"])
check("the route seat is a person's", seats[cmd["route_seat"]].get("actor") == "person")
eq("chosen edges: the command bundle and the DAG", sorted(cmd["chosen_edges"]), sorted(n for n, e in dag["edges"].items() if e["kind"] == "chosen"))
for nd in dag["nodes"].values():
    check(f"staff seat {nd['seat']} is seated at ib1", nd["seat"] in seats)

# ---- entries and pins ----
for e in ap_c["alphabet"]["entries"] + ap_c["alphabet"]["release_entries"]:
    name, digest = e.split("@")
    eq(f"entry digest of {name}", digest, tools[name]["digest"])
for e in ib_c["alphabet"]["entries"]:
    name, digest = e.split("@")
    eq(f"ib1 entry digest of {name}", digest, (staff_tools.get(name) or tools[name])["digest"])
eq("tally pins the mesh", tally["artifacts"]["mesh"], sha("2-workflows/night.mesh.json"))
eq("tally pins ap1's charter", tally["artifacts"]["ap1_charter"], sha("3-planes/ap1.charter.yaml"))
eq("tally pins ap1's seating", tally["artifacts"]["ap1_seating"], sha("3-planes/ap1.plane.yaml"))
eq("ap1's plane pins its charter", ap_p["charter"]["sha256"], sha("3-planes/ap1.charter.yaml"))
eq("ap1's plane pins the mesh", ap_p["workflow"]["sha256"], sha("2-workflows/night.mesh.json"))
eq("ib1's plane pins its charter", ib_p["charter"]["sha256"], sha("3-planes/ib1.charter.yaml"))
eq("ib1's plane pins the DAG", ib_p["workflows"][0]["sha256"], sha("2-workflows/campaign-prep.dag.json"))
eq("ap1's charter pins the plan", ap_c["task"], sha("4-mission/plan.rego"))
eq("the tally's bundles are the charter's", [tally["artifacts"]["instrument_bundle"], tally["artifacts"]["campaign_bundle"]], [b["revision"] for b in ap_c["bundles"][2:]])
eq("ib1's bundles open ap1's chain", ib_c["bundles"], ap_c["bundles"][:2])
eq("the tally's voters are ib1's grant roster", sorted(tally["voters"]), sorted(ib_p["rules"]["grant_roster"]))

print(f"{passed} checks passed, {len(failures)} failed")
sys.exit(1 if failures else 0)
