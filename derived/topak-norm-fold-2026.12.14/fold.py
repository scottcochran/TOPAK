#!/usr/bin/env python3
"""The fold of ADR-0086, as a program. AN ILLUSTRATION.
2026.12.14 · derived/topak-norm-fold-2026.12.14/

Why this file exists: ADR-0086 says the mechanism keeps a seat's flags, counts the seat's grants, closes a flag on
its row's remedy, records a dispensation, drops what is past the horizon and lifts the result as context.norms.
Its first two drafts had no program that did so. This is one, small enough to read beside the record and beside
spec/NormFold.tla, which states the same fold. Nothing loads it. It is not the reference and is not under
mechanism/.

The fold decides nothing. It is given entries in log order and keeps a state for one seat; lift() is what the
bundle's rules read (ADR-0086 §1). Whether an action is refused is the bundle's answer, and the caller applies
admitted() only for an action the bundle admitted.

What the fold reads of the table (ADR-0086 §1): for a row, `binds`, `remedy`, `dispensable`, `decay` and
`strict.evidence`; and `norms.horizon`. It reads no grade, window, count or threshold.
"""
import copy

# The evidence kinds are the mechanism's list (ADR-0086 §6). The record names none; this is the illustration's.
EVIDENCE_KINDS = ("covered-to-the-seal",)


class Refused(Exception):
    """The fold refuses the entry and its state is unchanged."""


def table_errors(table, horizon):
    """The load checks this fold relies on (ADR-0085 §3, ADR-0086 §7). The rest are the policy loader's."""
    errs = []
    if not isinstance(horizon, int) or horizon < 0:
        errs.append(("norms.horizon", "is not a number of grants"))
        return errs
    for norm, r in sorted(table.items()):
        for field in ("window", "decay"):
            if field in r and r[field] > horizon:
                errs.append((norm, "%s is longer than the horizon" % field))
        if r.get("grade") == "taboo":
            for field in ("decay", "remedy"):
                if field in r:
                    errs.append((norm, "a taboo row has no %s" % field))
            if r.get("dispensable"):
                errs.append((norm, "a taboo row is not dispensable"))
        if "strict" in r and r["strict"].get("evidence") not in EVIDENCE_KINDS:
            errs.append((norm, "the evidence kind is not one the mechanism defines"))
    return errs


def _strength(record, confidence):
    """A finding or a fact is stronger than a note. Between findings, omitting a confidence never weakens."""
    if record == "note":
        return (0, 0.0)
    return (1, float("inf") if confidence is None else float(confidence))


class SeatFold:
    """The norm history of one seat."""

    def __init__(self, table, horizon, kind, seat):
        errs = table_errors(table, horizon)
        if errs:
            raise ValueError("the table does not load: %r" % (errs,))
        self.table, self.horizon, self.kind, self.seat = table, horizon, kind, seat
        self.grant = 0       # the seat's grant ordinal. 0: not seated
        self.flags = []      # entries, in the order they were admitted
        self.evidence = {}   # evidence kind -> the grant ordinal it was last recorded at
        self.index = 0       # the log index of the last entry applied

    # --- what a row says, to the fold -------------------------------------------------------------------

    def _row(self, norm):
        """The row, if the table holds the norm label and the row binds this seat's kind (ADR-0085 §5)."""
        r = self.table.get(norm)
        return r if r is not None and r.get("binds") == self.kind else None

    def _stands(self, f):
        """Open and not lapsed. The fold writes `closed` and `dispensed` only where the row allows them."""
        r = self._row(f["norm"])
        return f["state"] == "open" and not ("decay" in r and self.grant - f["grant"] > r["decay"])

    def _drop(self):
        """ADR-0086 §7: an entry that no longer stands is dropped when it is older than the horizon."""
        self.flags = [f for f in self.flags if self._stands(f) or self.grant - f["grant"] <= self.horizon]

    def _find(self, norm, by, grant):
        for f in self.flags:
            if f["norm"] == norm and f["by"] == by and f["grant"] == grant:
                return f
        return None

    def _seated(self):
        if self.grant == 0:
            raise Refused("the seat has no grant")

    # --- the entries the fold applies -------------------------------------------------------------------

    def seated(self):
        """A seating: the flags and the evidence are emptied and the ordinal starts again (ADR-0086 §5)."""
        self.index += 1
        self.grant, self.flags, self.evidence = 1, [], {}

    def regranted(self, dispense=(), round=None):
        """A successor grant. `dispense` names flags by norm label, labeller and grant (ADR-0086 §5).

        `round` is the lease's round number. It is taken so that a caller can pass it, and it is never read
        (ADR-0086 §3)."""
        self._seated()
        named = []
        for ref in dispense:
            f = self._find(ref["norm"], ref["by"], ref["grant"])
            if f is None or not self._stands(f):
                raise Refused("a dispensation names no standing flag of the seat")
            if self._row(f["norm"]).get("dispensable") is not True:
                raise Refused("the row is not dispensable")
            named.append(f)
        self.index += 1
        for f in named:
            f["state"] = "dispensed"
        self.grant += 1
        self._drop()

    def recorded(self, record, norm, by, cls, confidence=None):
        """A finding, a note or the mechanism's fact, admitted against the seat (ADR-0086 §2).

        Returns the entry it left, or None when it keeps nothing: a record by the seat itself is not a flag
        (ADR-0084 §3), and a norm label the table does not hold for this seat's kind is an unlabelled
        finding (ADR-0085 §5), which this state does not carry."""
        self._seated()
        if record not in ("finding", "note", "fact"):
            raise Refused("not a record the fold keeps")
        self.index += 1
        if by == self.seat or cls == "self" or self._row(norm) is None:
            return None
        new = {"norm": norm, "by": by, "class": cls, "record": record, "grant": self.grant,
               "index": self.index, "state": "open"}
        if confidence is not None:
            new["confidence"] = confidence
        f = self._find(norm, by, self.grant)
        if f is None:
            self.flags.append(new)
            return new
        # One entry for each norm label, labeller and grant. A further record opens a closed entry again, as
        # the record it is, and otherwise the entry keeps the stronger of the two records.
        if f["state"] == "closed" or (
                f["state"] == "open"
                and _strength(record, confidence) > _strength(f["record"], f.get("confidence"))):
            f.clear()
            f.update(new)
        return f

    def admitted(self, action):
        """The seat's action was admitted. Every open flag of every row with that remedy is closed (§5)."""
        self._seated()
        self.index += 1
        for f in self.flags:
            if f["state"] == "open" and self._row(f["norm"]).get("remedy") == action:
                f["state"] = "closed"
        self._drop()

    def evidenced(self, kind, by):
        """Evidence of a kind, from another seat's act or the mechanism's own fold (ADR-0086 §6).

        Returns False and records nothing when it is the bound seat's own."""
        self._seated()
        if kind not in EVIDENCE_KINDS:
            raise Refused("not an evidence kind the mechanism defines")
        self.index += 1
        if by == self.seat:
            return False
        self.evidence[kind] = self.grant
        return True

    def apply(self, entry):
        """One log entry, as a dict with `op`."""
        e = dict(entry)
        op = e.pop("op")
        return {"seat": self.seated, "regrant": self.regranted, "record": self.recorded,
                "admit": self.admitted, "evidence": self.evidenced}[op](**e)

    # --- what the bundle reads ---------------------------------------------------------------------------

    def lift(self):
        """context.norms (ADR-0086 §1): the grant ordinal, the flags, and for each strict row its evidence."""
        attested = {}
        for norm, r in self.table.items():
            if r.get("binds") == self.kind and "strict" in r and r["strict"]["evidence"] in self.evidence:
                attested[norm] = self.evidence[r["strict"]["evidence"]]
        return {"grant": self.grant, "flags": copy.deepcopy(self.flags), "attested": attested}

    def input(self, action, round=0):
        """The input a rule is asked with. `round` is there to show that no rule reads it."""
        return {"action": action, "principal": {"seat": self.seat, "domain": "run", "kind": self.kind},
                "context": {"round": round, "norms": self.lift()}}
