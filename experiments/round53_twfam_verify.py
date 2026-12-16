#!/usr/bin/env python3
"""Round 53 twfam: membership checks for a word w by three implementations:
 (a) round53_twfam_lib.keys (this round), (b) R38 fullkey (round38_twinf_partners), (c) R52 check_keys.member (independent);
for: w in C5, phi(w) in C5 (so w in W_t), and for each third-partner frame beta given: beta(w) in C7 (or C5 when P' = 5), plus
beta(t2) ~ T_P'^{+-1}, beta an automorphism (beta o beta^-1 = id on x, y).
usage: python3 experiments/round53_twfam_verify.py WORDFILE [t2:X:Y:INVX:INVY ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_twfam_lib as L
from round38_twinf_partners import fullkey, KEY
from round36_peak_wh import cred as cred36, apply as apply36, ccanon, wmin
_argv = sys.argv; sys.argv = [_argv[0]]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import round52_twfam_check_keys as K52
sys.argv = _argv
def load(f):
    for ln in open(f):
        if ln.strip() and not ln.startswith('#'): return ln.split()[-1]
w = L.cred(load(sys.argv[1]))
print(f'|w| = {len(w)}, ab = {L.ab(w)}, type = {"A" if L.ab(w) in ((7, 3), (-7, -3)) else "B" if L.ab(w) in ((3, 1), (-3, -1)) else "?"}')
a = L.keys(w)
b = (fullkey(5, w) == KEY[5], fullkey(5, cred36(apply36(('yxx', 'x'), w))) == KEY[5])
c = (K52.member(w, K52.C5, 5), K52.member(K52.app(K52.phi, w), K52.C5, 5))
print('W_t membership (w in C5, phi(w) in C5): lib', a[:2], '| R38 fullkey', b, '| R52 check_keys', c)
for spec in sys.argv[2:]:
    t2, X, Y, IX, IY = spec.split(':')
    beta = (X, Y); binv = (IX, IY)
    assert L.apply(beta, binv[0]) == 'x' and L.apply(beta, binv[1]) == 'y', 'not an automorphism'
    bt2 = L.cred(L.apply(beta, t2))
    P = bt2.count('x') + bt2.count('X')
    Tp = 'x' * P + 'yy'
    okf = ccanon(bt2) in (ccanon(Tp), ccanon(L.inv(Tp)))
    bw = L.cred(L.apply(beta, w))
    if P == 7:
        r = (L.member(bw, L.C7, 'rho7'), fullkey(7, bw) == KEY[7], K52.member(bw, K52.C7, 7))
    else:
        r = (L.member(bw, L.C5, 'rho5'), fullkey(5, bw) == KEY[5], K52.member(bw, K52.C5, 5))
    print(f'third partner {t2} with frame ({X}, {Y}): beta(t2) ~ T{P}^+-1: {okf}; beta(w) in C{P}: lib {r[0]}, R38 {r[1]}, R52 {r[2]}')
