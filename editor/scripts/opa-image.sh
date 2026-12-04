#!/usr/bin/env bash
# The OPA build tools/OPA-PIN names, run from its image, as a command.
#
#   scripts/opa-image.sh <opa arguments>
#
# tools/opa runs the pinned binary, and tools/OPA-PIN pins a binary for linux amd64 only. On another platform the
# pin's own advice is its image, which mechanism/scripts/build-bundle.sh runs. This runs the same image, by the
# digest of the pin, for the editor's helper (ADR-0082 §5 V-1, V-2, V-4; Proposed).
#
# The working tree is mounted read-only at its own path, so that a path given as an argument is the path inside.
# So is each directory TOPAK_OPA_MOUNT names (separated by `:`), for a caller that writes files for OPA to read.
# The container has no network.
#
# TOPAK_OPA_ROOT names the tree whose pin is read; the default is the tree this script is in.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
root="${TOPAK_OPA_ROOT:-$(cd "$here/.." && pwd)}"
image="$(grep -E '^image ' "$root/tools/OPA-PIN" | head -1 | cut -d' ' -f2-)"
[ -n "$image" ] || { echo "tools/OPA-PIN names no image" >&2; exit 1; }
case "$image" in *@sha256:*) ;; *) echo "tools/OPA-PIN names the image without a digest: $image" >&2; exit 1 ;; esac
mounts=(-v "${root}:${root}:ro")
rest="${TOPAK_OPA_MOUNT:-}"
while [ -n "$rest" ]; do
  d="${rest%%:*}"
  [ -n "$d" ] && mounts+=(-v "${d}:${d}:ro")
  case "$rest" in *:*) rest="${rest#*:}" ;; *) rest="" ;; esac
done
exec docker run --rm --platform linux/amd64 --network none --user "$(id -u):$(id -g)" "${mounts[@]}" "$image" "$@"
