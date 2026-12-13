#!/usr/bin/env python3
"""Round 32, track bridge3: independent check of SL(2,p) separation certificates (written separately from
round32_bridge3_sl2sep.cpp).

Line format: "SL2SEP W u t p sign X11 X12 X21 X22 Y11 Y12 Y21 Y22 tr_u tr_t".
Checks: p is an odd prime, det X = det Y = 1 (mod p), the word W evaluated at (X, Y) (letters multiplied left to
right, capitals = inverses) equals sign*I with sign = +-1; tr u(X,Y), tr t(X,Y) as stated; and
  sign = +1: tr u != tr t  (rho: G_W -> SL(2,p); tr is a class function and tr g^-1 = tr g),
  sign = -1: tr u^2 != tr t^2  (rho: G_W -> PSL(2,p); tr^2 is a class function, invariant under inversion).
Then u is not conjugate to t^{+-1} in G_W = <x, y | W>.
Usage: round32_bridge3_sl2check.py FILE...
"""
import sys


def is_prime(n):
    return n > 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def mat_mul(A, B, p):
    return ((A[0] * B[0] + A[1] * B[2]) % p, (A[0] * B[1] + A[1] * B[3]) % p,
            (A[2] * B[0] + A[3] * B[2]) % p, (A[2] * B[1] + A[3] * B[3]) % p)


def adj(A, p):
    # inverse of a determinant-1 matrix
    return (A[3] % p, (-A[1]) % p, (-A[2]) % p, A[0] % p)


def word(w, X, Y, p):
    letters = {'x': X, 'X': adj(X, p), 'y': Y, 'Y': adj(Y, p)}
    R = (1, 0, 0, 1)
    for ch in w:
        R = mat_mul(R, letters[ch], p)
    return R


def check_line(f):
    W, u, t = f[1], f[2], f[3]
    p, sign = int(f[4]), int(f[5])
    X = tuple(int(v) % p for v in f[6:10])
    Y = tuple(int(v) % p for v in f[10:14])
    tu, tt = int(f[14]), int(f[15])
    if not is_prime(p) or sign not in (1, -1):
        return False
    if (X[0] * X[3] - X[1] * X[2]) % p != 1 or (Y[0] * Y[3] - Y[1] * Y[2]) % p != 1:
        return False
    R = word(W, X, Y, p)
    if R != (sign % p, 0, 0, sign % p):
        return False
    U, T = word(u, X, Y, p), word(t, X, Y, p)
    tru, trt = (U[0] + U[3]) % p, (T[0] + T[3]) % p
    if (tru, trt) != (tu % p, tt % p):
        return False
    return (tru != trt) if sign == 1 else ((tru * tru - trt * trt) % p != 0)


def main(files):
    ok = bad = 0
    for fn in files:
        for line in open(fn):
            f = line.split()
            if not f or f[0] != 'SL2SEP':
                continue
            good = check_line(f)
            ok += good
            bad += not good
            if not good:
                print('FAIL', line.strip()[:160])
    print('SL(2,p) separation certificates: %d valid, %d invalid' % (ok, bad))
    return bad == 0


if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1:]) else 1)
