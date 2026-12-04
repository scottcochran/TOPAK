// The canvas: a second view of the file (ADR-0082 §3, §2 L-5; Proposed). Everything drawn here is also in the
// outline's tables and the inspector's forms.
import { Box, Button, Chip, Paper, Stack, Typography } from "@mui/material";
import {
  Background,
  BaseEdge,
  Controls,
  EdgeLabelRenderer,
  Handle,
  MarkerType,
  Position,
  ReactFlow,
  getBezierPath,
  useNodesState,
  useNodesInitialized,
  useReactFlow,
  type Connection,
  type Edge,
  type EdgeProps,
  type Node,
  type NodeProps,
} from "@xyflow/react";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { NODE_H, NODE_W, layout } from "./layout";
import { guardText, kindOf, resolve, type BookEntry, type Definition, type EdgeDef, type NodeDef } from "./model";

export type Selection =
  | { type: "workflow" }
  | { type: "node"; id: string }
  | { type: "edge"; id: string }
  | { type: "orchestrator" };

type SeatingData = { id: string; node: NodeDef; root: boolean; sink: boolean; pins: { unresolved: number; malformed: number } };
type SeatingNode = Node<SeatingData, "seating">;
type GuardedData = { id: string; edge: EdgeDef; nth: number };
type GuardedEdge = Edge<GuardedData, "guarded">;

const mono = { fontFamily: "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" };

function SeatingCard({ data, selected }: NodeProps<SeatingNode>) {
  const n = data.node;
  const list = (xs: unknown) => (Array.isArray(xs) && xs.length ? xs.join(", ") : "none");
  return (
    <Paper
      variant="outlined"
      sx={{
        width: NODE_W,
        minHeight: NODE_H,
        p: 1,
        borderWidth: 2,
        borderColor: selected ? "primary.main" : "grey.500",
        bgcolor: "#fff",
      }}
    >
      <Handle type="target" position={Position.Left} aria-label={`edges into ${data.id}`} />
      <Stack direction="row" spacing={0.5} sx={{ alignItems: "center", mb: 0.5, flexWrap: "wrap" }}>
        <Typography sx={{ fontWeight: 700, fontSize: 15, mr: 0.5 }}>{data.id}</Typography>
        {data.root && <Chip size="small" color="primary" label="root" />}
        {data.sink && <Chip size="small" color="primary" variant="outlined" label="sink" />}
        {n.outward && <Chip size="small" color="warning" label="reaches outward" />}
      </Stack>
      <Typography sx={{ fontSize: 12 }}>
        seat <b>{n.seat || "not set"}</b> · {n.principal || "no principal"}
      </Typography>
      <Typography sx={{ fontSize: 12 }}>may: {list(n.alphabet)}</Typography>
      <Typography sx={{ fontSize: 12 }}>outcomes: {list(n.outcomes)}</Typography>
      <Typography sx={{ fontSize: 12 }}>
        lineage {n.lineage || "not set"} · join {n.join ?? "any"} · rung {n.confinement?.rung ?? "?"}
      </Typography>
      <Typography sx={{ fontSize: 11, color: "text.secondary", ...mono }}>
        bundle {typeof n.bundle === "string" && n.bundle ? n.bundle.slice(0, 12) : "not set"}
      </Typography>
      {(data.pins.malformed > 0 || data.pins.unresolved > 0) && (
        <Typography sx={{ fontSize: 11, color: data.pins.malformed ? "error.main" : "warning.dark" }}>
          pins: {data.pins.malformed ? `${data.pins.malformed} not a digest` : ""}
          {data.pins.malformed && data.pins.unresolved ? ", " : ""}
          {data.pins.unresolved ? `${data.pins.unresolved} unresolved` : ""}
        </Typography>
      )}
      <Handle type="source" position={Position.Right} aria-label={`edges out of ${data.id}`} />
    </Paper>
  );
}

// A chosen edge is dashed, carries the word, and ends in an open diamond. A computed edge is solid with a
// closed arrow. The two differ by shape and by a word, and not by colour (W-1).
function GuardedEdgeView(p: EdgeProps<GuardedEdge>) {
  const e = p.data!.edge;
  const chosen = e.kind === "chosen";
  let path: string, lx: number, ly: number;
  if (p.source === p.target) {
    // A self-loop goes over its node.
    const top = Math.min(p.sourceY, p.targetY) - NODE_H / 2 - 70;
    path = `M ${p.sourceX} ${p.sourceY} C ${p.sourceX + 90} ${top}, ${p.targetX - 90} ${top}, ${p.targetX} ${p.targetY}`;
    lx = (p.sourceX + p.targetX) / 2;
    ly = top + 28;
  } else if (p.targetX < p.sourceX) {
    // An edge that runs back goes under the nodes, so that it is not drawn over the edges that run forward.
    const dy = NODE_H + 40;
    path = `M ${p.sourceX} ${p.sourceY} C ${p.sourceX + 150} ${p.sourceY + dy}, ${p.targetX - 150} ${p.targetY + dy}, ${p.targetX} ${p.targetY}`;
    lx = (p.sourceX + p.targetX) / 2;
    ly = (p.sourceY + p.targetY) / 2 + 0.75 * dy;
  } else {
    [path, lx, ly] = getBezierPath(p);
  }
  // Two edges between the same pair of nodes have the same path. Their labels are stacked, not overlaid.
  ly += p.data!.nth * 38;
  return (
    <>
      <BaseEdge
        id={p.id}
        path={path}
        markerEnd={p.markerEnd}
        style={{ stroke: p.selected ? "#1f4e79" : "#333", strokeWidth: p.selected ? 3 : 2, strokeDasharray: chosen ? "9 6" : undefined }}
      />
      <EdgeLabelRenderer>
        <Box
          className="nodrag nopan"
          sx={{
            position: "absolute",
            transform: `translate(-50%, -50%) translate(${lx}px, ${ly}px)`,
            pointerEvents: "all",
            bgcolor: "#fff",
            border: "1px solid",
            borderStyle: chosen ? "dashed" : "solid",
            borderColor: p.selected ? "primary.main" : "grey.600",
            borderWidth: p.selected ? 2 : 1,
            px: 0.75,
            py: 0.25,
            fontSize: 11,
            lineHeight: 1.35,
            textAlign: "center",
            maxWidth: 210,
            cursor: "pointer",
          }}
        >
          <b>{p.data!.id}</b> · {chosen ? "CHOSEN ◇" : "computed ▸"} · by {e.delivery}
          <br />
          {guardText(e.guard)}
        </Box>
      </EdgeLabelRenderer>
    </>
  );
}

const nodeTypes = { seating: SeatingCard };
const edgeTypes = { guarded: GuardedEdgeView };

interface Props {
  def: Definition;
  book: BookEntry[];
  selection: Selection;
  onSelect(s: Selection): void;
  onConnect(from: string, to: string): void;
}

export function Canvas({ def, book, selection, onSelect, onConnect }: Props) {
  const [nodes, setNodes, onNodesChange] = useNodesState<SeatingNode>([]);
  const flow = useReactFlow();
  const placed = useRef(new Set<string>());

  const tidy = useCallback(async () => {
    const pos = await layout(def);
    placed.current = new Set(Object.keys(pos));
    setNodes((prev) => prev.map((n) => (pos[n.id] ? { ...n, position: pos[n.id] } : n)));
    setFit((n) => n + 1);
  }, [def, setNodes]);

  // The view is fitted only once the nodes that were just placed have been measured.
  // Fitting earlier fits the positions they had before.
  const measured = useNodesInitialized();
  const [fit, setFit] = useState(0);
  useEffect(() => {
    if (!measured || fit === 0) return;
    const frame = requestAnimationFrame(() => void flow.fitView({ padding: "32px", maxZoom: 1, duration: 0 }));
    return () => cancelAnimationFrame(frame);
  }, [measured, fit, flow]);

  // The file is the model. The canvas keeps only where each node sits, and that is not in the file.
  useEffect(() => {
    setNodes((prev) => {
      const old = new Map(prev.map((n) => [n.id, n]));
      return Object.entries(def.nodes).map(([id, node]) => {
        const pins = { unresolved: 0, malformed: 0 };
        for (const [kind, digest] of [
          ["persona", node.persona],
          ["bundle", node.bundle],
          ["confinement", node.confinement?.digest],
          ["task", node.task],
        ] as const) {
          const r = resolve(digest, kind, book);
          if (r !== "resolved") pins[r]++;
        }
        const was = old.get(id);
        return {
          ...(was ?? {}),
          id,
          type: "seating" as const,
          position: was?.position ?? { x: 0, y: 0 },
          selected: selection.type === "node" && selection.id === id,
          data: { id, node, root: def.root === id, sink: def.sinks.includes(id), pins },
        };
      });
    });
    if (Object.keys(def.nodes).some((id) => !placed.current.has(id))) void tidy();
  }, [def, book, selection, setNodes, tidy]);

  const edges = useMemo<GuardedEdge[]>(() => {
    const seen = new Map<string, number>();
    return Object.entries(def.edges)
      .filter(([, e]) => e.from in def.nodes && e.to in def.nodes)
      .map(([id, edge]) => {
        const pair = `${edge.from}\u0000${edge.to}`;
        const nth = seen.get(pair) ?? 0;
        seen.set(pair, nth + 1);
        return {
          id,
          type: "guarded" as const,
          source: edge.from,
          target: edge.to,
          selected: selection.type === "edge" && selection.id === id,
          markerEnd: { type: edge.kind === "chosen" ? MarkerType.Arrow : MarkerType.ArrowClosed, width: 22, height: 22, color: "#333" },
          data: { id, edge, nth },
        };
      });
  }, [def, selection]);

  const dangling = Object.entries(def.edges).filter(([, e]) => !(e.from in def.nodes) || !(e.to in def.nodes));
  const mesh = kindOf(def) === "mesh";

  return (
    <Box sx={{ height: "100%", display: "flex", flexDirection: "column" }}>
      <Stack direction="row" spacing={1} sx={{ p: 1, alignItems: "stretch", borderBottom: 1, borderColor: "divider", bgcolor: "#fff" }}>
        <Box sx={{ flex: 1, minWidth: 0 }}>
          <Typography sx={{ fontWeight: 700 }} data-testid="kind-heading">
            {mesh ? "MESH: cycles allowed, under a voted budget" : "DAG: acyclic, checked at load"}
          </Typography>
          {mesh && (
            <Typography sx={{ fontSize: 12 }}>
              budget: at most <b>{def.budget?.n ?? "not set"}</b> leases, ever
              {def.budget?.per_node && Object.keys(def.budget.per_node).length
                ? ` · per node: ${Object.entries(def.budget.per_node).map(([k, v]) => `${k} ≤ ${v}`).join(", ")}`
                : ""}
            </Typography>
          )}
          <Typography sx={{ fontSize: 11, color: "text.secondary" }}>
            solid ▸ computed: the mechanism fires it · dashed ◇ CHOSEN: an orchestrator picks among enabled ones · drag from a node's right edge to another's left to add an
            edge
          </Typography>
          {dangling.length > 0 && (
            <Typography sx={{ fontSize: 12, color: "error.main" }}>
              not drawn, an end is not a node: {dangling.map(([id]) => id).join(", ")}
            </Typography>
          )}
        </Box>
        <Button size="small" onClick={() => void tidy()} sx={{ alignSelf: "center", whiteSpace: "nowrap" }}>
          Tidy layout
        </Button>
        <Paper
          variant="outlined"
          role="button"
          tabIndex={0}
          onClick={() => onSelect({ type: "orchestrator" })}
          onKeyDown={(e) => (e.key === "Enter" || e.key === " ") && onSelect({ type: "orchestrator" })}
          sx={{ px: 1, py: 0.5, cursor: "pointer", borderWidth: 2, borderStyle: "dashed", borderColor: selection.type === "orchestrator" ? "primary.main" : "grey.500" }}
        >
          <Typography sx={{ fontWeight: 700, fontSize: 13 }}>Orchestrator</Typography>
          {def.orchestrator ? (
            <Typography sx={{ fontSize: 12 }}>
              seat <b>{def.orchestrator.seat || "not set"}</b> · may: {(def.orchestrator.alphabet ?? []).join(", ")}
              <br />
              picks among enabled CHOSEN edges, and enables none
            </Typography>
          ) : (
            <Typography sx={{ fontSize: 12 }}>none seated: every edge is the mechanism's</Typography>
          )}
        </Paper>
      </Stack>
      <Box sx={{ flex: 1, minHeight: 0 }}>
        <ReactFlow
          nodes={nodes}
          edges={edges}
          nodeTypes={nodeTypes}
          edgeTypes={edgeTypes}
          onNodesChange={onNodesChange}
          onConnect={(c: Connection) => c.source && c.target && onConnect(c.source, c.target)}
          onNodeClick={(_, n) => onSelect({ type: "node", id: n.id })}
          onEdgeClick={(_, e) => onSelect({ type: "edge", id: e.id })}
          onPaneClick={() => onSelect({ type: "workflow" })}
          deleteKeyCode={null}
          minZoom={0.2}
          aria-label="The workflow as a graph. The outline lists the same nodes and edges as tables."
        >
          <Background />
          <Controls showInteractive={false} />
        </ReactFlow>
      </Box>
    </Box>
  );
}
