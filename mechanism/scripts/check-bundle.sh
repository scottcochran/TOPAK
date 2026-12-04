#!/usr/bin/env bash
# Is the tracked bundle what the pinned OPA compiles from policies/?
#
#   scripts/check-bundle.sh [policies-dir]
#
# Rebuilds the bundle into a temporary directory with scripts/build-bundle.sh, which runs the image
# tools/OPA-PIN names, and compares the tarball with mechanism/bundles/<revision>.tar.gz byte for byte.
# Exits 1 if no tarball is tracked for the sources' revision, or if the rebuild differs: the tracked
# module is then not the one the pinned compiler gives, whatever its name says. Needs docker.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
src="${1:-$here/../policies}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
chmod 777 "$tmp"   # the image's user is not the caller's

rev="$(TOPAK_BUNDLE_REBUILD=1 TOPAK_BUNDLE_SECRET= "$here/scripts/build-bundle.sh" "$src" "$tmp")"
tracked="$here/bundles/$rev.tar.gz"
if [ ! -s "$tracked" ]; then
  echo "FAILED    no tarball is tracked for revision $rev: mechanism/bundles/ does not hold what policies/ builds"
  exit 1
fi
want="$(shasum -a 256 "$tracked" | cut -d' ' -f1)"
got="$(shasum -a 256 "$tmp/$rev.tar.gz" | cut -d' ' -f1)"
image="$(grep -E '^image ' "$here/../tools/OPA-PIN" | head -1 | cut -d' ' -f2-)"
if [ "$want" = "$got" ]; then
  echo "ok        mechanism/bundles/${rev:0:16}….tar.gz (sha256 ${want:0:16}) is what $image builds from policies/"
else
  echo "FAILED    the pinned OPA builds sha256 ${got:0:16} for revision ${rev:0:16}, and the tracked tarball is ${want:0:16}"
  echo "          $image"
  exit 1
fi
