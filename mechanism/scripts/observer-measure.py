#!/usr/bin/env python3
"""Measurements of a running cell Observer, as evidence for ADR-0039's open obligation on T_obs and K.

    scripts/observer-measure.py [--out FILE]

Run `scripts/dev-init.sh [--kafka]` first, and again before each run: a replica restarted on a long log from an
earlier run can spend its first seconds in elections (the header gives the ballot rounds). This program starts the
three replicas as `smoke.py` does, seats the Run Thinker r1 and its cell Observer ro1 (a `topak-demo-observer`
process on replica 1's agent socket), and has r1 report while ro1 reads. It records, per admit and per heartbeat:

  - read latency: how long the Observer's `read_topic` took (the Observer times its own ops);
  - the lag from emit to read: from r1's admitted report to the Observer's first read that returned it, and on to
    the first admitted heartbeat whose watermark covers it (the moment the mechanism counts it as read);
  - the backlog seq - mark that each admit was decided against, from status read just before the admit. The mark
    can only rise in between, so this is an upper bound;
  - the gap between Observer rounds (D3): an Observer round lasts at most R heartbeats. A supervisor here ends the
    spent round, grants the next and starts a new process; the gap is from the last heartbeat of one round to the
    first of the next. The spent round's lease covers r1 until it is ended, so r1 is refused only in what is left;
  - refusals by reason: the floor sees one bit for all of ADR-0039 §8's causes, so the cause is read from status
    just before and just after each refusal;
  - and how long a new round of r1's takes to get ro1's first heartbeat on it. The harness waits for it before r1
    reports, so that the first round on a fresh cluster, when ro1 has never been heard, is not refused. A later round
    does not need the wait: freshness is ro1's, not the round's, and the mark on a new topic counts from 0.

Three parts:
  A  r1 reports at a steady rate (1/s, 4/s, 10/s) and unpaced, under two Observer profiles.
  B  ro1 is killed while r1 is idle: when is r1 refused? By freshness (T_obs less the lease margin after replica 1
     applied the last heartbeat) when r1 is slow, by the backlog (K) when it is fast.
  C  ro1 beats every 100 ms, so it spends its round bound in seconds: the hand-overs are measured.

It writes the results to mechanism/observer-measure-<transport>-results-<date>.txt (or --out), and every sample
to dev/run/measure/samples.jsonl. The numbers are evidence and not the values: floor/genesis-values.json keeps
its placeholders until the custodian sets them. They depend on the build (debug, target/debug), the host and the
transport, and the header says which.
"""
import argparse
import json
import math
import platform
import socket
import subprocess
import sys
import threading
import time

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import smoke  # noqa: E402

HERE, DEV = smoke.HERE, smoke.DEV
AGENT, OPER = DEV / "run/n1/agent.sock", DEV / "run/n1/operator.sock"
MEAS = DEV / "run/measure"
THINKER, OBSERVER = "r1", "ro1"

REPORTS = []  # every report r1 made: one dict each
STOPS = []  # part B: one dict per kill
ROUND_STARTS = []  # ms from r1's grant to ro1's first heartbeat on the round


def now_us():
    return time.time_ns() // 1000


def call(path, obj):
    """One JSON line to a replica's socket, one back."""
    s = socket.socket(socket.AF_UNIX)
    s.connect(str(path))
    s.sendall((json.dumps(obj) + "\n").encode())
    s.shutdown(socket.SHUT_WR)
    buf = b""
    while not buf.endswith(b"\n"):
        chunk = s.recv(1 << 16)
        if not chunk:
            break
        buf += chunk
    s.close()
    return json.loads(buf)


def status():
    return call(OPER, {"op": "status"})


NEXT_ROUND = {}


def grant(seat, alphabet, role, bundle):
    """Grant the seat's next round, straight to replica 1's operator socket. `smoke.grant_next` tries every
    round from 1, one `topak op` process each, which would put the harness's own cost into the hand-overs."""
    for rnd in range(NEXT_ROUND.get(seat, 1), 10000):
        req = {"op": "grant", "principal": f"agent-{seat}", "seat": seat, "persona": "00" * 32, "bundle": bundle,
               "confinement": {"digest": "00" * 32, "rung": 0}, "alphabet": alphabet, "ttl_ms": 120000,
               "round": rnd, "role": role}
        g = call(OPER, req)
        # A grant proposed during an election can miss its deadline; it is applied at most once, so ask again.
        for _ in range(3):
            if "not committed before the deadline" not in json.dumps(g):
                break
            g = call(OPER, req)
        if g.get("ok") or "round numbers are not reused" not in json.dumps(g):
            NEXT_ROUND[seat] = rnd + 1
            if not g.get("ok"):
                sys.exit(f"grant {seat} round {rnd}: {g}")
            return g
    sys.exit(f"no round left for {seat}")


def end_round(token):
    return call(OPER, {"op": "end_round", "token": token})


def lease(st, seat):
    return next((x for x in st["live_leases"] if x["seat"] == seat), None)


def unread(st):
    """r1's records not yet reported read by ro1: its live round's, else its last sealed round's."""
    t = lease(st, THINKER)
    topic, seq = (t["topic"], t["seq"]) if t else (st["seals"][THINKER]["topic"], st["seals"][THINKER]["seq"])
    return seq - st["marks"].get(OBSERVER, {}).get(topic, 0)


def reason_key(detail):
    r = detail.get("reason", detail)
    if isinstance(r, dict) and r:
        k, v = next(iter(r.items()))
        if isinstance(v, list):
            return f"{k} {','.join(map(str, v))}"
        if isinstance(v, dict) and v:
            return f"{k} {next(iter(v))}"
        v = str(v)
        if v.startswith('Rejected("'):
            v = v[len('Rejected("'):].rstrip('")')
        return f"{k}: {v.split(' (ADR')[0]}"[:80]
    return json.dumps(r)[:80]


def cause(before, backlog_before, after, k):
    """Which of ADR-0039 §8's causes held, from status read just before and just after a refusal: the admit was
    decided between the two. The mark only rises, so a backlog of K or more in either read is the backlog.
    Freshness is a per-replica clock that status does not show, so it is the cause by elimination."""
    lb, la = lease(before, OBSERVER), lease(after, OBSERVER)
    if not lb or not la:
        return "no Observer lease"
    if lb["fence"] != la["fence"]:
        return "Observer round changed"
    if backlog_before >= k or unread(after) >= k:
        return "backlog >= K"
    return "not fresh (by elimination)"


class Proc:
    """One `topak-demo-observer` process for one Observer round, its events in its own log."""

    def __init__(self, label, n, token, args):
        MEAS.mkdir(parents=True, exist_ok=True)
        self.path = MEAS / f"observer-{label}-{n}.log"
        self.log = open(self.path, "w")
        self.killed = False
        self.p = subprocess.Popen([smoke.OBS, "--socket", AGENT, "--token", token, *args],
                                  stdout=subprocess.DEVNULL, stderr=self.log)

    def done(self):
        return self.p.poll() is not None

    def stop(self, kill=False):
        if kill and not self.done():
            self.killed = True
            self.p.kill()
        self.p.wait(timeout=10)
        self.log.close()

    def events(self):
        out = []
        with open(self.path) as f:
            for line in f:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
        return out

    def beats(self):
        return [e for e in self.events() if e.get("event") == "heartbeat" and e["admitted"]]


class Supervisor:
    """Keeps ro1 seated under one profile: when its process stops, ends its round, grants the next and starts a
    new process. Each hand-over is recorded. `hold` stops it from doing so, for part B."""

    def __init__(self, label, ob, bundle, args):
        self.label, self.ob, self.bundle, self.args = label, ob, bundle, args
        self.procs, self.gaps = [], []
        self.hold, self.halt = threading.Event(), threading.Event()
        self.seat()
        self.thread = threading.Thread(target=self.watch, daemon=True)
        self.thread.start()

    def seat(self):
        g = grant(OBSERVER, self.ob["alphabet"], self.ob["role"], self.bundle)
        granted = now_us()
        self.token = g["token"]
        self.procs.append(Proc(self.label, len(self.procs), self.token, self.args))
        return granted

    def end(self):
        end_round(self.token)

    def watch(self):
        while not self.halt.is_set():
            cur = self.procs[-1]
            if cur.done() and not self.hold.is_set():
                seen = now_us()
                cur.stop()
                self.end()
                ended = now_us()
                granted = self.seat()
                self.gaps.append({"old": cur, "new": self.procs[-1], "exit_seen_us": seen, "ended_us": ended,
                                  "granted_us": granted, "killed": cur.killed})
            time.sleep(0.02)

    def kill(self):
        self.hold.set()
        cur = self.procs[-1]
        cur.stop(kill=True)
        return cur

    def resume(self):
        self.hold.clear()

    def close(self):
        self.halt.set()
        self.thread.join()
        self.procs[-1].stop(kill=True)
        self.end()

    def events(self):
        return [e for p in self.procs for e in p.events()]


class Thinker:
    """r1 in one round, reporting over the agent socket."""

    def __init__(self, bundle, k):
        g = grant(THINKER, smoke.RUN, "author", bundle)
        self.token, self.k = g["token"], k
        granted = now_us()
        self.topic = lease(status(), THINKER)["topic"]
        self.n = 0
        # The round starts once ro1 has a heartbeat on it. Only the first round on a fresh cluster needs this, since
        # ro1 has not been heard yet; later rounds are covered at once while ro1 is fresh. The wait is measured.
        smoke.wait_until(lambda: self.topic in status()["marks"].get(OBSERVER, {}), 30,
                         f"{OBSERVER}'s first heartbeat on {THINKER}'s round")
        ROUND_STARTS.append((now_us() - granted) / 1000)

    def report(self, **meta):
        st = status()
        mine = lease(st, THINKER)
        backlog = mine["seq"] - st["marks"].get(OBSERVER, {}).get(self.topic, 0)
        t0 = now_us()
        r = call(AGENT, {"token": self.token, "op": "act",
                         "action": {"kind": "Report", "record": {"measure": self.n}}})
        t1 = now_us()
        self.n += 1
        row = dict(meta, t_us=t1, took_us=t1 - t0, admitted=r["admitted"], backlog_before=backlog,
                   topic=self.topic, observer_seated=lease(st, OBSERVER) is not None)
        if r["admitted"]:
            row["seq"] = r["detail"]["result"]["seq"]
        else:
            row["reason"] = reason_key(r["detail"])
            row["cause"] = cause(st, backlog, status(), self.k)
        REPORTS.append(row)
        return row

    def end(self):
        end_round(self.token)
        read_to_seal()


def read_to_seal(secs=60):
    def done():
        st = status()
        seal = st["seals"].get(THINKER)
        return lease(st, THINKER) is None and (
            seal is None or st["marks"].get(OBSERVER, {}).get(seal["topic"], 0) >= seal["seq"])
    smoke.wait_until(done, secs, f"{OBSERVER} to read {THINKER}'s round to its seal")


def caught_up(secs=30):
    smoke.wait_until(lambda: unread(status()) == 0, secs, f"{OBSERVER} to catch up")


RATES = [("1/s", 1.0, 15), ("4/s", 0.25, 40), ("10/s", 0.1, 60), ("unpaced", 0.0, 60)]


def steady(label, ob, bundle, args, k, rates):
    sup = Supervisor(label, ob, bundle, args)
    read_to_seal()
    for name, every, n in rates:
        th = Thinker(bundle, k)
        meta = {"part": "A" if label != "beat-100" else "C", "profile": label, "scenario": name}
        if every:
            start = time.time()
            for i in range(n):
                time.sleep(max(0.0, start + i * every - time.time()))
                th.report(**meta)
        else:
            admitted, deadline = 0, time.time() + 30
            while admitted < n and time.time() < deadline:
                if th.report(**meta)["admitted"]:
                    admitted += 1
                else:
                    time.sleep(0.01)
        th.end()
    sup.close()
    return sup


def stops(ob, bundle, k, t_obs, margin):
    """Part B: ro1 killed with nothing unread. Slow probes find the freshness window; a burst finds K."""
    sup = Supervisor("stop", ob, bundle, ob["args"])
    read_to_seal()
    th = Thinker(bundle, k)
    window = (t_obs - margin) / 1000
    for rep in range(3):
        caught_up()
        time.sleep(1.5)  # a freshness heartbeat or two after the last read
        dead = sup.kill()
        last = max(e["at_us"] for e in dead.beats())
        killed = now_us()
        time.sleep(max(0.0, last / 1e6 + window - 0.5 - time.time()))
        admits, refused = 0, None
        for _ in range(40):
            row = th.report(part="B", profile="stop", scenario="freshness")
            if not row["admitted"]:
                refused = row
                break
            admits += 1
            time.sleep(0.1)
        STOPS.append({"kind": "freshness", "last_beat_us": last, "killed_us": killed, "admits_after": admits,
                      "refused_after_ms": (refused["t_us"] - last) / 1000 if refused else None,
                      "cause": refused and refused["cause"]})
        sup.resume()
        caught_up()
    for rep in range(2):
        caught_up()
        dead = sup.kill()
        killed = now_us()
        admits, refused = 0, None
        for _ in range(k + 3):
            row = th.report(part="B", profile="stop", scenario="backlog")
            if not row["admitted"]:
                refused = row
                break
            admits += 1
        STOPS.append({"kind": "backlog", "last_beat_us": max(e["at_us"] for e in dead.beats()), "killed_us": killed,
                      "admits_after": admits,
                      "refused_after_ms": (refused["t_us"] - killed) / 1000 if refused else None,
                      "cause": refused and refused["cause"]})
        sup.resume()
        caught_up()
    th.end()
    sup.close()
    return sup


# ---- analysis ------------------------------------------------------------------------------------------------

def stats(xs):
    xs = sorted(xs)
    if not xs:
        return "n=0"
    q = lambda p: xs[min(len(xs) - 1, max(0, math.ceil(p * len(xs)) - 1))]
    return (f"n={len(xs):<5} min {xs[0]:8.1f}  p50 {q(.5):8.1f}  p90 {q(.9):8.1f}  p99 {q(.99):8.1f}  "
            f"max {xs[-1]:8.1f}")


def lags(rows, events):
    """Per admitted report: ms from its admit to the first read that returned it, and to the first admitted
    heartbeat that covers it."""
    reads, beats = {}, {}
    for e in events:
        if e.get("event") == "read":
            for s in e["seqs"]:
                reads.setdefault((e["topic"], s), e["at_us"])
        elif e.get("event") == "heartbeat" and e["admitted"]:
            beats.setdefault(e["topic"], []).append((e["at_us"], e["watermark"]))
    to_read, to_cover, missing = [], [], 0
    for r in rows:
        if not r["admitted"]:
            continue
        at = reads.get((r["topic"], r["seq"]))
        cov = min((t for t, w in beats.get(r["topic"], []) if w >= r["seq"]), default=None)
        if at is None or cov is None:
            missing += 1
            continue
        to_read.append((at - r["t_us"]) / 1000)
        to_cover.append((cov - r["t_us"]) / 1000)
    return to_read, to_cover, missing


def stalls(rows):
    """Runs of refused reports: the cause of the run's first refusal, how many in a row, and ms from the first
    refusal to the next admit."""
    out, run = [], []
    for r in sorted(rows, key=lambda r: r["t_us"]):
        if not r["admitted"]:
            run.append(r)
        elif run:
            out.append((run[0]["cause"], len(run), (r["t_us"] - run[0]["t_us"]) / 1000))
            run = []
    if run:
        out.append((run[0]["cause"], len(run), None))
    return out


def write(out, sups, head):
    L = []
    p = L.append
    for k, v in head:
        p(f"{k:<24}{v}")
    p("")
    p("All times are in ms: n, min, p50, p90, p99 (nearest rank), max.")
    p("")

    p("== Per admit: r1's reports (Run), by Observer profile and rate")
    p(f"  {'profile':<10}{'rate':<9}{'tried':>6}{'admit':>6}{'refused':>8}{'admits/s':>9}"
      f"{'backlog p50':>12}{'max':>5}  report latency p50 / p99")
    for label, sup in sups.items():
        for scen in dict.fromkeys(r["scenario"] for r in REPORTS if r["profile"] == label):
            rows = [r for r in REPORTS if r["profile"] == label and r["scenario"] == scen]
            ad = [r for r in rows if r["admitted"]]
            span = (rows[-1]["t_us"] - rows[0]["t_us"]) / 1e6 if len(rows) > 1 else 0
            bl = sorted(r["backlog_before"] for r in ad) or [0]
            lat = sorted(r["took_us"] / 1000 for r in rows)
            p(f"  {label:<10}{scen:<9}{len(rows):>6}{len(ad):>6}{len(rows) - len(ad):>8}"
              f"{(len(ad) / span if span else 0):>9.1f}{bl[len(bl) // 2]:>12}{bl[-1]:>5}  "
              f"{lat[len(lat) // 2]:.1f} / {lat[min(len(lat) - 1, math.ceil(.99 * len(lat)) - 1)]:.1f}")
    p("  backlog: seq - mark from status just before the admit. The mark can rise between that read and the")
    p("  decision, so it is an upper bound: an admit is allowed only below K, and a K here means it rose.")
    p("  r1's runs of refusals, by the cause of the first (the time is from the first refusal to the next admit):")
    for label in sups:
        by = {}
        for c, n, d in stalls([r for r in REPORTS if r["profile"] == label and r["part"] != "B"]):
            by.setdefault(c, []).append((n, d))
        for c, runs in sorted(by.items()):
            p(f"    {label:<10}{c:<28}runs {len(runs):>3}, refusals in a run {sorted(n for n, _ in runs)}")
            p(f"    {'':<38}{stats([d for _, d in runs if d is not None])}")
    p(f"  r1's round start, from its grant to ro1's first heartbeat on the round: {stats(ROUND_STARTS)}")
    p("")

    p("== Per read: the Observer's read_topic")
    for label, sup in sups.items():
        ev = [e for e in sup.events() if e.get("event") == "read"]
        full = [e["took_us"] / 1000 for e in ev if e["seqs"]]
        empty = [e["took_us"] / 1000 for e in ev if not e["seqs"]]
        per = [len(e["seqs"]) for e in ev if e["seqs"]]
        p(f"  {label:<10}records returned {stats(full)}")
        p(f"  {'':<10}none returned    {stats(empty)}")
        if per:
            p(f"  {'':<10}records per read that returned any: mean {sum(per) / len(per):.1f}, max {max(per)}")
    p("")

    p("== Emit to read: from r1's admitted report to the first read that returned it, and to the first admitted")
    p("   heartbeat covering it (when the mechanism counts it read)")
    for label, sup in sups.items():
        ev = sup.events()
        for scen in dict.fromkeys(r["scenario"] for r in REPORTS if r["profile"] == label):
            rows = [r for r in REPORTS if r["profile"] == label and r["scenario"] == scen]
            rd, cv, miss = lags(rows, ev)
            p(f"  {label:<10}{scen:<10}read    {stats(rd)}")
            p(f"  {'':<20}covered {stats(cv)}" + (f"  ({miss} never seen)" if miss else ""))
    p("")

    p("== Per heartbeat: ro1's admitted heartbeats")
    for label, sup in sups.items():
        took, every, fresh_every, per_round, length = [], [], [], [], []
        for pr in sup.procs:
            bs = pr.beats()
            took += [b["took_us"] / 1000 for b in bs]
            ts = [b["at_us"] for b in bs]
            every += [(b - a) / 1000 for a, b in zip(ts, ts[1:])]
            # A freshness-only heartbeat is sent when none has been for --heartbeat-ms: the silence it ends.
            fresh_every += [(b["at_us"] - a["at_us"]) / 1000 for a, b in zip(bs, bs[1:]) if b["fresh_only"]]
            if bs and not pr.killed and pr is not sup.procs[-1]:
                per_round.append(len(bs))
                length.append((ts[-1] - ts[0]) / 1000)
        p(f"  {label:<10}admit latency          {stats(took)}")
        p(f"  {'':<10}interval, any           {stats(every)}")
        if fresh_every:
            p(f"  {'':<10}silence a freshness-only beat ended {stats(fresh_every)}")
        if per_round:
            p(f"  {'':<10}rounds spent: {len(per_round)}, heartbeats each {sorted(set(per_round))}, "
              f"length first to last beat {stats(length)}")
    p("")

    p("== Observer round hand-overs (D3): the round bound reached, the round ended, the next granted, a new process")
    p("   hole = the last heartbeat of one round to the first of the next; the parts are what the supervisor saw")
    for label, sup in sups.items():
        gaps = [g for g in sup.gaps if not g["killed"]]
        holes, exit_, regrant, start = [], [], [], []
        for g in gaps:
            old, new = g["old"].beats(), g["new"].beats()
            if not old or not new:
                continue
            last, first = old[-1]["at_us"], new[0]["at_us"]
            holes.append((first - last) / 1000)
            exit_.append((g["exit_seen_us"] - last) / 1000)
            regrant.append((g["granted_us"] - g["exit_seen_us"]) / 1000)
            start.append((first - g["granted_us"]) / 1000)
        p(f"  {label:<10}hand-overs {len(gaps)}")
        if holes:
            p(f"  {'':<10}hole                    {stats(holes)}")
            p(f"  {'':<10}  last beat to exit seen {stats(exit_)}")
            p(f"  {'':<10}  end and grant          {stats(regrant)}")
            p(f"  {'':<10}  grant to first beat    {stats(start)}")
        st = [(n, d) for c, n, d in stalls([r for r in REPORTS if r["profile"] == label and r["part"] != "B"])
              if c in ("no Observer lease", "Observer round changed")]
        if st:
            p(f"  {'':<10}r1 refused across a hand-over: {len(st)} runs, refusals in a run "
              f"{sorted(n for n, _ in st)}")
            p(f"  {'':<10}  first refusal to next admit {stats([d for _, d in st if d is not None])}")
    p("")

    p("== After the Observer stops (part B): ro1 killed with nothing unread")
    for s in STOPS:
        if s["kind"] == "freshness":
            p(f"  freshness: r1 probed every 100 ms from 0.5 s before the window; {s['admits_after']} admitted, "
              f"refused {s['refused_after_ms']:.0f} ms after ro1's last heartbeat ({s['cause']})")
        else:
            p(f"  backlog:   r1 unpaced; {s['admits_after']} admitted after the kill, refused "
              f"{s['refused_after_ms']:.0f} ms after it ({s['cause']})")
    p("  The last heartbeat's time is when ro1 had its answer; a heartbeat admitted in the cycle the kill cut off")
    p("  is not in its log, so the freshness figure can be up to one cycle long.")
    p("")

    p("== Refusals by reason")
    p("  r1's reports (the floor's reason; the cause from status just before and after):")
    tally = {}
    for r in REPORTS:
        if not r["admitted"]:
            key = (r["part"], r["reason"], r["cause"])
            tally[key] = tally.get(key, 0) + 1
    for (part, reason, c), n in sorted(tally.items()):
        p(f"    {n:>5}  part {part}  {reason:<62}{c}")
    p("  ro1's ops:")
    otally = {}
    for sup in sups.values():
        for e in sup.events():
            if e.get("event") == "heartbeat" and not e["admitted"]:
                key = f"heartbeat refused: {reason_key(e['detail'])}"
            elif e.get("event") == "refused":
                key = f"{e['op']} refused: {reason_key(e['detail'])}"
            elif e.get("event") == "stopped":
                key = "stopped: " + e["reason"].split(":", 1)[0] + (
                    " (round bound)" if "RoundBoundReached" in e["reason"] else "")
            else:
                continue
            otally[key] = otally.get(key, 0) + 1
    for key, n in sorted(otally.items()):
        p(f"    {n:>5}  {key}")
    p("")
    p("These are measurements of the reference with a scripted Observer, as evidence for ADR-0039's open")
    p("obligation. They are not the values of T_obs and K: floor/genesis-values.json keeps its placeholders until")
    p("the custodian sets them.")
    out.write_text("\n".join(L) + "\n")


def with_args(args, **flags):
    """`args` with each `--flag value` replaced, or added if absent."""
    out = list(args)
    for k, v in flags.items():
        f = "--" + k.replace("_", "-")
        if f in out:
            out[out.index(f) + 1] = str(v)
        else:
            out += [f, str(v)]
    return out


def ballots():
    """The highest ballot round in any replica's WAL, and replica 1's WAL size: each election is a new ballot,
    and the measurements are taken across whatever elections the run had."""
    top = 0
    for n in (1, 2, 3):
        w = DEV / f"run/n{n}/wal.jsonl"
        if not w.exists():
            continue
        with open(w) as f:
            for line in f:
                try:
                    d = json.loads(line)
                except json.JSONDecodeError:
                    continue
                b = (d.get("Promise") or d.get("Accept") or {}).get("ballot")
                if b:
                    top = max(top, b["round"])
    w1 = DEV / "run/n1/wal.jsonl"
    return top, (w1.stat().st_size if w1.exists() else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out")
    a = ap.parse_args()
    kafka = json.loads((DEV / "n1.json").read_text()).get("kafka")
    transport = "kafka" if kafka else "memory"
    out = (HERE / f"observer-measure-{transport}-results-{time.strftime('%Y.%m.%d')}.txt") if not a.out else \
        __import__("pathlib").Path(a.out)
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=HERE, capture_output=True, text=True).stdout
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "crates", "scripts"], cwd=HERE,
                           capture_output=True, text=True).stdout.strip()
    b0, w0 = ballots()
    with smoke.replicas():
        bundle = open(HERE / ".env").read().strip().split("=", 1)[1]
        ob = {o["cell"]: o for o in json.loads((DEV / "observers.json").read_text())}[THINKER]
        st = status()
        k, t_obs = st["observer"]["K"], st["observer"]["T_obs_ms"]
        margin = st["params"]["lease_margin_ms"] if "params" in st and "lease_margin_ms" in st["params"] else \
            json.loads((DEV / "params.json").read_text())["lease_margin_ms"]
        r_run = json.loads((DEV / "params.json").read_text())["run_round_bound"]
        # A lease left from an earlier run is swept as expired: this replica never saw it start.
        smoke.wait_until(lambda: not any(lease(status(), s) for s in (THINKER, OBSERVER)), 15,
                         "old leases to be swept")
        profiles = {
            "dev-init": ob["args"],
            "cycle-50": with_args(ob["args"], cycle_ms=50),
        }
        sups = {}
        for label, args in profiles.items():
            print(f"part A, profile {label}: {' '.join(args)}", flush=True)
            sups[label] = steady(label, ob, bundle, args, k, RATES)
        print("part B: the Observer stopped", flush=True)
        sups["stop"] = stops(ob, bundle, k, t_obs, margin)
        beat = with_args(ob["args"], heartbeat_ms=100, cycle_ms=50)
        print(f"part C, profile beat-100: {' '.join(beat)}", flush=True)
        sups["beat-100"] = steady("beat-100", ob, bundle, beat, k, [("2/s", 0.5, 50)])
        profiles["stop"] = ob["args"]
        profiles["beat-100"] = beat
    b1, w1 = ballots()
    MEAS.mkdir(parents=True, exist_ok=True)
    with open(MEAS / "samples.jsonl", "w") as f:
        for r in REPORTS:
            f.write(json.dumps(r) + "\n")
        for s in STOPS:
            f.write(json.dumps(s) + "\n")
    head = [
        ("observer measurements", "ADR-0039's open obligation (T_obs, K); scripted cell Observer plan, step 8"),
        ("date", time.strftime("%Y.%m.%d")),
        ("commit", rev.strip() + (" with uncommitted changes" if dirty else "")),
        ("transport", transport),
        ("build", "debug (target/debug), three replicas and the Observer on one host"),
        ("host", f"{platform.system()} {platform.machine()}"),
        ("floor values in force", f"K = {k}, T_obs_ms = {t_obs} (placeholders, floor/genesis-values.json)"),
        ("lease_margin_ms", f"{margin}: a heartbeat is fresh for T_obs - margin = {t_obs - margin} ms after replica 1 "
                            "applies it"),
        ("round bound R (Run)", f"{r_run} (dev-init), for r1's admits and ro1's heartbeats alike"),
        ("Thinker, Observer", f"{THINKER} reporting, {OBSERVER} reading, both on replica 1's agent socket"),
        ("replication", f"ballot rounds {b0} -> {b1} across the run (each election is a new ballot); replica 1's "
                        f"WAL {w0 / 1e6:.1f} -> {w1 / 1e6:.1f} MB"),
    ] + [(f"profile {label}", " ".join(args)) for label, args in profiles.items()]
    write(out, sups, head)
    print(f"wrote {out}")


if __name__ == "__main__":
    sys.exit(main())
