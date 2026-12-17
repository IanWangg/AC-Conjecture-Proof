#!/usr/bin/env python3
"""Round 56 twfam: Alexander polynomial of G_w = <x, y | w> (H_1 = Z, ab w primitive) by Fox calculus.
phi: F2 -> Z = <s> kills w, phi(x) = a, phi(y) = b (b > 0); Delta(s) = (dw/dx)^phi (s - 1) / (s^b - 1) (exact division checked).
Prints deg Delta, Delta(1) (= +-1), Delta(-1) (|Delta(-1)| = order of H_1 of the 2-fold cover part; (|Delta(-1)| - 1)/2 binary
dihedral characters), leading and constant coefficient.
usage: python3 experiments/round56_twfam_alex.py WORDFILE ...   (word = last token of the first non-comment line)"""
import sys
from math import gcd


def word_of(path):
    for ln in open(path):
        if ln.strip() and not ln.startswith('#'):
            return ln.split()[-1]


def alex(w):
    X = w.count('x') - w.count('X'); Y = w.count('y') - w.count('Y')
    g = gcd(X, Y); assert g == 1, (X, Y)
    a, b = Y, -X          # phi(x) = a, phi(y) = b with a X + b Y = 0, where (X, Y) = ab(w)
    if b < 0: a, b = -a, -b
    # Fox derivative d w / d x evaluated under phi, as dict exponent -> coeff
    D = {}; e = 0
    for c in w:
        if c == 'x': D[e] = D.get(e, 0) + 1; e += a
        elif c == 'X': e -= a; D[e] = D.get(e, 0) - 1
        elif c == 'y': e += b
        else: e -= b
    assert e == 0
    lo = min(D); hi = max(D)
    P = [D.get(lo + i, 0) for i in range(hi - lo + 1)]          # dw/dx * s^-lo
    # multiply by (s - 1) and divide by (s^b - 1) exactly
    Q = [0] * (len(P) + 1)
    for i, v in enumerate(P): Q[i + 1] += v; Q[i] -= v
    # divide Q by s^b - 1: Q = R (s^b - 1)
    R = [0] * (len(Q) - b)
    Qc = Q[:]
    for i in range(len(Qc) - 1, b - 1, -1):
        c = Qc[i]
        if c:
            R[i - b] = c; Qc[i] -= c; Qc[i - b] += c
    assert all(v == 0 for v in Qc), 'not divisible'
    while R and R[-1] == 0: R.pop()
    while R and R[0] == 0: R.pop(0)
    return (a, b), R


if __name__ == '__main__':
    for f in sys.argv[1:]:
        w = word_of(f)
        (a, b), R = alex(w)
        val = sum(c * (-1) ** i for i, c in enumerate(R))
        print(f'{f.split("/")[-1]}: |w| = {len(w)}, phi(x), phi(y) = {a}, {b}; deg Delta = {len(R) - 1}, Delta(1) = {sum(R)}, '
              f'Delta(-1) = {val}, leading {R[-1]}, const {R[0]}')
