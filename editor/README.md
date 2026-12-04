# editor/: a prototype editor for workflow files

**A prototype, not part of the reference and not a decision.** ADR-0082 (Proposed) describes the editor this is a
first slice of. Nothing here is ratified, nothing here runs in a plane, and nothing the mechanism does depends on it.

It opens and saves `workflow.json` of kind `dag` or `mesh`, draws it, and runs the reference's own parse and load
check on it in the page. **It drafts and decides nothing**: it holds no credential, makes no request to anything but
the page it was served from, and has no control that runs, deploys, loads, grants, votes or approves.

Served by its **local helper**, it also shows what the pinned programs say of a bundle directory of the working
tree: V-1 to V-4 of ADR-0082 §5. The helper is a process on the author's machine that listens on `127.0.0.1` and
nowhere else. It starts the programs, and the page starts none. It holds no credential and writes nothing to the
tree.

## What this slice does

| | |
|---|---|
| **Opens** | A `workflow.json`, the issued rules whose `seats` the load check reads, and a list that names digests. Two examples are built in: the dag and the mesh of the reference's own test support |
| **Draws** | Each node as a seating. A computed edge is solid with a closed arrow and the word `computed`. A chosen edge is dashed with an open arrow and the word `CHOSEN`. The kind, the mesh budget and the orchestrator are above the canvas |
| **Lists** | Every node, edge and digest again as a table, so that nothing is only in the picture. Every edit can be made from the tables and the forms |
| **Checks** | `Definition::parse` and `Definition::check`, compiled from `mechanism/crates/topak-core` to WebAssembly and called. They are not rewritten. The page names the commit and the digests of what it asks |
| **Saves** | The reference's `canonical_json` of the parsed definition, and shows the artifact digest of those bytes before the save. A file the reference does not parse cannot be saved as a workflow |
| **Checks a bundle** | Only when the helper serves the page. For a directory of the tree, `policies` unless another is named: the revision as `build-bundle.sh` computes it, then `opa check` (V-1), `opa test` (V-2), the reference's `allowlist::check` (V-3), and `check-bundle.sh` and `compare-engines.py --strict` (V-4). Each line gives what the program said, the revision it read, and the digest of each program. A result for an earlier revision is marked **STALE** |
| **Refuses to guess** | A digest is picked from the list and never typed. Changing `dag` to `mesh` is its own act and asks for a budget. A check that was not run is shown as **NOT RUN** |

## What it does not do

- **No bundle, data or plane editing.** A bundle is checked as it lies in the tree and is edited elsewhere. V-5
  and V-8 of ADR-0082 §5 have no program, and are shown as not run.
- **The helper writes nothing, and opens no workflow.** Workflow files are still opened through the browser's file
  picker and saved as a download. Of ADR-0082 §2 L-3, the part that reads the tree and runs the programs of §5 is
  built, and the part that writes the tree is not.
- **Without the helper, no bundle check.** A page served by anything else shows V-1 to V-4 as not run.
- **No pipeline.** It proposes nothing to a Build round. ADR-0082 §7 is not built.
- **No lease view.** That is ADR-0083 (Proposed), and none of it is built.
- **Where a node sits is not saved.** The file has no place for it, and the layout is computed again on open.
- **The overlay's fields are not edited.** A file with a node's `lease` is drawn and shown as refused at parse,
  because the reference refuses it.
- **A clean result is the author's own reading.** It is not gate evidence.

## Build, run, test

It needs Node 22.18 or later, a Rust toolchain with the `wasm32-unknown-unknown` target, and Python 3.

**The Rust toolchain must be rustup's.** `scripts/build-wasm.sh` asks `rustup` whether the target is installed, and
a Rust installed by a package manager alone has neither `rustup` nor the target. `.github/workflows/editor.yml`
pins 1.98.1:

```
rustup toolchain install 1.98.1 --profile minimal --target wasm32-unknown-unknown
rustup default 1.98.1
```

Homebrew's `rustup` is not put on the `PATH`, because it conflicts with Homebrew's `rust`. There, install it with
`brew install rustup` and put `PATH=/opt/homebrew/opt/rustup/bin:$PATH` before the two commands above and before
`npm run wasm`.

To run the editor:

```
cd editor
npm ci
npm run wasm       # builds the checks from mechanism/crates/topak-core into src/generated/
npm run dev        # http://127.0.0.1:5173, until Ctrl-C
```

`npm run wasm` is needed once, and again when `mechanism/crates/topak-core` changes. `npm run dev` alone starts the
editor after that.

To build the page and serve what was built:

```
npm run build      # type-checks, then writes dist/ with a content security policy in the page
npm run preview    # serves dist/ on http://127.0.0.1:4173, until Ctrl-C
```

To serve what was built from the helper, which is what the bundle checks need:

```
npm run build
npm run helper     # builds the helper, then serves dist/ on http://127.0.0.1:4174, until Ctrl-C
```

The helper is built by Homebrew's Rust as well as by rustup's: it has no browser target. It reads the tree
`editor/` is in.

### What the helper needs, and what it trusts

| Check | Needs |
|---|---|
| V-1, V-2 | The OPA build `tools/OPA-PIN` names. On linux amd64, `tools/install-opa.sh` fetches the pinned binary and `tools/opa` runs it. Elsewhere the helper runs the pinned image by its digest, through docker (`scripts/opa-image.sh`), with no network and the tree mounted read-only |
| V-3 | Nothing more: `allowlist::check` is linked into the helper. Issued rules may be named for the two lists W7 to W9 read. With none named both lists are empty, as the node passes them today |
| V-4 | docker, for `check-bundle.sh`. For `compare-engines.py`, Python 3, cargo and the pinned OPA; its first run builds the reference's engine and takes minutes |

A check whose program cannot be started is shown as **NOT RUN** with the reason, and never as passed. Only a
program's own exit of 0 is shown as "exited 0".

- **The programs are the tree's own, and the helper runs them as you would by hand.** Point it only at a tree whose
  scripts you would run. A bundle's sources and `data.json` are data: they reach a program as a path.
- **Any page in your browser can reach `127.0.0.1`.** So the helper answers a request only when its `Host` is the
  helper's own address, its `Origin` is the helper's own when it has one, and, for anything but the page's files,
  it carries a header a page of another origin cannot send without asking first. The helper answers no such asking.
- **`--strict` is the editor's choice.** `compare-engines.py` exits 0 when the linked engine raises an error on a
  case OPA's evaluator refuses. The helper asks with `--strict`, so that is a refusal here. On `policies/` as it is
  today the check therefore refuses, on the ten cases ADR-0082 §5 records.

| Test | Command | What it shows |
|---|---|---|
| Fixtures | `cd wasm && cargo test` | The files in `fixtures/` are what the reference's test support and the native checks produce today. `TOPAK_EDITOR_WRITE_FIXTURES=1 cargo test` writes them again |
| Checks in the page's form | `npm test` | The WebAssembly module gives the native report, byte for byte, on every fixture. Edits made through the model give files the reference judges as expected |
| The page | `npm run build && npm run smoke` | In a real browser: both examples open and save with the native digest, a saved file opened and saved again is the same bytes, a cycle in a dag is refused and stays a dag, the overlay file is refused and not savable, and no request leaves the page's origin. With no helper, V-1 to V-5 and V-8 are shown as not run. With the helper built, the page is opened from it on a copy of `policies/`: V-1 to V-3 are shown as the programs said, a program the copy does not hold is not run, and a changed source marks each result stale |
| The helper | `cd helper && cargo test --locked --release` | Its revision is the one `build-bundle.sh` prints, a path outside the tree or through a link out of it is refused, V-3 is the linked check and refuses a planted field, and a request that is not the helper's own page is refused |
| The running helper | `npm run helper:build && npm run build && npm run test:helper` | Asked as the page asks: the tree, the revision, the refusals above over HTTP, V-3, and V-1 and V-2 on `policies/` and on a planted unparsed source and a planted failing test. `TOPAK_EDITOR_V4=1` asks V-4's two programs as well |

`npm run smoke` drives Chromium through Playwright, which the lockfile pins. The browser itself is not a package:
`npx playwright install chromium` fetches the build that version names.

`scripts/results.sh` runs all five, V-4 included, and writes `editor-results-<date>.txt`, with the commit and the
digests of what was run. A results file is generated and not edited.

`.github/workflows/editor.yml` runs the same commands when a change touches `editor/` or `mechanism/crates/topak-core`.
It runs as well when a change touches `mechanism/crates/topak-bundle`, `policies/` or the OPA pin, which the helper
is built from or runs. It does not ask V-4's two programs.

`scripts/build-wasm.sh` fails if `wasm/Cargo.lock` names a crate at a version `mechanism/Cargo.lock` does not have,
so the checks in the page are built from what the reference is built from. `scripts/build-helper.sh` holds
`helper/Cargo.lock` to the same rule, but for `httpdate` 1.0.3, which it names: hyper needs it to serve, and the
reference only asks.

## Layout

| Path | Holds |
|---|---|
| `wasm/` | A small crate over `topak-core`: one function that parses, makes the canonical bytes, digests and checks, and three C exports. The module has no imports |
| `helper/` | The local helper: `src/lib.rs` resolves paths inside the tree, computes a bundle's revision, runs one check and says which requests are answered; `src/main.rs` is the server on `127.0.0.1` |
| `scripts/opa-image.sh` | The pinned OPA image as a command, for a platform the pin has no binary for |
| `fixtures/` | Workflow files, the rules, the native reports and a digest list, all generated by `wasm/tests/fixtures.rs` |
| `src/model.ts` | The file's shape and every edit, with no drawing in it |
| `src/check.ts` | The call into the module |
| `src/Canvas.tsx`, `Outline.tsx`, `Inspector.tsx`, `ChecksPanel.tsx`, `App.tsx` | The canvas, the tables, the forms, the check results and the page |
| `src/helper.ts`, `BundlePanel.tsx` | The requests to the helper, and the bundle checks as the helper reported them |
| `tests/` | The tests above |

## Known limits of the drawing

- An edge that runs back is routed under the nodes. In a small mesh it can pass behind another edge's label.
- The layout is dagre's layered layout, left to right. It is not tuned for a large mesh.

ADR-0054 and ADR-0055, which give the file its shape, are Proposed. The shape can change, and this follows the
reference when it does.
