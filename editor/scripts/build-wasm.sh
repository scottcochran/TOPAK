#!/usr/bin/env bash
# Build the reference's workflow checks for the page (ADR-0082 §2 L-4, Proposed), and say what they were built from.
#
#   scripts/build-wasm.sh
#
# Writes src/generated/topak_editor_check.wasm and src/generated/reference.json, neither tracked. The second
# names the commit that last changed mechanism/crates/topak-core/src/workflow.rs, that file's digest and the
# digest of the module built, so that the page can say which reference it asks (ADR-0082 §8).
#
# Fails if a crate the editor's lock names is at another version than mechanism/Cargo.lock has it: the checks
# the page runs are then not built from what the reference is built from.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
root="$(cd "$here/.." && pwd)"
target="${CARGO_TARGET_DIR:-$here/wasm/target}"

python3 - "$here/wasm/Cargo.lock" "$root/mechanism/Cargo.lock" <<'PY'
import re, sys
def pkgs(path):
    text = open(path).read()
    return set(re.findall(r'\[\[package\]\]\nname = "([^"]+)"\nversion = "([^"]+)"', text))
mine, theirs = pkgs(sys.argv[1]), pkgs(sys.argv[2])
own = {p for p in mine if p[0] == "topak-editor-check"}
odd = sorted(mine - theirs - own)
if odd:
    sys.exit("editor/wasm/Cargo.lock names what mechanism/Cargo.lock does not: " + ", ".join(f"{n} {v}" for n, v in odd))
print(f"lock: {len(mine - own)} crates, each at the version mechanism/Cargo.lock has", file=sys.stderr)
PY

rustup target list --installed | grep -qx wasm32-unknown-unknown || {
  echo "the wasm32-unknown-unknown target is not installed: rustup target add wasm32-unknown-unknown" >&2; exit 1; }

(cd "$here/wasm" && CARGO_TARGET_DIR="$target" cargo build --locked --release --target wasm32-unknown-unknown >&2)

out="$here/src/generated"
mkdir -p "$out"
cp "$target/wasm32-unknown-unknown/release/topak_editor_check.wasm" "$out/topak_editor_check.wasm"

sha() { sha256sum "$1" | cut -d' ' -f1; }
src="mechanism/crates/topak-core/src/workflow.rs"
commit="$(git -C "$root" log -1 --format=%H -- "$src")"
dirty="false"; git -C "$root" diff --quiet HEAD -- mechanism || dirty="true"
cat > "$out/reference.json" <<JSON
{
  "source": "$src",
  "source_sha256": "$(sha "$root/$src")",
  "source_commit": "$commit",
  "mechanism_differs_from_head": $dirty,
  "module_sha256": "$(sha "$out/topak_editor_check.wasm")"
}
JSON
cat "$out/reference.json"
