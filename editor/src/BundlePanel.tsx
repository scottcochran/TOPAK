// The bundle checks: what the pinned programs say of a bundle directory of the working tree (ADR-0082 §5 V-1 to
// V-5; Proposed). The page runs none of them. The local helper does, and this panel shows what it was told,
// with the revision each result was read on and the digest of each program that produced it.
import { Box, Button, Stack, Table, TableBody, TableCell, TableRow, TextField, Typography } from "@mui/material";
import { useCallback, useEffect, useState } from "react";
import { probe, readBundle, runCheck, type Bundle, type Outcome, type Tree } from "./helper";

const cell = { fontSize: 12, py: 0.5, px: 1, verticalAlign: "top" } as const;
const mono = { fontFamily: "ui-monospace, Menlo, Consolas, monospace", fontSize: 11 } as const;

const ROWS: { id: string; label: string; program: string }[] = [
  { id: "V-1", label: "V-1 · The sources parse and type-check", program: "opa check" },
  { id: "V-2", label: "V-2 · The bundle's own tests pass", program: "opa test" },
  { id: "V-3", label: "V-3 · The allowlist in data.json is well-formed", program: "allowlist::check" },
  { id: "V-4.build", label: "V-4 · The tracked bundle is what the pinned OPA builds", program: "check-bundle.sh" },
  { id: "V-4.engines", label: "V-4 · The linked engine answers as OPA's evaluator does", program: "compare-engines.py --strict" },
];

const short = (d: string) => (d ? `${d.slice(0, 16)}…` : "");

function State({ text, tone }: { text: string; tone: "ok" | "bad" | "none" }) {
  return (
    <Typography component="span" sx={{ fontSize: 12, fontWeight: 700, color: tone === "bad" ? "error.main" : tone === "none" ? "text.secondary" : "success.dark" }}>
      {text}
    </Typography>
  );
}

export function BundlePanel() {
  // undefined: not yet asked. null: the page was not served by the helper.
  const [tree, setTree] = useState<Tree | null | undefined>(undefined);
  const [dir, setDir] = useState("policies");
  const [rules, setRules] = useState("");
  const [bundle, setBundle] = useState<Bundle | null>(null);
  const [bundleError, setBundleError] = useState("");
  const [results, setResults] = useState<Record<string, Outcome>>({});
  const [running, setRunning] = useState("");

  const read = useCallback(async (d: string) => {
    try {
      setBundle(await readBundle(d));
      setBundleError("");
    } catch (e) {
      setBundle(null);
      setBundleError(String(e instanceof Error ? e.message : e));
    }
  }, []);

  useEffect(() => {
    void probe().then(setTree);
  }, []);
  useEffect(() => {
    if (!tree) return;
    void read(dir);
    // The files are edited elsewhere, so the revision is read again when the author comes back to the page.
    const again = () => void read(dir);
    window.addEventListener("focus", again);
    return () => window.removeEventListener("focus", again);
  }, [tree, dir, read]);

  const checkAll = async () => {
    setResults({});
    for (const row of ROWS) {
      setRunning(row.id);
      const outcome = await runCheck(row.id, dir, rules);
      setResults((r) => ({ ...r, [row.id]: outcome }));
    }
    setRunning("");
    await read(dir);
  };

  const result = (id: string) => {
    if (tree === undefined) return <State text="NOT RUN" tone="none" />;
    if (tree === null) return <><State text="NOT RUN" tone="none" /> this page was not served by the local helper, and a page runs no program</>;
    if (running === id) return <><State text="RUNNING" tone="none" /> not a result yet</>;
    const o = results[id];
    if (!o) return <><State text="NOT RUN" tone="none" /> {running ? "waiting for the check before it" : "not asked for"}</>;
    // A check that was not run said nothing of any revision, so there is nothing of it to go stale.
    const stale = o.status !== "not_run" && !!bundle && !!o.revision && o.revision !== bundle.revision;
    return (
      <>
        {o.status === "clean" ? <State text="exited 0" tone="ok" /> : o.status === "refused" ? <State text={`REFUSED${o.exit === null ? "" : `, exit ${o.exit}`}`} tone="bad" /> : <State text="NOT RUN" tone="none" />}{" "}
        {o.summary}
        {stale && (
          <Box sx={{ color: "error.main", fontWeight: 700 }} data-testid={`stale-${id}`}>
            STALE: this is a result for revision {short(o.revision)}, and the directory is now {short(bundle.revision)}
          </Box>
        )}
        {(o.command || o.programs.length > 0) && (
          <details>
            <summary style={{ cursor: "pointer", color: "#555" }}>
              what ran{o.revision ? `, on revision ${short(o.revision)}` : ""}
            </summary>
            {o.command && <Box sx={mono}>{o.command}</Box>}
            {o.programs.map((p) => (
              <Box key={p.name} sx={mono}>
                {short(p.sha256)} {p.name}
                {p.note ? ` (${p.note})` : ""}
              </Box>
            ))}
            {o.output && (
              <Box component="pre" sx={{ ...mono, m: 0, mt: 0.5, p: 0.5, bgcolor: "#f6f6f6", maxHeight: 220, overflow: "auto", whiteSpace: "pre-wrap" }}>
                {o.output}
              </Box>
            )}
          </details>
        )}
      </>
    );
  };

  return (
    <Box data-testid="bundle-panel">
      <Typography sx={{ fontWeight: 700 }}>Bundle checks</Typography>
      {tree ? (
        <>
          <Typography sx={{ fontSize: 12 }} data-testid="helper-tree">
            The local helper reads <span style={mono}>{tree.root}</span>
            {tree.commit ? <> at commit {tree.commit.slice(0, 7)}</> : null}. It writes nothing there. OPA {tree.opa.release}: {tree.opa.how === "none" ? "NOT AVAILABLE. " : ""}
            {tree.opa.says}.
          </Typography>
          <Stack direction="row" spacing={1} sx={{ my: 1, alignItems: "center" }}>
            <TextField size="small" label="Bundle directory" value={dir} onChange={(e) => setDir(e.target.value)} disabled={!!running} sx={{ width: 220 }} />
            <TextField size="small" label="Issued rules, for V-3 (optional)" value={rules} onChange={(e) => setRules(e.target.value)} disabled={!!running} sx={{ width: 300 }} />
            <Button variant="outlined" size="small" onClick={() => void checkAll()} disabled={!!running || !bundle} data-testid="check-bundle">
              Check the bundle
            </Button>
          </Stack>
          <Typography sx={{ fontSize: 12 }} data-testid="bundle-revision">
            {bundle ? (
              <>
                <b>{bundle.dir}</b> is revision <span style={mono}>{bundle.revision}</span>, over {bundle.files.filter((f) => f.kind === "source" || f.kind === "data").length} files (
                {bundle.files.filter((f) => f.kind === "test").length} test files are not in it). {bundle.tarball ? "A tarball is tracked for it." : "No tarball is tracked for it, so V-4 has nothing to compare."}
              </>
            ) : (
              <State text={bundleError || "reading the directory"} tone={bundleError ? "bad" : "none"} />
            )}
          </Typography>
        </>
      ) : (
        <Typography sx={{ fontSize: 12 }} data-testid="helper-tree">
          {tree === null ? "No local helper is serving this page. Start it with npm run helper, and open the address it prints." : "Asking for the local helper."}
        </Typography>
      )}
      <Table size="small" aria-label="Bundle checks">
        <TableBody>
          {ROWS.map((row) => (
            <TableRow key={row.id}>
              <TableCell sx={{ ...cell, width: 330 }}>
                {row.label}
                <br />
                <code>{row.program}</code>
              </TableCell>
              <TableCell sx={cell} data-testid={`check-${row.id}`}>
                {result(row.id)}
              </TableCell>
            </TableRow>
          ))}
          <TableRow>
            <TableCell sx={cell}>V-5 · Totality, non-vacuity and discrimination</TableCell>
            <TableCell sx={cell} data-testid="check-V-5">
              <State text="NOT RUN" tone="none" /> no program in the tree runs these gates on a bundle
            </TableCell>
          </TableRow>
        </TableBody>
      </Table>
      <Typography sx={{ fontSize: 11, color: "text.secondary", mt: 0.5 }}>
        Each line is what a program of the tree said when the helper started it, and no more. "Exited 0" is the author's own reading and not gate evidence. The engine comparison is asked with{" "}
        <code>--strict</code>, so an error at the linked engine is a refusal here whichever way OPA's evaluator decided.
      </Typography>
    </Box>
  );
}
