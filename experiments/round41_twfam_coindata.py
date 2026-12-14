#!/usr/bin/env python3
"""Round 41 twfam: data for the 48 non-allowed coincidences of results/round40_twcase_coin24.txt.
For each: P, P2, t, the AC map phi with phi(t) ~ T_{P2}^{+-1}, frame matrix F and its D-coset rep, det(ab T_P, ab t),
|Q_t| (as recorded by Round 40), whether t lies in C_P and whether phi(T_P) lies in C_{P2} (Lemma K keys).
usage: python3 experiments/round41_twfam_coindata.py > results/round41_twfam_coin48.txt"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, inv, apply, compose, mat, mmul, minv, ab, ccanon, wmin
from round38_twinf_partners import c0, c1, TH, D, dleft, torus_list, fullkey, KEY
CW = {7: c0, 5: c1}
MTH = {P: mat(TH[P]) for P in TH}
res = [l.split() for l in open(os.path.join(REPO, 'results', 'round40_twcase_coin24.txt')) if l.startswith('RES')]
TL = {P: torus_list(P, 24) for P in (5, 7)}
out = []
for r in res:
    P, P2, t = int(r[1]), int(r[2]), r[3]
    info = ' '.join(r[4:])
    coin = ('conj=true' in info) or ('conjinv=true' in info)
    if not coin: continue
    phi = TL[P2][ccanon(t)]
    # phi(t) ~ T'^{+-1}
    T = 'x'*P + 'yy'; T2 = 'x'*P2 + 'yy'
    img = ccanon(apply(phi, t))
    assert img == ccanon(T2), (t, img)
    F = mmul(mmul(minv(MTH[P2]), mat(phi)), MTH[P])
    at, aT = ab(t), ab(T)
    det = aT[0]*at[1]-aT[1]*at[0]
    # is t in C_P (key test in frame P)?
    tinCP = fullkey(P, cred(t)) == KEY[P]
    # is phi(T) in C_P2 ?
    TinC2 = fullkey(P2, cred(apply(phi, T))) == KEY[P2]
    size = re.search(r'size([=>])(\d+)', info).group(0)
    out.append((P, P2, t, phi, F, dleft(F), det, size, tinCP, TinC2))
    print(P, P2, t, 'phi=%s,%s' % phi, 'F=', F, 'dcoset=', dleft(F), 'det(abT,abt)=', det, size, 'tinCP', tinCP, 'psiTinC', TinC2)
print(len(out))
