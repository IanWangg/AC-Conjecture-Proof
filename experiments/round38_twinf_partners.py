#!/usr/bin/env python3
"""Round 38 twinf: exact 'all torus partners' test of (TW-infinity) by Theorem T (R30) + Lemma K.
For a cyclic word m, every T(2,P) relator t (P = 5, 7) with |t| <= ELL is tested: (t, m) is a state of Aut.f_i iff
key(phi_t t, phi_t m) = key_i, where phi_t(t) ~ (x^P y^2)^{+-1}.  Frame of such a state (literal E562 frame, left D-coset):
D mu(theta_i)^-1 mu(phi_t).  (TW-inf) on m <=> all hits give the same left D-coset (m with trivial stabiliser)."""
import sys, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, ccanon, apply, compose, mat, mmul, minv, pnorm, WH, WHM, wmin, level, stab, ab
from round36_peak_keys import gbar_necklace

def chi(P, s):
    return 2 * (s.count('x') - s.count('X')) - P * (s.count('y') - s.count('Y'))

def fullkey(P, s):
    seq = gbar_necklace(P, s); c = chi(P, s)
    neg = lambda t: tuple((-e) % P for e in t)
    cands = []
    for t, cc in [(seq, c), (tuple(reversed(seq)), c), (neg(seq), -c), (tuple(reversed(neg(seq))), -c)]:
        for i in range(max(1, len(t))): cands.append((t[i:] + t[:i], cc))
    return min(cands)

WHINV = [('xY', 'y'), ('xy', 'y'), ('x', 'yX'), ('x', 'yx'), ('y', 'x'), ('X', 'y'), ('x', 'Y')]

def torus_list(P, ell):
    """all cyclic words t (canonical) in the Aut-orbit of x^P y^2 with |t| <= ell, with phi_t: phi_t(t) ~ (x^P y^2)^{+-1}"""
    T = 'x' * P + 'yy'
    out = {ccanon(T): ('x', 'y')}
    fr = [(T, ('x', 'y'))]
    while fr:
        nf = []
        for u, phi in fr:
            for g, gi in zip(WH, WHINV):
                v = cred(apply(g, u))
                if len(v) > ell: continue
                k = ccanon(v)
                if k in out: continue
                ph2 = compose(phi, gi)          # phi o g^-1 : v -> u -> T
                out[k] = ph2; nf.append((v, ph2))
        fr = nf
    return out

D = None
def gen(gens):
    G = {(1, 0, 0, 1)}; fr = [(1, 0, 0, 1)]
    while fr:
        nf = []
        for g in fr:
            for h in gens:
                p = mmul(h, g)
                if p not in G: G.add(p); nf.append(p)
        fr = nf
    return G
D = gen([(1, -1, 0, -1), (-2, 1, -3, 2), (-1, 0, 0, -1)]); assert len(D) == 12
def dleft(F):
    return min(pnorm(mmul(d, F)) for d in D)

r0 = 'xxxxyXXXy'; s0 = 'xyXYYYXYYYXyxyyy'
TH = {7: ('x', 'yxxx'), 5: ('XXYXXXYXXXY', 'yxxx')}
c0 = cred(apply(TH[7], s0)); c1 = cred(apply(TH[5], r0))
assert ccanon(cred(apply(TH[7], r0))) == ccanon('x' * 7 + 'yy') and ccanon(cred(apply(TH[5], s0))) == ccanon('x' * 5 + 'yy')
KEY = {7: fullkey(7, c0), 5: fullkey(5, c1)}
MTH = {P: mat(TH[P]) for P in TH}

def partners(m, TL, other=None):
    """all hits (P, t, frame-left-coset) for the fixed word m; TL = {P: torus_list}"""
    hits = []
    am = ab(m)
    for P, L in TL.items():
        for t, phi in L.items():
            at = ab(t)
            if abs(at[0] * am[1] - at[1] * am[0]) != 1: continue
            s = cred(apply(phi, m))
            k = fullkey(P, s)
            if k == KEY[P]:
                F = mmul(minv(MTH[P]), mat(phi))
                hits.append((P, t, dleft(F), len(s)))
            elif other is not None and abs(k[1]) == 1 and len(k[0]) >= 1:
                other.append((P, t, k, len(s)))
    return hits

if __name__ == '__main__':
    print('c0', len(c0), KEY[7]); print('c1', len(c1), KEY[5])
    for P in (5, 7):
        for ell in (12, 15, 18, 21):
            print(P, ell, len(torus_list(P, ell)))
