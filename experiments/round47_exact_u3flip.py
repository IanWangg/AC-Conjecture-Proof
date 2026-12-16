#!/usr/bin/env python3
"""Round 47, track exact (research/round-47-exact.md section 3.1b): strongly reduced conjugates of U3SITE words by site flips.
For every (W, u) of the U3SITE pairs (lines "TAG W s L u lines" from round47_exact_u3swap.py pairs), breadth-first search over
words obtained from u by flipping k-sites (k <= 3): a cyclic subword a = r[:l] (r a rotation of W^{+-1}) whose complement r[l:]
is a product of <= 3 pieces is replaced by inv(r[l:]) (a = inv(r[l:]) in G_W), the result is cyclically reduced and, if needed,
Dehn-reduced (greedy).  Every word met is conjugate to u.  The first strongly reduced word found (Dehn-reduced, no 3-site) is
reported in the U3SCAN format of round47_exact_u3scan.py ("U3SCAN W u cap 0 full 0 ball 0 dehnred 0 strong 1 u'"), so that
round47_exact_u3swap.py info / mincapin can be run on it.  Theorem S does not restrict |u'|.
Usage: python3 round47_exact_u3flip.py U3PAIRS DEPTH MAXWORDS
"""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import Rel, cyc_red, inv, canon


def dehn_reduce(R, z):
    z = cyc_red(z)
    while True:
        N = len(z)
        if N == 0:
            return z
        zz = z * 2; best = None
        for p in range(N):
            k = 0; lim = min(N, R.n)
            while k < lim and R.pref.get(zz[p:p + k + 1], 0) >= 1:
                k += 1
            if 2 * k > R.n:
                best = (p, k); break
        if best is None:
            return z
        p, k = best; a = zz[p:p + k]
        r = next(r for r in R.R if r.startswith(a))
        z = cyc_red(inv(r[k:]) + zz[p + k:p + N])


def flips(R, z):
    N = len(z); zz = z * 2
    for p, l, r in R.sites(z, 3):
        yield cyc_red(inv(r[l:]) + zz[p + l:p + N])


def main():
    depth, maxw = int(sys.argv[2]), int(sys.argv[3])
    seen_pairs = set(); stats = collections.Counter()
    for ln in open(sys.argv[1]):
        t, W, s, L, u, ml = ln.split()
        if (W, u) in seen_pairs:
            continue
        seen_pairs.add((W, u)); R = Rel(W)
        front = [u]; met = {canon(u)}; found = None
        for d in range(depth):
            nxt = []
            for z in front:
                for z1 in flips(R, z):
                    z2 = dehn_reduce(R, z1); c = canon(z2)
                    if c in met:
                        continue
                    met.add(c); nxt.append(z2)
                    if R.strongly_reduced(z2):
                        found = (z2, d + 1); break
                    if len(met) >= maxw:
                        break
                if found or len(met) >= maxw:
                    break
            if found or len(met) >= maxw or not nxt:
                break
            front = nxt
        if found:
            stats['found'] += 1
            print(f"U3SCAN {W} {u} cap 0 full 0 ball 0 dehnred 0 strong 1 {found[0]}")
            print(f"# FLIP W {W} u {u} u' {found[0]} |u'| {len(found[0])} depth {found[1]} met {len(met)}", file=sys.stderr)
        else:
            stats['none'] += 1
    print('# u3flip', dict(stats), file=sys.stderr)


if __name__ == '__main__':
    main()
