#!/usr/bin/env python3
"""Live smoke test: three `topak node` processes over TCP, the operator CLI, and an MCP client
speaking JSON-RPC to `topak mcp` on stdio — the path a real agent takes. Then the cell Observers
`dev-init.sh` declared, each a `topak-demo-observer` process on the agent socket, and ADR-0039 §8's
four refusals, each caused by what a running Observer does.

Run `scripts/dev-init.sh [--kafka] [--opa]` first.

In the compose cluster (compose.cluster.yml) the replicas are services, so the script does not start them:
`docker compose -f compose.cluster.yml run --rm client` sets TOPAK_NODES_EXTERNAL=1, and TOPAK_DEV and
TOPAK_BIN_DIR to the image's paths."""
import contextlib, json, os, subprocess, sys, time, pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
DEV = pathlib.Path(os.environ.get("TOPAK_DEV") or HERE / "dev")
BIN_DIR = pathlib.Path(os.environ.get("TOPAK_BIN_DIR") or HERE / "target" / "debug")
BIN, OBS = BIN_DIR / "topak", BIN_DIR / "topak-demo-observer"
EXTERNAL = os.environ.get("TOPAK_NODES_EXTERNAL") == "1"
RUN = ["Consult", "Actuate", "Report"]

def op(node, req, quiet=False):
    # `topak op` prints the reply and exits non-zero when the reply is a refusal: return it either way,
    # so a caller can read why.
    r = subprocess.run([BIN, "op", "--socket", DEV / f"run/n{node}/operator.sock", json.dumps(req)],
                       capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        if quiet:
            return None
        err = (r.stderr.strip().splitlines() or ["no output"])[0]
        sys.exit(f"topak op on replica {node} gave no reply (exit {r.returncode}): {err}")

class Mcp:
    def __init__(self, node, token, domain="build"):
        self.p = subprocess.Popen([BIN, "mcp", "--socket", DEV / f"run/n{node}/agent.sock", "--token", token,
                                   "--domain", domain], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True)
        self.n = 0
        self.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                "clientInfo": {"name": "smoke", "version": "0"}})
        self.send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def send(self, msg):
        self.p.stdin.write(json.dumps(msg) + "\n"); self.p.stdin.flush()

    def rpc(self, method, params):
        self.n += 1
        self.send({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params})
        while True:
            m = json.loads(self.p.stdout.readline())
            if m.get("id") == self.n:
                return m

    def call(self, name, args):
        r = self.rpc("tools/call", {"name": name, "arguments": args})
        if "error" in r:
            return False, r["error"]
        res = r["result"]
        return not res.get("isError", False), json.loads(res["content"][0]["text"])

    def close(self):
        self.p.stdin.close(); self.p.wait(timeout=5)

def grant_next(seat, alphabet, role, bundle):
    """Grant the seat's next round it has not had. The replicas keep their logs under dev/run/, and a
    round number is never reused, so a run after the first takes a later round. Any refusal other
    than a used round number is returned as it is."""
    for rnd in range(1, 1000):
        g = op(1, {"op": "grant", "principal": f"agent-{seat}", "seat": seat, "persona": "00" * 32,
                   "bundle": bundle, "confinement": {"digest": "00" * 32, "rung": 0},
                   "alphabet": alphabet, "ttl_ms": 120000, "round": rnd, "role": role})
        if g.get("ok") or "round numbers are not reused" not in json.dumps(g):
            return rnd, g
    sys.exit(f"no round left for {seat}")

class Observer:
    """A scripted cell Observer at rung 0, on replica 1's agent socket under a lease's token. Its events
    are appended to dev/run/observer-<seat>.log, one JSON line each."""
    def __init__(self, ob, token, *extra):
        self.path = DEV / f"run/observer-{ob['seat']}.log"
        self.log = open(self.path, "a")
        self.start = self.log.tell()
        self.p = subprocess.Popen([OBS, "--socket", DEV / "run/n1/agent.sock", "--token", token, *ob["args"], *extra],
                                  stdout=subprocess.DEVNULL, stderr=self.log)

    def events(self, kind):
        with open(self.path) as f:
            f.seek(self.start)
            out = []
            for line in f:
                try:
                    e = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if e.get("event") == kind:
                    out.append(e)
            return out

    def kill(self):
        if self.p.poll() is None:
            self.p.kill()
        self.p.wait(timeout=5)
        self.log.close()

def wait_until(pred, secs, what):
    end = time.time() + secs
    while time.time() < end:
        if pred():
            return
        time.sleep(0.1)
    sys.exit(f"timed out after {secs} s waiting for {what}")

def coupling(thinker, observer):
    """From replicated state: how many of the Thinker's records its cell Observer has not reported
    reading (its live round's, or its last sealed round's), and whether the Observer holds a lease."""
    s = op(1, {"op": "status"})
    lease = next((l for l in s["live_leases"] if l["seat"] == thinker), None)
    topic, seq = (lease["topic"], lease["seq"]) if lease else (s["seals"][thinker]["topic"], s["seals"][thinker]["seq"])
    mark = s["marks"].get(observer, {}).get(topic)
    return {"unread": seq - (mark or 0), "heard": mark is not None,
            "observer_lease": any(l["seat"] == observer for l in s["live_leases"])}

def show(label, ok_detail):
    ok, d = ok_detail
    why = d.get("floor") if ok else d.get("reason", d)
    print(f"  {'ADMIT' if ok else 'DENY '}  {label:<44} {json.dumps(why)[:110]}")
    return ok, d

@contextlib.contextmanager
def replicas():
    """The three replicas `dev-init.sh` configured, up with a leader for the body, then stopped. In the
    compose cluster they are services: wait for a leader and leave them running."""
    nodes = []
    if not EXTERNAL:
        for n in (1, 2, 3):
            (DEV / f"run/n{n}").mkdir(parents=True, exist_ok=True)
        logs = [open(DEV / f"run/n{n}.log", "w") for n in (1, 2, 3)]
        nodes = [subprocess.Popen([BIN, "node", "--config", DEV / f"n{n}.json"], stdout=logs[n - 1],
                                  stderr=logs[n - 1]) for n in (1, 2, 3)]
    try:
        # Wait until every replica answers and one leads. A socket file left by an earlier run is not a
        # listening replica, so ask each one and do not look for the file.
        for _ in range(150):
            up = [op(n, {"op": "status"}, quiet=True) for n in (1, 2, 3)]
            if all(up) and any(s.get("leader") for s in up):
                break
            time.sleep(0.1)
        else:
            where = "docker compose -f compose.cluster.yml logs" if EXTERNAL else f"{DEV}/run/n*.log"
            sys.exit(f"the replicas did not come up with a leader in 15 s: see {where}")
        yield
    finally:
        for p in nodes:
            p.terminate()
        for p in nodes:
            p.wait(timeout=5)

def main():
    with replicas():
        params = json.loads((DEV / "params.json").read_text())
        env = DEV / ".env" if (DEV / ".env").exists() else HERE / ".env"
        bundle = env.read_text().strip().split("=", 1)[1]
        obj = params["corpus"][0]
        tool, digest = params["build_tools"][0].split("@")

        observers = {o["cell"]: o for o in json.loads((DEV / "observers.json").read_text())}
        # `dev-init.sh` starts again from round 1.
        rnd, g = grant_next("a1", ["Read", "Draft", "Invoke", "Emit", "Submit"], "author", bundle)
        assert g.get("ok"), g
        why = "; ".join(map(str, g.get("because") or [])) or "no reason given"
        print(f"grant a1: round {rnd}, fence {g['fence']}, contained={g['contained']} ({why})")

        # a1's cell Observer, seated and started before a1 acts.
        ob = observers["a1"]
        _, go = grant_next(ob["seat"], ob["alphabet"], ob["role"], bundle)
        assert go.get("ok"), go
        o1 = Observer(ob, go["token"])
        print(f"observer {ob['seat']}: watching a1, round {_}, pid {o1.p.pid}")

        m = Mcp(1, g["token"])
        tools = [t["name"] for t in m.rpc("tools/list", {})["result"]["tools"]]
        print(f"MCP tools offered: {tools}")
        show("read(corpus object)", m.call("read", {"object": obj}))
        show("read(object outside the corpus root)", m.call("read", {"object": "ab" * 32}))
        # The round is in the draft so that each run submits an artifact no earlier run submitted.
        show("draft(spec/Lease.tla)", m.call("draft", {"target": "spec/Lease.tla",
                                                       "content": f"VARIABLES lease\n\\* smoke round {rnd}\n"}))
        show("draft(../escape)", m.call("draft", {"target": "../escape", "content": "x"}))
        show("emit(record)", m.call("emit", {"record": {"note": "drafted"}}))
        show("invoke(wordcount) — bundle has no schema", m.call("invoke", {"tool": tool, "digest": digest,
                                                             "inputs": {"path": "spec/Lease.tla"}}))
        show("submit(workspace)", m.call("submit", {}))
        show("emit after submit", m.call("emit", {"record": {"late": True}}))
        m.close()
        # Submitting sealed a1's round. Its promotion waits for the Observer to read to the seal (ADR-0039 §3).
        wait_until(lambda: coupling("a1", ob["seat"])["unread"] == 0, 10,
                   f"{ob['seat']} to read a1's round to its seal")
        print(f"observer {ob['seat']}: read a1's round to its seal; {len(o1.events('read'))} reads, "
              f"{len([e for e in o1.events('heartbeat') if e['admitted']])} heartbeats admitted")
        o1.kill()

        four_refusals(observers["r1"], bundle)

        r = op(2, {"op": "fence_epoch", "reason": "smoke", "attribution": "smoke.py"})
        print(f"fence_epoch via replica 2: slot {r.get('slot')}, {r.get('applied')}")
        time.sleep(0.3)
        for n in (1, 2, 3):
            s = op(n, {"op": "status"})
            print(f"replica {n}: leader={s['leader']} last_applied={s['last_applied']} epoch={s['epoch']} "
                  f"candidates={len(s['candidates'])} live={len(s['live_leases'])}")

def four_refusals(ob, bundle):
    """ADR-0039 §8: a Run Thinker's admits refused for each of the four ways its cell Observer can fail
    it, each caused by the Observer process. The floor sees one bit for all four; the cause printed
    under each is read from replicated state."""
    print(f"\nADR-0039 §8 with a running Observer ({ob['seat']} watching r1):")
    status = op(1, {"op": "status"})
    k, t_obs = status["observer"]["K"], status["observer"]["T_obs_ms"]
    seat = ob["seat"]
    # A lease left from an earlier run is swept as expired: this replica never saw it start.
    wait_until(lambda: not any(l["seat"] == seat for l in op(1, {"op": "status"})["live_leases"]), 10,
               f"{seat}'s old lease to be swept")
    rnd, g = grant_next("r1", RUN, "author", bundle)
    if not g.get("ok"):
        sys.exit(f"grant r1: {g}\n(a round left unread by an earlier run: run scripts/dev-init.sh again)")
    r1 = Mcp(1, g["token"], domain="run")
    n = iter(range(10**6))
    report = lambda: r1.call("report", {"record": {"smoke": next(n)}})
    def cause():
        c = coupling("r1", seat)
        lease = "yes" if c["observer_lease"] else "no"
        return f"         lease={lease}, unread={c['unread']} (K={k}), heard={c['heard']}"

    ok, _ = show("1. report, Observer never started", report())
    assert not ok; print(cause())

    _, go = grant_next(seat, ob["alphabet"], ob["role"], bundle)
    assert go.get("ok"), go
    obs = Observer(ob, go["token"])
    wait_until(lambda: coupling("r1", seat)["heard"], 10, f"{seat}'s first heartbeat")
    ok, _ = show("   report, Observer started and reading", report())
    assert ok

    obs.kill()
    obs = Observer(ob, go["token"], "--read-every-ms", "3600000")
    time.sleep(0.5)
    for i in range(k + 1):
        res = report()
        if not res[0]:
            break
    ok, _ = show(f"2. report #{i + 1}, Observer slow to read", res)
    assert not ok and i == k, (i, k)
    print(cause())
    obs.kill()
    obs = Observer(ob, go["token"])
    wait_until(lambda: coupling("r1", seat)["unread"] == 0, 10, f"{seat} to catch up")
    ok, _ = show("   report, Observer caught up", report())
    assert ok

    wait_until(lambda: coupling("r1", seat)["unread"] == 0, 10, f"{seat} to read the last report")
    obs.kill()
    time.sleep(t_obs / 1000 + 0.3)
    ok, _ = show(f"3. report, Observer killed {t_obs} ms ago", report())
    assert not ok; print(cause())
    obs = Observer(ob, go["token"])
    wait_until(lambda: len([e for e in obs.events("heartbeat") if e["admitted"]]) > 0, 10, f"{seat}'s heartbeat")
    ok, _ = show("   report, Observer restarted", report())
    assert ok

    for _ in range(3):
        assert report()[0]
    obs.kill()
    r1.close()
    assert op(1, {"op": "end_round", "token": g["token"]}).get("ok")
    _, refused = grant_next("r1", RUN, "author", bundle)
    rejected = (refused.get("applied") or {}).get("Rejected") or json.dumps(refused)
    print(f"  {'GRANT' if refused.get('ok') else 'DENY '}  {'4. grant r1, Observer stopped before the seal':<44} "
          f"{json.dumps(rejected.split(') ', 1)[-1], ensure_ascii=False)[:110]}")
    assert not refused.get("ok"); print(cause())
    obs = Observer(ob, go["token"])
    wait_until(lambda: coupling("r1", seat)["unread"] == 0, 10, f"{seat} to read to the seal")
    rnd2, g2 = grant_next("r1", RUN, "author", bundle)
    assert g2.get("ok"), g2
    r2 = Mcp(1, g2["token"], domain="run")
    ok, _ = show(f"   report in round {rnd2}, round {rnd} read to its seal",
                 r2.call("report", {"record": {"smoke": "r2"}}))
    assert ok
    r2.close()
    # Leave nothing unread for the next run: end the round and let the Observer read it to the seal.
    op(1, {"op": "end_round", "token": g2["token"]})
    wait_until(lambda: coupling("r1", seat)["unread"] == 0, 10, f"{seat} to read round {rnd2} to its seal")
    beats = [e for e in obs.events("heartbeat") if e["admitted"]]
    obs.kill()
    print(f"observer {seat}: {len(beats)} heartbeats admitted by its last process")

if __name__ == "__main__":
    sys.exit(main())
