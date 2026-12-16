#!/usr/bin/env python3
"""Round 50, track exact: independent re-enumeration of the NON-SINGULAR T_3 tilings (second check of the enumerator in
round50_exact_ring.py).  Built on the transition system of Round 49's Python filter (round49_exact_gapfilter.search): the same tile
types and costs, but without the state memo (every tile sequence is enumerated), without bead / corner transitions (non-singular
only), with every shell as anchor and every closure edge separately; tilings are compared as cyclic sets of
(start position on v, type, rotation, length) with the edge after each tile.

usage: python3 round50_exact_tilecheck.py SURVFILE [K NCH]   ->  'TCHK OK|DIFF W u v n_ring n_check'"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round49_exact_gapfilter as G
from round47_exact_wordlib import Rel
import round50_exact_ring as RG

FREE = G.FREE


def all_nonsingular(T, v, sigma=3):
    N = len(v); vv = v * 2; n = T.n; budget = 2 * sigma; gmax = T.gmax
    maxt = min(n // 2, N)
    occ = {(j, l): T.occ(vv[j:j + l]) for j in range(N) for l in range(1, maxt + 1)}
    found = set()
    for j0 in range(N):
        for l0 in range(1, maxt + 1):
            for i0 in occ[(j0, l0)]:
                if T.pc(i0, l0, n) > 3: continue
                # path: list of (offset, typ, rot, len, left edge); cost of finalised tiles
                stack = [([(0, 'S', i0, l0, None)], 1, 0, 0)]
                while stack:
                    path, nS, cost, gap = stack.pop()
                    o = path[-1][0] + path[-1][3]
                    if cost > budget or gap > gmax or nS > sigma: continue
                    last = path[-1]
                    if o == N:
                        if nS != sigma: continue
                        # closure: edge between last tile and the anchor
                        for e in [FREE] + list(range(1, T.common(last[2], last[3], i0) + 1)):
                            c = cost + (4 if e == FREE else 0)
                            if len(path) > 1: c += T.cost(last[1], last[2], last[3], last[4], e)
                            eA = path[1][4] if len(path) > 1 else e
                            c += T.cost('S', i0, l0, e, eA)
                            if c <= budget:
                                edges = [path[k + 1][4] for k in range(len(path) - 1)] + [e]
                                key = frozenset(((j0 + t[0]) % N, t[1], t[2], t[3], edges[k]) for k, t in enumerate(path))
                                found.add(key)
                        continue
                    j = (j0 + o) % N; rem = N - o
                    for l in range(1, min(maxt, rem) + 1):
                        for iY in occ[(j, l)]:
                            ytypes = (['S'] if T.pc(iY, l, n) <= 3 else []) + ['B', 'C']
                            for e in [FREE] + list(range(1, T.common(last[2], last[3], iY) + 1)):
                                c = cost + (4 if e == FREE else 0)
                                if len(path) > 1: c += T.cost(last[1], last[2], last[3], last[4], e)
                                if c > budget: continue
                                for ty in ytypes:
                                    stack.append((path + [(o, ty, iY, l, e)], nS + (ty == 'S'), c, gap + (0 if ty == 'S' else l)))
    return found


def ring_keys(W, v, sigma=3):
    C = RG.Ctx(W, v, sigma); N = len(v)
    out = set()
    for j0, tiles, edges in RG.enum_tilings(C, v, sigma):
        out.add(frozenset(((j0 + t[0]) % N, t[1], t[2], t[3], edges[k]) for k, t in enumerate(tiles)))
    return out


def main():
    fn = sys.argv[1]; K, NCH = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    ix = -1
    for ln in open(fn):
        if not ln.startswith('SURV'): continue
        ix += 1
        if ix % NCH != K: continue
        f = ln.split(); W, u, v = f[2], f[4], f[6]
        R = Rel(W); T = G.Rl(W, len(v) - 3 * (R.n - R.P[3]))
        a = ring_keys(W, v); b = all_nonsingular(T, v)
        print('TCHK %s W %s u %s v %s ring %d check %d' % ('OK' if a == b else 'DIFF', W, u, v, len(a), len(b)), flush=True)


if __name__ == '__main__':
    main()
