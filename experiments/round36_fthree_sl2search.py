#!/usr/bin/env python3
"""Round 36, track fthree: exact SL(2,F_p) trace separations for cross-family cases (structural second certificate).

For each case (W, u, v) (CASE lines of a famsep certificate file, optionally only the cover-kind ones) search primes
p <= PMAX for X = companion matrix [[0,-1],[1,t]] (every non-scalar class of SL(2,p) is GL(2,p)-conjugate to one) and
Y in SL(2,F_p) with W(X,Y) = I and tr u(X,Y) != tr v(X,Y).  Since tr is a class function and tr A^-1 = tr A in SL(2),
this proves u ~ v^{+-1} fails in G_W.  Output lines in the format of experiments/round32_conj_sl2check.py:
    SEP W u v p=P X=a,b,c,d Y=e,f,g,h
Usage: python3 round36_fthree_sl2search.py FAMSEPFILE PMAX [all|cover]
"""
import sys


def mul(A, B, p):
    return ((A[0] * B[0] + A[1] * B[2]) % p, (A[0] * B[1] + A[1] * B[3]) % p,
            (A[2] * B[0] + A[3] * B[2]) % p, (A[2] * B[1] + A[3] * B[3]) % p)


def inv(A, p):
    return (A[3], (-A[1]) % p, (-A[2]) % p, A[0])


def ev(w, M, p):
    R = (1, 0, 0, 1)
    for c in w:
        R = mul(R, M[c], p)
    return R


def primes(n):
    return [q for q in range(5, n + 1) if all(q % d for d in range(2, int(q ** 0.5) + 1))]


def sl2(p):
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if a:
                    d = (1 + b * c) * pow(a, -1, p) % p
                    yield (a, b, c, d)
                else:
                    if b * c % p == p - 1:
                        for d in range(p):
                            yield (a, b, c, d)


def search(W, u, v, pmax):
    for p in primes(pmax):
        Ys = list(sl2(p))
        for t in range(p):
            X = (0, p - 1, 1, t)
            for Y in Ys:
                M = {'x': X, 'X': inv(X, p), 'y': Y, 'Y': inv(Y, p)}
                if ev(W, M, p) != (1, 0, 0, 1):
                    continue
                U, V = ev(u, M, p), ev(v, M, p)
                if (U[0] + U[3]) % p != (V[0] + V[3]) % p:
                    return p, X, Y
    return None


def main():
    fn, pmax = sys.argv[1], int(sys.argv[2])
    mode = sys.argv[3] if len(sys.argv) > 3 else 'cover'
    cases, kind = [], {}
    for line in open(fn):
        q = line.split()
        if q and q[0] == 'CASE':
            cases.append(q[1:])
        if q and q[0] == 'SEP' and len(q) > 3:
            kind[q[1]] = q[2]
    nf = 0
    for name, W, u, v in cases:
        if mode == 'cover' and kind.get(name) != 'cover':
            continue
        r = search(W, u, v, pmax)
        if r:
            p, X, Y = r
            print('SEP %s %s %s p=%d X=%s Y=%s' % (W, u, v, p, ','.join(map(str, X)), ','.join(map(str, Y))), '#', name)
        else:
            nf += 1
            print('# NOSL2 %s (p <= %d)' % (name, pmax))
        sys.stdout.flush()
    print('# not found:', nf)


if __name__ == '__main__':
    main()
