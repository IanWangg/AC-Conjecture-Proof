#!/usr/bin/env python3
"""Round 33 e977: key test S on the t'-side (the case |a+A| = 2 missed by R32 Corollary S).
Corrected Corollary S: if (H(A,B,e), t) is unimodular and |a+A| = 2 then (e+1)(a-B) = eps + 4 sigma in {+-3, +-5},
so |e+1| in {1,3,5}; |e+1| = 1 gives a primitive t'; otherwise |a-B| = 1 and t' = x^(a+A) y^-(e+1) is T(2,3) or T(2,5),
while t = x^a Y X^B Y has type T(2, 2B +- 1) (any odd number).  Only the cases |a-B| = 1 are enumerated below.  So a base T(2,3)/T(2,5) family Fam(f,[g]) could contain a state (H, t') one
Lemma-S move away from a T(2,2B+-1) family.  We compare the coarse key of Fam(t',[H]) (R32 key function) with the
key of the base family, for all such parameters with |B| <= R.
Usage: python3 experiments/round33_e977_tprime_keys.py [R]
"""
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round28_finiteness_bridgecheck import red, cycred, classify
import round32_mech2_subst_keys as K

def pw(c, n):
    return c * n if n >= 0 else c.swapcase() * (-n)

R = int(sys.argv[1]) if len(sys.argv) > 1 else 30
states = []
for B in range(-R, R + 1):
    for d in (1, -1):              # a - B = d
        a = B + d
        for sigma in (1, -1):      # a + A = 2 sigma
            A = 2 * sigma - a
            for e in range(-8, 9):
                if e % 2: continue
                det = (e - 1) * (a - B) - 2 * (A + B)
                if abs(det) != 1: continue
                H = cycred(red(pw('x', A) + 'y' + pw('x', B) + pw('y', -e)))
                t = cycred(red(pw('x', a) + 'Y' + pw('X', B) + 'Y'))
                tp = cycred(red(pw('x', a + A) + pw('y', -(e + 1))))
                if len(H) < 4: continue
                states.append((A, B, e, a, H, t, tp))
print('# unimodular states with |a+A| = 2, |B| <= %d: %d; |e+1| values: %s' % (R, len(states), sorted(set(abs(s[2] + 1) for s in states))))
keys = {}
for (A, B, e, a, H, t, tp) in states:
    cl = classify(tp)
    if not cl.startswith('T(2,'):
        continue
    k = K.key(tp, H)
    keys.setdefault((cl, k[:2]), []).append((A, B, e, a, classify(t)))
for (cl, k), v in sorted(keys.items(), key=lambda kv: str(kv[0])):
    print("t' %s key %s : %d states, e.g. (A,B,e,a,type t) %s" % (cl, k, len(v), v[:3]))
CANDS = dict(K.CANDS)
CANDS['F3'] = ('xxxxyXy', 'yyyyxYYYx')
CANDS['E562'] = ('xxxxYXXXY', 'xyXyyyXyxYYYxYYY')
tkeys = set(k for (cl, k) in keys)
for nm, (r1, r2) in CANDS.items():
    for (f, g) in ((r1, r2), (r2, r1)):
        cl = classify(f)
        if cl not in ('T(2,3)', 'T(2,5)'):
            print('%s base family %s (%s): not T(2,3)/T(2,5), no t\'-side junction possible' % (nm, f, cl))
            continue
        kf = K.key(f, g)
        print('%s base family %s (%s): key %s (length %d) -> match with a t\'-side state: %s' % (nm, f, cl, kf[1], kf[2], kf[:2] in tkeys))
