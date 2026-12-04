// Form fields shared by the inspector's forms.
import { Box, Checkbox, FormControlLabel, MenuItem, Stack, TextField, Typography } from "@mui/material";
import { useEffect, useState } from "react";
import { resolve, type BookEntry, type Digest, type DigestKind } from "./model";

export const short = (d: unknown) => (typeof d === "string" && d.length > 14 ? `${d.slice(0, 12)}…` : String(d ?? ""));

/** A text field that commits when focus leaves it or Enter is pressed, so a half-typed value is never the file's. */
export function Text(p: {
  label: string;
  value: string;
  onCommit(v: string): void;
  help?: string;
  mono?: boolean;
  multiline?: boolean;
  error?: boolean;
}) {
  const [v, setV] = useState(p.value);
  useEffect(() => setV(p.value), [p.value]);
  const commit = () => v !== p.value && p.onCommit(v);
  return (
    <TextField
      size="small"
      fullWidth
      label={p.label}
      value={v}
      error={p.error}
      helperText={p.help}
      multiline={p.multiline}
      minRows={p.multiline ? 3 : undefined}
      onChange={(e) => setV(e.target.value)}
      onBlur={commit}
      onKeyDown={(e) => e.key === "Enter" && !p.multiline && (e.target as HTMLElement).blur()}
      slotProps={{ htmlInput: { style: p.mono ? { fontFamily: "ui-monospace, Menlo, Consolas, monospace", fontSize: 12 } : undefined } }}
    />
  );
}

export function Num(p: { label: string; value: number; onCommit(v: number): void; help?: string }) {
  return (
    <Text
      label={p.label}
      value={String(p.value ?? "")}
      help={p.help}
      onCommit={(s) => {
        const n = Number(s);
        if (s.trim() !== "" && Number.isInteger(n) && n >= 0) p.onCommit(n);
      }}
    />
  );
}

/** A set of names, written with commas. Kept sorted, as the reference keeps a set. */
export function Names(p: { label: string; value: string[] | undefined; onCommit(v: string[]): void; help?: string }) {
  return (
    <Text
      label={p.label}
      value={(p.value ?? []).join(", ")}
      help={p.help}
      onCommit={(s) => p.onCommit([...new Set(s.split(",").map((x) => x.trim()).filter(Boolean))].sort())}
    />
  );
}

export function Pick<T extends string>(p: {
  label: string;
  value: T | "";
  options: { value: T; label: string }[];
  onChange(v: T): void;
  help?: string;
  testid?: string;
}) {
  const known = p.options.some((o) => o.value === p.value);
  return (
    <TextField
      select
      size="small"
      fullWidth
      label={p.label}
      value={p.value}
      helperText={p.help}
      onChange={(e) => p.onChange(e.target.value as T)}
      slotProps={{ htmlInput: { "data-testid": p.testid } }}
    >
      {!known && (
        <MenuItem value={p.value} disabled>
          {p.value === "" ? "not set" : `${p.value} (not among the choices)`}
        </MenuItem>
      )}
      {p.options.map((o) => (
        <MenuItem key={o.value} value={o.value}>
          {o.label}
        </MenuItem>
      ))}
    </TextField>
  );
}

export function Checks(p: { label: string; all: readonly string[]; value: string[]; onChange(v: string[]): void }) {
  const extra = p.value.filter((v) => !p.all.includes(v));
  return (
    <Box>
      <Typography sx={{ fontSize: 12, color: "text.secondary" }}>{p.label}</Typography>
      <Stack direction="row" sx={{ flexWrap: "wrap" }}>
        {[...p.all, ...extra].map((a) => (
          <FormControlLabel
            key={a}
            label={a}
            control={
              <Checkbox
                size="small"
                checked={p.value.includes(a)}
                onChange={(e) => p.onChange(e.target.checked ? [...p.value, a].sort() : p.value.filter((x) => x !== a))}
              />
            }
          />
        ))}
      </Stack>
    </Box>
  );
}

/**
 * A digest is picked and not typed (ADR-0082 §3 W-3). The choices are the entries of the author's list for this
 * kind of artifact. A value that is not on the list stays as it is and is shown as unresolved, which is not a
 * refusal, or as not a digest, which is.
 */
export function DigestPick(p: { label: string; kind: DigestKind; value: Digest; book: BookEntry[]; onChange(v: Digest): void }) {
  const r = resolve(p.value, p.kind, p.book);
  const options = p.book.filter((b) => b.kind === p.kind);
  const help =
    r === "resolved"
      ? short(p.value)
      : r === "unresolved"
        ? "unresolved: not on the list. It may be promoted where the editor cannot see"
        : p.value
          ? "not a digest: 64 lowercase hex characters name an artifact, and this does not"
          : "not set: pick one from the list";
  return (
    <TextField
      select
      size="small"
      fullWidth
      label={p.label}
      value={p.value ?? ""}
      error={r === "malformed"}
      color={r === "unresolved" ? "warning" : undefined}
      focused={r === "unresolved" ? true : undefined}
      helperText={help}
      onChange={(e) => p.onChange(e.target.value)}
    >
      {r !== "resolved" && (
        <MenuItem value={p.value ?? ""} disabled>
          {p.value ? short(p.value) : "not set"}
        </MenuItem>
      )}
      {options.map((o) => (
        <MenuItem key={o.digest} value={o.digest}>
          {o.label} · {short(o.digest)}
        </MenuItem>
      ))}
    </TextField>
  );
}
