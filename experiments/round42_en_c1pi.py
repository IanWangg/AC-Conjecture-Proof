#!/usr/bin/env python3
"""Round 42, track en: the moduli of C1 type (4,4,8) tuples as a double cover of a plane (research/round-42-en.md, 2.2).

Type (4,4,8): a = diag(alpha) regular (4 distinct 7th roots of unity), s = ac with eigenvalues (1,1,-1,-1) (eigenspaces V+, V-),
c = a^-1 s with eigenvalues gamma = mu * (4 distinct 11th roots), exponents of zeta_616 as in Round 41 (4200 distinct data).
With Pluecker coordinates p of V+ and q of V-, the six torus invariants pi = (p12 q34, p13 q24, p14 q23, p23 q14, p24 q13, p34 q12)
(all of weight t1 t2 t3 t4 under the centraliser of a) give:
  * gamma is an eigenvalue of c  <=>  det[(1 - gamma a) V+ | (1 + gamma a) V-] = 0  <=>  L_gamma(pi) = 0 with
    L_gamma = x1x2y3y4 pi1 - x1x3y2y4 pi2 + x1x4y2y3 pi3 + x2x3y1y4 pi4 - x2x4y1y3 pi5 + x3x4y1y2 pi6,
    x_i = 1 - gamma alpha_i, y_i = 1 + gamma alpha_i (Laplace expansion; Delta = L_0 = det[V+ | V-] != 0);
  * the torus orbit over a point pi (all Pluecker coordinates non-zero) is given by (A:B:C) = (p12p34 : p13p24 : p14p23) on
    the line A - B + C = 0 and the conic pi1pi6 BC - pi2pi5 AC + pi3pi4 AB = 0 (the Pluecker relation of q): two points.
Checks (computed, over F_p, p = 1 mod 616): for every datum the four forms L_gamma_j have rank 3 (so the image is the plane
Pi_D = P^2), and at a random point of Pi_D both roots of the quadratic are reconstructed to explicit (V+, V-) for which
c = a^-1 (2 P - 1) has exactly the characteristic polynomial prod (x - gamma_j) (P the projection onto V+ along V-).
usage: python3 -B experiments/round42_en_c1pi.py [NPOINTS]     (prints a summary line; ALL CHECKS PASSED)
"""
import itertools
import random
import sys

NN = 616


def isprime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))


def setup():
    p = 1000000
    while not (isprime(p) and (p - 1) % NN == 0):
        p += 1
    fac = [q for q in range(2, 100) if (p - 1) % q == 0 and isprime(q)]
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            break
    return p, pow(g, (p - 1) // NN, p)


P_, Z_ = setup()


def inv(x):
    return pow(x, P_ - 2, P_)


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % P_ for j in range(len(B[0]))] for i in range(len(A))]


def minv(A):
    n = len(A)
    M = [r[:] + [int(i == j) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c] % P_)
        M[c], M[piv] = M[piv], M[c]
        iv = inv(M[c][c])
        M[c] = [x * iv % P_ for x in M[c]]
        for i in range(n):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % P_ for x, y in zip(M[i], M[c])]
    return [r[n:] for r in M]


def charpoly_at(A, x):
    n = len(A)
    M = [[((x if i == j else 0) - A[i][j]) % P_ for j in range(n)] for i in range(n)]
    det = 1
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] % P_), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        det = det * M[c][c] % P_
        iv = inv(M[c][c])
        for i in range(c + 1, n):
            f = M[i][c] * iv % P_
            M[i] = [(a - f * b) % P_ for a, b in zip(M[i], M[c])]
    return det % P_


def data():
    out = set()
    for A in itertools.combinations(range(7), 4):
        for Cj in itertools.combinations(range(11), 4):
            ae = tuple(88 * i for i in A)
            E = (sum(ae) + sum(56 * j for j in Cj)) % NN
            for m in range(NN):
                if (4 * m + E) % NN == 0:
                    out.add((ae, tuple(sorted((m + 56 * j) % NN for j in Cj))))
    return sorted(out)


SG = [1, -1, 1, 1, -1, 1]
PAIRS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)), ((1, 2), (0, 3)), ((1, 3), (0, 2)), ((2, 3), (0, 1))]


def lform(al, gam):
    x = [(1 - gam * a) % P_ for a in al]
    y = [(1 + gam * a) % P_ for a in al]
    return [SG[k] * x[ab[0]] * x[ab[1]] * y[cd[0]] * y[cd[1]] % P_ for k, (ab, cd) in enumerate(PAIRS)]


def rank_ker(rows):
    rows = [r[:] for r in rows]
    n = len(rows[0])
    piv, rk = [], 0
    for c in range(n):
        s = next((i for i in range(rk, len(rows)) if rows[i][c] % P_), None)
        if s is None:
            continue
        rows[rk], rows[s] = rows[s], rows[rk]
        iv = inv(rows[rk][c])
        rows[rk] = [x * iv % P_ for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(x - f * y) % P_ for x, y in zip(rows[i], rows[rk])]
        piv.append(c)
        rk += 1
    ker = []
    for f in range(n):
        if f in piv:
            continue
        v = [0] * n
        v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-rows[i][f]) % P_
        ker.append(v)
    return rk, ker


def sqrtmod(a):
    a %= P_
    if a == 0:
        return 0
    if pow(a, (P_ - 1) // 2, P_) != 1:
        return None
    q, s = P_ - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    zz = 2
    while pow(zz, (P_ - 1) // 2, P_) != P_ - 1:
        zz += 1
    M, c, t, R = s, pow(zz, q, P_), pow(a, q, P_), pow(a, (q + 1) // 2, P_)
    while t != 1:
        i, tt = 0, t
        while tt != 1:
            tt = tt * tt % P_
            i += 1
        b = pow(c, 1 << (M - i - 1), P_)
        M, c, t, R = i, b * b % P_, t * b * b % P_, R * b % P_
    return R


def check_point(al, ga, pi, Aq):
    A_, C_ = Aq, 1
    B_ = (A_ + C_) % P_
    if A_ == 0 or B_ == 0:
        return None
    pp = {(0, 1): 1, (0, 2): 1, (0, 3): 1, (2, 3): A_, (1, 3): B_, (1, 2): C_}
    qq = {(2, 3): pi[0], (1, 3): pi[1], (1, 2): pi[2], (0, 3): pi[3] * inv(C_) % P_, (0, 2): pi[4] * inv(B_) % P_,
          (0, 1): pi[5] * inv(A_) % P_}
    if (qq[(0, 1)] * qq[(2, 3)] - qq[(0, 2)] * qq[(1, 3)] + qq[(0, 3)] * qq[(1, 2)]) % P_:
        return False                                   # q must satisfy its Pluecker relation
    U = [[1, 0], [0, 1], [(-pp[(1, 2)]) % P_, pp[(0, 2)]], [(-pp[(1, 3)]) % P_, pp[(0, 3)]]]
    iq = inv(qq[(0, 1)])
    W = [[1, 0], [0, 1], [(-qq[(1, 2)]) * iq % P_, qq[(0, 2)] * iq % P_], [(-qq[(1, 3)]) * iq % P_, qq[(0, 3)] * iq % P_]]
    UW = [U[i] + W[i] for i in range(4)]
    Pm = mm(mm(UW, [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]), minv(UW))
    s = [[(2 * Pm[i][j] - (i == j)) % P_ for j in range(4)] for i in range(4)]
    c = mm([[inv(al[i]) if i == j else 0 for j in range(4)] for i in range(4)], s)
    return all(charpoly_at(c, g) == 0 for g in ga)


def main():
    npts = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    random.seed(42)
    D = data()
    ranks, pts, bad = {}, 0, 0
    for ae, ce in D:
        al = [pow(Z_, e, P_) for e in ae]
        ga = [pow(Z_, e, P_) for e in ce]
        rk, ker = rank_ker([lform(al, g) for g in ga])
        ranks[rk] = ranks.get(rk, 0) + 1
        if rk != 3:
            continue
        done = 0
        while done < npts:
            co = [random.randrange(P_) for _ in ker]
            pi = [sum(c * v[i] for c, v in zip(co, ker)) % P_ for i in range(6)]
            if any(x == 0 for x in pi) or sum(s_ * x for s_, x in zip(SG, pi)) % P_ == 0:
                continue
            b = (pi[0] * pi[5] - pi[1] * pi[4] + pi[2] * pi[3]) % P_
            r = sqrtmod(b * b - 4 * pi[2] * pi[3] * pi[0] * pi[5])
            if r is None or r == 0:
                continue
            res = [check_point(al, ga, pi, (sgn * r - b) * inv(2 * pi[2] * pi[3]) % P_) for sgn in (1, -1)]
            if None in res:
                continue
            pts += 2
            bad += sum(1 for x in res if not x)
            done += 1
    print('p = %d: %d data; rank of (L_gamma_1..4): %s; %d reconstructed points (both sheets), %d failures'
          % (P_, len(D), ranks, pts, bad))
    print('ALL CHECKS PASSED' if ranks == {3: len(D)} and bad == 0 else 'A CHECK FAILED')


if __name__ == '__main__':
    main()
