#!/usr/bin/env python3
"""Round 52, track exact: facts about the U3SITE pairs (research/round-52-exact.md section 5).

A u-shell is a region with one run on u and i = 3: its run is a 3-site of u, a cyclic subword t = r[0, l) of a relator r in R
(rotations of W^{+-1}) whose complement r[l, n) is a product of <= 3 pieces.  Distinct u-shells have disjoint runs, so the number
tau of u-shells of any diagram is at most the largest number of pairwise disjoint 3-site occurrences in the cyclic word u.

usage: round52_exact_u3.py count FILE      FILE: lines containing 'CERT3 W <W> ... u <u> ...' or 'PAIR ... W <W> u <u> ...' with the
                                           word U3SITE (gz allowed); one U3 line per distinct (W, u): |u|, n, number of 3-site
                                           occurrences, tau bound
       round52_exact_u3.py flip FILE L     for each pair and 3-site occurrence s (with complement c): u' = (u with s replaced by
                                           c^-1), cyclically reduced: |u'|, whether u' has a 3-site, whether u' is cyclically
                                           Dehn-reduced (no cyclic subword r[0, l) with 2l > n)
"""
import sys, os, gzip, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round49_exact_gapfilter import Rl
from round47_exact_wordlib import inv


def pairs(fn):
    seen = []
    op = gzip.open if fn.endswith('.gz') else open
    for ln in op(fn, 'rt'):
        if 'U3SITE' not in ln or ln.startswith('#'):
            continue
        f = ln.split()
        if 'W' not in f or 'u' not in f:
            continue
        W = f[f.index('W') + 1]
        u = f[len(f) - 1 - f[::-1].index('u') + 1]
        if (W, u) not in seen:
            seen.append((W, u))
    return seen


def sites(T, u):
    n, N = T.n, len(u)
    uu = u * 2
    occ = set()
    for i, r in enumerate(T.rots):
        for l in range(1, min(n, N + 1)):
            if T.pc(i, l, n) <= 3:
                t = r[:l]
                for s in range(N):
                    if uu[s:s + l] == t:
                        occ.add((s, l, r[l:]))
    return occ


def tau(occ, N):
    arcs = [frozenset((s + x) % N for x in range(l)) for (s, l, _) in occ]
    best = 0
    for k in range(1, len(arcs) + 1):
        if any(all(not (a & b) for a, b in itertools.combinations(c, 2)) for c in itertools.combinations(arcs, k)):
            best = k
        else:
            break
    return best


def cycred(w):
    out = []
    for ch in w:
        if out and out[-1] == ch.swapcase():
            out.pop()
        else:
            out.append(ch)
    w = ''.join(out)
    while len(w) >= 2 and w[0] == w[-1].swapcase():
        w = w[1:-1]
    return w


def dehn_reduced(T, w):
    n, N = T.n, len(w)
    ww = w * 2
    return not any(r[:l] in ww[:N + l - 1] for r in T.rots for l in range(n // 2 + 1, min(n, N) + 1))


def main():
    mode, fn = sys.argv[1], sys.argv[2]
    cache = {}
    stat = Counter()
    for W, u in pairs(fn):
        if W not in cache:
            cache[W] = Rl(W, 0)
        T = cache[W]
        occ = sites(T, u)
        if mode == 'count':
            t = tau(occ, len(u))
            stat['tau %d' % t] += 1
            stat['sites %d' % len(occ)] += 1
            print('U3 W %s u %s |u| %d n %d sites %d tau %d' % (W, u, len(u), T.n, len(occ), t))
        else:
            L = int(sys.argv[3])
            res = []
            for (s, l, c) in sorted(occ):
                rest = (u * 2)[s + l:s + len(u)]
                up = cycred(inv(c) + rest)
                h3 = bool(sites(T, up))
                dr = dehn_reduced(T, up)
                stat['flips'] += 1
                stat['|u\'| > |u|' if len(up) > len(u) else '|u\'| <= |u|'] += 1
                stat['Dehn-reduced' if dr else 'not Dehn-reduced'] += 1
                stat['has a 3-site' if h3 else 'no 3-site'] += 1
                res.append('%s(%d%s%s)' % (up, len(up), ',3site' if h3 else '', '' if dr else ',notDehn'))
            print('FLIP W %s u %s |u| %d n %d flips %s' % (W, u, len(u), T.n, ' '.join(res)))
    print('# %s: %s' % (mode, dict(sorted(stat.items()))))


if __name__ == '__main__':
    main()
