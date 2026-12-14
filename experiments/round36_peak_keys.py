#!/usr/bin/env python3
"""Round 36, track peak: R26-style keys of torus families (Gbar = Z/P * Z/2 necklace of the partner, normalised over
rotation, inversion and iota; |chi|).  By R30 Theorem T, two torus families with equal keys lie in one Aut-orbit.
Usage: python3 round36_peak_keys.py SIGFILE  (keys of all torus components and of all T(2,.) end states)"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import round36_peak_bott as B
def gbar_necklace(P, s):
    # reduced cyclic syllable sequence in Gbar = Z/P * Z/2 (x->a, y->b), as tuple of a-exponents in 1..P-1 (b-syllables are b)
    syl = []
    for ch in s:
        g = 0 if ch in 'xX' else 1; e = 1 if ch in 'xy' else -1
        syl.append([g, e])
    def norm(sy):
        out = []
        for g, e in sy:
            m = P if g == 0 else 2
            e %= m
            if e == 0: continue
            if out and out[-1][0] == g:
                out[-1][1] = (out[-1][1] + e) % m
                if out[-1][1] == 0: out.pop()
            else: out.append([g, e])
        return out
    sy = norm(syl)
    while len(sy) >= 2 and sy[0][0] == sy[-1][0]:
        g = sy[0][0]; m = P if g == 0 else 2
        e = (sy[0][1] + sy[-1][1]) % m
        sy = norm(sy[1:-1] + ([[g, e]] if e else []))
    seq = tuple(e for g, e in sy if g == 0)
    return seq
def canon_neck(P, seq):
    # normalise over rotation, inversion (reverse + negate), iota (negate)
    cands = []
    for t in [seq, tuple((-e) % P for e in seq), tuple(reversed(seq)), tuple((-e) % P for e in reversed(seq))]:
        for i in range(len(t)): cands.append(t[i:] + t[:i])
    return min(cands) if cands else ()
def chi(P, s):
    ex = s.count('x') - s.count('X'); ey = s.count('y') - s.count('Y')
    return 2 * ex - P * ey      # Q e_x - P e_y with Q = 2

if __name__ == '__main__':
    keys = collections.Counter()
    
    for fn in sys.argv[1:]:
        C, N = B.load(fn)
        for k, d in C.items():
            P = B.torus_P(d['W'])
            if not P: continue
            ne = canon_neck(P, gbar_necklace(P, d['minw']))
            keys[(P, ne, abs(chi(P, d['minw'])))] += 1
    for k, v in keys.items(): print(v, k)