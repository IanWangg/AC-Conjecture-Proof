#!/usr/bin/env python3
"""Round 31 (levels): direct check of a PSL(2) quotient of a flip cokernel M_m(W,c) = <x,y | W c, c^m>
found by experiments/round31_levels_sl2var.py (integer Groebner basis {p, ...}).

Given a prime p, a non-residue N mod p (F_{p^2} = F_p[s]/(s^2 - N)) and traces X, Y, Z of A = rho(x),
B = rho(y), AB, each written as "u" or "u+vs" with u, v integers, builds A = [[0,-1],[1,X]] and
B = [[0,b],[-1/b,Y]] with b^2 - (Z - XY) b + 1 = 0 (so tr B = Y, det B = 1, tr AB = Z), and reports
whether W c and c^m are scalar (+-I) while c, c^d (d | m, d < m) are not: then M_m -> PSL(2, p^2)
with c of order m, so M_m is not cyclic (Round 29 Lemma D1).
Usage: python3 -B round31_levels_pairverify.py W c m p N X Y Z
Examples (results/round31_levels_sl2var.txt):
  python3 -B round31_levels_pairverify.py XXYYxxyxyXYYXXyyxxxYXy X 5 41 3 6 2 4
  python3 -B round31_levels_pairverify.py XXYYxxyxyXYYXXyyxxxYXy X 6 181 63 -33 11s s
"""
import sys


def main():
    W, c, m, p, N = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])

    def parse(t):
        t = t.replace(' ', '')
        if 's' not in t:
            return (int(t) % p, 0)
        if '+' in t[1:] or '-' in t[1:]:
            k = max(t.rfind('+'), t.rfind('-'))
            u, v = t[:k], t[k:-1]
        else:
            u, v = '0', t[:-1]
        v = {'': 1, '+': 1, '-': -1}.get(v, None) if v in ('', '+', '-') else int(v)
        return (int(u) % p, v % p)

    add = lambda u, v: ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
    sub = lambda u, v: ((u[0] - v[0]) % p, (u[1] - v[1]) % p)
    mul = lambda u, v: ((u[0] * v[0] + N * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)

    def inv(u):
        n = (u[0] * u[0] - N * u[1] * u[1]) % p
        ni = pow(n, p - 2, p)
        return ((u[0] * ni) % p, (-u[1] * ni) % p)

    E, O = (1, 0), (0, 0)
    X, Y, Z = (parse(a) for a in sys.argv[6:9])
    k = sub(Z, mul(X, Y))
    b = next(((b0, b1) for b0 in range(p) for b1 in range(p if N else 1)
              if add(sub(mul((b0, b1), (b0, b1)), mul(k, (b0, b1))), E) == O), None)
    if b is None:
        print('no b found')
        return
    A = [[O, sub(O, E)], [E, X]]
    B = [[O, b], [sub(O, inv(b)), Y]]

    def mm(P, Q):
        return [[add(mul(P[i][0], Q[0][j]), mul(P[i][1], Q[1][j])) for j in range(2)] for i in range(2)]

    def minv(P):
        return [[P[1][1], sub(O, P[0][1])], [sub(O, P[1][0]), P[0][0]]]

    gens = {'x': A, 'X': minv(A), 'y': B, 'Y': minv(B)}

    def ev(w):
        R = [[E, O], [O, E]]
        for ch in w:
            R = mm(R, gens[ch])
        return R

    def scalar(R):
        return R[0][1] == O and R[1][0] == O and R[0][0] == R[1][1] and R[0][0] in (E, sub(O, E))

    kappa = sub(add(add(mul(X, X), mul(Y, Y)), mul(Z, Z)), add(mul(mul(X, Y), Z), (4 % p, 0)))
    print('irreducible (tr[A,B] != 2):', kappa != O)
    print('W c scalar:', scalar(ev(W + c)), '| c^%d scalar:' % m, scalar(ev(c * m)))
    for d in range(1, m):
        if m % d == 0:
            print('c^%d scalar:' % d, scalar(ev(c * d)))


if __name__ == '__main__':
    main()
