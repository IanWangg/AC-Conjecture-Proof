#!/usr/bin/env python3
"""Round 55, track exact (research/round-55-exact.md section 3): independent check of SLSEP lines of round55_exact_slsep.cpp.
For each line: recompute with Python integers W(A, B) mod p (must be +-I), det A = det B = 1, AB != BA, and the traces of u(A, B)
and v(A, B); the line is confirmed if tr u != +- tr v (mod p).  Usage: round55_exact_slcheck.py FILE"""
import sys


def mul(a, b, p):
    return ((a[0] * b[0] + a[1] * b[2]) % p, (a[0] * b[1] + a[1] * b[3]) % p, (a[2] * b[0] + a[3] * b[2]) % p, (a[2] * b[1] + a[3] * b[3]) % p)


def ev(w, A, B, p):
    Ai = (A[3], -A[1] % p, -A[2] % p, A[0]); Bi = (B[3], -B[1] % p, -B[2] % p, B[0])
    r = (1, 0, 0, 1)
    for c in w: r = mul(r, {'x': A, 'X': Ai, 'y': B, 'Y': Bi}[c], p)
    return r


ok = bad = 0
for ln in open(sys.argv[1]):
    f = ln.split()
    if not f or f[0] != 'SLSEP': continue
    g = dict(zip(f[1::2], f[2::2]))
    W, u, v, p = g['W'], g['u'], g['v'], int(g['p'])
    A = tuple(int(t) for t in g['A'].split(',')); B = tuple(int(t) for t in g['B'].split(','))
    good = all(q > 1 for q in [p]) and all(p % q for q in range(2, int(p ** 0.5) + 1))
    good &= (A[0] * A[3] - A[1] * A[2]) % p == 1 and (B[0] * B[3] - B[1] * B[2]) % p == 1
    r = ev(W, A, B, p)
    good &= r in ((1, 0, 0, 1), (p - 1, 0, 0, p - 1))
    good &= mul(A, B, p) != mul(B, A, p)
    U = ev(u, A, B, p); V = ev(v, A, B, p)
    tu = (U[0] + U[3]) % p; tv = (V[0] + V[3]) % p
    good &= tu != tv and tu != (-tv) % p
    if good: ok += 1
    else: bad += 1
    print('SLCHECK', 'OK' if good else 'BAD', W, u, v, 'p', p, 'tru', tu, 'trv', tv)
print('# slcheck: %d OK, %d BAD' % (ok, bad))
