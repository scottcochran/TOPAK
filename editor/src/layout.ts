// Where nodes sit on the canvas. Computed, and never part of the file (ADR-0082 §1 E-4, §2 L-1).
import { Graph, layout as dagreLayout } from "@dagrejs/dagre";
import type { Definition } from "./model";

export const NODE_W = 280;
export const NODE_H = 172;

// Layers run left to right. A cycle is broken by dagre for the layout alone: the edge is still drawn as it is
// in the file. Nodes and edges are given in the file's order, so that the same file is laid out the same way.
export async function layout(def: Definition): Promise<Record<string, { x: number; y: number }>> {
  const g = new Graph({ multigraph: true });
  g.setGraph({ rankdir: "LR", ranksep: 190, nodesep: 70, marginx: 12, marginy: 12 });
  g.setDefaultEdgeLabel(() => ({}));
  for (const id of Object.keys(def.nodes)) g.setNode(id, { width: NODE_W, height: NODE_H });
  for (const [id, e] of Object.entries(def.edges)) {
    if (e.from in def.nodes && e.to in def.nodes && e.from !== e.to) g.setEdge(e.from, e.to, {}, id);
  }
  dagreLayout(g);
  // dagre gives a node's centre, and the canvas wants its top left corner.
  return Object.fromEntries(
    g.nodes().map((id) => {
      const n = g.node(id);
      return [id, { x: n.x - NODE_W / 2, y: n.y - NODE_H / 2 }];
    }),
  );
}
