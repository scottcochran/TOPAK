#!/usr/bin/env python3
"""Counts read against Holzmann's ten rules, over Rust sources. Heuristic: text patterns, not a parser.

    measure.py DIR-OR-FILE ...        from the repository root; prints to stdout

Comments, string literals and char literals are blanked first, then every item under `#[cfg(test)]`, so the counts
are of production code. A function is `fn NAME` with a body; its length is the non-blank lines of the body, braces
included. Recursion is read by name only: a function whose body calls its own name, bare or through `self.` or
`Self::`. Calls through another function (indirect recursion) and through a trait object are not seen. A count
here is a place to look, not a proof of anything.

The annex of derived/topak-power-of-ten-reading-2026.12.11.md, which says what was read from each count.
"""
import re, sys, os, collections

def strip(src):
    """Replace comments, strings and char literals with spaces, keeping newlines."""
    out = []; i = 0; n = len(src)
    def blank(s): return ''.join(c if c == '\n' else ' ' for c in s)
    while i < n:
        c = src[i]
        if src.startswith('//', i):
            j = src.find('\n', i); j = n if j < 0 else j
            out.append(blank(src[i:j])); i = j
        elif src.startswith('/*', i):
            depth = 1; j = i + 2
            while j < n and depth:
                if src.startswith('/*', j): depth += 1; j += 2
                elif src.startswith('*/', j): depth -= 1; j += 2
                else: j += 1
            out.append(blank(src[i:j])); i = j
        elif c == 'r' and re.match(r'r#*"', src[i:i+12]) and (i == 0 or not (src[i-1].isalnum() or src[i-1] == '_')):
            m = re.match(r'r(#*)"', src[i:]); close = '"' + m.group(1)
            j = src.find(close, i + len(m.group(0))); j = n if j < 0 else j + len(close)
            out.append('""' + blank(src[i+2:j]) if j - i >= 2 else blank(src[i:j])); i = j
        elif c == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == '\\' else 1
            j = min(j + 1, n)
            out.append('"' + blank(src[i+1:j-1]) + '"'); i = j
        elif c == "'":
            m = re.match(r"'(\\.[^']*|[^'\\])'", src[i:])
            if m: out.append(blank(m.group(0))); i += len(m.group(0))
            else: out.append(c); i += 1
        else:
            out.append(c); i += 1
    return ''.join(out)

def test_spans(s):
    """Line spans of #[cfg(test)] items (mod or fn)."""
    spans = []
    for m in re.finditer(r'#\[cfg\(test\)\]', s):
        b = s.find('{', m.end()); semi = s.find(';', m.end())
        if b < 0 or (0 <= semi < b): continue
        d = 0; j = b
        while j < len(s):
            if s[j] == '{': d += 1
            elif s[j] == '}':
                d -= 1
                if d == 0: break
            j += 1
        spans.append((m.start(), j))
    return spans

FN = re.compile(r'\bfn\s+([A-Za-z_][A-Za-z0-9_]*)')
def functions(s):
    res = []
    for m in FN.finditer(s):
        # find body '{' before any ';' at paren/angle depth 0
        j = m.end(); d = 0; body = -1
        while j < len(s):
            ch = s[j]
            if ch in '([': d += 1
            elif ch in ')]': d -= 1
            elif ch == ';' and d == 0: break
            elif ch == '{' and d == 0: body = j; break
            j += 1
        if body < 0: continue
        d = 0; k = body
        while k < len(s):
            if s[k] == '{': d += 1
            elif s[k] == '}':
                d -= 1
                if d == 0: break
            k += 1
        res.append((m.group(1), m.start(), body, k))
    return res

def main():
    files = []
    for root in sys.argv[1:]:
        if os.path.isfile(root): files.append(root); continue
        for dp, dn, fn in os.walk(root):
            if '/target' in dp: continue
            for f in fn:
                if f.endswith('.rs'): files.append(os.path.join(dp, f))
    files.sort()
    tot = collections.Counter(); fnrows = []; rec = []; loops = []
    pats = {
        'assert!': r'\bassert(_eq|_ne)?!', 'debug_assert!': r'\bdebug_assert(_eq|_ne)?!',
        'unwrap()': r'\.unwrap\(\)', 'expect(': r'\.expect\(', 'panic!': r'\bpanic!',
        'unreachable!': r'\bunreachable!', 'todo!/unimplemented!': r'\b(todo|unimplemented)!',
        'let _ =': r'\blet\s+_\s*=', '.ok();': r'\.ok\(\)\s*;', 'unsafe': r'\bunsafe\b',
        'macro_rules!': r'\bmacro_rules!', '#[cfg(': r'#!?\[cfg(_attr)?\(', 'cfg!(': r'\bcfg!\(',
        'dyn ': r'\bdyn\s', 'fn-pointer type': r'[:<(,]\s*(unsafe\s+)?(extern\s+"[^"]*"\s+)?fn\s*\(',
        'impl Fn/FnMut/FnOnce': r'\b(impl|dyn)\s+Fn(Mut|Once)?\b|:\s*Fn(Mut|Once)?\s*\(',
        'loop {': r'\bloop\s*\{', 'while': r'\bwhile\b', 'for .. in': r'\bfor\s+[^;{]*?\bin\b',
        'static mut': r'\bstatic\s+mut\b', 'static': r'^\s*(pub(\([a-z]+\))?\s+)?static\s', 'unbounded_channel': r'unbounded_channel|unbounded\(',
        'Err(': r'\bErr\(', '?': r'\?\s*[;,)\n.]', '#[allow(': r'#!?\[allow\(', '#[must_use': r'#\[must_use',
        'Box::new': r'\bBox::new\(', 'Vec/vec!': r'\bVec::(new|with_capacity)\(|\bvec!\[', '.clone()': r'\.clone\(\)',
        'goto-ish labeled break/continue': r"\b(break|continue)\s+'",
    }
    for f in files:
        raw = open(f, encoding='utf-8').read(); s = strip(raw)
        spans = test_spans(s)
        def in_test(pos): return any(a <= pos <= b for a, b in spans)
        prod = ''.join(' ' if (in_test(i) and ch != '\n') else ch for i, ch in enumerate(s)) if spans else s
        tot['files'] += 1
        tot['lines (non-blank, non-comment, non-test)'] += sum(1 for l in prod.split('\n') if l.strip())
        for k, p in pats.items():
            tot[k] += len(re.findall(p, prod, re.M))
        for m in re.finditer(r'\bloop\s*\{|\bwhile\b', prod):
            ln = prod.count('\n', 0, m.start()) + 1
            loops.append((f, ln, raw.split('\n')[ln-1].strip()[:110]))
        for name, st, b, e in functions(prod):
            body = prod[b:e+1]
            nlines = sum(1 for l in body.split('\n') if l.strip())
            a = len(re.findall(r'\b(debug_)?assert(_eq|_ne)?!', body))
            fnrows.append((nlines, f, prod.count('\n', 0, st) + 1, name, a))
            inner = body[1:]
            if re.search(r'\bfn\s+' + re.escape(name) + r'\b', inner):
                continue
            for h in re.finditer(r'\b' + re.escape(name) + r'\s*\(', inner):
                before = inner[:h.start()].rstrip()
                if before.endswith('.') or before.endswith('::'):
                    if not re.search(r'(\bself\s*\.|\bSelf\s*::)$', before):
                        continue
                rec.append((f, prod.count('\n', 0, st) + 1, name))
                break
    print('== totals (production code: #[cfg(test)] items blanked)')
    for k, v in tot.items(): print(f'{v:7d}  {k}')
    fnrows.sort(reverse=True)
    n = len(fnrows); over = [r for r in fnrows if r[0] > 60]
    print(f'\n== functions: {n}; over 60 lines: {len(over)} ({100*len(over)/max(n,1):.1f}%); median {sorted(r[0] for r in fnrows)[n//2] if n else 0}')
    withassert = sum(1 for r in fnrows if r[4]); asum = sum(r[4] for r in fnrows)
    print(f'   assertions inside fn bodies: {asum}; per fn {asum/max(n,1):.3f}; fns with >=1: {withassert}')
    for r in fnrows[:25]: print(f'   {r[0]:5d}  {r[1]}:{r[2]}  {r[3]}')
    print('\n== self-recursion candidates (name-based)')
    for r in rec: print(f'   {r[0]}:{r[1]}  {r[2]}')
    print('\n== loop/while sites')
    for r in loops: print(f'   {r[0]}:{r[1]}  {r[2]}')
main()
