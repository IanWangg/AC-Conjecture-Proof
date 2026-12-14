#!/usr/bin/env python3
"""Round 36, track peak: keys of the torus families Fam(t, [W]) of all T(2,.) end states (E lines) of a --sig file.
Usage: python3 round36_peak_ekeys.py SIGFILE"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import *
from round36_peak_keys import gbar_necklace, canon_neck, chi
_tn = {}
def torus_normalize(t):
    """automorphism theta with theta(t) ~ (x^P y^2)^{+-1} cyclically; returns (P, theta)"""
    k = ccanon(t)
    if k in _tn: return _tn[k]
    m, phi = wmin(t)
    # BFS over the level of m tracking automorphisms
    start = cred(m); seen = {ccanon(start): (start, phi)}; order = [ccanon(start)]; i = 0
    res = None
    while i < len(order):
        u, th = seen[order[i]]; i += 1
        # two syllables x^{+-a} y^{+-b}?
        for cand in [u, inv(u)]:
            for r in range(len(cand)):
                c = cand[r:] + cand[:r]
                if c.count('x') + c.count('X') + c.count('y') + c.count('Y') != len(c): continue
                # pattern x^P y^2 exactly
                P = c.count('x')
                if P >= 3 and c == 'x' * P + 'yy': res = (P, th); break
            if res: break
        if res: break
        for g in WH:
            o = cred(apply(g, u))
            if len(o) != len(start): continue
            kk = ccanon(o)
            if kk not in seen: seen[kk] = (o, compose(g, th)); order.append(kk)
    if res is None:
        # try swapping to get x^P y^2 from y^P x^2 etc. by applying signed permutations at the end
        for u_k in order:
            u, th = seen[u_k]
            for g in [('y', 'x'), ('X', 'y'), ('x', 'Y'), ('Y', 'x'), ('y', 'X'), ('X', 'Y'), ('Y', 'X')]:
                o = cred(apply(g, u))
                for cand in [o, inv(o)]:
                    for r in range(len(cand)):
                        c = cand[r:] + cand[:r]; P = c.count('x')
                        if P >= 3 and c == 'x' * P + 'yy': res = (P, compose(g, th)); break
                    if res: break
                if res: break
            if res: break
    _tn[k] = res
    return res
keys = collections.Counter(); bad = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        if not line.startswith('E '): continue
        W, t = line.split()[1].split('|')
        res = torus_normalize(t)
        if res is None: bad += 1; continue
        P, th = res
        assert ccanon(apply(th, t)) == ccanon('x' * P + 'yy')
        Wn = cred(apply(th, W))
        keys[(P, canon_neck(P, gbar_necklace(P, Wn)), abs(chi(P, Wn)))] += 1
print('end states:', sum(keys.values()), 'not normalised:', bad)
for k, v in keys.items(): print(v, k)
