// The canvas: a second view of the file (ADR-0082 §3, §2 L-5; Proposed). Everything drawn here is also in the
// outline's tables and the inspector's forms.
import { Box, Button, Chip, Dialog, DialogContent, DialogTitle, Divider, ListItemText, Menu, MenuItem, Paper, Stack, Table, TableBody, TableCell, TableRow, Typography } from "@mui/material";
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
import { useCallback, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { NODE_H, NODE_W, layout } from "./layout";
import { guardText, kindOf, resolve, type BookEntry, type Command, type Definition, type EdgeDef, type NodeDef, type Selection } from "./model";

export type { Selection };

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
          data-edge={p.data!.id}
          sx={{
            position: "absolute",
            transform: `translate(-50%, -50%) translate(${lx}px, ${ly}px)`,
            pointerEvents: "all",
            // Above the line of a selected edge, which the library lifts over the labels.
            zIndex: 1001,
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
  // An edit asked for from the menu or the keys. The canvas makes none itself: the editor's window applies it.
  onCommand(c: Command): void;
  can: { undo: boolean; redo: boolean };
  // Where the nodes sat when the canvas was last shown, in this window or another. Read once, when the canvas
  // is first drawn, so that moving the canvas between windows keeps what the author arranged.
  places?: Places;
  onPlaces?(p: Places): void;
  // The button that moves the canvas to its own window, or back.
  windowControl?: ReactNode;
  // Whether the canvas takes the keys as soon as it is drawn: so in its own window, where there is nothing else.
  focused?: boolean;
}

export type Places = Record<string, { x: number; y: number }>;
type Point = { x: number; y: number };
type KeyLike = Pick<KeyboardEvent, "key" | "metaKey" | "ctrlKey" | "altKey" | "shiftKey" | "target" | "preventDefault" | "stopPropagation">;
type MenuAt = Point & { on: { type: "pane"; at: Point } | { type: "node"; id: string; before: Selection } | { type: "edge"; id: string } };

const MAC = typeof navigator !== "undefined" && /Mac|iPhone|iPad/.test(navigator.platform);
const KEY = {
  node: "N",
  edge: "E",
  remove: MAC ? "⌫" : "Del",
  root: "R",
  sink: "S",
  outward: "O",
  kind: "K",
  tidy: "T",
  fit: "F",
  undo: MAC ? "⌘Z" : "Ctrl+Z",
  redo: MAC ? "⇧⌘Z" : "Ctrl+Y",
  menu: MAC ? "right click" : "right click, or Shift+F10",
  keys: "?",
};
// The whole list, as the canvas shows it. Every edit here can also be made from the outline and the forms.
const KEYS: [string, string][] = [
  [KEY.node, "Add a node, under the pointer"],
  [KEY.edge, "Start an edge from the selected node, then pick the node it goes to"],
  ["Delete, Backspace", "Delete the selected node, with its edges, or the selected edge"],
  [KEY.root, "Make the selected node the root"],
  [KEY.sink, "Mark the selected node as a sink, or take the mark away"],
  [KEY.outward, "Mark the selected node as reaching outward, or take the mark away"],
  [KEY.kind, "Change the selected edge between computed and chosen"],
  [KEY.undo, "Undo the last edit to the file"],
  [KEY.redo, "Redo it"],
  [KEY.tidy, "Tidy the layout"],
  [KEY.fit, "Fit the whole graph in view"],
  ["Enter", "Select the node the keyboard is on"],
  ["Arrows", "Move the selected node"],
  ["Esc", "Give up an edge that was started, or select the workflow"],
  [KEY.menu, "The menu for what is under the pointer, or for the selection"],
  [KEY.keys, "This list"],
];

export function Canvas({ def, book, selection, onSelect, onCommand, can, places, onPlaces, windowControl, focused }: Props) {
  const [nodes, setNodes, onNodesChange] = useNodesState<SeatingNode>([]);
  const flow = useReactFlow();
  const first = useRef<Places>(places ?? {});
  const placed = useRef(new Set<string>(Object.keys(first.current)));
  // Where each node was last seen, so that a node an undo brings back sits where it was.
  const last = useRef<Places>({ ...first.current });
  // Where the next new node goes: the place the author asked for it.
  const wanted = useRef<Point | null>(null);
  const frame = useRef<HTMLDivElement>(null);
  const pointer = useRef<Point | null>(null);
  const [menu, setMenu] = useState<MenuAt | null>(null);
  const [keys, setKeys] = useState(false);
  // The node an edge was started from, until the author picks where it goes.
  const [linking, setLinking] = useState<string | null>(null);

  const tidy = useCallback(async () => {
    const pos = await layout(def);
    placed.current = new Set(Object.keys(pos));
    setNodes((prev) => prev.map((n) => (pos[n.id] ? { ...n, position: pos[n.id] } : n)));
    setFit((n) => n + 1);
  }, [def, setNodes]);

  // The view is fitted only once the nodes that were just placed have been measured.
  // Fitting earlier fits the positions they had before.
  const measured = useNodesInitialized();
  const [fit, setFit] = useState(() => (placed.current.size ? 1 : 0));
  // Once for each layout, and not again when a node added by hand is measured: that would move the view under
  // the author's pointer.
  const fitted = useRef(0);
  useEffect(() => {
    if (!measured || fit === fitted.current) return;
    const frame = requestAnimationFrame(() => {
      fitted.current = fit;
      void flow.fitView({ padding: "32px", maxZoom: 1, duration: 0 });
    });
    return () => cancelAnimationFrame(frame);
  }, [measured, fit, flow]);

  // The file is the model. The canvas keeps only where each node sits, and that is not in the file.
  useEffect(() => {
    const gone = [...placed.current].filter((id) => !(id in def.nodes));
    const come = Object.keys(def.nodes).filter((id) => !placed.current.has(id));
    for (const id of gone) placed.current.delete(id);
    // One node gone and one come in the same edit is a rename, or the undo of one: the node stays where it sat.
    const renamed = gone.length === 1 && come.length === 1 ? last.current[gone[0]] : undefined;
    // A node that is new to the canvas goes where the author asked for it, or where it last sat. Only a node
    // with neither has the layout computed again, for every node.
    const given: Places = {};
    for (const id of come) {
      const at = wanted.current ?? renamed ?? last.current[id];
      wanted.current = null;
      if (at) {
        given[id] = at;
        placed.current.add(id);
      }
    }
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
          position: was?.position ?? given[id] ?? first.current[id] ?? { x: 0, y: 0 },
          selected: selection.type === "node" && selection.id === id,
          data: { id, node, root: def.root === id, sink: def.sinks.includes(id), pins },
        };
      });
    });
    if (Object.keys(def.nodes).some((id) => !placed.current.has(id))) void tidy();
  }, [def, book, selection, setNodes, tidy]);

  // Where the nodes sit is reported once a drag has ended, and not while it runs.
  useEffect(() => {
    if (!nodes.length || nodes.some((n) => n.dragging)) return;
    const now = Object.fromEntries(nodes.filter((n) => placed.current.has(n.id)).map((n) => [n.id, n.position]));
    Object.assign(last.current, now);
    onPlaces?.(now);
  }, [nodes, onPlaces]);

  useEffect(() => {
    if (focused) frame.current?.focus({ preventScroll: true });
  }, [focused]);
  // Deleting the node the keyboard was on leaves the keyboard nowhere, and so does closing a menu that was
  // opened from it. While the canvas was the last thing the author used, a key that arrives nowhere is the
  // canvas's: an undo above all.
  const held = useRef(!!focused);
  const onKey = useRef<(e: KeyLike, nowhere?: boolean) => void>(() => {});
  useEffect(() => {
    const doc = frame.current?.ownerDocument;
    if (!doc) return;
    const key = (e: KeyboardEvent) => {
      if (e.target !== doc.body || !held.current) return;
      frame.current?.focus({ preventScroll: true });
      onKey.current(e, true);
    };
    const press = (e: PointerEvent) => {
      const on = e.target as Element | null;
      if (on && !frame.current?.contains(on) && !on.closest?.(".MuiPopover-root, .MuiDialog-root")) held.current = false;
    };
    doc.addEventListener("keydown", key);
    doc.addEventListener("pointerdown", press, true);
    return () => {
      doc.removeEventListener("keydown", key);
      doc.removeEventListener("pointerdown", press, true);
    };
  }, []);
  useEffect(() => {
    if (linking && !(linking in def.nodes)) setLinking(null);
  }, [linking, def]);

  // ---- what the menu and the keys do ----
  const addNodeAt = (screen: Point | null) => {
    const box = frame.current?.getBoundingClientRect();
    const p = screen ?? (box ? { x: box.left + box.width / 2, y: box.top + box.height / 2 } : null);
    if (p) {
      const at = flow.screenToFlowPosition(p);
      wanted.current = { x: at.x - NODE_W / 2, y: at.y - NODE_H / 2 };
    }
    onCommand({ type: "add-node" });
  };
  // A click on a node selects it, or ends the edge that was started.
  const pickNode = (id: string) => {
    if (linking) {
      onCommand({ type: "connect", from: linking, to: id });
      setLinking(null);
    } else onSelect({ type: "node", id });
  };
  // A command that can take a node off the page is sent with the keyboard on the canvas and not on the node,
  // so that the next key still has somewhere to go.
  const send = (c: Command) => {
    if (c.type === "remove-node" || c.type === "undo" || c.type === "redo") frame.current?.focus({ preventScroll: true });
    onCommand(c);
  };
  const remove = (s: Selection) => {
    if (s.type === "node") send({ type: "remove-node", id: s.id });
    else if (s.type === "edge") send({ type: "remove-edge", id: s.id });
  };
  const fitView = () => void flow.fitView({ padding: "32px", maxZoom: 1, duration: 0 });
  const openMenu = (e: { preventDefault(): void; clientX: number; clientY: number }, on: MenuAt["on"]) => {
    e.preventDefault();
    setMenu({ x: e.clientX, y: e.clientY, on });
  };
  const menuForNode = (e: Parameters<typeof openMenu>[0], id: string) => {
    openMenu(e, { type: "node", id, before: selection });
    onSelect({ type: "node", id });
  };
  const menuForEdge = (e: Parameters<typeof openMenu>[0], id: string) => {
    openMenu(e, { type: "edge", id });
    onSelect({ type: "edge", id });
  };

  const onKeyDown = (e: KeyLike, nowhere = false) => {
    // Keys pressed in the menu or the list of keys are theirs. React hands them up here all the same.
    if (menu || keys || (!nowhere && !frame.current?.contains(e.target as Element))) return;
    const k = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    const done = () => (e.preventDefault(), e.stopPropagation());
    if (e.metaKey || e.ctrlKey) {
      if (e.altKey) return;
      if (k === "z") return done(), send({ type: e.shiftKey ? "redo" : "undo" });
      if (k === "y") return done(), send({ type: "redo" });
      return;
    }
    if (e.altKey) return;
    const node = selection.type === "node" ? selection.id : null;
    const edge = selection.type === "edge" ? selection.id : null;
    if (k === "Enter" || k === " ") {
      const on = (e.target as Element).closest?.(".react-flow__node")?.getAttribute("data-id");
      if (on) return done(), pickNode(on);
      return;
    }
    if (k === "Escape") return done(), linking ? setLinking(null) : onSelect({ type: "workflow" });
    if (k === "?") return done(), setKeys(true);
    if (k === "n") return done(), addNodeAt(pointer.current);
    if (k === "t") return done(), void tidy();
    if (k === "f") return done(), fitView();
    if (k === "Delete" || k === "Backspace") return done(), remove(selection);
    if (node) {
      if (k === "e") return done(), setLinking(node);
      if (k === "r") return done(), onCommand({ type: "root", id: node });
      if (k === "s") return done(), onCommand({ type: "sink", id: node });
      if (k === "o") return done(), onCommand({ type: "outward", id: node });
    }
    if (edge && k === "k") return done(), onCommand({ type: "edge-kind", id: edge });
  };

  onKey.current = onKeyDown;

  // An edge's label is not part of the edge the library draws, so a click on it is read here.
  const labelOf = (t: EventTarget) => (t as Element).closest?.("[data-edge]")?.getAttribute("data-edge");
  // The menu asked for from the keyboard has no pointer: it is the menu for the selection.
  const menuForSelection = (e: React.MouseEvent) => {
    if (e.defaultPrevented) return;
    const label = labelOf(e.target);
    if (label) return menuForEdge(e, label);
    const box = frame.current!.getBoundingClientRect();
    const mid = { x: box.left + box.width / 2, y: box.top + box.height / 2 };
    const at = { preventDefault: () => e.preventDefault(), clientX: mid.x, clientY: mid.y };
    if (selection.type === "node") menuForNode(at, selection.id);
    else if (selection.type === "edge") menuForEdge(at, selection.id);
    else openMenu(at, { type: "pane", at: mid });
  };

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
            edge · right click for a menu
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
        <Button size="small" onClick={() => setKeys(true)} sx={{ alignSelf: "center", whiteSpace: "nowrap" }} data-testid="canvas-keys">
          Keys
        </Button>
        {windowControl}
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
      <Box
        ref={frame}
        tabIndex={0}
        aria-keyshortcuts="N E R S O K T F Delete Backspace Escape Control+Z Meta+Z"
        // Before the library's own keys: its Esc takes the keyboard off the node and leaves it nowhere.
        onKeyDownCapture={onKeyDown}
        onFocus={() => (held.current = true)}
        onBlur={(e) => {
          const to = e.relatedTarget as Element | null;
          if (to && !frame.current?.contains(to) && !to.closest(".MuiPopover-root, .MuiDialog-root")) held.current = false;
        }}
        onMouseMove={(e) => (pointer.current = { x: e.clientX, y: e.clientY })}
        onMouseLeave={() => (pointer.current = null)}
        onClick={(e) => {
          const label = labelOf(e.target);
          if (label) onSelect({ type: "edge", id: label });
        }}
        onContextMenu={menuForSelection}
        sx={{ flex: 1, minHeight: 0, position: "relative", "&:focus-visible": { outline: "2px solid", outlineColor: "primary.main", outlineOffset: -2 } }}
        data-testid="canvas-frame"
      >
        <ReactFlow
          nodes={nodes}
          edges={edges}
          nodeTypes={nodeTypes}
          edgeTypes={edgeTypes}
          onNodesChange={onNodesChange}
          onConnect={(c: Connection) => c.source && c.target && onCommand({ type: "connect", from: c.source, to: c.target })}
          onNodeClick={(_, n) => pickNode(n.id)}
          onEdgeClick={(_, e) => onSelect({ type: "edge", id: e.id })}
          onPaneClick={() => (linking ? setLinking(null) : onSelect({ type: "workflow" }))}
          onPaneContextMenu={(e) => openMenu(e, { type: "pane", at: { x: e.clientX, y: e.clientY } })}
          onNodeContextMenu={(e, n) => menuForNode(e, n.id)}
          onEdgeContextMenu={(e, edge) => menuForEdge(e, edge.id)}
          deleteKeyCode={null}
          minZoom={0.2}
          aria-label="The workflow as a graph. The outline lists the same nodes and edges as tables."
        >
          <Background />
          <Controls showInteractive={false} />
        </ReactFlow>
        {linking && (
          <Paper elevation={3} sx={{ position: "absolute", top: 8, left: "50%", transform: "translateX(-50%)", px: 1.5, py: 0.5, zIndex: 5 }} data-testid="linking">
            <Typography sx={{ fontSize: 12 }}>
              An edge from <b>{linking}</b>: pick the node it goes to, <b>{linking}</b> itself for a loop. Esc gives it up.
            </Typography>
          </Paper>
        )}
      </Box>

      <Menu
        open={!!menu}
        onClose={() => setMenu(null)}
        anchorReference="anchorPosition"
        anchorPosition={menu ? { top: menu.y, left: menu.x } : undefined}
        slotProps={{ list: { dense: true, "aria-label": "Canvas menu" }, root: { onContextMenu: (e: React.MouseEvent) => (e.preventDefault(), setMenu(null)) } }}
        onClick={() => setMenu(null)}
      >
        {menu && menuItems(menu)}
      </Menu>

      <Dialog open={keys} onClose={() => setKeys(false)} maxWidth="sm" fullWidth>
        <DialogTitle>Keys in the canvas</DialogTitle>
        <DialogContent>
          <Typography sx={{ fontSize: 12, mb: 1 }}>They act when the canvas has the keyboard: click it, or tab to it. Each edit can also be made from the outline and the forms.</Typography>
          <Table size="small" aria-label="Keys in the canvas">
            <TableBody>
              {KEYS.map(([k, what]) => (
                <TableRow key={k}>
                  <TableCell sx={{ fontSize: 12, fontWeight: 700, whiteSpace: "nowrap", ...mono }}>{k}</TableCell>
                  <TableCell sx={{ fontSize: 12 }}>{what}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </DialogContent>
      </Dialog>
    </Box>
  );

  function menuItems(m: MenuAt) {
    const item = (label: string, key: string | null, run: () => void, opts: { disabled?: boolean; danger?: boolean } = {}) => (
      <MenuItem key={label} onClick={run} disabled={opts.disabled} sx={opts.danger ? { color: "error.main" } : undefined}>
        <ListItemText>{label}</ListItemText>
        {key && <Typography sx={{ ml: 3, fontSize: 11, color: "text.secondary", ...mono }}>{key}</Typography>}
      </MenuItem>
    );
    const history = [
      <Divider key="d-history" />,
      item("Undo", KEY.undo, () => send({ type: "undo" }), { disabled: !can.undo }),
      item("Redo", KEY.redo, () => send({ type: "redo" }), { disabled: !can.redo }),
    ];
    if (m.on.type === "node" && def.nodes[m.on.id]) {
      const id = m.on.id;
      const n = def.nodes[id];
      const from = m.on.before.type === "node" && m.on.before.id !== id && m.on.before.id in def.nodes ? m.on.before.id : null;
      const touching = Object.values(def.edges).filter((e) => e.from === id || e.to === id).length;
      return [
        item(`Add an edge from ${id}…`, KEY.edge, () => setLinking(id)),
        from && item(`Add an edge from ${from} to ${id}`, null, () => onCommand({ type: "connect", from, to: id })),
        <Divider key="d-marks" />,
        item(def.root === id ? `${id} is the root` : `Make ${id} the root`, KEY.root, () => onCommand({ type: "root", id }), { disabled: def.root === id }),
        item(def.sinks.includes(id) ? "No longer a sink" : "Mark as a sink", KEY.sink, () => onCommand({ type: "sink", id })),
        item(n.outward ? "No longer reaches outward" : "Mark as reaching outward", KEY.outward, () => onCommand({ type: "outward", id })),
        <Divider key="d-remove" />,
        item(`Delete node ${id}${touching ? ` and its ${touching} edge${touching === 1 ? "" : "s"}` : ""}`, KEY.remove, () => send({ type: "remove-node", id }), { danger: true }),
        ...history,
      ];
    }
    if (m.on.type === "edge" && def.edges[m.on.id]) {
      const id = m.on.id;
      const chosen = def.edges[id].kind === "chosen";
      return [
        item(chosen ? "Make it computed: the mechanism fires it" : "Make it chosen: an orchestrator picks it", KEY.kind, () => onCommand({ type: "edge-kind", id })),
        <Divider key="d-remove" />,
        item(`Delete edge ${id}`, KEY.remove, () => onCommand({ type: "remove-edge", id }), { danger: true }),
        ...history,
      ];
    }
    const at = m.on.type === "pane" ? m.on.at : null;
    return [
      item("Add a node here", KEY.node, () => addNodeAt(at)),
      item("Tidy layout", KEY.tidy, () => void tidy()),
      item("Fit the graph in view", KEY.fit, fitView),
      ...history,
      <Divider key="d-keys" />,
      item("Keys in the canvas…", KEY.keys, () => setKeys(true)),
    ];
  }
}
