#!/usr/bin/env python3
"""Asks the policy of the illustration, served by the OPA image the tree pins. AN ILLUSTRATION.
2026.12.14 · derived/topak-norm-fold-2026.12.14/

Why this file exists: the fold decides nothing, so a test of it needs the rules' answer on what it lifts. This
starts `opa run --server` in the pinned image over norms.rego, ask.rego and one data file, on a local port, and
stops it when the block ends. It needs Docker.
"""
import contextlib
import http.client
import json
import os
import subprocess
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
POLICY = os.path.join(ROOT, "derived", "topak-norm-records-illustration-2026.12.14")


def image():
    for line in open(os.path.join(ROOT, "tools", "OPA-PIN")):
        if line.startswith("image "):
            return line.split()[1]
    raise SystemExit("tools/OPA-PIN names no image")


class Policy:
    def __init__(self, port):
        self.port, self.asked = port, 0
        self.conn = http.client.HTTPConnection("127.0.0.1", port, timeout=30)

    def _post(self, path, doc):
        body = json.dumps(doc)
        for attempt in (0, 1):
            try:
                self.conn.request("POST", path, body, {"Content-Type": "application/json"})
                return json.loads(self.conn.getresponse().read())
            except (http.client.HTTPException, OSError):
                if attempt:
                    raise
                self.conn.close()
                self.conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)

    def refused(self, inp):
        """The set of the three actions the rules refuse on this input. input.action is replaced for each."""
        self.asked += 1
        return frozenset(self._post("/v1/data/fold/ask/refused", {"input": inp}).get("result", []))

    def norms(self, inp):
        """Every rule of norms.rego on this input, for a test that reads a level or the exposure set."""
        self.asked += 1
        return self._post("/v1/data/illustration/norms", {"input": inp}).get("result", {})


@contextlib.contextmanager
def serving(data_path, port=18181):
    name = "topak-norm-fold-%d" % os.getpid()
    cmd = ["docker", "run", "-d", "--rm", "--name", name, "-p", "127.0.0.1:%d:8181" % port,
           "-v", "%s:/p/norms.rego:ro" % os.path.join(POLICY, "norms.rego"),
           "-v", "%s:/p/ask.rego:ro" % os.path.join(HERE, "ask.rego"),
           "-v", "%s:/p/data.json:ro" % os.path.abspath(data_path),
           image(), "run", "--server", "--addr", "0.0.0.0:8181", "--log-level", "error",
           "/p/norms.rego", "/p/ask.rego", "/p/data.json"]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    try:
        for _ in range(100):
            try:
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
                c.request("GET", "/health")
                if c.getresponse().status == 200:
                    break
            except OSError:
                pass
            time.sleep(0.2)
        else:
            raise SystemExit("the OPA server did not come up")
        yield Policy(port)
    finally:
        subprocess.run(["docker", "stop", "-t", "1", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
