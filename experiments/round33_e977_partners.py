#!/usr/bin/env python3
"""Round 33 e977: list the Lemma-S substitution partners t, t' of a hub word H (in the coordinates of H).
Usage: python3 experiments/round33_e977_partners.py H"""
import sys
sys.path.insert(0, 'experiments')
from round33_e977_hubtest import hub_readings
from round33_e977_lib import *
from round28_finiteness_bridgecheck import cycred, subst, canon, classify
H = sys.argv[1]
for A, B, e, phi in hub_readings(H):
    if e == 1: continue
    for sgn in (1, -1):
        num = sgn + 2*(A+B)
        if num % (e-1): continue
        a = B + num//(e-1)
        if (a+B) % 2 == 0 or abs(a+B) < 3: continue
        tstd = (('x'*a) if a > 0 else ('X'*-a)) + 'Y' + (('X'*B) if B > 0 else ('x'*-B)) + 'Y'
        aa = a + A; ee = e + 1
        tpstd = (('x'*aa) if aa > 0 else ('X'*-aa)) + 'Y'*ee
        t = cycred(subst(tstd, phi)); tp = cycred(subst(tpstd, phi))
        print(A, B, e, a, 't', t, classify(t) if True else '', "t'", tp, classify(tp))
