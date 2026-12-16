#!/usr/bin/env python3
"""Runs conform.py over six broken copies of the fold. AN ILLUSTRATION.
2026.12.14 · derived/topak-norm-fold-2026.12.14/

Why this file exists: a comparison that never fails shows nothing. Each copy here breaks one sentence of ADR-0086,
and conform.py is expected to print NOT THE SAME for each. The first version of conform.py compared states only,
and passed `firstkept` and `selfattest`: both reach the module's states by steps the module does not take. That
is why it compares steps. Six copies measure the comparison against these six and no others.

Run: python3 broken.py --jar <tla2tools.jar> [--java <java>]      (one copy at a time; needs Docker and Java)
     python3 broken.py --one <copy> --jar ...                      (conform.py's own output for that copy)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fold       # noqa: E402

F = fold.SeatFold


def firstkept():
    """ADR-0086 §2 at R1: a further record under an entry's norm label, labeller and grant is dropped."""
    orig = F.recorded

    def recorded(self, record, norm, by, cls, confidence=None):
        self._seated()
        if self._row(norm) is not None and self._find(norm, by, self.grant) is not None:
            self.index += 1
            return self._find(norm, by, self.grant)
        return orig(self, record, norm, by, cls, confidence)
    F.recorded = recorded


def dropatgrant():
    """The horizon is applied only at a grant."""
    def admitted(self, action):
        self._seated()
        self.index += 1
        for f in self.flags:
            if f["state"] == "open" and self._row(f["norm"]).get("remedy") == action:
                f["state"] = "closed"
    F.admitted = admitted


def closeany():
    """Any effect closes every open flag."""
    def admitted(self, action):
        self._seated()
        self.index += 1
        for f in self.flags:
            if f["state"] == "open" and action in ("Actuate", "Report"):
                f["state"] = "closed"
        self._drop()
    F.admitted = admitted


def selfattest():
    """The bound seat's own report is recorded as evidence."""
    def evidenced(self, kind, by):
        self._seated()
        self.index += 1
        self.evidence[kind] = self.grant
        return True
    F.evidenced = evidenced


def dispenseany():
    """A Regrant may dispense a standing flag of any row."""
    def regranted(self, dispense=(), round=None):
        self._seated()
        named = []
        for ref in dispense:
            f = self._find(ref["norm"], ref["by"], ref["grant"])
            if f is None or not self._stands(f):
                raise fold.Refused("a dispensation names no standing flag of the seat")
            named.append(f)
        self.index += 1
        for f in named:
            f["state"] = "dispensed"
        self.grant += 1
        self._drop()
    F.regranted = regranted


def dropall():
    """Every entry older than the horizon is dropped, standing or not."""
    def _drop(self):
        self.flags = [f for f in self.flags if self.grant - f["grant"] <= self.horizon]
    F._drop = _drop


COPIES = [firstkept, dropatgrant, closeany, selfattest, dispenseany, dropall]


def main():
    args = sys.argv[1:]
    if args[:1] == ["--one"]:
        dict((c.__name__, c) for c in COPIES)[args[1]]()
        import conform
        sys.argv = ["conform.py"] + args[2:]
        return conform.main()
    caught = 0
    for c in COPIES:
        p = subprocess.run([sys.executable, os.path.abspath(__file__), "--one", c.__name__] + args,
                           capture_output=True, text=True)
        lines = p.stdout.strip().splitlines()
        counts = " · ".join(ln for ln in lines if ln.startswith(("states in", "steps in")))
        verdict = lines[-1] if lines else "no output: " + p.stderr.strip()[-200:]
        caught += verdict == "→ NOT THE SAME"
        print("%-12s %s\n%-12s %s\n%-12s %s" % (c.__name__, c.__doc__, "", counts, "", verdict))
    print("%d of %d broken copies are not the same as the module" % (caught, len(COPIES)))
    return 0 if caught == len(COPIES) else 1


if __name__ == "__main__":
    sys.exit(main())
