#!/usr/bin/env python3
"""Round 40, track exact: sharpened excess of the exact partner cap for P3 classes (research/round-40-exact.md §1).

W cyclically reduced, R = distinct rotations of W and W^-1, a piece = a common prefix of two distinct elements of R, m = longest piece,
P_k = longest subword of an element of R that is a product of k pieces (greedy: pieces are closed under subwords, so the longest piece at
each step is optimal).  P3 <=> 2 P_3 < |W|.  Theorem 2 (Round 39): cap max(|s|,|s'|) + E(W), E = max(2m, 10m-|W|, 16m-2|W|).
Theorem 3 (Round 40): cap max(|s|,|s'|) + Estar(W),
  Estar = max(2m, P_2, 2P_4-|W|, 2P_4+2P_3-2|W|, 2P_4+2m-|W|, 2P_4+2P_3+2m-2|W|, 2P_4+2P_2+2m-2|W|)  (= max(2m, 2P_4+2m-|W|) under P3).
This file is an independent implementation (strings, prefix counting as in round39_undirected_p3.py) of the C++ piece_info of
experiments/round40_exact_open.cpp; mode `check` compares the two on the PIECE lines of `open40 --pieceinfo`.
Modes:
  census SIG L0              component lines (C lines) of a closure signature: classes C'(1/6) / P3 / neither, the distribution of E and Estar
                             and of the caps max(L0, |s|) + E resp. + Estar; Estar <= E and (under P3) Estar = max(2m, 2P_4+2m-|W|) <= 4m-1
                             are asserted on every class;
  scan SIG L0 BUDGET [MAXCAP] input lines "W s L0 CAP BUDGET tag" for `open40 --p3scan` (one per distinct (W, s) with P3, not a proper
                             power, CAP = max(L0, |s|) + Estar <= MAXCAP (default 60)), sorted by CAP, then |W| (descending), tag = c16 / p3;
  check PIECEFILE            compare with the C++ values (PIECE lines);
  ccensus SIG                (Q4) component lines and classes without P3 by the condition C(k), k <= 7 (C(k): P_{k-1} < |W|).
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
    def piece_end(rr, pos):            # end of the longest piece starting at pos (rr = r r r)
        j = pos
        while j < pos + n and pref[rr[pos:j + 1]] >= 2: j += 1
        return j
    P = [0] * 5
    for r in R:
        rr = r + r + r; pos = 0
        for k in range(1, 5):
            j = piece_end(rr, pos) if pos < n else pos
            pos = min(n, j); P[k] = max(P[k], pos)
    m, P2, P3, P4 = P[1], P[2], P[3], P[4]
    Eold = max(2 * m, 10 * m - n, 16 * m - 2 * n)
    Estar = max(2 * m, P2, 2 * P4 - n, 2 * P4 + 2 * P3 - 2 * n, 2 * P4 + 2 * m - n, 2 * P4 + 2 * P3 + 2 * m - 2 * n, 2 * P4 + 2 * P2 + 2 * m - 2 * n)
    res = dict(n=n, m=m, P2=P2, P3=P3, P4=P4, pp=proper_power(W), c16=(6 * m < n), p3=(2 * P3 < n), Eold=Eold, Estar=Estar)
    if not res['pp'] and res['p3']:
        assert Estar <= Eold, W
        assert Estar == max(2 * m, 2 * P4 + 2 * m - n), W
        assert Estar <= 4 * m - 1, W
    _cache[W] = res
    return res
def clines(fn):
    for ln in open(fn):
        if ln.startswith('C '):
            f = ln.split(); yield f[2], f[3], f[f.index('full') + 1] == '1'
def census(sig, L0):
    cnt = Counter(); cl = {}; capo = Counter(); caps = Counter(); Es = Counter()
    for W, s, full in clines(sig):
        a = analyse(W); cl[W] = a; cnt['lines'] += 1; cnt['budget-full lines'] += full
        if a['pp'] or not a['p3']: cnt['no proved cap'] += 1; continue
        kind = "C'(1/6)" if a['c16'] else "P3, not C'(1/6)"
        cnt[kind] += 1
        co = max(L0, len(s)) + a['Eold']; cs = max(L0, len(s)) + a['Estar']
        capo[(kind, co if co <= 60 else '>60')] += 1; caps[(kind, cs if cs <= 60 else '>60')] += 1
        Es[(kind, a['m'], a['n'], a['Eold'], a['Estar'])] += 1
    print(f'{sig}: component lines {dict(cnt)}')
    ncl = Counter()
    for W, a in cl.items():
        ncl['classes'] += 1
        if not a['pp'] and a['p3']: ncl["C'(1/6)" if a['c16'] else "P3, not C'(1/6)"] += 1
    print(f'{sig}: classes {dict(ncl)}')
    for kind in ("C'(1/6)", "P3, not C'(1/6)"):
        print(f'  {kind}: lines by cap max(L0,|s|)+E (Theorem 1\'/2): ' + ', '.join(f'{k[1]}:{v}' for k, v in sorted(capo.items(), key=lambda kv: (str(kv[0][1]).rjust(3))) if k[0] == kind))
        print(f'  {kind}: lines by cap max(L0,|s|)+Estar (Theorem 3):  ' + ', '.join(f'{k[1]}:{v}' for k, v in sorted(caps.items(), key=lambda kv: (str(kv[0][1]).rjust(3))) if k[0] == kind))
    print('  lines by (kind, m, |W|, E, Estar): ' + '; '.join(f'{k[0][:3]} m{k[1]} n{k[2]} E{k[3]} E*{k[4]}:{v}' for k, v in sorted(Es.items())))
def scan(sig, L0, budget, maxcap=60):
    seen = set(); out = []
    for W, s, full in clines(sig):
        a = analyse(W)
        if a['pp'] or not a['p3'] or (W, s) in seen: continue
        seen.add((W, s)); cap = max(L0, len(s)) + a['Estar']
        if cap > maxcap or len(s) > 60: continue
        out.append((cap, -a['n'], W, s, 'c16' if a['c16'] else 'p3'))
    out.sort()
    for cap, nn, W, s, tag in out: print(W, s, L0, cap, budget, tag)
    print(f'# scan lines {len(out)}', file=sys.stderr)
def check(fn):
    n = 0; bad = 0
    for ln in open(fn):
        if not ln.startswith('PIECE '): continue
        f = ln.split(); W = f[1]; d = dict(zip(f[2::2], map(int, f[3::2]))); a = analyse(W); n += 1
        for k in ('n', 'm', 'P2', 'P3', 'P4', 'Eold', 'Estar'):
            if d[k] != a[k]: bad += 1; print('MISMATCH', W, k, d[k], a[k]); break
        else:
            if (d['pp'], d['c16'], d['p3']) != (int(a['pp']), int(a['c16']), int(a['p3'])): bad += 1; print('MISMATCH flags', W)
    print(f'# check: {n} classes, mismatches {bad}')
def pk_list(W, K=6):
    """P_1..P_K (longest products of k pieces inside an element of R), same greedy as analyse()."""
    n = len(W); R = set()
    for v in (W, winv(W)):
        for i in range(n): R.add(v[i:] + v[:i])
    pref = Counter()
    for r in R:
        for l in range(1, n + 1): pref[r[:l]] += 1
    P = [0] * (K + 1)
    for r in R:
        rr = r + r + r; pos = 0
        for k in range(1, K + 1):
            j = pos
            if pos < n:
                while j < pos + n and pref[rr[pos:j + 1]] >= 2: j += 1
            pos = min(n, j); P[k] = max(P[k], pos)
    return P
def ccensus(sig):
    """Q4: component lines without P3 (and not proper powers), by the small-cancellation condition C(k) (P_{k-1} < |W|)."""
    cnt = Counter(); seen = {}
    for W, s, full in clines(sig):
        if W not in seen:
            a = analyse(W)
            if a['pp']: seen[W] = 'proper power'
            elif a['p3']: seen[W] = 'P3'
            else:
                P = pk_list(W); n = len(W)
                ck = max([k for k in range(2, 8) if P[k - 1] < n], default=1)
                seen[W] = 'not P3, C(%d)%s' % (ck, '' if ck < 7 else ' or better')
        cnt[seen[W]] += 1
    print(f'{sig}: component lines by condition: ' + ', '.join(f'{k}: {v}' for k, v in sorted(cnt.items())))
    cc = Counter(seen.values())
    print(f'{sig}: classes by condition: ' + ', '.join(f'{k}: {v}' for k, v in sorted(cc.items())))
if __name__ == '__main__':
    if sys.argv[1] == 'census': census(sys.argv[2], int(sys.argv[3]))
    elif sys.argv[1] == 'scan': scan(sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 60)
    elif sys.argv[1] == 'check': check(sys.argv[2])
    elif sys.argv[1] == 'ccensus': ccensus(sys.argv[2])
