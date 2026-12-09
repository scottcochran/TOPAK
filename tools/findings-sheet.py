#!/usr/bin/env python3
"""Fill a pass's decision sheet in the terminal (ADR-0079 DS-2, Proposed).

    tools/findings-sheet.py findings/passes/<date>-<n>     open the sheet
    tools/findings-sheet.py --selftest                     the sheet model and the screen, without a terminal

It edits `sheet.tsv` in the pass directory, and nothing else: the `channel` line, and the `decision`, `ref` and
`note` cells, each on a keystroke of whoever is at the keyboard. It fills nothing in by itself. What it shows of a
row is read from the kept `presentation.md`, so it is what the presentation showed. `v` runs the checks that
`tools/findings-present.py apply` would run, on a copy, and writes no ledger.

Keys
    up/down  j/k     move                    a  applied     d  declined     c  carried     x  clear the decision
    PgUp/PgDn        a page                  p  ref = the ref this row's proposal names (after "For `ref`:")
                                             A  for the current line's group: p and a on each undecided row whose
                                                proposal is applied, after you confirm; rows that warn (CK-3) or
                                                are High or Medium-High are skipped, to be read on their own
    g / G            first / last            r  edit ref    n  edit note    C  edit the channel line
    Enter            the row in full         v  check the sheet as apply would, writing nothing
    f                filter: all, undecided, decided, warned          /  find an identifier or text
    s                save sheet.tsv          q  quit (asks if unsaved)    ?  this help

A line whose decision is `-` belongs to a row with a `same_as`; it is decided by the row it names, and cannot be
set here. A group line decides the group's rows whose own line is empty.

Each field's name is bold where the field starts (statement, against, evidence, carrier, proposed, each check, and
the sheet's decision, ref and note), in the lower pane and in the full row, so the eye finds where one ends and the
next begins. The words shown are unchanged.

Pasted text is one event and never keystrokes. In an edit field it is inserted where the cursor is, with each line
break and the space around it made one space, so text copied from a wrapped screen goes in whole. Anywhere else it
is ignored and the sheet says so: a paste sets no decision and moves nothing.
"""
import collections
import curses
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
COLUMNS = ["line", "id", "group", "decision", "ref", "note"]
DECISIONS = ("applied", "declined", "carried")
FILTERS = ("all", "undecided", "decided", "warned")


# ------------------------------------------------------------------------------------------------- the model

class Sheet:
    """A pass's sheet and what its presentation showed of each line. Saving changes only what was edited."""

    def __init__(self, passdir):
        self.dir = passdir
        self.path = os.path.join(passdir, "sheet.tsv")
        with open(self.path, encoding="utf-8") as f:
            text = f.read()
        self.head, self.lines, body = [], [], False
        for raw in text.split("\n"):
            if not body and raw.split("\t") == COLUMNS:
                body = True
                continue
            if not body:
                self.head.append(raw)
            elif raw.strip():
                cells = (raw.split("\t") + [""] * 6)[:6]
                self.lines.append(dict(zip(COLUMNS, cells)))
        if not body:
            raise SystemExit(f"findings-sheet: {self.path} has no `{chr(9).join(COLUMNS)}` header")
        self.rows, self.groups = parse_presentation(os.path.join(passdir, "presentation.md"))
        self.dirty = False

    @property
    def channel(self):
        for h in self.head:
            if h.startswith("# channel:"):
                return h[len("# channel:"):].strip()
        return ""

    def set_channel(self, value):
        value = clean(value)
        for k, h in enumerate(self.head):
            if h.startswith("# channel:"):
                if self.head[k] != "# channel: " + value:
                    self.head[k] = "# channel: " + value
                    self.dirty = True
                return
        self.head.insert(1, "# channel: " + value)
        self.dirty = True

    def is_group(self, line):
        return line["id"].startswith("group:")

    def settable(self, line):
        return line["decision"] != "-"

    def set(self, line, column, value):
        """Set one cell, on a keystroke. Returns a message when the cell cannot be set."""
        if column == "decision" and not self.settable(line):
            return f"{line['id']} has a same_as; its primary decides it"
        if column == "decision" and value not in ("",) + DECISIONS:
            return f"{value!r} is not applied, declined or carried"
        if column in ("ref", "note") and not self.settable(line):
            return f"{line['id']} has a same_as; nothing is decided on its line"
        value = clean(value)
        if line[column] != value:
            line[column] = value
            self.dirty = True
        return None

    def proposed_ref(self, line):
        row = self.rows.get(line["id"])
        if not row:
            return None
        m = re.search(r"For `ref`: (.*)$", row["cells"].get("proposed", ""))
        return m.group(1).strip() if m else None

    def group_plan(self, group):
        """For `A`: the rows of a group to set to applied with their proposal's ref, the rows skipped and why, and
        whether the group line has a decision of its own that would reach the skipped rows."""
        take, skip, gline = [], [], None
        for line in self.lines:
            if line["group"] != group:
                continue
            if self.is_group(line):
                gline = line
                continue
            if not self.settable(line) or line["decision"] in DECISIONS:
                continue
            row = self.rows.get(line["id"], {"cells": {}, "warnings": []})
            proposal = row["cells"].get("proposed", "")
            if not proposal.startswith("applied") or self.proposed_ref(line) is None:
                skip.append((line["id"], "its proposal is not applied with a ref"))
            elif row["warnings"]:
                skip.append((line["id"], "it warns (" + ", ".join(row["warnings"]) + ")"))
            elif row["cells"].get("severity") in ("High", "Medium-High"):
                skip.append((line["id"], "it is graded " + row["cells"]["severity"]))
            else:
                take.append(line)
        return take, skip, gline

    def apply_group(self, group):
        """Set applied and the proposal's ref on the rows group_plan takes, and clear the group line's decision."""
        take, skip, gline = self.group_plan(group)
        for line in take:
            self.set(line, "ref", self.proposed_ref(line))
            self.set(line, "decision", "applied")
        if gline is not None and gline["decision"]:
            self.set(gline, "decision", "")
            self.set(gline, "ref", "")
        return take, skip

    def warned(self, line):
        row = self.rows.get(line["id"])
        return bool(row and row["warnings"])

    def visible(self, filt):
        out = []
        for k, line in enumerate(self.lines):
            decided = line["decision"] in DECISIONS
            if filt == "undecided" and (decided or not self.settable(line)):
                continue
            if filt == "decided" and not decided:
                continue
            if filt == "warned" and not self.warned(line):
                continue
            out.append(k)
        return out

    def counts(self):
        c = {d: 0 for d in DECISIONS}
        for line in self.lines:
            if line["decision"] in DECISIONS and not self.is_group(line):
                c[line["decision"]] += 1
        rows = [l for l in self.lines if not self.is_group(l) and self.settable(l)]
        return c, len(rows)

    def text(self):
        return "\n".join(self.head + ["\t".join(COLUMNS)]
                         + ["\t".join(l[c] for c in COLUMNS) for l in self.lines]) + "\n"

    def save(self):
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(self.text())
        os.replace(tmp, self.path)
        self.dirty = False


def clean(value):
    """A cell holds no tab and no line break."""
    return re.sub(r"[\t\r\n]+", " ", value).strip()


def parse_presentation(path):
    """{id: {cells, checks, warnings, tied, note, group}}, {group number: {heading, line}}, from presentation.md."""
    rows, groups = {}, {}
    if not os.path.exists(path):
        return rows, groups
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    group, cur, in_block = None, None, False
    for line in lines:
        m = re.match(r"## Group (\d+): (.*)$", line)
        if m:
            group = m.group(1)
            groups[group] = {"heading": m.group(2), "line": "", "note": ""}
            cur = None
            continue
        if group and line.startswith("**Group line (DS-4):**"):
            groups[group]["line"] = line.replace("**Group line (DS-4):**", "").strip()
            continue
        m = re.match(r"### (FL-\d{4})(.*)$", line)
        if m:
            cur = {"cells": {}, "checks": [], "warnings": [], "tied": "", "note": "", "group": group,
                   "aside": m.group(2).strip()}
            rows[m.group(1)] = cur
            continue
        if cur is None:
            if group and line.startswith("> **Note by"):
                groups[group]["note"] = re.sub(r"^> \*\*Note by [^*]*\*\* ?", "", line)
            continue
        if line.startswith("```"):
            in_block = not in_block
            continue
        if in_block:
            k, _, v = line.partition(": ")
            cur["cells"][k] = v
        elif line.startswith("- CK-"):
            text = line[2:]
            cur["checks"].append(text)
            if "**warning.**" in text and "(if " not in text.split(":")[0]:
                cur["warnings"].append(text.split(":")[0])
        elif line.startswith("- Tied rows:"):
            cur["tied"] = line[len("- Tied rows:"):].strip()
        elif line.startswith("> **Note by"):
            cur["note"] = re.sub(r"^> \*\*Note by [^*]*\*\* ?", "", line)
    return rows, groups


def validate(sheet):
    """Refusals and warnings `apply` would give for the sheet as it stands, from a copy; nothing is written."""
    spec_path = os.path.join(HERE, "findings-present.py")
    if not os.path.exists(spec_path):
        return [("-", "-", "tools/findings-present.py is not beside this tool")], []
    import importlib.util
    spec = importlib.util.spec_from_file_location("findings_present", spec_path)
    fp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fp)
    top = subprocess.run(["git", "-C", sheet.dir, "rev-parse", "--show-toplevel"], capture_output=True,
                         text=True).stdout.strip()
    tmp = tempfile.mkdtemp(prefix="findings-sheet-")
    try:
        copy = os.path.join(tmp, os.path.basename(os.path.normpath(sheet.dir)))
        shutil.copytree(sheet.dir, copy)
        with open(os.path.join(copy, "sheet.tsv"), "w", encoding="utf-8") as f:
            f.write(sheet.text())
        refusals, warnings, plan, _ = fp.decide(top, copy)
        return refusals, warnings
    except SystemExit as e:
        return [("-", "-", str(e))], []
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ------------------------------------------------------------------------------------------------ the screen

class View:
    def __init__(self, sheet):
        self.s = sheet
        self.cur = 0
        self.top = 0
        self.filt = "all"
        self.msg = "? for help.  Nothing is decided until you set a line, and nothing is written until you save."

    def visible(self):
        return self.s.visible(self.filt)

    def line(self):
        vis = self.visible()
        if not vis:
            return None
        self.cur = max(0, min(self.cur, len(vis) - 1))
        return self.s.lines[vis[self.cur]]

    def label(self, line, width):
        if self.s.is_group(line):
            g = self.s.groups.get(line["group"], {})
            text = f"{line['line']:>3}  group {line['group']:<3} {line['decision'] or '·':<9}  " \
                   f"applies to its rows whose own line is empty: {g.get('heading', '')}"
            return text[:width]
        row = self.s.rows.get(line["id"], {"cells": {}, "warnings": []})
        sev = row["cells"].get("severity", "")
        warn = ",".join(row["warnings"])
        dec = line["decision"] or "·"
        if dec == "-":
            dec = "- same_as"
        text = (f"{line['line']:>3}  {line['id']}  G{line['group']:<2} {dec:<9}  {sev[:11]:<11} "
                f"{warn:<10} {row['cells'].get('statement', '')}")
        return text[:width]

    def items(self, line):
        """What the lower pane says of a line, one item to a string, each field under its name."""
        out = []
        if line is None:
            return ["No line matches the filter."]
        if self.s.is_group(line):
            g = self.s.groups.get(line["group"], {})
            out += [f"Group {line['group']}: {g.get('heading', '')}", "", "The group line: " + g.get("line", "")]
            if g.get("note"):
                out += ["", "Note (the selection maker's): " + g["note"]]
            out += ["", f"decision: {line['decision'] or '(none)'}", f"ref: {line['ref']}", f"note: {line['note']}"]
        else:
            row = self.s.rows.get(line["id"], {"cells": {}, "checks": [], "tied": "", "note": "", "aside": ""})
            c = row["cells"]
            out.append(f"{line['id']}  {c.get('kind', '')} · {c.get('severity', '')} · state {c.get('state', '')}"
                       + (f"  {row.get('aside', '')}" if row.get("aside") else ""))
            for k in ("statement", "against", "evidence", "carrier", "proposed"):
                if c.get(k):
                    out.append(f"{k}: {c[k]}")
            out += row["checks"]
            if row.get("tied"):
                out.append("Tied rows: " + row["tied"])
            if row.get("note"):
                out.append("Note (the selection maker's): " + row["note"])
            out += ["", f"decision: {line['decision'] or '(none)'}", f"ref: {line['ref']}", f"note: {line['note']}"]
        return [o.replace("**", "") for o in out]

    def detail(self, line, width):
        return [text for text, _ in wrap_items(self.items(line), width - 1)]

    def draw(self, scr):
        h, w = scr.getmaxyx()
        scr.erase()
        c, n = self.s.counts()
        title = (f" {os.path.basename(os.path.normpath(self.s.dir))}  ·  {c['applied']} applied, "
                 f"{c['declined']} declined, {c['carried']} carried, of {n}  ·  filter {self.filt}  ·  "
                 f"channel: {self.s.channel or '(empty)'}" + ("  ·  UNSAVED" if self.s.dirty else ""))
        put(scr, 0, 0, title.ljust(w), curses.A_REVERSE)
        list_h = max(3, (h - 3) // 2)
        vis = self.visible()
        if self.cur < self.top:
            self.top = self.cur
        if self.cur >= self.top + list_h:
            self.top = self.cur - list_h + 1
        for k in range(list_h):
            idx = self.top + k
            if idx >= len(vis):
                break
            line = self.s.lines[vis[idx]]
            attr = curses.A_REVERSE if idx == self.cur else curses.A_NORMAL
            if self.s.warned(line) and idx != self.cur:
                attr |= curses.A_BOLD
            put(scr, 1 + k, 0, self.label(line, w - 1).ljust(w - 1), attr)
        put(scr, 1 + list_h, 0, "─" * (w - 1), curses.A_DIM)
        for k, (text, name) in enumerate(wrap_items(self.items(self.line()), w - 1)[: h - 3 - list_h]):
            put_named(scr, 2 + list_h + k, 0, text, name)
        put(scr, h - 1, 0, self.msg[: w - 1].ljust(w - 1), curses.A_REVERSE)
        scr.refresh()


# A field's name at the start of an item: the row's cells, the sheet's three, a check's label, the row or group.
NAME = re.compile(r"(?:statement|against|evidence|carrier|proposed|decision|ref|note|Tied rows|The group line"
                  r"|Note \(the selection maker's\)|(?:- )?CK-\d+(?: \([^)]*\))?):|FL-\d{4}\b|Group \S+:")


def wrap_items(items, width):
    """Each item wrapped to the width, as (text, n): n is the length of the field name the item begins with, on its
    first line only, so that a name is marked where a field starts and never where a wrapped line happens to."""
    out = []
    for item in items:
        m = NAME.match(item)
        lines = textwrap.wrap(item, width=max(20, width)) or [""]
        out.append((lines[0], m.end() if m and lines[0].startswith(m.group(0)) else 0))
        out += [(text, 0) for text in lines[1:]]
    return out


def put_named(scr, y, x, text, name):
    """A line whose first `name` characters are a field's name: the name in bold, to anchor the eye."""
    put(scr, y, x, text)
    if name:
        put(scr, y, x, text[:name], curses.A_BOLD)


def put(scr, y, x, text, attr=0):
    h, w = scr.getmaxyx()
    if 0 <= y < h and x < w:
        try:
            scr.addnstr(y, x, text, max(0, w - x - 1), attr)
        except curses.error:
            pass


def cursor(visible):
    try:
        curses.curs_set(visible)
    except curses.error:
        pass


PASTE_ON, PASTE_OFF = "\x1b[?2004h", "\x1b[?2004l"   # bracketed paste: the terminal marks what it pastes
PASTE_START, PASTE_END = "[200~", "\x1b[201~"
ESC_WAIT, PASTE_WAIT, BURST = 25, 500, 6


class Input:
    """The screen, with its input read one event at a time: a key, or ("paste", text).

    Text arrives as a paste in two ways. A terminal with bracketed paste on sends it between two markers. One
    without sends it as keys, all at once: BURST or more characters already waiting behind a typed character are
    read as one paste, since nobody types that fast and a held key repeats more slowly than the screen is drawn.
    Read the first way or the second, a pasted line break never acts as Enter and a pasted letter never as a key.
    """

    def __init__(self, scr):
        self._scr, self._queue = scr, collections.deque()

    def __getattr__(self, name):
        return getattr(self._scr, name)

    def _raw(self, wait=None):
        """The next raw key; None if `wait` milliseconds pass with none (wait None blocks)."""
        self._scr.timeout(-1 if wait is None else wait)
        try:
            return self._scr.get_wch()
        except curses.error:
            return None
        finally:
            self._scr.timeout(-1)

    def _marked(self):
        """What a bracketed paste holds, up to its end marker or a pause."""
        text = ""
        while not text.endswith(PASTE_END):
            ch = self._raw(PASTE_WAIT)
            if ch is None:
                return text
            text += ch if isinstance(ch, str) else ""
        return text[:-len(PASTE_END)]

    def get_wch(self):
        if self._queue:
            return self._queue.popleft()
        ch = self._raw()
        if ch == "\x1b":
            seq = ""
            while len(seq) < 32:                 # the rest of an escape sequence, to its final character
                nxt = self._raw(ESC_WAIT)
                if not isinstance(nxt, str):
                    break
                seq += nxt
                if seq not in ("[", "O") and (seq[0] not in "[O" or "@" <= nxt <= "~"):
                    break
            if seq == PASTE_START:
                return ("paste", self._marked())
            return None if seq else "\x1b"      # a sequence curses does not name is dropped whole, never run as keys
        if isinstance(ch, str):
            waiting = []
            while len(waiting) < 65536:
                nxt = self._raw(0)
                if nxt is None:
                    break
                waiting.append(nxt)
            if len(waiting) >= BURST:
                text = ch + "".join(c for c in waiting if isinstance(c, str))
                if PASTE_END in text:            # the markers themselves, where the first Esc was not seen
                    text = text.split(PASTE_END)[0]
                return ("paste", text)
            self._queue.extend(waiting)
        return ch


def pasted(text):
    """Pasted text as it goes into a one-line field: each line break, with the space around it, is one space."""
    text = re.sub(r"[ \t]*[\r\n]+[ \t]*", " ", text).replace("\t", " ")
    return "".join(c for c in text if c.isprintable()).strip()


def prompt(scr, label, initial):
    """A one-line editor at the foot of the screen. Enter keeps, Esc cancels (None). A paste is inserted whole."""
    cursor(1)
    buf, pos = list(initial), len(initial)
    while True:
        h, w = scr.getmaxyx()
        room = max(10, w - len(label) - 2)
        start = max(0, pos - room + 1)
        put(scr, h - 1, 0, (label + "".join(buf[start:start + room])).ljust(w - 1), curses.A_REVERSE)
        scr.move(h - 1, min(w - 2, len(label) + pos - start))
        scr.refresh()
        ch = scr.get_wch()
        if isinstance(ch, tuple):
            new = list(pasted(ch[1]))
            buf[pos:pos] = new
            pos += len(new)
            continue
        if ch in ("\n", "\r", curses.KEY_ENTER):
            cursor(0)
            return "".join(buf)
        if ch == "\x1b":
            cursor(0)
            return None
        if ch in (curses.KEY_BACKSPACE, "\x7f", "\b"):
            if pos:
                del buf[pos - 1]
                pos -= 1
        elif ch == curses.KEY_DC:
            if pos < len(buf):
                del buf[pos]
        elif ch == curses.KEY_LEFT:
            pos = max(0, pos - 1)
        elif ch == curses.KEY_RIGHT:
            pos = min(len(buf), pos + 1)
        elif ch in (curses.KEY_HOME, "\x01"):
            pos = 0
        elif ch in (curses.KEY_END, "\x05"):
            pos = len(buf)
        elif ch == "\x15":
            del buf[:pos]
            pos = 0
        elif isinstance(ch, str) and ch.isprintable():
            buf.insert(pos, ch)
            pos += 1


def pager(scr, title, lines):
    """A scrolling page; any of q, Esc or Enter returns."""
    top = 0
    while True:
        h, w = scr.getmaxyx()
        scr.erase()
        put(scr, 0, 0, title.ljust(w), curses.A_REVERSE)
        wrapped = wrap_items(lines, w - 2)
        for k, (text, name) in enumerate(wrapped[top:top + h - 2]):
            put_named(scr, 1 + k, 0, text, name)
        put(scr, h - 1, 0, " up/down, PgUp/PgDn to scroll; q, Esc or Enter to go back".ljust(w - 1), curses.A_REVERSE)
        scr.refresh()
        ch = scr.get_wch()
        if isinstance(ch, tuple):
            continue
        if ch in ("q", "\x1b", "\n", "\r", curses.KEY_ENTER):
            return
        if ch in (curses.KEY_DOWN, "j"):
            top = min(max(0, len(wrapped) - 1), top + 1)
        elif ch in (curses.KEY_UP, "k"):
            top = max(0, top - 1)
        elif ch == curses.KEY_NPAGE:
            top = min(max(0, len(wrapped) - 1), top + h - 3)
        elif ch == curses.KEY_PPAGE:
            top = max(0, top - (h - 3))


def handle(view, scr, ch):
    """One keystroke. Returns False to quit."""
    s, line = view.s, view.line()
    h, _ = scr.getmaxyx()
    page = max(1, (h - 3) // 2 - 1)
    n = len(view.visible())
    if isinstance(ch, tuple):
        view.msg = (f"pasted text ignored ({len(ch[1])} characters): nothing was set. "
                    "Press r or n first, then paste into the field")
        return True
    if ch in (curses.KEY_DOWN, "j"):
        view.cur = min(n - 1, view.cur + 1)
    elif ch in (curses.KEY_UP, "k"):
        view.cur = max(0, view.cur - 1)
    elif ch == curses.KEY_NPAGE:
        view.cur = min(n - 1, view.cur + page)
    elif ch == curses.KEY_PPAGE:
        view.cur = max(0, view.cur - page)
    elif ch == "g":
        view.cur = 0
    elif ch == "G":
        view.cur = max(0, n - 1)
    elif ch in ("a", "d", "c") and line:
        d = {"a": "applied", "d": "declined", "c": "carried"}[ch]
        err = s.set(line, "decision", d)
        view.msg = err or f"{line['id']}: {d}" + ("; it needs a ref (r, or p for the proposal's)" if not line["ref"]
                                                    else "")
    elif ch == "x" and line:
        err = s.set(line, "decision", "")
        view.msg = err or f"{line['id']}: no decision"
    elif ch == "p" and line:
        ref = s.proposed_ref(line)
        if ref is None:
            view.msg = f"{line['id']}: its proposal names no ref after \"For `ref`:\""
        else:
            err = s.set(line, "ref", ref)
            view.msg = err or f"{line['id']}: ref is the proposal's: {ref[:80]}"
    elif ch == "A" and line:
        group = line["group"]
        take, skip, gline = s.group_plan(group)
        if not take:
            view.msg = f"group {group}: no undecided row whose proposal is applied with a ref" + (
                f"; {len(skip)} skipped" if skip else "")
        else:
            clears = " and clear the group line's decision" if gline is not None and gline["decision"] else ""
            ans = prompt(scr, f" group {group}: set applied with the proposal's ref on {len(take)} row(s), skip "
                              f"{len(skip)}{clears}? y to do it: ", "")
            if ans == "y":
                s.apply_group(group)
                view.msg = f"group {group}: {len(take)} row(s) applied with the proposal's ref" + (
                    "; skipped " + ", ".join(f"{i} ({why})" for i, why in skip) if skip else "")
            else:
                view.msg = f"group {group}: nothing changed"
    elif ch in ("r", "n") and line:
        col = {"r": "ref", "n": "note"}[ch]
        if not s.settable(line):
            view.msg = f"{line['id']} has a same_as; nothing is decided on its line"
        else:
            value = prompt(scr, f" {col}: ", line[col])
            if value is not None:
                view.msg = s.set(line, col, value) or f"{line['id']}: {col} set"
    elif ch == "C":
        value = prompt(scr, " channel (how and by whom this sheet is filled): ", s.channel)
        if value is not None:
            s.set_channel(value)
            view.msg = "channel set"
    elif ch == "f":
        view.filt = FILTERS[(FILTERS.index(view.filt) + 1) % len(FILTERS)]
        view.cur = 0
        view.msg = f"filter: {view.filt}"
    elif ch == "/":
        q = prompt(scr, " find: ", "")
        if q:
            vis = view.visible()
            order = list(range(view.cur + 1, len(vis))) + list(range(0, view.cur + 1))
            hit = next((k for k in order if q.lower() in (
                s.lines[vis[k]]["id"] + " " + s.rows.get(s.lines[vis[k]]["id"], {"cells": {}})["cells"].get(
                    "statement", "")).lower()), None)
            if hit is None:
                view.msg = f"not found: {q}"
            else:
                view.cur = hit
                view.msg = f"found: {q}"
    elif ch in ("\n", "\r", curses.KEY_ENTER) and line:
        pager(scr, f" {line['id']} ", view.items(line))
    elif ch == "v":
        view.msg = "checking as apply would, on a copy…"
        view.draw(scr)
        refusals, warnings = validate(s)
        out = [f"{len(refusals)} refusal(s), {len(warnings)} warning(s). Nothing was written.", ""]
        out += [f"REFUSED {r[0]} {r[1]}: {r[2]}" for r in refusals]
        out += [f"warn {w_[0]} {w_[1]}: {w_[2]}" for w_ in warnings]
        pager(scr, " what apply would say ", out)
        view.msg = f"check: {len(refusals)} refusal(s), {len(warnings)} warning(s)"
    elif ch == "s":
        if not s.channel:
            value = prompt(scr, " the channel line is empty; say how and by whom this sheet is filled: ", "")
            if not value:
                view.msg = "not saved: the channel line is empty"
                return True
            s.set_channel(value)
        s.save()
        view.msg = f"saved {s.path}"
    elif ch == "?":
        pager(scr, " help ", __doc__.split("\n"))
    elif ch == "q":
        if s.dirty:
            ans = prompt(scr, " unsaved changes: s to save and quit, q to quit without saving, Esc to stay: ", "")
            if ans == "s":
                if not s.channel:
                    view.msg = "not saved: set the channel line first (C)"
                    return True
                s.save()
                return False
            return ans != "q" if ans is not None else True
        return False
    elif ch == curses.KEY_RESIZE:
        pass
    return True


def green(scr):
    """Green text on the terminal's own background, where the terminal has colours."""
    try:
        if curses.has_colors():
            curses.start_color()
            try:
                curses.use_default_colors()
                bg = -1
            except curses.error:
                bg = curses.COLOR_BLACK
            curses.init_pair(1, curses.COLOR_GREEN, bg)
            scr.bkgd(" ", curses.color_pair(1))
    except curses.error:
        pass


def run(scr, sheet):
    cursor(0)
    green(scr)
    scr.keypad(True)
    scr = Input(scr)
    view = View(sheet)
    while True:
        view.draw(scr)
        try:
            ch = scr.get_wch()
        except KeyboardInterrupt:
            ch = "q"
        if not handle(view, scr, ch):
            return


# --------------------------------------------------------------------------------------------------- selftest

GAP = object()


class FakeScreen:
    def __init__(self, h, w, keys=()):
        self.h, self.w, self.cells, self.keys = h, w, {}, list(keys)

    def getmaxyx(self):
        return self.h, self.w

    def erase(self):
        self.cells = {}

    def addnstr(self, y, x, text, n, attr=0):
        text = text[:n]
        row = self.cells.get(y, "").ljust(x)
        self.cells[y] = row[:x] + text + row[x + len(text):]
        if attr & curses.A_BOLD:
            self.bold = getattr(self, "bold", []) + [text]

    def refresh(self):
        pass

    def move(self, y, x):
        pass

    def keypad(self, flag):
        pass

    def timeout(self, ms):
        self.wait = ms

    def get_wch(self):
        """The next key. GAP in the keys is a pause in the input: a read that will not wait finds nothing there."""
        waits = getattr(self, "wait", -1) < 0
        if self.keys and self.keys[0] is GAP:
            self.keys.pop(0)
            if not waits:
                raise curses.error("no input")
        if self.keys and self.keys[0] is not GAP:
            return self.keys.pop(0)
        if not waits:
            raise curses.error("no input")
        return "\x1b"

    def screen(self):
        return "\n".join(self.cells.get(y, "") for y in range(self.h))


def selftest():
    tmp = tempfile.mkdtemp(prefix="findings-sheet-test-")
    ok, results = True, []
    try:
        d = os.path.join(tmp, "2026.11.29-1")
        os.makedirs(d)
        sheet_text = ("# presentation: abc\n# channel: \n# a comment line kept as it is\n" + "\t".join(COLUMNS) + "\n"
                      "1\tgroup:1\t1\t\t\t\n2\tFL-0001\t1\t\t\t\n3\tFL-0002\t1\t-\t\t\n")
        open(os.path.join(d, "sheet.tsv"), "w").write(sheet_text)
        open(os.path.join(d, "presentation.md"), "w").write(
            "# x\n\n## Group 1: plain rows\n\n**Group line (DS-4):** offered.\n\n### FL-0001\n\n```text\n"
            "id: FL-0001\nstatement: a statement\nseverity: Low\nstate: appears addressed\n"
            "proposed: applied (assistant): fine. For `ref`: commit abcdef1, which wrote it\n```\n\n"
            "- CK-3: **warning.** 1 of the 1 lines the evidence cites have changed\n"
            "- CK-8 (if declined): **warning.** x\n\n"
            "### FL-0002 (its `same_as` names FL-0001; shown, not selected)\n\n```text\nid: FL-0002\n"
            "statement: dup\n```\n")
        s = Sheet(d)

        def check(what, cond):
            nonlocal ok
            ok &= bool(cond)
            results.append(f"{'ok      ' if cond else 'NOT OK  '}  {what}")

        check("reads the sheet and the presentation", len(s.lines) == 3 and "FL-0001" in s.rows and s.groups)
        check("a CK-3 warning marks the row; a decision-only warning does not",
              s.warned(s.lines[1]) and s.rows["FL-0001"]["warnings"] == ["CK-3"])
        check("nothing is dirty before a keystroke", not s.dirty)
        check("a same_as line cannot be decided", s.set(s.lines[2], "decision", "applied") is not None)
        check("a decision that is not one of the three is refused", s.set(s.lines[1], "decision", "wontfix"))
        check("p takes the ref the proposal names", s.proposed_ref(s.lines[1]) == "commit abcdef1, which wrote it")
        s.set(s.lines[1], "decision", "applied")
        s.set(s.lines[1], "ref", s.proposed_ref(s.lines[1]))
        s.set(s.lines[1], "note", "a note\twith a tab\nand a break")
        check("a tab or line break in a cell becomes a space", "\t" not in s.lines[1]["note"]
              and "\n" not in s.lines[1]["note"])
        s.set_channel("the custodian, in tools/findings-sheet.py")
        s.save()
        again = open(os.path.join(d, "sheet.tsv")).read().split("\n")
        check("saving keeps the header, the comment and the column line",
              again[0] == "# presentation: abc" and again[2] == "# a comment line kept as it is"
              and again[3] == "\t".join(COLUMNS))
        check("saving writes the channel and the one decided line",
              again[1] == "# channel: the custodian, in tools/findings-sheet.py"
              and again[5].split("\t")[3:5] == ["applied", "commit abcdef1, which wrote it"]
              and again[4].split("\t")[3] == "" and again[6].split("\t")[3] == "-")
        check("a second load reads back what was saved", Sheet(d).lines[1]["decision"] == "applied")
        check("filters: undecided leaves out decided and same_as lines",
              [s.lines[k]["id"] for k in s.visible("undecided")] == ["group:1"])
        check("filters: warned keeps the warned row", [s.lines[k]["id"] for k in s.visible("warned")] == ["FL-0001"])
        for h, w in ((24, 80), (8, 30), (50, 200)):
            scr = FakeScreen(h, w)
            v = View(Sheet(d))
            v.draw(scr)
            out = scr.screen()
            check(f"draws at {h}x{w}", "2026.11.29-1" in out and (h < 10 or "FL-0001" in out))
        scr = FakeScreen(24, 100, keys=list("a client note") + ["\n"])
        v = View(Sheet(d))
        v.cur = 0
        handle(v, scr, "j")
        handle(v, scr, "x")
        check("x clears a decision on a keystroke", v.s.lines[1]["decision"] == "" and v.s.dirty)
        handle(v, scr, "n")
        check("n edits the note through the line editor", v.s.lines[1]["note"].endswith("a client note"))
        g = os.path.join(tmp, "2026.11.29-2")
        os.makedirs(g)
        open(os.path.join(g, "sheet.tsv"), "w").write(
            "# presentation: abc\n# channel: \n" + "\t".join(COLUMNS) + "\n1\tgroup:1\t1\tapplied\t\t\n"
            "2\tFL-0011\t1\t\t\t\n3\tFL-0012\t1\t\t\t\n4\tFL-0013\t1\t\t\t\n5\tFL-0014\t1\t\t\t\n"
            "6\tFL-0015\t1\tdeclined\tA reason that is long enough.\t\n")
        pres = "## Group 1: g\n\n**Group line (DS-4):** offered.\n\n"
        for i, extra, checks in (("FL-0011", "", ""), ("FL-0012", "severity: High\n", ""),
                                 ("FL-0013", "", "- CK-3: **warning.** changed\n"), ("FL-0014", "", ""),
                                 ("FL-0015", "", "")):
            prop = "applied (assistant): x. For `ref`: commit 1234567" if i != "FL-0014" else "declined (assistant): y"
            pres += f"### {i}\n\n```text\nid: {i}\n{extra}proposed: {prop}\n```\n\n{checks}\n"
        open(os.path.join(g, "presentation.md"), "w").write(pres)
        sg = Sheet(g)
        take, skip, gline = sg.group_plan("1")
        check("A takes the plain applied row and skips the High, the warned and the declined proposal",
              [l["id"] for l in take] == ["FL-0011"]
              and sorted(i for i, _ in skip) == ["FL-0012", "FL-0013", "FL-0014"])
        v2 = View(sg)
        v2.cur = 1
        handle(v2, FakeScreen(24, 100, keys=["y", "\n"]), "A")
        check("A, confirmed, sets applied and the ref, and clears the group line's own decision",
              sg.lines[1]["decision"] == "applied" and sg.lines[1]["ref"] == "commit 1234567"
              and sg.lines[0]["decision"] == "" and sg.lines[5]["decision"] == "declined")
        sg2 = Sheet(g)
        v3 = View(sg2)
        handle(v3, FakeScreen(24, 100, keys=["\x1b"]), "A")
        check("A not confirmed changes nothing", not sg2.dirty and sg2.lines[1]["decision"] == "")
        # a paste is one event: it never ends a field at a line break, and its letters are never keys
        wrapped = 'commit 1234567 (2026.11.16, "Narrative\n   against G12"), which wrote\r\nnarrative/x.md:16'
        whole = 'commit 1234567 (2026.11.16, "Narrative against G12"), which wrote narrative/x.md:16'
        sp = Sheet(g)
        vp = View(sp)
        vp.cur = 1
        marked = ["\x1b"] + list(PASTE_START) + list(wrapped) + list(PASTE_END) + [GAP, "\n"]
        handle(vp, Input(FakeScreen(24, 100, keys=marked)), "r")
        check("a marked paste into the ref field goes in whole, each line break one space",
              sp.lines[1]["ref"] == whole and sp.lines[1]["decision"] == "" and vp.cur == 1)
        sp = Sheet(g)
        vp = View(sp)
        vp.cur = 1
        handle(vp, Input(FakeScreen(24, 100, keys=list(wrapped) + [GAP, "\n"])), "r")
        check("the same paste from a terminal that does not mark it goes in whole too",
              sp.lines[1]["ref"] == whole and sp.lines[1]["decision"] == "" and vp.cur == 1)
        sp = Sheet(g)
        vp = View(sp)
        vp.cur = 1
        before = [dict(l) for l in sp.lines]
        scr = Input(FakeScreen(24, 100, keys=list(wrapped) + [GAP]))
        while scr._scr.keys:
            handle(vp, scr, scr.get_wch())
        check("a paste outside a field sets nothing and moves nothing, and the sheet says so",
              not sp.dirty and vp.cur == 1 and "pasted text ignored" in vp.msg and sp.lines == before)
        scr = Input(FakeScreen(24, 100, keys=["x", "y", GAP, "\x1b", GAP]))
        check("Esc alone still cancels a field", prompt(scr, " ref: ", "") is None)
        scr = Input(FakeScreen(24, 100, keys=["x", GAP, "y", GAP, curses.KEY_LEFT, GAP, "z", GAP, "\n"]))
        check("typed keys still go in one at a time", prompt(scr, " ref: ", "") == "xzy")
        scr = Input(FakeScreen(24, 100, keys=["\x1b", "[", "9", "9", "~", GAP, "a", GAP, "\n"]))
        check("an escape sequence the tool does not know is dropped whole", prompt(scr, " ref: ", "") == "a")
        # field names are bold, where a field starts and nowhere else
        vb = View(Sheet(d))
        vb.cur = 1
        scr = FakeScreen(40, 60)
        vb.draw(scr)
        bold = getattr(scr, "bold", [])
        check("the lower pane shows each field's name in bold",
              all(name in bold for name in ("statement:", "proposed:", "decision:", "ref:", "note:"))
              and any(b.startswith("FL-") for b in bold) and "CK-3:" in bold and "CK-8 (if declined):" in bold)
        check("the text of the screen is what it was", "statement: " in scr.screen() and "decision: " in scr.screen())
        long = wrap_items(["evidence: " + "word " * 30 + "note: not a field here"], 40)
        check("a name is marked on a field's first line only, never on a wrapped one",
              long[0][1] == len("evidence:") and all(n == 0 for _, n in long[1:]) and len(long) > 2)
        check("a line that names no field is not marked", wrap_items(["plain text: with a colon"], 40)[0][1] == 0)
        quit_scr = FakeScreen(24, 100, keys=["q", "\n"])
        check("q with unsaved changes asks, and q again quits without saving", handle(v, quit_scr, "q") is False)
        check("the unsaved change was not written", Sheet(d).lines[1]["decision"] == "applied")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for r in results:
        print(r)
    print("selftest: " + ("each as expected" if ok else "NOT as expected"))
    return 0 if ok else 1


def main():
    args = sys.argv[1:]
    if args == ["--selftest"]:
        return selftest()
    if len(args) != 1 or not os.path.isfile(os.path.join(args[0], "sheet.tsv")):
        print(__doc__)
        return 2
    sheet = Sheet(args[0])
    if os.path.exists(os.path.join(args[0], "refused.txt")) or "result:" in open(
            os.path.join(args[0], "pass.txt"), encoding="utf-8").read():
        print("findings-sheet: this pass was already applied or refused; a pass is made once")
        return 1
    os.environ.setdefault("ESCDELAY", "25")
    sys.stdout.write(PASTE_ON)
    sys.stdout.flush()
    try:
        curses.wrapper(run, sheet)
    finally:
        sys.stdout.write(PASTE_OFF)
        sys.stdout.flush()
    if sheet.dirty:
        print("findings-sheet: quit without saving; sheet.tsv is as it was")
    return 0


if __name__ == "__main__":
    sys.exit(main())
