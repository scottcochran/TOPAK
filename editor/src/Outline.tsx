// The outline: the file's nodes, edges and pins as tables (ADR-0082 §2 L-5; Proposed). Everything the canvas
// draws is listed here, and every edit the canvas offers can be started here from the keyboard.
import { Box, Button, Stack, Table, TableBody, TableCell, TableHead, TableRow, Typography } from "@mui/material";
import type { Selection } from "./Canvas";
import { short } from "./fields";
import { digestUses, guardText, labelOf, resolve, type BookEntry, type Definition } from "./model";

interface Props {
  def: Definition;
  book: BookEntry[];
  selection: Selection;
  select(s: Selection): void;
  addNode(): void;
  addEdge(): void;
}

const cell = { fontSize: 12, py: 0.4, px: 0.75 } as const;

export function Outline({ def, book, selection, select, addNode, addEdge }: Props) {
  const row = (on: boolean) => ({ cursor: "pointer", bgcolor: on ? "action.selected" : undefined });
  const key = (go: () => void) => (e: React.KeyboardEvent) => (e.key === "Enter" || e.key === " ") && (e.preventDefault(), go());
  const uses = digestUses(def);
  return (
    <Stack spacing={1.5}>
      <Box>
        <Stack direction="row" sx={{ alignItems: "center", justifyContent: "space-between" }}>
          <Typography sx={{ fontWeight: 700 }}>Nodes ({Object.keys(def.nodes).length})</Typography>
          <Button size="small" onClick={addNode} data-testid="add-node">
            Add node
          </Button>
        </Stack>
        <Table size="small" aria-label="Nodes">
          <TableHead>
            <TableRow>
              <TableCell sx={cell}>Node</TableCell>
              <TableCell sx={cell}>Seat</TableCell>
              <TableCell sx={cell}>Outcomes</TableCell>
              <TableCell sx={cell}>Marks</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {Object.entries(def.nodes).map(([id, n]) => {
              const go = () => select({ type: "node", id });
              return (
                <TableRow key={id} hover tabIndex={0} onClick={go} onKeyDown={key(go)} sx={row(selection.type === "node" && selection.id === id)}>
                  <TableCell sx={{ ...cell, fontWeight: 700 }}>{id}</TableCell>
                  <TableCell sx={cell}>{n.seat}</TableCell>
                  <TableCell sx={cell}>{(n.outcomes ?? []).join(", ")}</TableCell>
                  <TableCell sx={cell}>
                    {[def.root === id && "root", def.sinks.includes(id) && "sink", n.outward && "outward", n.join === "all" && "join all"].filter(Boolean).join(", ")}
                  </TableCell>
                </TableRow>
              );
            })}
            <TableRow hover tabIndex={0} onClick={() => select({ type: "orchestrator" })} onKeyDown={key(() => select({ type: "orchestrator" }))} sx={row(selection.type === "orchestrator")}>
              <TableCell sx={{ ...cell, fontStyle: "italic" }}>orchestrator</TableCell>
              <TableCell sx={cell} colSpan={3}>
                {def.orchestrator ? def.orchestrator.seat || "seat not set" : "none seated"}
              </TableCell>
            </TableRow>
          </TableBody>
        </Table>
      </Box>

      <Box>
        <Stack direction="row" sx={{ alignItems: "center", justifyContent: "space-between" }}>
          <Typography sx={{ fontWeight: 700 }}>Edges ({Object.keys(def.edges).length})</Typography>
          <Button size="small" onClick={addEdge} disabled={Object.keys(def.nodes).length === 0} data-testid="add-edge">
            Add edge
          </Button>
        </Stack>
        <Table size="small" aria-label="Edges">
          <TableHead>
            <TableRow>
              <TableCell sx={cell}>Edge</TableCell>
              <TableCell sx={cell}>From, to</TableCell>
              <TableCell sx={cell}>Kind</TableCell>
              <TableCell sx={cell}>By</TableCell>
              <TableCell sx={cell}>Guard</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {Object.entries(def.edges).map(([id, e]) => {
              const go = () => select({ type: "edge", id });
              return (
                <TableRow key={id} hover tabIndex={0} onClick={go} onKeyDown={key(go)} sx={row(selection.type === "edge" && selection.id === id)}>
                  <TableCell sx={{ ...cell, fontWeight: 700 }}>{id}</TableCell>
                  <TableCell sx={cell}>
                    {e.from} → {e.to}
                  </TableCell>
                  <TableCell sx={cell}>{e.kind === "chosen" ? "CHOSEN" : e.kind}</TableCell>
                  <TableCell sx={cell}>{e.delivery}</TableCell>
                  <TableCell sx={cell}>{guardText(e.guard)}</TableCell>
                </TableRow>
              );
            })}
          </TableBody>
        </Table>
      </Box>

      <Box>
        <Typography sx={{ fontWeight: 700 }}>Pins ({uses.length})</Typography>
        <Typography sx={{ fontSize: 11, color: "text.secondary" }}>Every digest the file names, and whether the author's list says what it is.</Typography>
        <Table size="small" aria-label="Pins">
          <TableHead>
            <TableRow>
              <TableCell sx={cell}>Where</TableCell>
              <TableCell sx={cell}>Kind</TableCell>
              <TableCell sx={cell}>Digest</TableCell>
              <TableCell sx={cell}>Names</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {uses.map((u, i) => {
              const r = resolve(u.digest, u.kind, book);
              return (
                <TableRow key={i}>
                  <TableCell sx={cell}>{u.where}</TableCell>
                  <TableCell sx={cell}>{u.kind}</TableCell>
                  <TableCell sx={{ ...cell, fontFamily: "ui-monospace, Menlo, Consolas, monospace" }}>{short(u.digest) || "not set"}</TableCell>
                  <TableCell sx={{ ...cell, color: r === "malformed" ? "error.main" : r === "unresolved" ? "warning.dark" : undefined }}>
                    {r === "resolved" ? labelOf(u.digest, u.kind, book) : r === "unresolved" ? "unresolved" : "not a digest"}
                  </TableCell>
                </TableRow>
              );
            })}
          </TableBody>
        </Table>
      </Box>
    </Stack>
  );
}
