import react from "@vitejs/plugin-react";
import { defineConfig, type Plugin } from "vite";

// The built page may load its own files and nothing else: no other origin for scripts, styles, images or
// requests (ADR-0082 §2 L-3, Proposed). Emotion writes style elements, so styles are allowed inline. The policy
// is added to the build only, because the development server injects an inline script and a socket of its own.
const CSP =
  "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; " +
  "img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'";

const contentSecurityPolicy = (): Plugin => ({
  name: "topak-editor-csp",
  apply: "build",
  transformIndexHtml: (html) =>
    html.replace("<head>", `<head>\n    <meta http-equiv="Content-Security-Policy" content="${CSP}" />`),
});

export default defineConfig({
  plugins: [react(), contentSecurityPolicy()],
  base: "./",
  server: { host: "127.0.0.1", port: 5173, strictPort: true },
  preview: { host: "127.0.0.1", port: 4173, strictPort: true },
  build: { target: "es2022", sourcemap: false },
});
