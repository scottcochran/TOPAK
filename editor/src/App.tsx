// The workflow editor's first slice (ADR-0082, Proposed): open, draw, edit, check and save `workflow.json`.
// It reads and writes files the person hands it, and nothing else. It has no control named run, deploy, load,
// grant, vote or approve, and it makes no request to anything but its own page (§1 E-1).
import { Alert, AppBar, Box, Button, Dialog, DialogActions, DialogContent, DialogTitle, Menu, MenuItem, Stack, TextField, Toolbar, Typography } from "@mui/material";
import { ReactFlowProvider } from "@xyflow/react";
import { useMemo, useRef, useState } from "react";
import dagText from "../fixtures/dag.workflow.json?raw";
import bookText from "../fixtures/digests.json?raw";
import meshText from "../fixtures/mesh.workflow.json?raw";
import rulesExample from "../fixtures/rules.json?raw";
import { Canvas, type Selection } from "./Canvas";
import type { Checker } from "./check";
import { BundlePanel } from "./BundlePanel";
import { ChecksPanel } from "./ChecksPanel";
import { Pick } from "./fields";
import { Inspector, type SeatInfo } from "./Inspector";
import { addEdge, addNode, drawable, emptyDefinition, kindOf, parseBook, setKind, toText, type BookEntry, type Definition, type DigestKind } from "./model";
import { Outline } from "./Outline";

function download(name: string, text: string) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], { type: "application/json" }));
  a.download = name;
  a.click();
  URL.revokeObjectURL(a.href);
}

function seatsOf(rules: string): Record<string, SeatInfo> | null {
  try {
    const seats = JSON.parse(rules)?.seats;
    return seats && typeof seats === "object" ? seats : null;
  } catch {
    return null;
  }
}

export function App({ checker }: { checker: Checker }) {
  // The file: a definition the editor can draw, or text it cannot.
  const [def, setDef] = useState<Definition | null>(emptyDefinition());
  const [raw, setRaw] = useState("");
  const [opened, setOpened] = useState<{ name: string; digest: string } | null>(null);
  const [rules, setRules] = useState("");
  const [rulesName, setRulesName] = useState("");
  const [book, setBook] = useState<BookEntry[]>([]);
  const [selection, setSelection] = useState<Selection>({ type: "workflow" });
  const [notice, setNotice] = useState("");
  const [examples, setExamples] = useState<HTMLElement | null>(null);
  const [kindDialog, setKindDialog] = useState(false);
  const [budget, setBudget] = useState("8");
  const [edgeDialog, setEdgeDialog] = useState<{ from: string; to: string } | null>(null);
  const [entry, setEntry] = useState<{ digest: string; kind: DigestKind; label: string } | null>(null);
  const [canvasKey, setCanvasKey] = useState(0);
  const pick = useRef<{ what: "workflow" | "rules" | "book" }>({ what: "workflow" });
  const input = useRef<HTMLInputElement>(null);

  const text = def ? toText(def) : raw;
  const report = useMemo(() => checker.inspect(text, rules), [checker, text, rules]);
  const seats = useMemo(() => seatsOf(rules), [rules]);

  const openWorkflow = (name: string, content: string) => {
    let parsed: unknown;
    try {
      parsed = JSON.parse(content);
    } catch {
      parsed = undefined;
    }
    setOpened({ name, digest: checker.inspect(content, "").digest });
    setSelection({ type: "workflow" });
    setCanvasKey((k) => k + 1);
    if (drawable(parsed)) {
      setDef({ ...parsed, sinks: Array.isArray(parsed.sinks) ? parsed.sinks : [] });
      setRaw("");
      setNotice("");
    } else {
      setDef(null);
      setRaw(content);
      setNotice(`${name} is not a file the editor can draw. Its text is shown as it is.`);
    }
  };

  const onFile = async (f: File | undefined) => {
    if (!f) return;
    const content = await f.text();
    if (pick.current.what === "workflow") openWorkflow(f.name, content);
    else if (pick.current.what === "rules") {
      setRules(content);
      setRulesName(f.name);
    } else {
      try {
        const { book: b, dropped } = parseBook(content);
        setBook(b);
        setNotice(dropped ? `${dropped} entries of ${f.name} were dropped: each needs a 64-hex digest, a kind and a label.` : "");
      } catch (e) {
        setNotice(`${f.name}: ${String(e instanceof Error ? e.message : e)}`);
      }
    }
  };
  const choose = (what: "workflow" | "rules" | "book") => {
    pick.current.what = what;
    input.current?.click();
  };
  const example = (name: string, content: string) => {
    openWorkflow(name, content);
    setRules(rulesExample);
    setRulesName("rules.json (the reference's test support)");
    setBook(parseBook(bookText).book);
    setExamples(null);
  };

  const change = (d: Definition) => setDef(d);
  const mesh = def ? kindOf(def) === "mesh" : false;

  return (
    <Box sx={{ height: "100vh", display: "flex", flexDirection: "column" }}>
      <AppBar position="static" elevation={0}>
        <Toolbar variant="dense" sx={{ gap: 1, flexWrap: "wrap", py: 0.5 }}>
          <Typography sx={{ fontWeight: 700, mr: 1 }}>TOPAK workflow editor</Typography>
          <Typography sx={{ fontSize: 12, opacity: 0.9, mr: "auto" }}>prototype · ADR-0082, Proposed</Typography>
          <Button color="inherit" size="small" onClick={() => { setDef(emptyDefinition()); setRaw(""); setOpened(null); setNotice(""); setCanvasKey((k) => k + 1); setSelection({ type: "workflow" }); }}>
            New
          </Button>
          <Button color="inherit" size="small" onClick={() => choose("workflow")}>
            Open workflow.json…
          </Button>
          <Button color="inherit" size="small" onClick={() => choose("rules")}>
            Open issued rules…
          </Button>
          <Button color="inherit" size="small" onClick={() => choose("book")}>
            Open digest list…
          </Button>
          <Button color="inherit" size="small" onClick={(e) => setExamples(e.currentTarget)} data-testid="examples">
            Examples
          </Button>
          <Menu anchorEl={examples} open={!!examples} onClose={() => setExamples(null)}>
            <MenuItem onClick={() => example("dag.workflow.json", dagText)} data-testid="example-dag">
              The reference's DAG (ADR-0054 §12)
            </MenuItem>
            <MenuItem onClick={() => example("mesh.workflow.json", meshText)} data-testid="example-mesh">
              The reference's mesh (ADR-0055 §11)
            </MenuItem>
          </Menu>
          <Button
            color="inherit"
            variant="outlined"
            size="small"
            disabled={!report.canonical}
            onClick={() => report.canonical && download("workflow.json", report.canonical)}
            data-testid="save"
          >
            Save workflow.json
          </Button>
          {!report.canonical && (
            <Button color="inherit" size="small" onClick={() => download("workflow.not-loadable.json", text)}>
              Save text as it is
            </Button>
          )}
          <input ref={input} type="file" accept=".json,application/json" hidden onChange={(e) => { void onFile(e.target.files?.[0]); e.target.value = ""; }} />
        </Toolbar>
      </AppBar>
      <Alert severity="warning" icon={false} sx={{ borderRadius: 0, py: 0, fontSize: 12 }} data-testid="draft-banner">
        <b>Draft.</b> Nothing saved here is in force anywhere until a quorum promotes it. A vote is cast on the digest and the gate's evidence, and not on this picture.
        {rulesName ? ` · Seats from ${rulesName}.` : " · No issued rules are open, so no load check runs."}
      </Alert>
      {notice && (
        <Alert severity="info" onClose={() => setNotice("")} sx={{ borderRadius: 0, py: 0 }}>
          {notice}
        </Alert>
      )}

      <Box sx={{ flex: 1, minHeight: 0, display: "flex" }}>
        {def ? (
          <>
            <Box component="nav" aria-label="Outline" sx={{ width: 400, overflow: "auto", p: 1, borderRight: 1, borderColor: "divider", bgcolor: "#fff" }}>
              <Outline
                def={def}
                book={book}
                selection={selection}
                select={setSelection}
                addNode={() => {
                  const r = addNode(def);
                  change(r.def);
                  setSelection({ type: "node", id: r.id });
                }}
                addEdge={() => setEdgeDialog({ from: Object.keys(def.nodes)[0], to: Object.keys(def.nodes)[0] })}
              />
              <Button size="small" sx={{ mt: 1 }} onClick={() => setEntry({ digest: "", kind: "bundle", label: "" })}>
                Add a digest to the list…
              </Button>
              <Button size="small" sx={{ mt: 1 }} disabled={!book.length} onClick={() => download("digests.json", JSON.stringify(book, null, 2) + "\n")}>
                Save the digest list
              </Button>
            </Box>
            <Box component="main" sx={{ flex: 1, minWidth: 0 }}>
              <ReactFlowProvider key={canvasKey}>
                <Canvas
                  def={def}
                  book={book}
                  selection={selection}
                  onSelect={setSelection}
                  onConnect={(from, to) => {
                    const r = addEdge(def, from, to);
                    change(r.def);
                    setSelection({ type: "edge", id: r.id });
                  }}
                />
              </ReactFlowProvider>
            </Box>
            <Box component="aside" aria-label="Inspector" sx={{ width: 380, overflow: "auto", p: 1.5, borderLeft: 1, borderColor: "divider", bgcolor: "#fff" }}>
              <Inspector def={def} book={book} seats={seats} change={change} select={setSelection} selection={selection} askKind={() => setKindDialog(true)} />
            </Box>
          </>
        ) : (
          <Box sx={{ flex: 1, p: 2, overflow: "auto" }}>
            <Typography sx={{ fontWeight: 700 }}>The file as text</Typography>
            <TextField multiline fullWidth minRows={12} value={raw} onChange={(e) => setRaw(e.target.value)} slotProps={{ htmlInput: { style: { fontFamily: "ui-monospace, Menlo, monospace", fontSize: 12 } } }} />
          </Box>
        )}
      </Box>

      <Box component="section" aria-label="Checks" sx={{ borderTop: 1, borderColor: "divider", p: 1.5, bgcolor: "#fff", maxHeight: "34vh", overflow: "auto" }}>
        <ChecksPanel report={report} def={def} book={book} opened={opened} />
        <Box sx={{ mt: 1.5, pt: 1, borderTop: 1, borderColor: "divider" }}>
          <BundlePanel />
        </Box>
      </Box>

      <Dialog open={kindDialog} onClose={() => setKindDialog(false)}>
        <DialogTitle>Change the kind to {mesh ? "dag" : "mesh"}</DialogTitle>
        <DialogContent>
          {mesh ? (
            <Typography>A dag carries no budget, so the budget is removed. A dag whose graph has a cycle does not load.</Typography>
          ) : (
            <Stack spacing={2} sx={{ mt: 1 }}>
              <Typography>
                A mesh may have cycles. It is a widening the quorum sees and votes on, and it does not load without an activation budget: the most leases the workflow may
                ever issue, the orchestrator's rounds included.
              </Typography>
              <TextField label="Budget N" size="small" value={budget} onChange={(e) => setBudget(e.target.value)} slotProps={{ htmlInput: { "data-testid": "budget-n" } }} />
            </Stack>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setKindDialog(false)}>Cancel</Button>
          <Button
            variant="contained"
            data-testid="confirm-kind"
            onClick={() => {
              if (def) change(mesh ? setKind(def, "dag") : setKind(def, "mesh", Math.max(0, Math.floor(Number(budget)) || 0)));
              setKindDialog(false);
            }}
          >
            Change the kind
          </Button>
        </DialogActions>
      </Dialog>

      <Dialog open={!!edgeDialog} onClose={() => setEdgeDialog(null)} fullWidth maxWidth="xs">
        <DialogTitle>Add an edge</DialogTitle>
        <DialogContent>
          {edgeDialog && def && (
            <Stack spacing={2} sx={{ mt: 1 }}>
              <Pick label="From" testid="edge-from" value={edgeDialog.from} options={Object.keys(def.nodes).map((id) => ({ value: id, label: id }))} onChange={(from) => setEdgeDialog({ ...edgeDialog, from })} />
              <Pick label="To" testid="edge-to" value={edgeDialog.to} options={Object.keys(def.nodes).map((id) => ({ value: id, label: id }))} onChange={(to) => setEdgeDialog({ ...edgeDialog, to })} />
              <Typography sx={{ fontSize: 12 }}>The new edge is computed, always enabled and delivered by handle. Change any of the three in its form.</Typography>
            </Stack>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setEdgeDialog(null)}>Cancel</Button>
          <Button
            variant="contained"
            data-testid="confirm-edge"
            onClick={() => {
              if (def && edgeDialog) {
                const r = addEdge(def, edgeDialog.from, edgeDialog.to);
                change(r.def);
                setSelection({ type: "edge", id: r.id });
              }
              setEdgeDialog(null);
            }}
          >
            Add the edge
          </Button>
        </DialogActions>
      </Dialog>

      <Dialog open={!!entry} onClose={() => setEntry(null)} fullWidth maxWidth="sm">
        <DialogTitle>Add a digest to the list</DialogTitle>
        <DialogContent>
          {entry && (
            <Stack spacing={2} sx={{ mt: 1 }}>
              <Typography sx={{ fontSize: 12 }}>
                A digest enters the file by being picked from this list, so that it is written once, here, with what it names. The list is the author's and is not part
                of the workflow.
              </Typography>
              <Pick
                label="Kind of artifact"
                value={entry.kind}
                onChange={(kind) => setEntry({ ...entry, kind })}
                options={[
                  { value: "persona", label: "persona" },
                  { value: "bundle", label: "bundle revision" },
                  { value: "confinement", label: "confinement profile" },
                  { value: "task", label: "task template" },
                ]}
              />
              <TextField label="Digest, 64 lowercase hex" size="small" value={entry.digest} onChange={(e) => setEntry({ ...entry, digest: e.target.value.trim() })} error={!!entry.digest && !/^[0-9a-f]{64}$/.test(entry.digest)} />
              <TextField label="What it names" size="small" value={entry.label} onChange={(e) => setEntry({ ...entry, label: e.target.value })} />
            </Stack>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setEntry(null)}>Cancel</Button>
          <Button
            variant="contained"
            disabled={!entry || !/^[0-9a-f]{64}$/.test(entry.digest) || !entry.label.trim()}
            onClick={() => {
              if (entry) setBook([...book.filter((b) => !(b.digest === entry.digest && b.kind === entry.kind)), { ...entry, label: entry.label.trim() }]);
              setEntry(null);
            }}
          >
            Add to the list
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
}
