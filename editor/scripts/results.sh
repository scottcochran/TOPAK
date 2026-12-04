#!/usr/bin/env bash
# Run the editor's five tests and write what they said and what they were run on.
#
#   scripts/results.sh [suffix]
#
# Writes editor-results-<today>.txt beside this directory's README, or editor-results-<today>-<suffix>.txt. A
# results file is generated and never edited (the repository's rule F6), so a later run writes a later file, and a
# second run on one day takes a suffix and leaves the first file as it is. Timings are left out, so that two runs
# on the same tree differ only in their first lines.
#
# Needs what the README names, and for the third test the Chromium the pinned Playwright names. The fifth asks the
# helper for V-1 to V-4, so it needs the pinned OPA (its binary, or docker for its image), docker, and a build of
# the reference's engine. What it could not run it says, and the file then says so.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
root="$(cd "$here/.." && pwd)"
day="$(date -u +%Y.%m.%d)"
out="$here/editor-results-$day${1:+-$1}.txt"
if [ -e "$out" ]; then
  echo "${out#$root/} exists, and a results file is not written twice: give a suffix" >&2
  exit 1
fi
cd "$here"

d16() { sha256sum "$1" | cut -c1-16; }
dirty() { if git -C "$root" status --porcelain -- "$1" | grep -v 'editor-results-' | grep -q .; then echo yes; else echo no; fi; }

"$here/scripts/build-wasm.sh" >/dev/null 2>&1
"$here/scripts/build-helper.sh" >/dev/null 2>&1
npm run build >/dev/null 2>&1

{
  echo "editor results · $day · for ADR-0082 §10 (Proposed)"
  echo "commit                      $(git -C "$root" rev-parse HEAD)"
  echo "editor/ differs from it     $(dirty editor)"
  echo "mechanism/ differs from it  $(dirty mechanism)"
  echo "rustc                       $(rustc --version)"
  echo "node                        $(node --version)"
  echo "playwright                  $(node -e 'console.log(require("playwright/package.json").version)' 2>/dev/null || echo 'not found')"
  echo
  echo "digests, first 16 hex of SHA-256"
  for f in package-lock.json wasm/Cargo.lock wasm/src/lib.rs fixtures/expected.json src/generated/topak_editor_check.wasm \
           helper/Cargo.lock helper/src/lib.rs helper/src/main.rs scripts/opa-image.sh; do
    printf '  %s  editor/%s\n' "$(d16 "$f")" "$f"
  done
  for f in mechanism/Cargo.lock mechanism/crates/topak-core/src/workflow.rs mechanism/crates/topak-core/src/types.rs \
           mechanism/crates/topak-bundle/src/allowlist.rs mechanism/scripts/check-bundle.sh mechanism/scripts/build-bundle.sh \
           mechanism/scripts/compare-engines.py tools/OPA-PIN tools/opa; do
    printf '  %s  %s\n' "$(d16 "$root/$f")" "$f"
  done
  echo
  echo "== 1. cd wasm && cargo test --locked"
  echo "   the fixtures are what the reference's test support and the native checks produce"
  (cd wasm && cargo test --locked 2>&1) | grep -E '^test [a-z_]+ \.\.\. |^test result: ' | sed -E 's/; finished in [0-9.]+s//' | grep -v ' 0 passed; 0 failed'
  echo
  echo "== 2. npm test"
  echo "   the WebAssembly module gives the native report on every fixture; edits give files the reference judges"
  node --test --test-reporter=tap tests/check.test.mjs tests/model.test.mjs 2>&1 | grep -E '^(ok|not ok) |^# (tests|pass|fail) '
  echo
  echo "== 3. npm run smoke, on the built page"
  echo "   in a browser"
  node tests/smoke.mjs 2>&1 | grep -E '^(ok|FAIL)  |^(SKIPPED|NOTE) |steps passed|Error' | sed -E 's/ Screenshots in .*//'
  echo
  echo "== 4. cd helper && cargo test --locked --release"
  echo "   the helper's revision is the reference's, a path outside the tree is refused, V-3 is the linked check,"
  echo "   and only the helper's own page is answered"
  (cd helper && cargo test --locked --release 2>&1) | grep -E '^test [a-z0-9_]+ \.\.\. |^test result: ' | sed -E 's/; finished in [0-9.]+s//' | grep -v ' 0 passed; 0 failed'
  echo
  echo "== 5. TOPAK_EDITOR_V4=1 node --test tests/helper.test.mjs"
  echo "   the running helper, asked as the page asks it: V-1 to V-4 on this tree's policies/, and planted defects"
  TOPAK_EDITOR_V4=1 node --test --test-reporter=tap tests/helper.test.mjs 2>&1 | grep -E '^(ok|not ok) |^# (tests|pass|fail|skipped) |^# (OPA|NO PINNED|V-4)' | sed -E 's/sha256 [0-9a-f]{16}\)/sha256 …)/'
} > "$out"
echo "wrote ${out#$root/}"
