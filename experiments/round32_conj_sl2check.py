#!/usr/bin/env python3
"""Round 32, track conj: independent check of SL2(F_p) separation certificates.

Written separately from round32_conj_sl2sep.cpp.  For every line
    SEP W u t p=P X=a,b,c,d Y=e,f,g,h [tru=.. trt=..]
it checks, with exact integer arithmetic modulo P:
  1. P is prime (Miller-Rabin with the deterministic base set for P < 3.3e24), P > 2;
  2. det X = det Y = 1 (mod P), X = [[a,b],[c,d]], Y = [[e,f],[g,h]];
  3. W(X, Y) = I, where a word is the product of its letters' matrices (x -> X, X -> X^-1, y -> Y, Y -> Y^-1).
     Here the product is accumulated from the RIGHT (R <- M_letter * R, reading the word backwards), a different
     code path from the C++ search;
  4. tr u(X, Y) != tr t(X, Y) (mod P); if tru/trt are given they must agree with the recomputed traces.
Conclusion of an accepted line (proved): x -> X, y -> Y defines a homomorphism rho: G_W = <x,y | W> -> SL2(F_P);
if u = g t^e g^-1 in G_W with e = +-1, then tr rho(u) = tr rho(t)^e = tr rho(t) (tr A^-1 = tr A for det A = 1),
a contradiction.  So u is not conjugate to t or to t^-1 in G_W.
Usage: round32_conj_sl2check.py FILE...      (exit code 0 iff every SEP line is valid)
"""
import re
import sys


def is_prime(n):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    for q in small:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def mat_mul(A, B, p):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p), \
           ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p)


def adj_inverse(A, p):
    det = (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % p
    di = pow(det, p - 2, p)
    return ((A[1][1] * di % p, -A[0][1] * di % p), (-A[1][0] * di % p, A[0][0] * di % p))


def word_matrix(word, X, Y, p):
    table = {'x': X, 'X': adj_inverse(X, p), 'y': Y, 'Y': adj_inverse(Y, p)}
    R = ((1, 0), (0, 1))
    for ch in reversed(word):
        R = mat_mul(table[ch], R, p)
    return R


LINE = re.compile(r'^SEP\s+([xXyY]+)\s+([xXyY]+)\s+([xXyY]+)\s+p=(\d+)\s+X=(-?\d+),(-?\d+),(-?\d+),(-?\d+)\s+'
                  r'Y=(-?\d+),(-?\d+),(-?\d+),(-?\d+)(?:\s+tru=(\d+)\s+trt=(\d+))?')


def check_line(line):
    m = LINE.match(line)
    if not m:
        return False, 'unparsable'
    W, u, t = m.group(1), m.group(2), m.group(3)
    p = int(m.group(4))
    a, b, c, d, e, f, g, h = (int(m.group(i)) for i in range(5, 13))
    if p <= 2 or not is_prime(p):
        return False, 'p not an odd prime'
    X = ((a % p, b % p), (c % p, d % p))
    Y = ((e % p, f % p), (g % p, h % p))
    if (a * d - b * c) % p != 1 or (e * h - f * g) % p != 1:
        return False, 'det != 1'
    if word_matrix(W, X, Y, p) != ((1, 0), (0, 1)):
        return False, 'W(X,Y) != I'
    U, T = word_matrix(u, X, Y, p), word_matrix(t, X, Y, p)
    tru, trt = (U[0][0] + U[1][1]) % p, (T[0][0] + T[1][1]) % p
    if tru == trt:
        return False, 'equal traces'
    if m.group(13) is not None and (int(m.group(13)) != tru or int(m.group(14)) != trt):
        return False, 'stated traces differ from recomputed ones'
    return True, 'p=%d tr u=%d tr t=%d' % (p, tru, trt)


def main():
    nok = nbad = 0
    for fn in sys.argv[1:]:
        with open(fn) as fh:
            for line in fh:
                if not line.startswith('SEP '):
                    continue
                ok, why = check_line(line.strip())
                if ok:
                    nok += 1
                else:
                    nbad += 1
                    print('INVALID (%s): %s' % (why, line.strip()))
    print('round32_conj_sl2check: %d valid, %d invalid' % (nok, nbad))
    sys.exit(0 if nbad == 0 and nok > 0 else 1)


if __name__ == '__main__':
    main()
