import { CssBaseline, ThemeProvider, createTheme } from "@mui/material";
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "@xyflow/react/dist/style.css";
import { App } from "./App";
import { CANVAS_WINDOW, CanvasWindow } from "./CanvasWindow";
import { instantiate } from "./check";
import wasmUrl from "./generated/topak_editor_check.wasm?url";

// System fonts: the page fetches nothing but its own files.
const theme = createTheme({
  typography: {
    fontFamily: 'system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
    fontSize: 13,
  },
  palette: { primary: { main: "#1f4e79" }, background: { default: "#f4f5f7" } },
  shape: { borderRadius: 4 },
});

const root = createRoot(document.getElementById("root")!);
// The canvas's own window draws what the editor's window sends it. It runs no check, so it loads none.
if (new URLSearchParams(location.search).has(CANVAS_WINDOW)) {
  document.title = "Canvas · TOPAK workflow editor (prototype)";
  root.render(
    <StrictMode>
      <ThemeProvider theme={theme}>
        <CssBaseline />
        <CanvasWindow />
      </ThemeProvider>
    </StrictMode>,
  );
} else {
  fetch(wasmUrl)
    .then((r) => r.arrayBuffer())
    .then(instantiate)
    .then((checker) =>
      root.render(
        <StrictMode>
          <ThemeProvider theme={theme}>
            <CssBaseline />
            <App checker={checker} />
          </ThemeProvider>
        </StrictMode>,
      ),
    )
    .catch((e) => {
      // Without the reference's checks the editor would be showing a file it cannot judge. It does not start.
      root.render(<pre style={{ padding: 16 }}>The reference's checks did not load, so the editor did not start.{"\n"}{String(e)}</pre>);
    });
}
