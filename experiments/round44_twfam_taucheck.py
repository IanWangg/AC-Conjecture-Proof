#!/usr/bin/env python3
"""Round 44 twfam: computed check for Proposition D (cosets Sigma tau_{p0}^k are pairwise distinct).

p0 = xxxyxxyxxy = x (xxy)^3, q0 = xxy (a basis).  tau = tau_{p0}: p0 -> p0, q0 -> q0 p0.
Builds tau(x), tau(y) as reduced words, reads off mu(tau) (columns = ab images of e_x, e_y, the convention of
round44_twfam_coset.py), checks chi mu(tau)^k = (2 + 3k, -5 - 7k), and runs the exact Gamma-membership test
in_gamma of round44_twfam_coset.py on mu(tau)^k for 1 <= |k| <= K (default 40).
Usage: python3 experiments/round44_twfam_taucheck.py [K]
"""
import importlib.util
import os
import sys

K = int(sys.argv[1]) if len(sys.argv) > 1 else 40
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('coset44', os.path.join(HERE, 'round44_twfam_coset.py'))
cos = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cos)


def red(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(c.swapcase() for c in reversed(w))


def sub(w, im):
    return red(''.join(im[c] if c.islower() else inv(im[c.lower()]) for c in w))


def ab(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


p0, q0 = 'xxxyxxyxxy', 'xxy'
# x = p0 q0^-3, y = x^-2 q0 in the basis (p0, q0)
x_in = red(p0 + inv(q0) * 3)
y_in = red(inv(x_in) * 2 + q0)
assert x_in == 'x' and y_in == 'y'
tq = red(q0 + p0)
tx = red(p0 + inv(tq) * 3)
ty = red(inv(tx) * 2 + tq)
tau = {'x': tx, 'y': ty}
assert sub(p0, tau) == p0 and sub(q0, tau) == tq, 'tau does not fix p0 / send q0 to q0 p0'
(a, c), (b, d) = ab(tx), ab(ty)
A = (a, b, c, d)
print('tau(x) =', tx)
print('tau(y) =', ty)
print('mu(tau) =', A, ' det =', a * d - b * c)
assert A == (-20, 49, -9, 22)
P = 5
bad = []
M = (1, 0, 0, 1)
for k in range(1, K + 1):
    M = cos.mmul(M, A)
    for X, kk in ((M, k), (cos.minv(M), -k)):
        assert cos.rowmul((2, -P), X) == (2 + 3 * kk, -5 - 7 * kk)
        if cos.in_gamma(X, P):
            bad.append(kk)
assert cos.in_gamma((1, 0, 0, 1), P) and cos.in_gamma(cos.RP(P), P)
print(f'k with mu(tau)^k in Gamma, 1 <= |k| <= {K}: {bad}')
print('RESULT:', 'OK (no power in Gamma)' if not bad else 'FAIL')
