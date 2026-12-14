#!/usr/bin/env python3
"""Round 34, track e562: hidden reflections and reference group of a T(2,.)+T(2,.) pair.

For U = (r, s) with both relators of type T(2,.) prints the two hidden reflections rho_r, rho_s (R24, Lean
`hidden_mem_stab`), the trace of rho_r rho_s, and D = <rho_r, rho_s, -I> in the "a,b,c,d;..." format of r25orb
--ref (matrices with columns the exponent vectors of the images of x and y, as in experiments/round27_newcand_enum.py).
Usage: python3 round34_e562_refgroup.py r s
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from round24_chirality_tools import mmul, minv, matrix, torus_type  # noqa: E402

I2 = ((1, 0), (0, 1))


def hidden(P, Th):
    return mmul(mmul(Th, ((1, -P), (0, -1))), minv(Th))


def closure(gens, limit=24):
    seen = {I2}
    fr = [I2]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                p = mmul(g, h)
                if p not in seen:
                    seen.add(p)
                    nx.append(p)
                    if len(seen) > limit:
                        return None
        fr = nx
    return seen


def main():
    r, s = sys.argv[1], sys.argv[2]
    hs = []
    for w in (r, s):
        t = torus_type(w)
        if t is None:
            print(w, 'not torus')
            return
        P, Q, thinv = t
        Th = minv(matrix(thinv))
        if Q != 2:
            print(w, 'type T(%d,%d), no hidden reflection' % (Q, P))
            continue
        h = hidden(P, Th)
        hs.append(h)
        print('%s type T(2,%d) hidden reflection %s' % (w, P, h))
    if len(hs) == 2:
        pr = mmul(hs[0], hs[1])
        print('trace(rho_r rho_s) =', pr[0][0] + pr[1][1])
    G = closure(hs + [((-1, 0), (0, -1))])
    if G is None:
        print('D: infinite')
        return
    print('|D| =', len(G))
    print('REF', ';'.join('%d,%d,%d,%d' % (g[0][0], g[0][1], g[1][0], g[1][1]) for g in sorted(G)))


if __name__ == '__main__':
    main()
