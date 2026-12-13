#!/usr/bin/env python3
"""Round 29, track `bridges`: exhaustive tests of Theorem A_m and of the auxiliary bound used by
round29_bridges_tmsol.py, on all generating pairs of Zbar = Z/P * Z/Q reachable from (a, b) by Nielsen moves
within a total syllable length (images of bases of F(x,y)).

Checked for every pair (g, h) (both orderings), m = 2..MMAX and 3 <= |n| <= NMAX:
  (A_m)  ||g^n h^m|| >= (|n| - 2) ||g||                                     [Theorem A_m, proved in the report]
  (Lam)  for m >= 3: ||h|| <= max(L, ||g||, (L + |n| ||g||)/m), L = ||g^n h^m||  [case list of Theorem A_m]
  (Inv)  for m >= 3 and h hyperbolic: g^2 h^m is not elliptic               [used in case (c4)]
Usage: python3 round29_bridges_amtest.py P Q MAXLEN MAXPAIRS MMAX NMAX
"""
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP  # noqa: E402


def main():
    P, Q, maxlen, maxpairs, mmax, nmax = map(int, sys.argv[1:7])
    G = FP(P, Q)
    start = (((0, 1),), ((1, 1),))
    seen = {start}
    dq = deque([start])
    checks = 0
    viol_A = 0
    viol_L = 0
    viol_I = 0
    tight = {}
    while dq and len(seen) < maxpairs:
        g, h = dq.popleft()
        gl, hl = list(g), list(h)
        for (x, y) in ((gl, hl), (hl, gl)):
            lx = G.tlen(x)
            ly = G.tlen(y)
            for m in range(2, mmax + 1):
                ym = G.pw(y, m)
                if m >= 3 and ly > 0:
                    if G.tlen(G.mul(G.pw(x, 2), ym)) == 0:
                        viol_I += 1
                        print('INV-VIOLATION', x, y, m)
                for n in list(range(3, nmax + 1)) + list(range(-nmax, -2)):
                    L = G.tlen(G.mul(G.pw(x, n), ym))
                    checks += 1
                    if L < (abs(n) - 2) * lx:
                        viol_A += 1
                        print('A_m VIOLATION', x, y, m, n, L, lx)
                    elif lx > 0 and L == (abs(n) - 2) * lx:
                        tight[m] = tight.get(m, 0) + 1
                    if m >= 3 and ly > max(L, lx, (L + abs(n) * lx) / m):
                        viol_L += 1
                        print('LAMBDA VIOLATION', x, y, m, n, L, lx, ly)
        for (ng, nh) in ((hl, gl), (G.inv(gl), hl), (gl, G.mul(hl, gl)), (gl, G.mul(gl, hl)),
                         (gl, G.mul(hl, G.inv(gl))), (gl, G.mul(G.inv(gl), hl))):
            if len(ng) + len(nh) > maxlen:
                continue
            k = (tuple(ng), tuple(nh))
            if k not in seen:
                seen.add(k)
                dq.append(k)
    print(f'P={P} Q={Q} maxlen={maxlen} pairs={len(seen)} m=2..{mmax} 3<=|n|<={nmax}: checks={checks} '
          f'A_m violations={viol_A} Lambda violations={viol_L} g^2h^m-elliptic (h hyp) violations={viol_I} '
          f'tight cases per m={dict(sorted(tight.items()))}')


if __name__ == '__main__':
    main()
