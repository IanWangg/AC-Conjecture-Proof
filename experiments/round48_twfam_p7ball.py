#!/usr/bin/env python3
"""Round 48 twfam: heuristic look at T(2,7)-partners of the members (research/round-48-twfam.md, section 3.3).

A T(2,P)-partner of w needs psi in Aut F2 with rho_P psi(w) ~ rho_P(c)^{+-1} in Z/P * Z/2 (condition (i) of R44 Theorem C;
c = R38's c1 for P = 5, c0 for P = 7), in particular ||rho_P psi(w)|| = ||rho_P c|| (34 for P = 5, 22 for P = 7).
This script walks the Nielsen graph of generating pairs (g, h) = (rho_P psi(x), rho_P psi(y)) breadth first from (a, b)
(moves (g,h) -> (h,g), (g^-1,h), (gh,h), (hg,h), i.e. psi of word length <= DEPTH), and records the cyclic syllable
length of w(g, h) and whether it is conjugate to rho_P(c)^{+-1}.  BOUNDED and HEURISTIC: it says nothing about deep psi.
usage: python3 round48_twfam_p7ball.py P DEPTH
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round38_twinf_partners import c0, c1
from round36_peak_wh import cred
from round46_twfam_orbitdrv import word


def mk(P):
    def push(u, s):                       # u: list of syllables (0 = b, e = a^e, 1 <= e < P), right-multiply by s
        if u and s == 0 and u[-1] == 0:
            u.pop()
        elif u and s != 0 and u[-1] != 0:
            e = (u[-1] + s) % P
            if e:
                u[-1] = e
            else:
                u.pop()
        else:
            u.append(s)

    def mul(u, v):
        r = list(u)
        for s in v:
            push(r, s)
        return r

    def inv(u):
        return [0 if s == 0 else P - s for s in reversed(u)]

    def cyc(u):                           # cyclically reduced syllable sequence (a conjugate of u)
        u = list(u)
        while len(u) >= 2:
            f, l = u[0], u[-1]
            if f == 0 and l == 0:
                u = u[1:-1]
            elif f != 0 and l != 0:
                e = (f + l) % P
                u = ([e] if e else []) + u[1:-1]
            else:
                break
        return u

    def key(u):                           # rotation-canonical form of a cyclically reduced element
        u = cyc(u)
        n = len(u)
        return min(tuple(u[i:] + u[:i]) for i in range(n)) if n else ()

    def evalw(w, g, h):
        m = {'x': g, 'X': inv(g), 'y': h, 'Y': inv(h)}
        r = []
        for ch in w:
            for s in m[ch]:
                push(r, s)
        return r
    return mul, inv, cyc, key, evalw


def main():
    P, depth = int(sys.argv[1]), int(sys.argv[2])
    mul, inv, cyc, key, evalw = mk(P)
    c = {5: c1, 7: c0}[P]
    a, b = [1], [0]
    cg = evalw(c, a, b)
    targets = {key(cg), key(inv(cg))}
    tl = len(cyc(cg))
    for tag in ('m344', 'm504'):
        w = cred(word(tag))
        seen = {(tuple(a), tuple(b))}
        fr = [(a, b)]
        best, nhit, nodes = None, 0, 0
        hist = {}
        for dpt in range(depth + 1):
            nf = []
            for g, h in fr:
                nodes += 1
                v = evalw(w, g, h)
                L = len(cyc(v))
                hist[L] = hist.get(L, 0) + 1
                if best is None or L < best[0]:
                    best = (L, dpt)
                if L == tl and key(v) in targets:
                    nhit += 1
                if dpt == depth:
                    continue
                for g2, h2 in ((h, g), (inv(g), h), (mul(g, h), h), (mul(h, g), h)):
                    k2 = (tuple(g2), tuple(h2))
                    if k2 not in seen:
                        seen.add(k2)
                        nf.append((g2, h2))
            fr = nf
        small = sorted(hist.items())[:6]
        print(f"# P={P} {tag}: Nielsen ball of depth {depth}: {nodes} pairs; ||rho_P(c)|| = {tl}; "
              f"min ||w(g,h)|| = {best[0]} (first at depth {best[1]}); pairs with w(g,h) ~ rho_P(c)^(+-1): {nhit}; "
              f"smallest lengths (length: count) {small}", flush=True)


if __name__ == '__main__':
    main()
