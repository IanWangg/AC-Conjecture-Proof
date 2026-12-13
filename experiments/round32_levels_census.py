#!/usr/bin/env python3
"""Round 32 (levels): all flip cokernels M_m(W,c) = <x,y | Wc, c^m> of a relator R, up to the key reduction
(W = P^-1 R^e P  =>  M_m(W,c) = <x,y | R^e c', c'^m>, c' = P c P^-1; key (e,c') ~ (-e, c'^-1); see
round32_levels_newpairs.key).  c runs over all freely reduced words of length <= L whose cyclic reduction is
primitive in F2 (Whitehead test: a cyclically reduced word of length > 1 is primitive iff some Whitehead
automorphism shortens it, applied until length 1 or no shortening).  The cokernel does not depend on v, so this
census covers every side-B pair (Wc, v) with W a rotation of R^{+-1} and |c| <= L, for every v.
Output: one line "W c m" per distinct cokernel (input format of round31_levels_tcscreen.py / pgl2batch).
Usage: python3 -B round32_levels_census.py L m [R] > CASES      (R defaults to L24_53)
"""
import sys, os
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round32_levels_newpairs import key, inv, red

INVc = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def words(L):
    cur, out = [''], []
    for _ in range(L):
        cur = [w + ch for w in cur for ch in 'xXyY' if not w or w[-1] != INVc[ch]]
        out += cur
    return out


def cycred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INVc[w[-1]]:
        w = w[1:-1]
    return w


def subst(w, img):
    return cycred(''.join(img[ch] for ch in w))


# Whitehead automorphisms of F2 (up to inner): x -> x y^e, x -> y^e x, x -> y^-e x y^e and the same with x <-> y
def whitehead_images():
    ims = []
    for a, b in (('x', 'y'), ('y', 'x')):
        A, Bc = a.upper(), b.upper()
        for e in (b, Bc):
            ei = INVc[e]
            for kind in ('r', 'l', 'c'):
                img = {ch: ch for ch in 'xXyY'}
                if kind == 'r':
                    img[a], img[A] = a + e, ei + A
                elif kind == 'l':
                    img[a], img[A] = e + a, A + ei
                else:
                    img[a], img[A] = ei + a + e, ei + A + e
                ims.append(img)
    return ims


WH = whitehead_images()


def primitive(w):
    c = cycred(w)
    ex, ey = c.count('x') - c.count('X'), c.count('y') - c.count('Y')
    if gcd(abs(ex), abs(ey)) != 1:
        return False
    while len(c) > 1:
        best = min((subst(c, img) for img in WH), key=len)
        if len(best) >= len(c):
            return False
        c = best
    return len(c) == 1


def main():
    L, m = int(sys.argv[1]), int(sys.argv[2])
    R = sys.argv[3] if len(sys.argv) > 3 else 'XXYxyXyxYxyXYYXyxyXYxyxY'
    cs = [w for w in words(L) if primitive(w)]
    Ws = sorted({RR[r:] + RR[:r] for RR in (R, inv(R)) for r in range(len(R))})
    seen = {}
    for W in Ws:
        for c in cs:
            e, cp = key(R, W, c)
            k = min((e, cp), (-e, inv(cp)))
            if k not in seen or len(c) < len(seen[k][1]):
                seen[k] = (W, c)
    print(len(cs), 'words c with primitive cyclic reduction;', len(seen), 'distinct cokernels', file=sys.stderr)
    for k, (W, c) in sorted(seen.items(), key=lambda t: (len(t[1][1]), t[0])):
        print(W, c, m)


if __name__ == '__main__':
    main()
