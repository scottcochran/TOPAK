// Where nodes sit on the canvas. Computed, and never part of the file (ADR-0082 §1 E-4, §2 L-1).
import ELK from "elkjs/lib/elk.bundled.js";
import type { Definition } from "./model";

export const NODE_W = 280;
export const NODE_H = 172;

const elk = new ELK();

export async function layout(def: Definition): Promise<Record<string, { x: number; y: number }>> {
  const ids = Object.keys(def.nodes);
  const graph = await elk.layout({
    id: "workflow",
    layoutOptions: {
      "elk.algorithm": "layered",
      "elk.direction": "RIGHT",
      "elk.layered.spacing.nodeNodeBetweenLayers": "190",
      "elk.spacing.nodeNode": "70",
      "elk.layered.cycleBreaking.strategy": "DEPTH_FIRST",
    },
    children: ids.map((id) => ({ id, width: NODE_W, height: NODE_H })),
    edges: Object.entries(def.edges)
      .filter(([, e]) => e.from in def.nodes && e.to in def.nodes && e.from !== e.to)
      .map(([id, e]) => ({ id, sources: [e.from], targets: [e.to] })),
  });
  return Object.fromEntries((graph.children ?? []).map((c) => [c.id, { x: c.x ?? 0, y: c.y ?? 0 }]));
}
