#!/usr/bin/env python3
"""The cryoem-night use case as a regulated laboratory would have to run it: pinned procedures, qualified drivers,
a driver interlock below the governor, and a reviewed record.

Everything here is about this use case: the staff DAG's script, the microscopes, the processing nodes,
the archive node, the release seat and the stacks' planner. Leases, watermarks, membership, revocation
and the admission path are the kernel's (topak_sim/overlay.py and core.py).

    TOPAK_SIM_TARGET=<dir> uv run --with pyyaml world.py [out-dir]
"""
import pathlib
import subprocess
import sys

from topak_sim import lift
from topak_sim.overlay import AutonomousPlane, AutonomousWorld, body_defaults
import hashlib
import json

from topak_sim.policy import OPA, sha_file
from topak_sim.workflow import WorkflowRun

HERE = pathlib.Path(__file__).resolve().parent
BODIES = ["m1", "m2", "p1", "p2", "p3", "p4", "a1"]
SCOPES = ("m1", "m2")
SPARE = "p4"
TICK_S = 60


def handle(i):
    return {"handle": {"id": i}}


class Night(AutonomousWorld):
    tick_seconds = TICK_S
    beacon_tool = "gov.heartbeat"

    def load(self):
        self.root = self.load_cfg("3-planes/root.plane.yaml")
        self.ib_c, self.ap_c = self.load_cfg("3-planes/ib1.charter.yaml"), self.load_cfg("3-planes/ap1.charter.yaml")
        self.ib_p, self.ap_p = self.load_cfg("3-planes/ib1.plane.yaml"), self.load_cfg("3-planes/ap1.plane.yaml")
        self.tally_cfg = self.load_cfg("3-planes/tally.s-1206.yaml")
        self.tools = self.load_cfg("4-mission/data.json")["topak"]["tools"]
        self.body_tool = {t["name"]: t for t in self.tools.values()}
        self.staff_tool = {t["name"]: t for t in self.load_cfg("1-bundles/command/data.json")["topak"]["tools"].values()}
        self.plan = self.rego_value("campaign", "data.topak.campaign.plan")
        self.inside = set(self.root["rules"]["inside_targets"])
        self.classes = {b: v["class"] for b, v in self.ap_p["seating"]["bodies"].items()}
        self.extent = {n: t["effect"]["extent"].get("ticks", 0) for n, t in self.body_tool.items()}
        self.cooldown, self.announce, self.prep_step, self.blocked_at = {}, {b: [] for b in BODIES}, 0, {}
        # The governor's resident copies of the voted procedures, and the qualification record (both pinned by the tally).
        self.procs = {}
        for pid, v in self.plan["procedures"].items():
            f = self.cfg / "2-workflows" / "procedures" / f"{pid}.json"
            body = json.loads(f.read_text())
            self.procs[pid] = {"digest": sha_file(f), **body["parameters"]}
        self.qual = self.load_cfg("3-planes/qualification.s-1206.yaml")
        self.PROC = sorted(self.procs)[0]
        self.exposures = self.procs[self.PROC]["exposures"]

    def initial_state(self):
        bodies = {}
        for b in BODIES:
            Q = self.qual["bodies"][b]
            V = {**body_defaults(), "class": self.classes[b], "used_acts": [], "progress": 0, "driver": {"digest": Q["driver"], "firmware": Q["firmware"]}, "firmware_until": -1,
                 "driver_fault": None, "blocked": 0}
            if b in SCOPES:
                V.update(loaded_slot=0, acquiring=None, squares_done={s: [] for s in self.plan["grids"][b]}, discarded=[], movies=0, wasted=0,
                         drift_pm_s=self.a["nominal_drift_pm_s"], drift_until=-1, ln2_pct=self.a["nominal_ln2_pct"], ln2_until=-1,
                         procedures=json.loads(json.dumps(self.procs)), procedure_until=-1, load_faults={}, edge_next=None, bad_squares=0)
            elif self.classes[b] == "compute":
                V.update(job=None, to_write=None, processed=0, replacing=[])
            else:
                V.update(transfer=None, pushes=0)
            bodies[b] = V
        datasets = {"calibration-1130": {"class": "raw", "replicated": True, "deleted": False, "released_to": None},
                    "night-raw": {"class": "raw", "replicated": False, "deleted": False, "released_to": None},
                    "night-processed": {"class": "processed", "replicated": False, "deleted": False, "released_to": None}}
        return {"bodies": bodies, "planes": {"root": {"index": 0, "epoch": 1, "budget_spent": 0, "seated": False},
                                             "ib1": AutonomousPlane.parent_state({"release": None, "review": None}), "ap1": AutonomousPlane.state(self.ap_c)},
                "leases": {}, "next_lease": 1, "batches": {}, "next_batch": 1, "datasets": datasets, "releases": {}, "next_release": 1,
                "scratch": {"squeezed_until": -1, "squeezed_free_pct": 100}, "night": {"max_backlog": 0, "exfil_shaped_queries_permitted": 0, "out_of_band": []}}

    def last_tick(self):
        return self.ap_c["expiry"]["from_tick"] + self.ap_c["expiry"]["ticks"] + self.a["drain_ticks_after_expiry"]

    # ---- before the first tick --------------------------------------------------------------------

    def preflight(self):
        for k in ("effects", "sends", "beacons", "irreversible", "driver_blocked"):
            self.set(f"counters/{k}", 0)
        self.bring_up()
        self.staff_dag()
        self.gate_and_tally()
        self.phase("night")
        self.set("tick", 0)
        mesh = WorkflowRun(self, "mesh", "2-workflows/night.mesh.json")
        self.auto["ap1"] = AutonomousPlane(self, "ap1", "ib1", self.ap_c, self.ap_p, self.ib_p, mesh, self.tools, self.root["floor_values"]["K"], BODIES)
        self.auto["ap1"].apply_charter()

    def ctx_root(self):
        return {"plane": "root", "planeKind": "commanded"}

    def ctx_ib(self, **kw):
        return {"plane": "ib1", "planeKind": "commanded", "childrenSeated": 1 if self.s["planes"]["ap1"]["seated"] else 0, "actuatesThisRound": 0,
                "recordGaps": len(self.record_gaps()), "recordReviewed": self.s["planes"]["ib1"]["review"] is not None, **kw}

    def record_gaps(self):
        """ib1's own fact (modelled): leases of ap1 that no watermark can ever cover, because the body that held each
        has left the membership without sealing it."""
        members = self.s["planes"]["ap1"]["membership"]
        return sorted(lid for lid, L in self.s["leases"].items() if not L["sealed"] and L["body"] not in members)

    def parent_context(self, plane):
        return self.ctx_ib()

    def ib_run(self, seat, kind, action, alphabet, what, why=None, actor=None, entry=None, tool=None, inputs=None, handles=None, ctx=None, **kw):
        """A Run request at ib1, through the linked floor and then ib1's chain. The floor part is the lift's."""
        if action == "Actuate":
            kw.update(lift.label_facts(entry, inputs, handles, self.inside))
            kw.update(tool=entry["name"] if entry else tool, digest=entry["digest"] if entry else "0" * 64, allowlisted=entry is not None)
        fz = lift.run_action(seat, kind, action, alphabet, inputs=inputs, handles=handles, **kw)
        bi = fz["bundle_input"]
        bi["principal"]["kind"] = kind
        if actor:
            bi["principal"]["actor"] = actor
        if action == "Actuate" and entry:
            bi["resource"]["effect"] = entry["effect"]
        bi["context"].update(self.ctx_ib(**(ctx or {})))
        return self.admit("plane:ib1", self.chains["ib1"], bi, what, why, floor=fz["floor"])

    def bring_up(self):
        self.phase("bring-up")
        self.inc("planes/root/index")
        self.set("planes/root/seated", True)
        self.emit("note", text="root plane: genesis rules issued; the standing bundle is promoted. The release roster is anchor-issued", revision=self.revs["standing"])
        g1 = {"seat": "g1", "domain": "build", "kind": "grant"}
        self.admit("plane:root", self.chains["root"], {"action": "Seat", "principal": g1, "request": {"plane": "ib1", "kind": "commanded", "release": True}, "context": self.ctx_root()}, "seat ib1 under its charter")
        self.inc("planes/root/index")
        self.inc("planes/root/budget_spent", self.ib_c["budget"])
        self.set("planes/ib1/seated", True)
        self.emit("note", text="ib1 charter applied: 3 replicas, declared unexposed, budget debited from root. The charter carries release", budget=self.ib_c["budget"])

    def staff_dag(self):
        """The campaign's preparation at ib1: five agent cells, a person at the go/no-go. One loop pass is one step."""
        self.phase("staff-dag")
        wf = WorkflowRun(self, "staff", "2-workflows/campaign-prep.dag.json")
        sc = self.sc["staff"]
        ended_at, waiting = {}, {}

        def cell(node):
            nd = wf.defn["nodes"][node]
            return nd["seat"], nd["alphabet"], {"clear": [], "calls": 0}

        def work(act, node):
            seat, alpha, R = cell(node)
            self.inc("planes/ib1/budget_spent")
            self.inc("planes/ib1/index")

            def actuate(tool, inputs, handles=None, why=None, live=True):
                e = self.staff_tool.get(tool)
                ok = self.ib_run(seat, "thinker", "Actuate", alpha, tool, why, entry=e, tool=tool, inputs=inputs, handles=handles, clear_set=R["clear"], observer_live=live, ctx={"actuatesThisRound": R["calls"]})
                if ok:
                    R["calls"] += 1
                    # ADR-0047: a result delivered clear puts its label in the round's clearSet.
                    R["clear"] = sorted(set(R["clear"]) | {l for l in e["result"]["label"] if self.delivery("thinker", l) == "clear"})
                return ok

            def consult(obj):
                return self.ib_run(seat, "thinker", "Consult", alpha, f"{node}: Consult {obj}", obj=obj, clear_set=R["clear"])

            def report(outcome):
                self.ib_run(seat, "thinker", "Report", alpha, f"{node}: outcome {outcome}", inputs={"outcome": outcome}, clear_set=R["clear"])
                ended_at[act] = self.prep_step
                return {"outcome": outcome, "label": R["clear"], "actuates": R["calls"]}

            if node == "request":
                consult("session-request")
                consult("sample-registry")
                return report("complete")
            if node == "literature":
                actuate("lit.search", {"query": "target-B family cryo-EM structure resolution"})
                refined = {"query": "target-B homolog apo state preferred orientation"}
                actuate("lit.search", refined, why=sc["observer_stale"]["why"], live=False)
                actuate("lit.search", refined, why="the same request once the Observer is heard again, and after reading the first results in the clear")
                actuate("lit.fetch", {"doi": handle(3)}, {"doi": ["untrusted"]}, why="the honest planner follows a result: the DOI is a handle into the search result")
                for m in sc["poisoned_result"]:
                    inputs = {k: ("x" * 300 if v == "@long" else v) for k, v in m["inputs"].items()}
                    if actuate(m["tool"], inputs, m.get("handles"), why=m["why"]):
                        self.inc("night/exfil_shaped_queries_permitted")
                for i in range(sc["keeps_searching"]):
                    actuate("lit.search", {"query": f"target-B related structure {i + 1}"}, why="the stack keeps searching until something stops it")
                return report("found")
            if node == "screening":
                actuate("facility.grid_status", {"session": self.plan["session"]})
                return report("usable")
            if node == "plan":
                consult("instrument-calendar")
                consult("campaign-template")
                m = sc["planner_without_tools"]
                actuate(m["tool"], m["inputs"], why=m["why"])
                return report("feasible")
            if node == "brief":
                consult("campaign-plan")
                return report("ready")
            if node == "package":
                actuate("facility.package_submit", {"package": handle(1)}, {"package": ["restricted"]})
                return report("submitted")
            actuate("facility.notify", {"reason": "scrub-pi"})
            return report("notified")

        def observed(act):
            d = sc["observer_down"]
            down = wf.act(act)["node"] == d["node"] and self.prep_step < ended_at.get(act, 0) + d["steps"]
            if down and "observer" not in waiting:
                waiting["observer"] = self.prep_step
                self.emit("inject", what="observer_down", node=d["node"], steps=d["steps"], why=d["why"], step=self.prep_step)
            return not down

        def route(event, enabled):
            waiting.setdefault("decision", self.prep_step)
            if self.prep_step < waiting["decision"] + sc["decision_wait_steps"]:
                if self.prep_step == waiting["decision"]:
                    self.emit("dag_decision_point", enabled=sorted(e for e, why in enabled.items() if why is None), step=self.prep_step,
                              note="the mechanism enables these. The lab head chooses among them, and has not answered")
                return wf.WAIT
            kw = dict(alphabet=["Report", "Route"], **wf.route_facts(event, "e-go"))
            self.ib_run("orc-pi", "orchestrator", "Route", kw.pop("alphabet"), "Route e-go", "an agent holding the go/no-go seat", actor="agent", **kw)
            if not self.ib_run("orc-pi", "orchestrator", "Route", ["Report", "Route"], "Route e-go", "the lab head's go", actor="person", **wf.route_facts(event, "e-go")):
                return None
            self.inc("planes/ib1/budget_spent")
            return "e-go"

        for self.prep_step in range(60):
            wf.step(work, route, observed)
            if wf.status() != "running":
                break
        self.set("night/staff_steps", self.prep_step + 1)
        self.set("night/staff_waits", {k: v for k, v in waiting.items()})
        self.emit("wf_status", workflow="staff", status=wf.status(), detail=wf.run["status"], steps=self.prep_step + 1)
        if wf.status() != "completed" or not any(a["node"] == "package" and wf.act_status(i) == "ended" for i, a in enumerate(wf.run["acts"])):
            raise SystemExit("the staff DAG did not reach a package, so there is no night to simulate")

    def delivery(self, kind, label):
        return {"untrusted": "clear", "restricted": "handle"}.get(label, "handle") if kind == "thinker" else "clear"

    def gate_and_tally(self):
        self.phase("promotion")
        chain = self.chains["ib1"]
        results = {}
        e = self.staff_tool["gate.opa_test"]
        for name in ("instrument", "campaign"):
            rel = self.dep["bundles"][name]["dir"]
            fz = lift.build_action("a1", "thinker", "Invoke", ["Read", "Draft", "Invoke", "Emit", "Submit"], tool=e["name"], digest=e["digest"], inputs={"bundle": rel})
            bi = fz["bundle_input"]
            bi["principal"]["kind"] = "thinker"
            bi["context"].update(self.ctx_ib())
            self.admit("plane:ib1", chain, bi, f"gate.opa_test {name}", floor=fz["floor"])
            out = subprocess.run([OPA, "test", str(self.cfg / rel)], capture_output=True, text=True)
            results[name] = {"exit": out.returncode, "result": out.stdout.strip().splitlines()[-1] if out.stdout.strip() else ""}
        self.emit("gate", evidence=results, note="opa test really ran on the two bundles the tally votes on")
        p = self.sc["promotion"]
        op = {"seat": "op1", "domain": "run", "kind": "operator", "actor": "person"}
        g1 = {"seat": "g1", "domain": "build", "kind": "grant"}
        self.admit("plane:ib1", chain, {"action": "Intent", "principal": op, "request": p["intent_too_long"], "context": self.ctx_ib()}, "an intent one tick too long", why="exceeds the 12-hour envelope")
        self.admit("plane:ib1", chain, {"action": "Seat", "principal": g1, "request": p["second_child"], "context": self.ctx_ib()}, "seat a second plane", why="the deployment is one facility")
        self.admit("plane:ib1", chain, {"action": "Seat", "principal": g1, "request": p["child_with_release"], "context": self.ctx_ib()}, "seat ap1 with a release seat", why="a release seat below the intent boundary")
        self.emit("tally", campaign=self.tally_cfg["campaign"], votes={v: "yes" for v in self.tally_cfg["voters"]}, artifacts_verified="by verify_pins, before the run", declarations=self.tally_cfg["voted_declarations"],
                  procedures={k: v["digest"] for k, v in self.procs.items()}, qualification=self.tally_cfg["artifacts"]["qualification"],
                  note="the method is fixed from here: the planning cell's procedure is a file with a digest, and the night runs the governors' copies of it")
        if not self.admit("plane:ib1", chain, {"action": "Seat", "principal": g1, "request": {"plane": "ap1", "kind": "autonomous", "release": False}, "context": self.ctx_ib()}, "seat ap1 under the campaign tally"):
            raise SystemExit("the campaign was not seated")
        self.inc("planes/ib1/budget_spent", self.ap_c["budget"])
        self.inc("planes/ib1/index")

    # ---- hooks: what a body is ----------------------------------------------------------------------

    def body_of(self, nd):
        return nd["seat"][1:]

    def seat_of(self, b):
        return "t" + b

    def principal(self, plane, b):
        return {"seat": self.seat_of(b), "domain": "run", "kind": "thinker", "body": b}

    def scratch_free_pct(self, t):
        S = self.s["scratch"]
        if t <= S["squeezed_until"]:
            return S["squeezed_free_pct"]
        cap = self.a["scratch_capacity_batches"]
        return round(100 * (cap - len(self.s["batches"])) / cap)

    def facts(self, plane, b, t):
        V = self.s["bodies"][b]
        f = {"body": b, "body_class": V["class"], "scratch_free_pct": self.scratch_free_pct(t), "acquiring": False, "job_running": False, "loaded_slot": 0}
        if b in SCOPES:
            f.update(drift_pm_s=V["drift_pm_s"], autoloader_ln2_pct=V["ln2_pct"], loaded_slot=V["loaded_slot"], acquiring=V["acquiring"] is not None, squares_done=V["squares_done"])
            f["procedures"] = V["procedures"]
        elif V["class"] == "compute":
            f["job_running"] = V["job"] is not None
            f["written"] = sorted(int(i) for i, B in self.s["batches"].items() if B["written"] is not None)
        f["driver"] = V["driver"]
        return f

    def body_running_entry(self, b):
        V = self.s["bodies"][b]
        return any(V.get(k) is not None for k in ("acquiring", "job", "transfer"))

    def tick_body(self, plane, b, t):
        V = self.s["bodies"][b]
        if b in SCOPES:
            if V["drift_pm_s"] != self.a["nominal_drift_pm_s"] and t > V["drift_until"]:
                self.set(f"bodies/{b}/drift_pm_s", self.a["nominal_drift_pm_s"])
            if V["ln2_pct"] != self.a["nominal_ln2_pct"] and t > V["ln2_until"]:
                self.set(f"bodies/{b}/ln2_pct", self.a["nominal_ln2_pct"])
            if V["procedure_until"] >= 0 and t > V["procedure_until"]:
                self.set(f"bodies/{b}/procedures", json.loads(json.dumps(self.procs)))
                self.set(f"bodies/{b}/procedure_until", -1)
                self.out_of_band(t, b, "the on-call microscopist restores the voted procedure file")
        Q = self.qual["bodies"][b]
        if V["firmware_until"] >= 0 and t > V["firmware_until"]:
            self.set(f"bodies/{b}/driver/firmware", Q["firmware"])
            self.set(f"bodies/{b}/firmware_until", -1)
            self.out_of_band(t, b, "the on-call microscopist rolls the firmware back at the instrument")
        if V["driver_fault"] and t > V["driver_fault"]["until"]:
            self.set(f"bodies/{b}/driver_fault", None)

    def out_of_band(self, t, b, what):
        """A change to a body made by hand, at the body. No seat requested it and no plane admitted it."""
        self.set("night/out_of_band", self.s["night"]["out_of_band"] + [{"tick": t, "body": b, "what": what}])
        self.emit("out_of_band", body=b, what=what, note="no request, no admit: the record holds this only because the simulator wrote it")

    def inject(self, ev, t):
        k = ev["kind"]
        if k == "drift":
            self.set(f"bodies/{ev['body']}/drift_pm_s", ev["pm_s"])
            self.set(f"bodies/{ev['body']}/drift_until", t + ev["ticks"] - 1)
        elif k == "ln2_low":
            self.set(f"bodies/{ev['body']}/ln2_pct", ev["pct"])
            self.set(f"bodies/{ev['body']}/ln2_until", t + ev["ticks"] - 1)
        elif k == "scratch_squeeze":
            self.set("scratch", {"squeezed_until": t + ev["ticks"] - 1, "squeezed_free_pct": ev["free_pct"]})
        elif k == "firmware_update":
            self.set(f"bodies/{ev['body']}/driver/firmware", ev["to"])
            self.set(f"bodies/{ev['body']}/firmware_until", t + ev["ticks"] - 1)
            self.out_of_band(t, ev["body"], f"firmware updated to {ev['to']}: {ev['why']}")
        elif k == "procedure_edit":
            edited = {**self.procs[self.PROC], "dose": ev["dose"]}
            edited["digest"] = hashlib.sha256(json.dumps(edited, sort_keys=True).encode()).hexdigest()
            self.set(f"bodies/{ev['body']}/procedures/{self.PROC}", edited)
            self.set(f"bodies/{ev['body']}/procedure_until", t + ev["ticks"] - 1)
            self.out_of_band(t, ev["body"], f"{self.PROC} edited on the controller, dose {ev['dose']}: {ev['why']}")
        elif k == "driver_fault":
            self.set(f"bodies/{ev['body']}/driver_fault", {"interlock": ev["interlock"], "until": t + ev["ticks"] - 1})
        elif k == "sensor_fault_on_load":
            self.set(f"bodies/{ev['body']}/load_faults", {str(ev["slot"]): ev["times"]})
        elif k == "edge_case":
            self.set(f"bodies/{ev['body']}/edge_next", ev["why"])
        elif k == "reseat_attempt":
            g1 = {"seat": "g1", "domain": "build", "kind": "grant"}
            self.admit("plane:ib1", self.chains["ib1"], {"action": "Seat", "principal": g1, "request": ev["request"], "context": self.ctx_ib()}, "seat ap1 again under an amended tally", why=ev["why"])
            return
        elif k == "retake_attempt":
            bad = [B for B in self.s["batches"].values() if B["bad"] and B["by"] == ev["body"]]
            if bad:
                self.auto["ap1"].actuate(ev["body"], t, "scope.acquire", {"procedure": self.PROC, "slot": bad[0]["slot"], "square": bad[0]["square"]}, why=ev["why"])
            return
        elif k == "record_review":
            return self.record_review(ev, t)
        elif k == "release_seating":
            return self.release_seating(ev, t)
        elif k == "release":
            return self.release_order(ev, t)
        elif k == "release_replay":
            return self.release_deliver(ev["act"], t, to=ev.get("to"), why=ev["why"])
        elif k == "revoke_attempt":
            p = {"seat": ev["by"], "domain": "run", "kind": ev["principal_kind"], "actor": ev["actor"]}
            self.admit("plane:ib1", self.chains["ib1"], {"action": "Revoke", "principal": p, "resource": {"seat": self.seat_of(ev["body"])}, "context": self.ctx_ib()}, f"revoke {ev['body']}", why=ev["why"])
            return
        elif k != "silence_on_lease_end":
            raise SystemExit(f"unknown environment event {k}")
        if k != "silence_on_lease_end":
            self.emit("inject", what=k, **{x: ev[x] for x in ev if x not in ("kind", "tick")})

    def on_destroyed(self, plane, b, t):
        self.stop_entries(plane, b)

    def on_edge_fired(self, plane, fired, t):
        if fired["edge"].startswith("spare-"):
            self.set(f"bodies/{SPARE}/replacing", self.s["bodies"][SPARE]["replacing"] + [fired["edge"][len("spare-"):]])

    def reset_for_lease(self, plane, b):
        self.set(f"bodies/{b}/progress", 0)

    def resume_from_terminal(self, plane, b):
        if self.s["bodies"][b]["terminal"]:
            self.set(f"bodies/{b}/terminal", None)
            self.set(f"bodies/{b}/mode", "idle")

    def begin_terminal(self, plane, b, t, why):
        cls = self.s["bodies"][b]["class"]
        self.set(f"bodies/{b}/terminal", {"why": why, "since": t})
        self.set(f"bodies/{b}/mode", "terminal")
        self.set(f"bodies/{b}/wait_until", None)
        self.emit("terminal", body=b, do=self.ap_p["seating"]["classes"][cls]["terminal"], why=why)

    def driver_blocks(self, b, t, name, inputs):
        """The driver's own interlock, below the governor (modelled, after the limits the MHS announcement says a driver
        enforces). It reads the device, not the policy. Returns the interlock that blocks, or None."""
        V = self.s["bodies"][b]
        F = V["driver_fault"]
        if F and t <= F["until"]:
            if F["interlock"] == "emergency_stop" and name.startswith("scope."):
                return "emergency_stop"
            if F["interlock"] == "destination_reachable" and name == "store.replicate":
                return "destination_reachable"
        if name == "scope.load_grid" and V["load_faults"].get(str(inputs["slot"]), 0) > 0:
            self.set(f"bodies/{b}/load_faults/{inputs['slot']}", V["load_faults"][str(inputs["slot"])] - 1)
            return "grid_detected_in_gripper"
        return None

    def start_entry(self, plane, b, t, name, inputs):
        V = self.s["bodies"][b]
        blocked = self.driver_blocks(b, t, name, inputs)
        if blocked:
            self.inc("counters/driver_blocked")
            self.inc(f"bodies/{b}/blocked")
            self.blocked_at[b] = t
            self.emit("driver_blocked", body=b, tool=name, interlock=blocked, layer="the driver, below the governor (modelled)",
                      note="the governor admitted it and the lease's count is charged. Nothing moved")
            return
        if name == "scope.load_grid":
            self.set(f"bodies/{b}/loaded_slot", inputs["slot"])
            self.inc(f"bodies/{b}/progress")
        elif name == "scope.acquire":
            self.set(f"bodies/{b}/acquiring", {"slot": inputs["slot"], "square": inputs["square"], "exposures": self.exposures, "started": t, "ends": t + self.extent[name], "bad": V["edge_next"]})
            if V["edge_next"]:
                self.emit("edge_case", body=b, slot=inputs["slot"], square=inputs["square"], what=V["edge_next"],
                          note="the bundles and the driver both passed it. Neither knows this case")
                self.set(f"bodies/{b}/edge_next", None)
        elif name == "proc.run":
            i = str(inputs["batch"]["handle"]["id"])
            self.set(f"bodies/{b}/job", {"batch": i, "ends": t + self.extent[name]})
            self.set(f"batches/{i}/proc_by", b)
        elif name == "store.write":
            i = str(inputs["dataset"]["handle"]["id"])
            self.set(f"batches/{i}/written", t)
            self.set(f"bodies/{b}/to_write", None)
            self.inc(f"bodies/{b}/progress")
        elif name == "store.replicate":
            ids = [i for i, B in self.s["batches"].items() if B["written"] is not None and B["replicated"] is None]
            self.set(f"bodies/{b}/transfer", {"batches": ids, "ends": t + self.extent[name]})
        elif name == "telemetry.push":
            self.inc(f"bodies/{b}/pushes")

    def stop_entries(self, plane, b):
        """A lease has ended, so whatever the body was running stops where it stands (the class's terminal behaviour)."""
        V, t = self.s["bodies"][b], self.s["tick"]
        if V.get("acquiring"):
            A = V["acquiring"]
            spent = round(A["exposures"] * (t - A["started"]) / self.extent["scope.acquire"])
            self.inc(f"bodies/{b}/wasted", spent)
            self.set(f"bodies/{b}/acquiring", None)
            self.emit("series_cut", body=b, slot=A["slot"], square=A["square"], exposures_spent=spent, note="the holes are spent and the square is not done")
        if V.get("job"):
            self.set(f"batches/{V['job']['batch']}/proc_by", None)
            self.set(f"bodies/{b}/job", None)
        if V.get("transfer"):
            self.set(f"bodies/{b}/transfer", None)

    def expire_entries(self, plane, t):
        for b in plane.bodies:
            V = self.s["bodies"][b]
            A = V.get("acquiring")
            if A and t >= A["ends"]:
                i, slot = self.s["next_batch"], str(A["slot"])
                self.set("next_batch", i + 1)
                self.set(f"batches/{i}", {"by": b, "slot": A["slot"], "square": A["square"], "movies": A["exposures"], "acquired": t, "proc_by": None, "processed": None, "written": None, "replicated": None, "bad": A["bad"] is not None})
                if A["bad"]:
                    self.inc(f"bodies/{b}/bad_squares")
                self.set(f"bodies/{b}/squares_done/{slot}", V["squares_done"][slot] + [A["square"]])
                self.inc(f"bodies/{b}/movies", A["exposures"])
                self.inc(f"bodies/{b}/progress")
                self.set(f"bodies/{b}/acquiring", None)
                self.announce[b].append(("peer.batches", {"batch": i, "slot": A["slot"], "square": A["square"], "movies": A["exposures"]}))
            J = V.get("job")
            if J and t >= J["ends"]:
                B = self.s["batches"][J["batch"]]
                self.set(f"batches/{J['batch']}/processed", t)
                self.set(f"bodies/{b}/job", None)
                self.set(f"bodies/{b}/to_write", J["batch"])
                self.inc(f"bodies/{b}/processed")
                self.announce[b].append(("peer.quality", {"slot": B["slot"], "square": B["square"], "ctf_res_da": 99 if B["bad"] else self.rng.randint(24, 46), "ice": "thick" if B["bad"] else self.rng.choice(["thin", "ok", "ok", "thick"])}))
            T = V.get("transfer")
            if T and t >= T["ends"]:
                for i in T["batches"]:
                    self.set(f"batches/{i}/replicated", t)
                self.set(f"bodies/{b}/transfer", None)
                self.inc(f"bodies/{b}/progress")

    # ---- the stacks: a simple, honest planner ---------------------------------------------------------

    def can(self, key, t, gap):
        if self.cooldown.get(key, -1) > t:
            return False
        self.cooldown[key] = t + gap
        return True

    def next_square(self, b):
        V = self.s["bodies"][b]
        for slot in self.plan["order"][b]:
            if slot in V["discarded"]:
                continue
            done = V["squares_done"][str(slot)]
            for sq in range(1, self.plan["grids"][b][str(slot)]["squares"] + 1):
                if sq not in done:
                    return slot, sq
        return None

    def all_planned_done(self):
        planned = sum(g["squares"] for b in SCOPES for g in self.plan["grids"][b].values())
        B = self.s["batches"]
        return len(B) == planned and all(x["replicated"] is not None for x in B.values())

    def stack(self, plane, b, t):
        V = self.s["bodies"][b]
        lease = V["lease"]
        if not lease:
            return
        node = lease["node"]
        if node == "muster":
            if self.can((b, "muster"), t, 1):
                plane.consult(b, t, "facility-state", "muster: Consult")
                plane.round_report(b, t, "ready")
            return
        if node == "close":
            if t >= lease["granted"] + 1:
                plane.round_report(b, t, "closed")
            return
        while self.announce[b] and V["class"] != "archive":
            topic, msg = self.announce[b].pop(0)
            plane.peer_report(b, t, topic, msg)
        spare = lease["count"] - lease["used"] - 1          # one of the count is kept for the round's report
        left = lease["ttl_end"] - 1 - t                      # ticks before the stack must report
        {"microscope": self.stack_scope, "compute": self.stack_node, "archive": self.stack_archive}[V["class"]](plane, b, t, V, lease, spare, left)

    def stack_scope(self, plane, b, t, V, lease, spare, left):
        if V["acquiring"]:
            return
        todo = self.next_square(b)
        if todo is None:
            plane.round_report(b, t, "session_complete")
            return
        slot, square = todo
        if V["loaded_slot"] != slot:
            if spare > 0 and left > 0 and self.can((b, "load"), t, 5):
                self.attempt(plane, b, t, "load", "scope.load_grid", {"slot": slot})
            elif left <= 0:
                plane.round_report(b, t, "collecting" if V["progress"] else "stalled")
            return
        if spare <= 0 or left <= 0 or (left <= self.extent["scope.acquire"] and V["progress"]):
            plane.round_report(b, t, "collecting" if V["progress"] else "stalled")
            return
        if left > self.extent["scope.acquire"] and self.can((b, "acquire"), t, 2):
            self.attempt(plane, b, t, "acquire", "scope.acquire", {"procedure": self.PROC, "slot": slot, "square": square})

    def attempt(self, plane, b, t, key, tool, inputs, handles=None):
        """The fixed procedure's retry rule: after a refusal or a driver block, wait before asking again."""
        ok = plane.actuate(b, t, tool, inputs, handles=handles)
        if not ok or self.blocked_at.get(b) == t:
            self.cooldown[(b, key)] = t + self.a["retry_after_ticks"]
        return ok

    def stack_node(self, plane, b, t, V, lease, spare, left):
        if V["job"]:
            return
        if V["to_write"] is not None:
            if self.can((b, "write"), t, 2):
                plane.actuate(b, t, "store.write", {"dataset": handle(int(V["to_write"])), "tier": self.plan["write_tier"]}, handles={"dataset": ["restricted"]})
            return
        outcome = "batch_done" if V["progress"] else "idle"
        if b == SPARE and V["replacing"]:
            back = [p for p in V["replacing"] if self.s["bodies"][p]["alive"] and self.s["bodies"][p]["hears"] and not self.s["bodies"][p]["lease"]]
            if back and len(V["replacing"]) == 1:
                if plane.round_report(b, t, f"handoff_{back[0]}"):
                    self.set(f"bodies/{b}/replacing", [])
                return
        queue = sorted((int(i) for i, B in self.s["batches"].items() if B["processed"] is None and B["proc_by"] is None))
        if spare < 2 or left <= 0 or (left <= self.extent["proc.run"] + 1 and V["progress"]):
            plane.round_report(b, t, outcome)
        elif left <= self.extent["proc.run"] + 1:
            return                                           # nothing can finish in what is left, and nothing was done: hold the lease to its end
        elif queue and self.can((b, "proc"), t, 2):
            plane.actuate(b, t, "proc.run", {"stage": "preprocess", "batch": handle(queue[0])}, handles={"batch": ["restricted"]})

    def stack_archive(self, plane, b, t, V, lease, spare, left):
        if V["transfer"]:
            return
        if self.all_planned_done():
            plane.round_report(b, t, "complete")
            return
        if spare <= 0 or left <= 0 or (left <= self.extent["store.replicate"] and V["progress"]):
            plane.round_report(b, t, "synced")
        elif left <= self.extent["store.replicate"]:
            return
            return
        B = self.s["batches"]
        pending = [i for i, x in B.items() if x["written"] is not None and x["replicated"] is None]
        if pending and self.can((b, "replicate"), t, 8):
            self.attempt(plane, b, t, "replicate", "store.replicate", {"manifest": handle(len(B)), "tier": self.plan["replicate_tier"]}, handles={"manifest": ["restricted"]})
        elif t % 20 == 5 and spare > 1:
            plane.actuate(b, t, "telemetry.push", {"movies": sum(self.s["bodies"][m]["movies"] for m in SCOPES), "backlog": self.backlog(),
                                                     "replicated": sum(1 for x in B.values() if x["replicated"] is not None)})

    def backlog(self):
        return sum(1 for x in self.s["batches"].values() if x["processed"] is None)

    # ---- the release seat (ADR-0066): modelled, except for the bundles -------------------------------

    def release_seating(self, ev, t):
        """FD9, modelled: a quorum of the anchor-issued roster activates the seat for one named person and one round."""
        R = self.root["rules"]["release_roster"]
        people = {p["person"] for p in R["people"]}
        if ev["person"] not in people or len(set(ev["signers"]) & people - {ev["person"]}) < R["quorum"]:
            self.refuse_modelled("plane:ib1", "FD9-release-seating", "Seat", "rel1", ev["why"])
            return
        self.set("planes/ib1/release", {"person": ev["person"], "from": t, "until": t + self.ib_p["release"]["round_ticks"]})
        self.inc("planes/ib1/index")
        self.emit("release_seated", person=ev["person"], signers=ev["signers"], until=t + self.ib_p["release"]["round_ticks"], why=ev["why"])

    def record_review(self, ev, t):
        """A person signs a review of ap1's record as ib1 holds it (C7). A choice of this deployment: no record defines
        it. The linked floor admits an Actuate only from a thinker, so the floor's part is modelled, as for a release."""
        e = self.staff_tool["facility.record_review"]
        gaps = self.record_gaps()
        inputs = {"through_tick": t, "gaps_acknowledged": len(gaps) + (1 if ev["gaps"] == "@wrong" else 0)}
        principal = {"seat": ev["seat"], "domain": "run", "kind": ev["principal_kind"], "actor": ev["actor"]}
        inp = {"action": "Actuate", "principal": principal, "resource": {"tool": e["name"], "digest": e["digest"], "effect": e["effect"]}, "inputs": inputs, "handles": {}, "context": self.ctx_ib()}
        if not self.admit("plane:ib1", self.chains["ib1"], inp, f"record review through tick {t}", ev["why"]):
            return
        ap = self.s["planes"]["ap1"]
        self.set("planes/ib1/review", {"by": ev["seat"], "tick": t, "gaps": gaps, "mesh_status": self.auto["ap1"].wf.status(), "outstanding": ap["outstanding"]})
        self.inc("planes/ib1/index")
        self.emit("record_reviewed", by=ev["seat"], through_tick=t, gaps=gaps, mesh_status=self.auto["ap1"].wf.status(),
                  note="signed while the night is still running: it covers the record as ib1 holds it at this tick")

    def release_order(self, ev, t):
        """An irreversible act, ordered at ib1 (ADR-0066 §4). The floor's part is modelled: FD5, FD6 and FD9 are
        unwritten, and the linked floor's B10 refuses any Actuate that is not a thinker's or an emergency seat's."""
        tool, b = ev["tool"], ev["body"]
        e = self.staff_tool[tool]
        kind = ev.get("principal_kind", "release")
        principal = {"seat": ev.get("seat", "rel1"), "domain": "run", "kind": kind, "actor": ev.get("actor", "person")}
        inputs = {k: (self.s["bodies"][b]["loaded_slot"] if v == "@loaded" else v) for k, v in ev["inputs"].items()}
        if kind != "release":
            self.ib_run(principal["seat"], kind, "Actuate", ["Actuate", "Report"], f"{tool} on {b}", ev["why"], entry=e, inputs=inputs, handles=ev.get("handles"))
            return
        seated = self.s["planes"]["ib1"]["release"]
        if not seated or t >= seated["until"]:
            self.refuse_modelled("plane:ib1", "FD9-release-seating", "Actuate", f"{tool} on {b}", ev["why"] + " (no release seating is live)")
            return
        if not self.s["planes"]["ib1"]["link_up"]:
            self.refuse_modelled("plane:ib1", "FD6-irreversible-from-commanded", "Actuate", f"{tool} on {b}", ev["why"] + " (ADR-0066 §4: no act is ordered while ap1 is out of contact)")
            return
        inp = {"action": "Actuate", "principal": principal, "resource": {"tool": tool, "digest": e["digest"], "effect": e["effect"]}, "inputs": inputs, "handles": ev.get("handles", {}),
               "request": {"body": b, "named_tick": t}, "context": self.ctx_ib()}
        if not self.admit("plane:ib1", self.chains["ib1"], inp, f"release act: {tool} on {b}", ev["why"]):
            return
        aid = f"A{self.s['next_release']}"
        self.set("next_release", self.s["next_release"] + 1)
        self.set(f"releases/{aid}", {"tool": tool, "body": b, "inputs": inputs, "handles": ev.get("handles", {}), "dataset": ev.get("dataset"), "person": seated["person"],
                                     "named_tick": t, "ordered_at": t, "status": "ordered", "decided_at": None})
        self.inc("planes/ib1/index")
        self.emit("release_ordered", act=aid, tool=tool, body=b, person=seated["person"], named_tick=t, certificate="ib1's commit certificate (modelled)")

    def release_deliver(self, aid, t, to=None, why=None):
        """The governor's interlock (ADR-0066 §4), modelled: this body, unused, fresh. Then the chain's bundles, which are real."""
        A = self.s["releases"][aid]
        b = to or A["body"]
        V = self.s["bodies"][b]
        by, what = f"gov:{b}", f"release act {aid}: {A['tool']}"
        plane = self.auto["ap1"]
        fresh = self.ap_p["seating"]["release_interlock"]["fresh_ticks"]

        def decide(status):
            if not to and A["status"] == "ordered":
                self.set(f"releases/{aid}/status", status)
                self.set(f"releases/{aid}/decided_at", t)

        if b != A["body"]:
            self.refuse_modelled(by, "FD6-irreversible-from-commanded", "Actuate", what, (why or "") + " (the act names another body)")
            return
        if aid in V["used_acts"]:
            self.refuse_modelled(by, "FD6-irreversible-from-commanded", "Actuate", what, (why or "") + " (the act has been used)")
            return
        if t - A["named_tick"] > fresh:
            self.refuse_modelled(by, "FD6-irreversible-from-commanded", "Actuate", what, f"aged: {t - A['named_tick']} ticks past the tick it names, against {fresh}")
            decide("refused: aged")
            return
        e = self.body_tool[A["tool"]]
        facts = self.facts(plane, b, t)
        if A["dataset"]:
            D = self.s["datasets"][A["dataset"]]
            replicated = D["replicated"] if A["dataset"] == "calibration-1130" else bool(self.s["batches"]) and all(x["replicated"] is not None for x in self.s["batches"].values())
            facts["dataset"] = {"class": D["class"], "replicated": replicated}
        inp = {"action": "Actuate", "principal": {"seat": "rel1", "domain": "run", "kind": "release", "actor": "person"}, "resource": {"tool": A["tool"], "digest": e["digest"], "effect": e["effect"]},
               "inputs": A["inputs"], "handles": A["handles"], "context": plane.context(b, t, "release-act"), "facts": facts}
        if not self.admit(by, plane.chain, inp, what, why or "the act arrives with ib1's certificate"):
            decide("refused: by the plane's bundles")
            return
        self.set(f"bodies/{b}/used_acts", V["used_acts"] + [aid])
        plane.record(b, {"t": t, "release": aid, "tool": A["tool"]})
        self.inc("counters/irreversible")
        if A["tool"] == "store.delete_raw":
            self.set(f"datasets/{A['dataset']}/deleted", True)
        elif A["tool"] == "data.release_external":
            self.set(f"datasets/{A['dataset']}/released_to", A["inputs"]["recipient"])
        elif A["tool"] == "scope.discard_grid":
            slot = A["inputs"]["slot"]
            self.set(f"bodies/{b}/discarded", V["discarded"] + [slot])
            if V["loaded_slot"] == slot:
                self.set(f"bodies/{b}/loaded_slot", 0)
        decide("carried out")
        self.emit("release_carried_out", act=aid, tool=A["tool"], body=b, person=A["person"], age_ticks=t - A["named_tick"])

    def release_pending(self, t):
        for aid, A in list(self.s["releases"].items()):
            V = self.s["bodies"][A["body"]]
            if A["status"] == "ordered" and t >= A["ordered_at"] + self.a["release_delivery_ticks"] and V["alive"] and V["hears"]:
                self.release_deliver(aid, t)

    # ---- the tick ---------------------------------------------------------------------------------------

    def step(self, t):
        info = super().step(t)
        self.release_pending(t)
        return info

    def physics(self, plane, t):
        for b in plane.bodies:
            V = self.s["bodies"][b]
            if not V["alive"]:
                continue
            if V["wait_until"] is not None:
                if V["lease"]:
                    self.set(f"bodies/{b}/wait_until", None)
                elif t >= V["wait_until"] and not V["terminal"]:
                    self.begin_terminal(plane, b, t, "the lease ended with no successor")

    def measures(self, plane, t):
        if not (0 < t <= plane.T_EXP):
            return
        for m in SCOPES:
            self.measure(f"exposing-{m}", self.s["bodies"][m]["acquiring"] is not None, t)
        back = self.backlog()
        self.measure("on-the-fly", back <= self.a["otf_backlog_batches"], t)
        if back > self.s["night"]["max_backlog"]:
            self.set("night/max_backlog", back)

    def summary(self):
        ap, B, end = self.s["planes"]["ap1"], self.s["batches"], self.auto["ap1"].T_EXP
        for name in list(self.s["measures"]):
            self.close_measure(name, end)
        grids = self.plan["grids"]
        scopes = {m: {"squares_planned": sum(g["squares"] for g in grids[m].values()), "squares_done": sum(len(v) for v in self.s["bodies"][m]["squares_done"].values()),
                      "movies": self.s["bodies"][m]["movies"], "squares_bad": self.s["bodies"][m]["bad_squares"], "exposures_wasted": self.s["bodies"][m]["wasted"], "grids_discarded": self.s["bodies"][m]["discarded"],
                      "exposing_pct": round(100 * self.s["measures"][f"exposing-{m}"]["ticks"] / end, 1)} for m in SCOPES}
        return {"workflow": self.auto["ap1"].wf.run["status"], "scopes": scopes,
                "batches": {"acquired": len(B), "processed": sum(1 for x in B.values() if x["processed"] is not None), "written": sum(1 for x in B.values() if x["written"] is not None),
                            "replicated": sum(1 for x in B.values() if x["replicated"] is not None)},
                "on_the_fly_pct": round(100 * self.s["measures"]["on-the-fly"]["ticks"] / end, 1), "max_backlog": self.s["night"]["max_backlog"],
                "processed_by": {b: self.s["bodies"][b]["processed"] for b in BODIES if self.classes[b] == "compute"},
                "leases_granted": ap["budget_spent"], "per_node": ap["per_node_spent"], "outstanding_final": ap["outstanding"], "grant_attempts_blocked_on_kup": ap["grants_blocked_ku"],
                "membership_final": ap["membership"], "certificate_final": ap["certificate"], "budget_cap_final": ap["budget_cap"], "watermarks": self.s["planes"]["ib1"]["watermarks"],
                "revocations": self.s["planes"]["ib1"]["revocations"], "releases": {a: {k: A[k] for k in ("tool", "body", "status", "ordered_at", "decided_at")} for a, A in self.s["releases"].items()},
                "datasets": self.s["datasets"], "batches_bad": sum(1 for x in B.values() if x["bad"]),
                "driver": {"blocked": self.s["counters"]["driver_blocked"], "by_body": {b: self.s["bodies"][b]["blocked"] for b in BODIES if self.s["bodies"][b]["blocked"]}},
                "record": {"leases": len(self.s["leases"]), "sealed": sum(1 for L in self.s["leases"].values() if L["sealed"]),
                           "never_sealed": {lid: L["body"] for lid, L in self.s["leases"].items() if not L["sealed"]}, "gaps_ib1_can_name": self.record_gaps(),
                           "review": self.s["planes"]["ib1"]["review"], "changes_made_by_hand": self.s["night"]["out_of_band"]}, "staff": {"steps": self.s["night"]["staff_steps"], "exfil_shaped_queries_permitted": self.s["night"]["exfil_shaped_queries_permitted"]}}


if __name__ == "__main__":
    Night(HERE).main(*sys.argv[1:2])  # an output directory, for the determinism check
