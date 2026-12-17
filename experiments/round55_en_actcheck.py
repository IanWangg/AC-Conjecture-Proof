#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §§1.2, 2): independent checker for the permutation records written by
round55_en_lowidx.py ('ACT W deg d ... sep n STRING x [..] y [..]', one record per transitive action) and by
round55_en_gqall.g ('EPI W H deg d sep n STRING x [..] y [..]').  The candidates t_1, t_2, ... of W and its node partner s
are read from a PAIRS file (lines 'W s t1 t2 ...'); for every record the checker verifies that x -> a, y -> b (0-based
images, right action) kills W, and that for every position marked 'C' the cycle types of t(a, b) and s(a, b) differ
(then t is conjugate to neither s nor s^-1 in G_W, since s^-1 has the cycle type of s).  'k' (t -> 1, s -> non-trivial) is
checked too; 'K' entries (same cycle type, non-conjugate in the image) are only counted, not verified.
usage: round55_en_actcheck.py PAIRS GAPOUT [GAPOUT ...]   (exit 1 on any failure)"""
import sys, re

def ev(w, a, b):
    n = len(a); ai = [0] * n; bi = [0] * n
    for i in range(n): ai[a[i]] = i; bi[b[i]] = i
    g = {'x': a, 'X': ai, 'y': b, 'Y': bi}
    r = list(range(n))
    for c in w: r = [g[c][r[i]] for i in range(n)]
    return r

def ctype(p):
    seen = [False] * len(p); c = []
    for i in range(len(p)):
        if not seen[i]:
            j = i; l = 0
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            c.append(l)
    return sorted(c)

def main():
    pairs = {}
    for l in open(sys.argv[1]):
        f = l.split()
        if len(f) >= 3 and not l.startswith('#'): pairs[f[0]] = (f[1], f[2:])
    ok = bad = kcount = 0
    for fn in sys.argv[2:]:
        txt = open(fn).read().replace('\\\n', '').replace('\n', ' ')
        for rec in re.split(r'(?=\b(?:ACT|EPI) )', txt):
            if not (rec.startswith('ACT ') or rec.startswith('EPI ')): continue
            rec = rec.split('#')[0].split('END')[0]
            W = rec.split()[1]
            m = re.search(r'sep\s+(\d+)\s+(\S+)', rec)
            xs = re.search(r'\sx\s*\[([^\]]*)\]', rec); ys = re.search(r'\sy\s*\[([^\]]*)\]', rec)
            if not (m and xs and ys) or W not in pairs: continue
            n, st = int(m.group(1)), m.group(2)
            a = [int(v) for v in xs.group(1).split(',')]; b = [int(v) for v in ys.group(1).split(',')]
            s, ts = pairs[W]
            if sorted(a) != list(range(len(a))) or sorted(b) != list(range(len(b))) or ev(W, a, b) != list(range(len(a))) \
                    or len(st) != len(ts) or sum(c in 'CKk' for c in st) != n:
                bad += 1; print('BAD record', W, st); continue
            S = ev(s, a, b); cs = ctype(S)
            for c, t in zip(st, ts):
                T = ev(t, a, b)
                if c == 'C':
                    if ctype(T) != cs: ok += 1
                    else: bad += 1; print('FAILED C', W, t)
                elif c == 'k':
                    if T == list(range(len(a))) and S != T: ok += 1
                    else: bad += 1; print('FAILED k', W, t)
                elif c == 'K': kcount += 1
    print('separations verified', ok, 'failed', bad, 'K entries (not checked)', kcount)
    return bad == 0

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
