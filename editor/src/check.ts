// The page's side of the reference's checks (ADR-0082 §2 L-4, Proposed). This file decides nothing: it copies two
// strings into the module's memory, calls `tk_inspect`, and reads the JSON that comes back.

export interface Report {
  /** `workflow_artifact` of the bytes given. */
  digest: string;
  parsed: boolean;
  parse_error: string | null;
  /** The definition as the reference's `canonical_json` writes it, and those bytes' artifact digest. */
  canonical: string | null;
  canonical_digest: string | null;
  /** `Definition::check` ran. False means not run, and never means passed. */
  checked: boolean;
  rules_error: string | null;
  errors: string[];
}

export interface Checker {
  inspect(workflow: string, rules: string): Report;
}

interface Exports {
  memory: WebAssembly.Memory;
  tk_alloc(len: number): number;
  tk_free(ptr: number, len: number): void;
  tk_inspect(wp: number, wl: number, rp: number, rl: number): number;
}

export async function instantiate(module: BufferSource): Promise<Checker> {
  // No imports: the module reaches nothing outside its own memory.
  const { instance } = await WebAssembly.instantiate(module, {});
  const x = instance.exports as unknown as Exports;
  const enc = new TextEncoder();
  const dec = new TextDecoder("utf-8", { fatal: true });

  const put = (text: string): [number, number] => {
    const bytes = enc.encode(text);
    const ptr = x.tk_alloc(bytes.length);
    new Uint8Array(x.memory.buffer, ptr, bytes.length).set(bytes);
    return [ptr, bytes.length];
  };

  return {
    inspect(workflow, rules) {
      const [wp, wl] = put(workflow);
      const [rp, rl] = put(rules);
      const out = x.tk_inspect(wp, wl, rp, rl);
      const len = new DataView(x.memory.buffer).getUint32(out, true);
      const json = dec.decode(new Uint8Array(x.memory.buffer, out + 4, len));
      x.tk_free(out, len + 4);
      x.tk_free(wp, wl);
      x.tk_free(rp, rl);
      const report = JSON.parse(json);
      if (report.fatal) throw new Error(report.fatal);
      return report as Report;
    },
  };
}
