#!/usr/bin/env python3
"""Each mutation hypothesis of a proof module's lemmas is needed: drop it, and the prover must fail.

  usage: proof-drop.py <Module>_proof [...] > proof-drop-results-<date>.txt      (from spec/)

For every LEMMA of each named proof module whose ASSUME holds hypotheses of the form `Mut # "M_X"`, and for each such
hypothesis in turn, this writes a scratch copy of the module with that one hypothesis removed and runs the prover on
the lemma's own lines only (tlapm --toolbox <first> <last>), so that what is tried is the lemma and not the theorems
that cite it. A drop is "needed" when the prover then fails an obligation of the lemma, and "NOT NEEDED" when every
obligation is still proved, which means the hypothesis is not used and the theorem above it says less than it could.
The module, the module it extends and the prover are named by digest. Nothing under spec/ is written: the scratch
copies are in a temporary directory. Exits 1 if any hypothesis is not needed or a run gives no verdict.

What it does not show: that a theorem's hypothesis is needed where the lemma it cites has none (a state lemma lifted
by PTL), and anything about a hypothesis that is not a mutation.
"""
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
TLAPM = HERE.parent / "tools" / "tlapm"
HYP = re.compile(r'Mut # "(M_[A-Z0-9_]+)"')


def d16(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()[:16]


def lemmas(text):
    """(name, first line, last line, start offset, offset of PROVE) for each LEMMA with a mutation hypothesis."""
    out = []
    starts = [m for m in re.finditer(r"^(?:LEMMA|THEOREM) (\w+) ==", text, re.M)]
    for i, m in enumerate(starts):
        if not m.group(0).startswith("LEMMA"):
            continue
        end = starts[i + 1].start() if i + 1 < len(starts) else len(text)
        body = text[m.start():end]
        prove = body.find("PROVE")
        if prove < 0 or not HYP.search(body[:prove]):
            continue
        body = re.sub(r"\n-{20,}\n.*\Z", "\n", body, flags=re.S)     # stop at a rule line and what follows it
        first = text.count("\n", 0, m.start()) + 1
        last = first + body.rstrip("\n").count("\n")
        out.append((m.group(1), first, last, m.start(), m.start() + prove))
    return out


def main(argv):
    if not argv:
        sys.exit(__doc__)
    cfg = subprocess.run([str(TLAPM), "--config"], capture_output=True, text=True).stdout
    exe = re.search(r'^tlapm_executable == "(.*)"$', cfg, re.M)
    ver = subprocess.run([str(TLAPM), "--version"], capture_output=True, text=True).stdout.strip()
    print("TOPAK — each mutation hypothesis of a lemma is needed: with it dropped, the prover fails the lemma")
    print(f"Prover: tlapm {ver} (binary sha256 {d16(exe.group(1)) if exe else '?'}) · driver: proof-drop.py "
          f"(sha256 {d16(__file__)}) · each run: tlapm --toolbox <first> <last> on a scratch copy")
    bad = total = 0
    for name in argv:
        mod = name[:-4] if name.endswith(".tla") else name
        src = (HERE / f"{mod}.tla").read_text()
        base = re.search(r"^EXTENDS (\w+)", src, re.M).group(1)
        print()
        print(f"== {mod}.tla (sha256 {d16(HERE / (mod + '.tla'))}) · extends {base}.tla "
              f"(sha256 {d16(HERE / (base + '.tla'))})")
        for lemma, first, last, at, prove in lemmas(src):
            head = src[at:prove]
            for mut in HYP.findall(head):
                h2 = head.replace(f'Mut # "{mut}", ', "", 1)
                if h2 == head:
                    h2 = head.replace(f', Mut # "{mut}"', "", 1)
                if h2 == head:
                    h2 = head.replace(f'Mut # "{mut}"', "TRUE", 1)
                tmp = tempfile.mkdtemp(prefix="topak-drop.")
                try:
                    shutil.copy(HERE / f"{base}.tla", tmp)
                    pathlib.Path(tmp, f"{mod}.tla").write_text(src[:at] + h2 + src[prove:])
                    r = subprocess.run([str(TLAPM), "--cleanfp", "--cache-dir", "cache", "--toolbox", str(first),
                                        str(last), f"{mod}.tla"], cwd=tmp, capture_output=True, text=True,
                                       env=dict(os.environ))
                    out = r.stdout + r.stderr
                finally:
                    shutil.rmtree(tmp, ignore_errors=True)
                final = {}                              # obligation id -> its last status in tlapm's messages
                for blk in out.split("@!!BEGIN"):
                    f = dict(re.findall(r"@!!(\w+):(.*)", blk))
                    if f.get("type") == "obligation" and f.get("status") in ("proved", "trivial", "failed"):
                        final[f["id"]] = f["status"]
                failed = sum(1 for v in final.values() if v == "failed")
                proved = sum(1 for v in final.values() if v != "failed")
                total += 1
                if failed:
                    verdict = f"needed: {failed} obligation(s) of the lemma fail"
                elif proved and r.returncode == 0:
                    verdict = "NOT NEEDED: every obligation of the lemma is still proved"
                    bad += 1
                else:
                    verdict = f"NO VERDICT (tlapm exit {r.returncode})"
                    bad += 1
                print(f"{lemma} (lines {first}-{last}) without {mut}: {verdict}")
    print()
    print(f"Hypotheses dropped: {total} · needed: {total - bad} · not needed or no verdict: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
