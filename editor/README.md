# editor/: a prototype editor for workflow files

**A prototype, not part of the reference and not a decision.** ADR-0082 (Proposed) describes the editor this is a
first slice of. Nothing here is ratified, nothing here runs in a plane, and nothing the mechanism does depends on it.

It opens and saves `workflow.json` of kind `dag` or `mesh`, draws it, and runs the reference's own parse and load
check on it in the page. **It drafts and decides nothing**: it holds no credential, makes no request to anything but
the page it was served from, and has no control that runs, deploys, loads, grants, votes or approves.

## What this slice does

| | |
|---|---|
| **Opens** | A `workflow.json`, the issued rules whose `seats` the load check reads, and a list that names digests. Two examples are built in: the dag and the mesh of the reference's own test support |
| **Draws** | Each node as a seating. A computed edge is solid with a closed arrow and the word `computed`. A chosen edge is dashed with an open arrow and the word `CHOSEN`. The kind, the mesh budget and the orchestrator are above the canvas |
| **Undocks** | The canvas moves to a window of its own with **Undock**, and back with **Dock** or by closing that window. The editor's window keeps the file, and sends it to the canvas's window on every change. A node stays where it was dragged to across the move |
| **Authors on the canvas** | A right click opens a menu for what is under the pointer: add a node there, start an edge from a node, make a node the root, mark it as a sink or as reaching outward, change an edge between computed and chosen, delete a node or an edge. The same edits have keys, listed by **Keys** above the canvas or by `?`: `N`, `E`, `R`, `S`, `O`, `K`, Delete. Undo and redo cover every edit to the open file, from the canvas or the forms, and are forgotten when a file is opened |
| **Lists** | Every node, edge and digest again as a table, so that nothing is only in the picture. Every edit can be made from the tables and the forms |
| **Checks** | `Definition::parse` and `Definition::check`, compiled from `mechanism/crates/topak-core` to WebAssembly and called. They are not rewritten. The page names the commit and the digests of what it asks |
| **Saves** | The reference's `canonical_json` of the parsed definition, and shows the artifact digest of those bytes before the save. A file the reference does not parse cannot be saved as a workflow |
| **Refuses to guess** | A digest is picked from the list and never typed. Changing `dag` to `mesh` is its own act and asks for a budget. A check that was not run is shown as **NOT RUN** |

## What it does not do

- **No bundle, data or plane editing, and no policy checks.** V-1 to V-5 and V-8 of ADR-0082 §5 are shown as not run.
- **No local helper.** Files are opened through the browser's file picker and saved as a download. ADR-0082 §2 L-3
  is not built.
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

| Test | Command | What it shows |
|---|---|---|
| Fixtures | `cd wasm && cargo test` | The files in `fixtures/` are what the reference's test support and the native checks produce today. `TOPAK_EDITOR_WRITE_FIXTURES=1 cargo test` writes them again |
| Checks in the page's form | `npm test` | The WebAssembly module gives the native report, byte for byte, on every fixture. Edits made through the model give files the reference judges as expected |
| The page | `npm run build && npm run smoke` | In a real browser: both examples open and save with the native digest, a saved file opened and saved again is the same bytes, the canvas undocks into its own window and docks again with the file unchanged, the menu and the keys add, join, change, delete and undo in both windows, a cycle in a dag is refused and stays a dag, the overlay file is refused and not savable, and no request leaves the page's origin |

`npm run smoke` drives Chromium through Playwright, which the lockfile pins. The browser itself is not a package:
`npx playwright install chromium` fetches the build that version names.

`scripts/results.sh` runs all three and writes `editor-results-<date>.txt`, with the commit and the digests of what
was run. A results file is generated and not edited.

`.github/workflows/editor.yml` runs the same commands when a change touches `editor/` or `mechanism/crates/topak-core`.

`scripts/build-wasm.sh` fails if `wasm/Cargo.lock` names a crate at a version `mechanism/Cargo.lock` does not have,
so the checks in the page are built from what the reference is built from.

## Layout

| Path | Holds |
|---|---|
| `wasm/` | A small crate over `topak-core`: one function that parses, makes the canonical bytes, digests and checks, and three C exports. The module has no imports |
| `fixtures/` | Workflow files, the rules, the native reports and a digest list, all generated by `wasm/tests/fixtures.rs` |
| `src/model.ts` | The file's shape and every edit, with no drawing in it |
| `src/check.ts` | The call into the module |
| `src/Canvas.tsx`, `Outline.tsx`, `Inspector.tsx`, `ChecksPanel.tsx`, `App.tsx` | The canvas, the tables, the forms, the check results and the page |
| `src/CanvasWindow.tsx` | The canvas's own window, `index.html?canvas`: the canvas alone, drawn from what the editor's window sends it |
| `tests/` | The tests above |

## Known limits of the drawing

- An edge that runs back is routed under the nodes. In a small mesh it can pass behind another edge's label.
- The layout is dagre's layered layout, left to right. It is not tuned for a large mesh.

ADR-0054 and ADR-0055, which give the file its shape, are Proposed. The shape can change, and this follows the
reference when it does.
