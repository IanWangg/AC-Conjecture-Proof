#!/usr/bin/env python3
"""Round 28, track `finiteness`: exhaustive check of Theorem A (Length Lemma) and of the commutator fact
||[g,h]|| = 4 on every generating pair of Z/P * Z/Q reachable from (a, b) by Nielsen moves within a length bound.

Theorem A: for (g, h) the image of a basis of F(x,y) under x->a, y->b and |n| >= 3,
           ||g^n h^2|| >= (|n| - 2) ||g||   (|| || = Bass-Serre translation length).
usage: python3 -B experiments/round28_finiteness_lengthlemma.py P Q MAXLEN [MAXPAIRS]
"""
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP  # noqa: E402


def main():
    P, Q, maxlen = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    maxpairs = int(sys.argv[4]) if len(sys.argv) > 4 else 200000
    G = FP(P, Q)
    a, b = [(0, 1)], [(1, 1)]
    start = (tuple(a), tuple(b))
    seen = {start}
    dq = deque([start])
    viol, comm_bad, tight, checks = 0, 0, 0, 0
    ns = (3, -3, 5, -5, 7, -7, 9, -9)
    while dq and len(seen) < maxpairs:
        g, h = dq.popleft()
        gl, hl = list(g), list(h)
        # commutator
        c = G.mul(G.inv(gl), G.inv(hl), gl, hl)
        if G.tlen(c) != 4:
            comm_bad += 1
        for (x, y) in ((gl, hl), (hl, gl)):
            lx = G.tlen(x)
            y2 = G.mul(y, y)
            for n in ns:
                w = G.mul(G.pw(x, n), y2)
                lw = G.tlen(w)
                checks += 1
                if lw < (abs(n) - 2) * lx:
                    viol += 1
                    print('VIOLATION', x, y, n, lw, lx)
                elif lw == (abs(n) - 2) * lx and lx > 0:
                    tight += 1
        for (ng, nh) in ((hl, gl), (G.inv(gl), hl), (gl, G.mul(hl, gl)), (gl, G.mul(gl, hl)),
                         (gl, G.mul(hl, G.inv(gl))), (gl, G.mul(G.inv(gl), hl))):
            if len(ng) + len(nh) > maxlen:
                continue
            key = (tuple(ng), tuple(nh))
            if key not in seen:
                seen.add(key)
                dq.append(key)
    print(f'P={P} Q={Q} maxlen={maxlen}: pairs={len(seen)} T(2,n) checks={checks} violations={viol} '
          f'tight={tight} commutator length != 4: {comm_bad}')


if __name__ == '__main__':
    main()
