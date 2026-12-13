#!/usr/bin/env python3
"""Round 32, track bridge3: convert SL2SEP certificates (round32_bridge3_sl2sep.cpp) to the line format of the conj
track's independent checker experiments/round32_conj_sl2check.py ("SEP W u t p=P X=a,b,c,d Y=e,f,g,h tru=.. trt=..",
which requires W(X,Y) = +I).

A line with W(X,Y) = -I (a PSL(2,p) representation) is normalised first: if the exponent sum of x in W is odd,
X -> -X (then W(-X,Y) = (-1)^{e_x(W)} W(X,Y) = +I); otherwise, if e_y(W) is odd, Y -> -Y.  The traces of u, t change
at most by signs, so tr^2 u != tr^2 t implies tr u != tr t after the change.  Lines whose W has both exponent sums
even cannot be normalised and are skipped (none occur for unimodular W).
Usage: round32_bridge3_toconj.py IN > OUT
"""
import sys


def mul(A, B, p):
    return ((A[0] * B[0] + A[1] * B[2]) % p, (A[0] * B[1] + A[1] * B[3]) % p,
            (A[2] * B[0] + A[3] * B[2]) % p, (A[2] * B[1] + A[3] * B[3]) % p)


def ev(w, X, Y, p):
    Xi = (X[3], -X[1] % p, -X[2] % p, X[0])
    Yi = (Y[3], -Y[1] % p, -Y[2] % p, Y[0])
    M = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    R = (1, 0, 0, 1)
    for c in w:
        R = mul(R, M[c], p)
    return R


skipped = 0
for line in open(sys.argv[1]):
    f = line.split()
    if not f or f[0] != 'SL2SEP':
        continue
    W, u, t = f[1], f[2], f[3]
    p, sign = int(f[4]), int(f[5])
    X = tuple(int(v) % p for v in f[6:10])
    Y = tuple(int(v) % p for v in f[10:14])
    if sign == -1:
        ex = W.count('x') - W.count('X')
        ey = W.count('y') - W.count('Y')
        if ex % 2:
            X = tuple(-v % p for v in X)
        elif ey % 2:
            Y = tuple(-v % p for v in Y)
        else:
            skipped += 1
            continue
    assert ev(W, X, Y, p) == (1, 0, 0, 1)
    U, T = ev(u, X, Y, p), ev(t, X, Y, p)
    tu, tt = (U[0] + U[3]) % p, (T[0] + T[3]) % p
    assert tu != tt
    print('SEP %s %s %s p=%d X=%s Y=%s tru=%d trt=%d' % (W, u, t, p, ','.join(map(str, X)), ','.join(map(str, Y)), tu, tt))
if skipped:
    print('# skipped (not normalisable) %d' % skipped, file=sys.stderr)
