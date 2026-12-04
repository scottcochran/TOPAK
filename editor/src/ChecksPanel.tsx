// What the reference says of the file, and what the editor cannot say (ADR-0082 §5, §3 W-5; Proposed).
import { Alert, Box, Stack, Table, TableBody, TableCell, TableRow, Typography } from "@mui/material";
import type { Report } from "./check";
import reference from "./generated/reference.json";
import { digestUses, resolve, type BookEntry, type Definition } from "./model";

interface Props {
  report: Report;
  def: Definition | null;
  book: BookEntry[];
  opened: { name: string; digest: string } | null;
}

const mono = { fontFamily: "ui-monospace, Menlo, Consolas, monospace", fontSize: 12, wordBreak: "break-all" } as const;
const cell = { fontSize: 12, py: 0.5, px: 1, verticalAlign: "top" } as const;

export function ChecksPanel({ report, def, book, opened }: Props) {
  const pins = def ? digestUses(def).map((u) => resolve(u.digest, u.kind, book)) : [];
  const count = (r: string) => pins.filter((p) => p === r).length;
  const state = (text: string, tone: "ok" | "bad" | "none") => (
    <Typography component="span" sx={{ fontSize: 12, fontWeight: 700, color: tone === "bad" ? "error.main" : tone === "none" ? "text.secondary" : "success.dark" }}>
      {text}
    </Typography>
  );
  return (
    <Stack direction="row" spacing={2} sx={{ alignItems: "flex-start" }}>
      <Box sx={{ flex: "1 1 55%", minWidth: 0 }}>
        <Typography sx={{ fontWeight: 700 }}>Checks</Typography>
        <Table size="small" aria-label="Checks">
          <TableBody>
            <TableRow>
              <TableCell sx={{ ...cell, width: 250 }}>
                Parses as a workflow
                <br />
                <code>Definition::parse</code>
              </TableCell>
              <TableCell sx={cell} data-testid="check-parse">
                {report.parsed ? state("yes", "ok") : <>{state("REFUSED", "bad")} {report.parse_error}</>}
              </TableCell>
            </TableRow>
            <TableRow>
              <TableCell sx={cell}>
                V-6 · Loads
                <br />
                <code>Definition::check</code>
              </TableCell>
              <TableCell sx={cell} data-testid="check-load">
                {!report.checked ? (
                  <>{state("NOT RUN", "none")} {report.parsed ? report.rules_error : "the file does not parse, so there is nothing to check"}</>
                ) : report.errors.length === 0 ? (
                  <>{state("reports nothing", "ok")} against the seats of the issued rules that are open</>
                ) : (
                  <>
                    {state(`REFUSED, ${report.errors.length}`, "bad")}
                    <ul style={{ margin: "2px 0 0 0", paddingLeft: 18 }}>
                      {report.errors.map((e, i) => (
                        <li key={i}>{e}</li>
                      ))}
                    </ul>
                  </>
                )}
              </TableCell>
            </TableRow>
            <TableRow>
              <TableCell sx={cell}>
                V-7 · Pins
                <br />
                the editor's own reading
              </TableCell>
              <TableCell sx={cell} data-testid="check-pins">
                {!def ? (
                  state("NOT RUN", "none")
                ) : (
                  <>
                    {count("malformed") ? state(`${count("malformed")} not a digest`, "bad") : state("every pin is a digest", "ok")} · {count("resolved")} named by the author's
                    list · {count("unresolved")} unresolved, which is not a refusal
                  </>
                )}
              </TableCell>
            </TableRow>
            <TableRow>
              <TableCell sx={cell}>V-8 · Each charter field is its parent's or narrower</TableCell>
              <TableCell sx={cell} data-testid="check-V-8">
                {state("NOT RUN", "none")} no program in the tree, and this slice opens no plane
              </TableCell>
            </TableRow>
          </TableBody>
        </Table>
        <Typography sx={{ fontSize: 11, color: "text.secondary", mt: 0.5 }}>
          A clean result here is the author's own reading. It is not gate evidence, and a check that was not run has not passed.
        </Typography>
      </Box>
      <Box sx={{ flex: "1 1 45%", minWidth: 0 }}>
        <Typography sx={{ fontWeight: 700 }}>What a save writes</Typography>
        {report.canonical_digest ? (
          <>
            <Typography sx={{ fontSize: 12 }}>Artifact digest of the bytes a save writes, as the reference computes it:</Typography>
            <Typography sx={mono} data-testid="canonical-digest">
              {report.canonical_digest}
            </Typography>
          </>
        ) : (
          <Alert severity="error" sx={{ py: 0 }}>
            No canonical bytes: the reference does not parse this file.
          </Alert>
        )}
        {opened && (
          <Typography sx={{ fontSize: 12, mt: 0.5 }} data-testid="opened-digest">
            Opened <b>{opened.name}</b>, whose bytes have digest <span style={mono}>{opened.digest.slice(0, 16)}…</span>.{" "}
            {report.canonical_digest === opened.digest ? "A save writes the same bytes." : "A save writes other bytes, so a save is a different artifact."}
          </Typography>
        )}
        <Typography sx={{ fontSize: 11, color: "text.secondary", mt: 0.5 }}>
          The checks are the reference's own, built from <code>{reference.source}</code> as commit {reference.source_commit.slice(0, 7)} left it (file{" "}
          {reference.source_sha256.slice(0, 16)}, module {reference.module_sha256.slice(0, 16)}
          {reference.mechanism_differs_from_head ? ", built from an edited tree" : ""}). ADR-0054 and ADR-0055 are Proposed, and this shape can change.
        </Typography>
      </Box>
    </Stack>
  );
}
