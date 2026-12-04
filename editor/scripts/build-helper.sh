#!/usr/bin/env bash
# Build the editor's local helper (ADR-0082 §2 L-3, Proposed).
#
#   scripts/build-helper.sh
#
# Writes helper/target/release/topak-editor-helper, which is not tracked. The helper links topak-bundle for V-3, so
# it is built from the reference's crates as the tree has them.
#
# Fails if a crate the helper's lock names is at another version than mechanism/Cargo.lock has it: the allowlist
# check the helper runs is then not built from what the reference is built from. One crate is excepted by name and
# version, below: hyper needs it to serve, and the reference only asks. topak-bundle does not link it.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
root="$(cd "$here/.." && pwd)"

python3 - "$here/helper/Cargo.lock" "$root/mechanism/Cargo.lock" <<'PY'
import re, sys
def pkgs(path):
    text = open(path).read()
    return set(re.findall(r'\[\[package\]\]\nname = "([^"]+)"\nversion = "([^"]+)"', text))
mine, theirs = pkgs(sys.argv[1]), pkgs(sys.argv[2])
own = {p for p in mine if p[0] == "topak-editor-helper"}
# hyper's `server` feature; MIT OR Apache-2.0 by its manifest. No other crate may be added here without a reason.
serving = {("httpdate", "1.0.3")}
odd = sorted(mine - theirs - own - serving)
if odd:
    sys.exit("editor/helper/Cargo.lock names what mechanism/Cargo.lock does not: " + ", ".join(f"{n} {v}" for n, v in odd))
extra = sorted(mine & serving - theirs)
print(f"lock: {len(mine - own - serving)} crates, each at the version mechanism/Cargo.lock has"
      + ("; and " + ", ".join(f"{n} {v}" for n, v in extra) + ", which only the helper's serving needs" if extra else ""), file=sys.stderr)
PY

(cd "$here/helper" && cargo build --locked --release >&2)
bin="$here/helper/target/release/topak-editor-helper"
echo "built ${bin#$root/} (sha256 $(shasum -a 256 "$bin" | cut -c1-16))"
