// The canvas in a window of its own (ADR-0082 §3, Proposed). It is a view and holds nothing: the editor's window
// sends it the file on every change, and it sends back what the person picked or moved and the edit they asked for. It opens no
// file, saves none, and makes no request. Closing it, or its Dock button, puts the canvas back in the editor.
import { Alert, Box, Button, Typography } from "@mui/material";
import { ReactFlowProvider } from "@xyflow/react";
import { useCallback, useEffect, useState } from "react";
import { Canvas, type Places } from "./Canvas";
import type { BookEntry, Command, Definition, Selection } from "./model";

// The query that makes the page this window: index.html?canvas.
export const CANVAS_WINDOW = "canvas";

export type ToCanvas = { type: "state"; def: Definition | null; book: BookEntry[]; selection: Selection; canvasKey: number; places: Places; can: { undo: boolean; redo: boolean } };
export type FromCanvas =
  | { type: "ready" }
  | { type: "select"; selection: Selection }
  | { type: "command"; command: Command }
  | { type: "places"; places: Places }
  | { type: "dock" };

const editor = (): Window | null => (window.opener && !window.opener.closed ? window.opener : null);
const say = (m: FromCanvas) => editor()?.postMessage(m, location.origin);

export function CanvasWindow() {
  const [state, setState] = useState<ToCanvas | null>(null);
  const [alone, setAlone] = useState(() => !editor());

  useEffect(() => {
    const hear = (e: MessageEvent<ToCanvas>) => {
      if (e.source !== window.opener || e.origin !== location.origin) return;
      if (e.data.type === "state") setState(e.data);
    };
    window.addEventListener("message", hear);
    say({ type: "ready" });
    // Without the editor's window there is no file to show.
    const watch = setInterval(() => !editor() && setAlone(true), 300);
    return () => {
      clearInterval(watch);
      window.removeEventListener("message", hear);
    };
  }, []);

  const onSelect = useCallback((selection: Selection) => say({ type: "select", selection }), []);
  const onCommand = useCallback((command: Command) => say({ type: "command", command }), []);
  const onPlaces = useCallback((places: Places) => say({ type: "places", places }), []);

  if (alone)
    return (
      <Box sx={{ p: 2 }} data-testid="canvas-alone">
        <Typography sx={{ fontWeight: 700 }}>No editor window is open for this canvas</Typography>
        <Typography sx={{ fontSize: 12 }}>This page draws the file an editor window holds. Open the editor, and undock the canvas from there.</Typography>
      </Box>
    );

  return (
    <Box sx={{ height: "100vh", display: "flex", flexDirection: "column" }}>
      <Alert severity="warning" icon={false} sx={{ borderRadius: 0, py: 0, fontSize: 12 }} data-testid="draft-banner">
        <b>Draft.</b> The canvas of the file open in the editor's window. A vote is cast on the digest and the gate's evidence, and not on this picture.
      </Alert>
      <Box component="main" sx={{ flex: 1, minHeight: 0 }}>
        {!state ? (
          <Typography sx={{ p: 2, fontSize: 12 }}>Waiting for the editor's window.</Typography>
        ) : !state.def ? (
          <Typography sx={{ p: 2, fontSize: 12 }} data-testid="canvas-not-drawable">
            The file open in the editor is not one it can draw. Its text is shown there.
          </Typography>
        ) : (
          <ReactFlowProvider key={state.canvasKey}>
            <Canvas
              def={state.def}
              book={state.book}
              selection={state.selection}
              onSelect={onSelect}
              onCommand={onCommand}
              can={state.can}
              focused
              places={state.places}
              onPlaces={onPlaces}
              windowControl={
                <Button size="small" onClick={() => say({ type: "dock" })} sx={{ alignSelf: "center", whiteSpace: "nowrap" }} data-testid="dock-canvas">
                  Dock
                </Button>
              }
            />
          </ReactFlowProvider>
        )}
      </Box>
    </Box>
  );
}
