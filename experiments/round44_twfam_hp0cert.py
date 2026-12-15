#!/usr/bin/env python3
"""Round 44 twfam: line checker for certificates/round44_twfam_hp0_fill.txt (Proposition D', no member is conjugate
into H_p0).  Self-contained (no folding code): checks that X, Y are permutations with X^5 = 1 and Y^2 = 1, that
0 . P1 = 0 . P2 = 0, that P1 = p0 and P2 = q0 p0 q0^-1 freely reduced, and that C has no fixed point; finally that C
is the word c1 of experiments/round38_twinf_partners.py (the representative of C_5).
Usage: python3 experiments/round44_twfam_hp0cert.py [certificate]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'certificates', 'round44_twfam_hp0_fill.txt')
D = {}
for line in open(path):
    line = line.strip()
    if line and not line.startswith('#'):
        k, v = line.split(None, 1)
        D[k] = v
n = int(D['N'])
X = [int(t) for t in D['X'].split(',')]
Y = [int(t) for t in D['Y'].split(',')]
ok = True


def need(cond, msg):
    global ok
    print(('OK   ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)


need(sorted(X) == list(range(n)) and sorted(Y) == list(range(n)), f'X, Y are permutations of 0..{n - 1}')


def power(Z, k, i):
    for _ in range(k):
        i = Z[i]
    return i


need(all(power(X, 5, i) == i for i in range(n)), 'X^5 = 1')
need(all(power(Y, 2, i) == i for i in range(n)), 'Y^2 = 1')
Xi = [0] * n
Yi = [0] * n
for i in range(n):
    Xi[X[i]] = i
    Yi[Y[i]] = i


def act(word, i):
    for ch in word:
        i = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}[ch][i]
    return i


def red(w):
    out = []
    for ch in w:
        if out and out[-1] == ch.swapcase():
            out.pop()
        else:
            out.append(ch)
    return ''.join(out)


p0, q0 = 'xxxyxxyxxy', 'xxy'
need(D['P1'] == p0, 'P1 = p0 = xxxyxxyxxy')
need(D['P2'] == red(q0 + p0 + ''.join(c.swapcase() for c in reversed(q0))), 'P2 = q0 p0 q0^-1 with q0 = xxy')
need(act(D['P1'], 0) == 0 and act(D['P2'], 0) == 0, '0 . P1 = 0 and 0 . P2 = 0')
fp = [i for i in range(n) if act(D['C'], i) == i]
need(not fp, f'C has no fixed point (fixed points: {fp})')
sys.path.insert(0, HERE)
from round38_twinf_partners import c1
need(D['C'] == c1, 'C = c1 of round38_twinf_partners.py (representative of C_5)')
print('ALL OK' if ok else 'CERTIFICATE FAILED')
