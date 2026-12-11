#!/usr/bin/env bash
# Build the bundle tier as an OPA WASM bundle whose revision is a content digest.
#
# The revision is the bundle's identity everywhere: the lease's `bundle` field, the sidecar's
# reported provenance, and the local fallback's file name. It is SHA-256 over the sorted
# (path, bytes) of every non-test .rego file and data.json, so equal sources give equal ids.
#
# A bundle is trusted by its signature (ADR-0044): with TOPAK_BUNDLE_SECRET set to a 32-byte hex
# Ed25519 secret, the revision is signed for the purpose `bundle` into <revision>.sig beside the
# tarball, and the mechanism loads the bundle only if that key is in the issued rules'
# `bundle_keys`. Without the secret the tarball is built unsigned and nothing will load it;
# scripts/dev-init.sh signs a copy under the dev bundle key into dev/bundles/.
#
# The compiler is the OPA image tools/OPA-PIN names by digest. It matters which: the revision names the sources
# and not the compiler, and OPA releases have given different policy.wasm for the same sources. The sources are
# mounted at /policies because the module carries the path of each source file, so the same sources at another
# path are another tarball. scripts/check-bundle.sh checks the tracked tarball against a rebuild.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
image="$(grep -E '^image ' "$here/../tools/OPA-PIN" | head -1 | cut -d' ' -f2-)"
[ -n "$image" ] || { echo "tools/OPA-PIN names no image" >&2; exit 1; }
src="${1:-$here/../policies}"
out="${2:-$here/bundles}"
mkdir -p "$out"

rev="$(cd "$src" && find . -type f \( -name '*.rego' ! -name '*_test.rego' -o -name 'data.json' \) | LC_ALL=C sort |
  while read -r f; do printf '%s\0' "$f"; cat "$f"; printf '\0'; done | shasum -a 256 | cut -d' ' -f1)"

# The revision names the sources, so a tarball already here under this revision was built from these
# sources and is reused: no docker is needed while policies/ matches the tracked tarball.
# TOPAK_BUNDLE_REBUILD=1 builds it again.
if [ -s "$out/$rev.tar.gz" ] && [ -z "${TOPAK_BUNDLE_REBUILD:-}" ]; then
  echo "bundle $rev: reusing $out/$rev.tar.gz (TOPAK_BUNDLE_REBUILD=1 rebuilds it)" >&2
else
  docker run --rm --platform linux/amd64 -v "$src:/policies:ro" -v "$out:/out" "$image" \
    build -t wasm -e topak/bundle/allow --revision "$rev" --ignore '*_test.rego' -o "/out/$rev.tar.gz" /policies >&2
fi

if [ -n "${TOPAK_BUNDLE_SECRET:-}" ]; then
  "${TOPAK_BIN_DIR:-$here/target/debug}/topak" sign --purpose bundle --secret "$TOPAK_BUNDLE_SECRET" <(printf '{"revision":"%s"}' "$rev") > "$out/$rev.sig"
fi
echo "$rev"
