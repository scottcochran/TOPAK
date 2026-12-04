#!/bin/bash
# Fetch the pinned OPA binary into tools/opa-<release>/, which is not tracked. The release and the digest are
# tools/OPA-PIN's. The download is checked against the pinned digest before it is kept, and a file that does not
# match is removed. Only the linux amd64 static build is pinned by digest; on another platform use the pinned
# image, which mechanism/scripts/build-bundle.sh runs.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
pin() { grep -E "^$1 " "$here/OPA-PIN" | head -1 | cut -d' ' -f2-; }
release="$(pin release)"
want="$(pin binary_linux_amd64_static_sha256)"
if [ "$(uname -s)-$(uname -m)" != "Linux-x86_64" ]; then
  echo "tools/OPA-PIN pins a binary for linux amd64 only; this is $(uname -s) $(uname -m). Use the image: $(pin image)" >&2
  exit 1
fi
dir="$here/opa-$release"
bin="$dir/opa"
if [ -x "$bin" ] && [ "$(shasum -a 256 "$bin" | cut -d' ' -f1)" = "$want" ]; then
  echo "opa $release is present and is the pinned build (sha256 ${want:0:16})"
  exit 0
fi
mkdir -p "$dir"
echo "Downloading opa $release (linux amd64, static)..."
curl -sSfL "https://openpolicyagent.org/downloads/$release/opa_linux_amd64_static" -o "$bin.download"
got="$(shasum -a 256 "$bin.download" | cut -d' ' -f1)"
if [ "$got" != "$want" ]; then
  rm -f "$bin.download"
  echo "The download is sha256 $got, not the pinned $want (tools/OPA-PIN). Nothing was installed." >&2
  exit 1
fi
mv "$bin.download" "$bin"
chmod +x "$bin"
echo "Installed $bin (sha256 ${got:0:16}, the pinned build)"
