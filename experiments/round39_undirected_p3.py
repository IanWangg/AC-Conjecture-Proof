#!/usr/bin/env python3
"""Round 39, track undirected: the three-piece condition P3 (research/round-39-undirected.md §4).

W cyclically reduced, R = distinct rotations of W and W^-1, a piece = a common prefix of two distinct elements of R (every subword of a
piece is a piece), m = longest piece.  P3: every subword of an element of R that is a product of at most three pieces has length
< |W|/2.  C'(1/6) (6m < |W|) implies P3, and P3 implies C(7).  Theorem 2 of the report: for W not a proper power with P3, every
partner s' of s lies in the undirected ball of s of cap max(|s|, |s'|) + E(W), E(W) = max(2m, 10m - |W|, 16m - 2|W|).
The longest product of <= 3 pieces starting at a position is found greedily (pieces are closed under subwords, so the longest piece at
each step is optimal); the number of pieces needed for an element of R likewise (C(p) = every element of R needs >= p pieces).
Modes:
  census FILE...           per class (signature C lines or class dumps "W ..."): C'(1/6), P3, C(7), proper power; counts per line
                           and per class, and the distribution of E(W) and of the cap L + E(W) for P3 classes that are not C'(1/6);
  scan SIG L0 [BUDGET]     input lines "W s L0 CAP BUDGET" for `round39_undirected_open --symbfs --famballs2` for every component
                           (C line: class W, minimal word s) whose class is P3 but not C'(1/6), with CAP = max(L0, |s|) + E(W) <= 60
                           (components with a larger cap are counted on stderr, not written);
  fraction SIG             component lines of a closure signature: all, budget-full ("full 1"), C'(1/6) (and budget-full among
                           them), P3 but not C'(1/6) (the exact-cap fraction of research/round-39-undirected.md section 5.2);
  gaining SCANFILE         classify (C'(1/6) / P3 / C(7) / not C(7)) the classes of the FAMBALLS lines marked DIFFERENT of a famballs
                           scan output (e.g. results/round38_coverage_scan30.txt: the components whose cap-26 family grows at cap 30).
"""
import sys
from collections import Counter
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def winv(w): return ''.join(INV[c] for c in reversed(w))
def proper_power(w):
    n = len(w)
    return any(n % d == 0 and w == w[d:] + w[:d] for d in range(1, n))
_cache = {}
def analyse(W):
    if W in _cache: return _cache[W]
    n = len(W); R = set()
    for v in (W, winv(W)):
        for i in range(n): R.add(v[i:] + v[:i])
    pref = Counter()
    for r in R:
        for l in range(1, n + 1): pref[r[:l]] += 1
    def longest_piece_at(rr, pos):
        j = pos
        while j < pos + n and pref[rr[pos:j + 1]] >= 2: j += 1
        return j
    m = 0; best3 = 0; minp = 10 ** 9
    for r in R:
        rr = r + r + r
        j = longest_piece_at(rr, 0); m = max(m, j)
        pos = 0; cnt = 0; reach = []
        while pos < n and cnt < 64:
            j = longest_piece_at(rr, pos)
            if j == pos: break
            pos = j; cnt += 1; reach.append(pos)
        if pos >= n: minp = min(minp, cnt)
        best3 = max(best3, reach[min(2, len(reach) - 1)] if reach else 0)
    res = dict(n=n, m=m, b3=best3, minp=minp, pp=proper_power(W), c16=(6 * m < n), p3=(2 * best3 < n),
               E=max(2 * m, 10 * m - n, 16 * m - 2 * n))
    _cache[W] = res
    return res
def words_of(fn):
    for ln in open(fn):
        f = ln.split()
        if not f or ln.startswith('#') or f[0] in ('N', 'E'): continue
        if f[0] == 'C' and len(f) > 3: yield f[2], f[3]
        else: yield f[0], None
def census(files, L0=26):
    for fn in files:
        lines = Counter(); classes = {}; Ed = Counter()
        for W, s in words_of(fn):
            a = analyse(W); classes[W] = a
            lines['all'] += 1
            if a['pp']: lines['proper power'] += 1; continue
            if a['c16']: lines["C'(1/6)"] += 1
            if a['p3']: lines['P3'] += 1
            if a['p3'] and not a['c16']: lines["P3, not C'(1/6)"] += 1
            if a['minp'] >= 7: lines['C(7)'] += 1
        cl = Counter()
        for W, a in classes.items():
            cl['classes'] += 1
            if a['pp']: continue
            cl["C'(1/6)"] += a['c16']; cl['P3'] += a['p3']; cl["P3, not C'(1/6)"] += (a['p3'] and not a['c16']); cl['C(7)'] += (a['minp'] >= 7)
            if a['p3'] and not a['c16']: Ed[(a['m'], a['n'], a['E'])] += 1
            if a['c16'] and not a['p3']: print('IMPLICATION FAILED', W); sys.exit(1)
            if a['p3'] and a['minp'] < 7: print('IMPLICATION FAILED (P3 -> C(7))', W); sys.exit(1)
        print(f'{fn}: lines {dict(lines)}')
        print(f'{fn}: classes {dict(cl)}')
        print(f'{fn}: P3 classes that are not C\'(1/6), by (m, |W|, E(W)): ' + ', '.join(f'{k}:{v}' for k, v in sorted(Ed.items())))
def scan(sig, L0, budget):
    nw = 0; big = 0; cl = set()
    for W, s in words_of(sig):
        if s is None: continue
        a = analyse(W)
        if a['pp'] or not a['p3'] or a['c16']: continue
        cap = max(L0, len(s)) + a['E']
        if cap > 60: big += 1; continue
        print(W, s, L0, cap, budget); nw += 1; cl.add(W)
    print(f'# scan lines {nw} (classes {len(cl)}), components with cap > 60 skipped: {big}', file=sys.stderr)
def fraction(fn):
    cnt = Counter()
    for ln in open(fn):
        if not ln.startswith('C '): continue
        f = ln.split(); W = f[2]; full = f[f.index('full') + 1] == '1'; a = analyse(W)
        cnt['lines'] += 1; cnt['budget-full'] += full
        if a['pp']: continue
        if a['c16']: cnt["C'(1/6)"] += 1; cnt["C'(1/6), budget-full"] += full
        elif a['p3']: cnt["P3, not C'(1/6)"] += 1
    print(f'{fn}: component lines {dict(cnt)}')
def gaining(fn):
    cnt = Counter(); tot = 0
    for ln in open(fn):
        if not ln.startswith('FAMBALLS') or 'DIFFERENT' not in ln: continue
        W = ln.split()[2]; a = analyse(W); tot += 1
        cnt["C'(1/6)" if a['c16'] else ('P3' if a['p3'] else ('C(7)' if a['minp'] >= 7 else 'not C(7)'))] += 1
    print(f'{fn}: DIFFERENT lines {tot}: {dict(cnt)}')
if __name__ == '__main__':
    if sys.argv[1] == 'census': census(sys.argv[2:])
    elif sys.argv[1] == 'gaining': gaining(sys.argv[2])
    elif sys.argv[1] == 'fraction': fraction(sys.argv[2])
    elif sys.argv[1] == 'scan': scan(sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else '3000000')
