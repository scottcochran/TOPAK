#!/usr/bin/env python3
"""Eight broken copies of norms.rego, each with one rule changed, and the tests each fails. AN ILLUSTRATION.
2026.12.15 · derived/topak-corroborated-standing-annex-2026.12.15/

Why this file exists: a test that passes says little unless a wrong rule fails it. Each copy below changes one
rule of the corroboration in norms.rego. This writes the copy to a temporary directory, runs the 32 tests of
this directory and the 45 of derived/topak-norm-records-illustration-2026.12.14/ against it, and prints which
fail. A copy that fails nothing is a rule no test holds.

Usage: broken.py <path to the opa binary tools/OPA-PIN names>
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join(os.path.dirname(HERE), "topak-norm-records-illustration-2026.12.14", "norms_test.rego")

# name, what it is, [(old text, new text), ...]. Each old text occurs once in norms.rego.
COPIES = [
    ("M_LONESTANDS", "A lone finding is held at its row's grade. ADR-0085 as drafted, at R2.",
     [("soft(f) if lone(f)\n", "")]),
    ("M_SAMEVOICE", "Corroboration counts flags and not labellers, so a watcher that repeats backs itself.",
     [("voices(f) := {g.by |\n\tsome g in raised\n\tg.norm == f.norm\n\tg.about == f.about\n\tfirm(g)\n}\n",
       "voices(f) := [g.by |\n\tsome g in raised\n\tg.norm == f.norm\n\tg.about == f.about\n\tfirm(g)\n]\n")]),
    ("M_ANYROUND", "Two voices under one norm label corroborate, whatever rounds they are about.",
     [("\tg.about == f.about\n\tfirm(g)\n", "\tfirm(g)\n")]),
    ("M_NOTEVOICE", "A note is a voice.",
     [('firm(f) if f.record == "fact"\n', 'firm(f) if f.record == "fact"\n\nfirm(f) if f.record == "note"\n')]),
    ("M_SOFTVOICE", "A finding under its threshold is a voice.",
     [('\tf.record == "finding"\n\tnot under_threshold(f)\n}', '\tf.record == "finding"\n}')]),
    ("M_FLAGCOUNT", "Under a row that asks, escalation counts flags, as under any other row. The records' rule.",
     [("]) if not table[norm].corroborate\n", "])\n"),
      ("\tbacked(f)\n}) if table[norm].corroborate\n", "\tbacked(f)\n}) if false\n")]),
    ("M_STANDINGVOICE", "Only a flag that still stands corroborates, so a pair comes apart as one lapses.",
     [("voices(f) := {g.by |\n\tsome g in raised\n", "voices(f) := {g.by |\n\tsome g in standing\n")]),
    ("M_FAILOPEN", "A flag with no round is lone.",
     [('\trow(f).corroborate\n\tf.about\n', '\trow(f).corroborate\n')]),
]


def run(opa, src):
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("norms_load.rego", "data.json", "corroborate_test.rego"):
            shutil.copy(os.path.join(HERE, name), tmp)
        shutil.copy(FROZEN, tmp)
        with open(os.path.join(tmp, "norms.rego"), "w") as f:
            f.write(src)
        done = subprocess.run([opa, "test", tmp, "--timeout", "600s"], capture_output=True, text=True)
        out = done.stdout
        if "PASS:" not in out and "FAIL:" not in out:
            raise SystemExit("the tests did not run:\n%s%s" % (out, done.stderr))
    failed = sorted(line.split(":")[0].split(".")[-1] for line in out.splitlines()
                    if line.rstrip().endswith(")") and (": FAIL (" in line or ": ERROR (" in line))
    summary = "  ".join(line.strip() for line in out.splitlines() if line.startswith(("PASS:", "FAIL:", "ERROR:")))
    return summary, failed


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    opa = sys.argv[1]
    base = open(os.path.join(HERE, "norms.rego")).read()
    summary, failed = run(opa, base)
    print("norms.rego as it stands\n  %s" % summary)
    if failed:
        raise SystemExit("the module as it stands fails: %s" % failed)
    unheld = []
    for name, what, edits in COPIES:
        src = base
        for old, new in edits:
            if src.count(old) != 1:
                raise SystemExit("%s: %r occurs %d times in norms.rego" % (name, old, src.count(old)))
            src = src.replace(old, new)
        summary, failed = run(opa, src)
        print("\n%s  %s\n  %s" % (name, what, summary))
        for t in failed:
            print("    %s" % t)
        if not failed:
            unheld.append(name)
    print("\n%s" % ("No copy passes." if not unheld else "THESE COPIES PASS: %s" % ", ".join(unheld)))
    sys.exit(1 if unheld else 0)


if __name__ == "__main__":
    main()
