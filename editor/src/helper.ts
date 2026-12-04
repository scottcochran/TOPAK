// The page's side of the local helper (ADR-0082 §2 L-3, §5 V-1 to V-4; Proposed). This file decides nothing: it
// asks the origin the page was served from, and reads what comes back. A page served by anything but the helper
// gets no answer, and every bundle check is then shown as not run.

export interface Tree {
  helper: string;
  root: string;
  commit: string | null;
  opa: { how: "binary" | "image" | "none"; release: string; says: string };
  checks: string[];
  writes: boolean;
}

export interface BundleFile {
  path: string;
  sha256: string;
  kind: "source" | "test" | "data" | "other";
}

export interface Bundle {
  dir: string;
  revision: string;
  files: BundleFile[];
  tarball: boolean;
}

export interface Outcome {
  check: string;
  /** Only `clean` is a program that ran and exited 0. `not_run` is never a pass. */
  status: "clean" | "refused" | "not_run";
  summary: string;
  command: string;
  programs: { name: string; sha256: string; note?: string }[];
  dir: string;
  revision: string;
  exit: number | null;
  output: string;
}

const MARK = { "X-Topak-Editor": "1" };

async function ask<T>(path: string, body?: unknown): Promise<T> {
  const r = await fetch(path, {
    method: body === undefined ? "GET" : "POST",
    headers: body === undefined ? MARK : { ...MARK, "Content-Type": "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body),
    cache: "no-store",
    credentials: "omit",
    redirect: "error",
  });
  const text = await r.text();
  let value: unknown;
  try {
    value = JSON.parse(text);
  } catch {
    throw new Error("the page's origin did not answer as the helper does");
  }
  if (!r.ok) throw new Error((value as { error?: string }).error ?? `the helper answered ${r.status}`);
  return value as T;
}

/** The tree the helper reads, or null when the page was not served by the helper. */
export async function probe(): Promise<Tree | null> {
  try {
    const t = await ask<Tree>("api/tree");
    return t && t.helper === "topak-editor-helper" && Array.isArray(t.checks) ? t : null;
  } catch {
    return null;
  }
}

export const readBundle = (dir: string) => ask<Bundle>("api/bundle", { dir });

/** One check on one bundle directory. A request that fails is a check that was not run. */
export async function runCheck(check: string, dir: string, rules: string): Promise<Outcome> {
  try {
    return await ask<Outcome>("api/check", { check, dir, rules: rules.trim() || null });
  } catch (e) {
    return { check, status: "not_run", summary: String(e instanceof Error ? e.message : e), command: "", programs: [], dir, revision: "", exit: null, output: "" };
  }
}
