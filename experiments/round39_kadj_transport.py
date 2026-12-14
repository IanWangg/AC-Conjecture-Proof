#!/usr/bin/env python3
"""Round 39 kadj: (K_adj) pairs over whole minimal level sets, transported to the class representative.
For each class word m (Whitehead-minimal), let w0 = m and walk its minimal level set by length-preserving Whitehead moves, keeping
an explicit automorphism phi_w (phi_w(w0) ~ w, cyclic words up to inversion) and its inverse.  For each level word w: base
partners t (Theorem T base key) and non-base-key T(2,5)/T(2,7) words t' (|t'| <= ELL, |det(ab t', ab w)| = 1), exactly as
round38_twinf_kadjsample.py / round39_kadj_pairs.py.  The pair (w, t', t) is equivalent under phi_w to (w0, phi_w^-1 t', phi_w^-1 t):
t' ~ t^{+-1} in G_w iff phi_w^-1(t') ~ phi_w^-1(t)^{+-1} in G_{w0}.  Output (one line per distinct transported pair):
  TP m t0' t0 | w t' t | phiinv_x phiinv_y
and per class '# CLASS m levelwords k candidates c pairs p distinct q'.  Sanity: cyc(phi_w^-1(w)) ~ w0^{+-1} is asserted.
Usage: python3 round39_kadj_transport.py ELL classes.txt [--all] > tp.txt"""
import sys, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_twinf_partners import *
ELL = int(sys.argv[1]); words = open(sys.argv[2]).read().split(); ALL = '--all' in sys.argv   # --all: one line per level-word pair (no dedup)
TL = {7: torus_list(7, ELL), 5: torus_list(5, ELL)}
GI = dict(zip(WH, WHINV))
def level_aut(w0):
    n = len(w0); start = cred(w0); ID2 = ('x', 'y')
    seen = {ccanon(start): (start, ID2, ID2)}; order = [ccanon(start)]; i = 0
    while i < len(order):
        u, phi, phinv = seen[order[i]]; i += 1
        for g in WH:
            o = cred(apply(g, u))
            if len(o) != n: continue
            k = ccanon(o)
            if k in seen: continue
            seen[k] = (o, compose(g, phi), compose(phinv, GI[g])); order.append(k)
    return [seen[k] for k in order]
tot = collections.Counter()
for m in words:
    m1 = wmin(m)[0]; c0 = ccanon(m1)
    lev = level_aut(m1)
    out = {}; ncand = 0; npair = 0
    for w, phi, phinv in lev:
        assert ccanon(cred(apply(phi, m1))) == ccanon(w) and ccanon(cred(apply(phinv, w))) == c0
        other = []
        base = [(P, t) for P, t, F, n in partners(w, TL, other)]
        cands = sorted(set((P, ccanon(t)) for P, t, key, n in other))
        if not base: tot['level words without base partner'] += 1; continue
        for P2, tc in cands:
            ncand += 1
            for P, t in base:
                npair += 1
                a = ccanon(cred(apply(phinv, tc))); b = ccanon(cred(apply(phinv, t)))
                if ALL: print('TP', m1, a, b, '|', w, tc, ccanon(t), '|', phinv[0], phinv[1])
                out.setdefault((a, b), (w, tc, ccanon(t), phinv))
    if not ALL:
        for (a, b), (w, tc, t, phinv) in out.items():
            print('TP', m1, a, b, '|', w, tc, t, '|', phinv[0], phinv[1])
    tot['classes'] += 1; tot['level words'] += len(lev); tot['candidates (w,t\')'] += ncand; tot['pairs (w,t\',t)'] += npair; tot['distinct transported pairs'] += len(out)
    print('# CLASS', m1, 'levelwords', len(lev), 'candidates', ncand, 'pairs', npair, 'distinct', len(out), flush=True)
print('#', dict(tot))
