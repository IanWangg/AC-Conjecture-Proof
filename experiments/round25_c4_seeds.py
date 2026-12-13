#!/usr/bin/env python3
"""Round 25, track c4: long-conjugator ("frozen-move") seeds for the framed orbit-graph engine.

For a pair U = (r, s) this prints the states
    (r, cyc(s . g r^e g^-1))   and   (cyc(r . g s^e g^-1), s)
for every freely reduced g with 1 <= |g| <= ELL and e = +-1 (cyc = cyclic reduction).  Each is
AC-equivalent to U by three explicit moves (conjugate the donor by g, multiply, conjugate back;
invert the donor first and afterwards when e = -1), so it is a root of frame I for
`round25_c4_orbit --seeds`.  The orbit graph itself only uses rotation conjugators (cyclic
products), so these seeds can lie outside the explored component of U although they are
AC-equivalent to U by a single frozen move.

    python3 experiments/round25_c4_seeds.py xxxxyXy,xyyyxYY 8 > seeds.txt
"""
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def cyc(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def words(ell):
    out = ['']
    level = ['']
    for _ in range(ell):
        nxt = []
        for w in level:
            for c in 'xXyY':
                if w and w[-1] == INV[c]:
                    continue
                nxt.append(w + c)
        out += nxt
        level = nxt
    return out[1:]


def main(argv):
    r, s = argv[0].split(',')
    ell = int(argv[1])
    seen = set()
    for g in words(ell):
        for e in (1, -1):
            for t in (0, 1):
                a, b = (r, s) if t == 0 else (s, r)       # b is multiplied by a conjugate of a
                donor = a if e == 1 else inv(a)
                nb = cyc(b + g + donor + inv(g))
                if not nb:
                    continue
                st = (a, nb) if t == 0 else (nb, a)
                if st in seen:
                    continue
                seen.add(st)
                print('%s,%s' % st)


if __name__ == '__main__':
    main(sys.argv[1:])
