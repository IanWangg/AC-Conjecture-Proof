#!/usr/bin/env python3
"""Round 25 (towers track): lift a PSL_2(F_p) image of Q_n = <x,y | [x,y]^n> to SL_2(Z/p^k).

Input: p, k, n and a Fricke triple (t1, t2, t3) mod p with tr[a,b] = zeta + zeta^-1 for zeta of
order 2n in F_p (as produced by round25_towers_psl2pairs.py).  We take the Teichmueller lift
zeta' of zeta to Z/p^k (zeta' = zeta^(p^(k-1)) iterated), c' = zeta' + zeta'^-1, keep t1, t2 and
Hensel-lift t3 so that t1^2 + t2^2 + t3^2 - t1 t2 t3 - 2 = c' (mod p^k) (needs 2 t3 - t1 t2 a unit).
Then a = [[t1, -1], [1, 0]] and b = [[s0, q], [r, t2 - s0]] with tr(ab) = t3, det b = 1 are found
by search, and [a,b]^n = +-I (mod p^k) is verified.  Since the eigenvalues zeta'^{+-1} of [a,b] are
distinct mod p, [a,b] is diagonalizable over Z/p^k and [a,b]^n = -I exactly; so x -> a, y -> b
defines a surjection of Q_n onto the subgroup <a,b> of PSL_2(Z/p^k) (onto all of PSL_2(Z/p^k) when
p >= 5 and the reduction mod p generates PSL_2(F_p), by the standard lifting lemma).
If F_p has no element of order 2n (e.g. p = 13, n = 7), c = tr[a,b] is instead Hensel-lifted as a
simple root of Psi_2n, the minimal polynomial of 2cos(pi/n) (roots zeta^j + zeta^-j, zeta of order 2n);
then [a,b]^n = -I holds because Psi_2n divides s_n(c) and s_(n-1)(c) - 1 in Z[c], where
M^k = s_k(c) M - s_(k-1)(c) I for M with M^2 - c M + I = 0.  This lift of c is the same as the
Teichmueller one when both apply.
Usage: python3 round25_towers_lift.py p k n t1 t2 t3
Output: one line "mat N 1 a11 a12 a21 a22 b11 b12 b21 b22" for round25_towers_bidir2.
"""
import sys


def mm(A, B, N):
    return [(A[0] * B[0] + A[1] * B[2]) % N, (A[0] * B[1] + A[1] * B[3]) % N,
            (A[2] * B[0] + A[3] * B[2]) % N, (A[2] * B[1] + A[3] * B[3]) % N]


def minv(A, N):
    return [A[3] % N, (-A[1]) % N, (-A[2]) % N, A[0] % N]


def psi2n(n):
    """Minimal polynomial of 2cos(pi/n) over Q (monic, integer coefficients), highest degree first."""
    import cmath
    from math import gcd
    roots = [2 * cmath.cos(cmath.pi * j / n).real for j in range(1, n) if j % 2 == 1 and gcd(j, 2 * n) == 1]
    P = [1.0]
    for r in roots:
        P = [a - r * b for a, b in zip(P + [0.0], [0.0] + P)]
    Q = [round(a) for a in P]
    assert all(abs(a - b) < 1e-6 for a, b in zip(P, Q)), "Psi_2n not integral"
    return Q


def main():
    p, k, n, t1, t2, t3 = map(int, sys.argv[1:7])
    N = p ** k
    c1 = (t1 * t1 + t2 * t2 + t3 * t3 - t1 * t2 * t3 - 2) % p
    # zeta mod p with zeta + zeta^-1 = c1 and order 2n
    zs = [z for z in range(1, p) if (z + pow(z, -1, p)) % p == c1]
    if zs:
        z = zs[0]
        order = next(e for e in range(1, p) if pow(z, e, p) == 1)
        assert order == 2 * n, ("order", order)
        zl = z
        for _ in range(k):
            zl = pow(zl, p, N)  # Teichmueller lift
        assert pow(zl, 2 * n, N) == 1 and zl % p == z
        c = (zl + pow(zl, -1, N)) % N
    else:
        psi = psi2n(n)  # integer coefficients, highest degree first
        ev = lambda P, u, M: sum(co * pow(u, len(P) - 1 - i, M) for i, co in enumerate(P)) % M
        dpsi = [co * (len(psi) - 1 - i) for i, co in enumerate(psi[:-1])]
        assert ev(psi, c1, p) == 0, "c is not a root of Psi_2n mod p"
        assert ev(dpsi, c1, p) != 0, "c is a multiple root of Psi_2n mod p"
        c = c1
        for _ in range(k + 2):
            c = (c - ev(psi, c, N) * pow(ev(dpsi, c, N), -1, N)) % N
        assert ev(psi, c, N) == 0 and c % p == c1
    # Hensel-lift one trace coordinate (t3 if 2 t3 - t1 t2 is a unit mod p, else t2, else t1);
    # the Fricke polynomial is symmetric, so lifting coordinate i uses the partial derivative
    # 2 t_i - t_j t_k.
    t = [t1, t2, t3]
    fr = lambda u: (u[0] * u[0] + u[1] * u[1] + u[2] * u[2] - u[0] * u[1] * u[2] - 2 - c) % N
    i = next((i for i in (2, 1, 0) if (2 * t[i] - t[(i + 1) % 3] * t[(i + 2) % 3]) % p), None)
    assert i is not None, "no coordinate with unit derivative"
    for _ in range(k + 2):
        if fr(t) == 0:
            break
        df = (2 * t[i] - t[(i + 1) % 3] * t[(i + 2) % 3]) % N
        t[i] = (t[i] - fr(t) * pow(df, -1, N)) % N
    assert fr(t) == 0
    t1, t2, T3 = t
    A = [t1 % N, N - 1, 1, 0]
    for s0 in range(N):
        s3 = (t2 - s0) % N
        for q in range(N):
            r = (t1 * s0 + q - T3) % N
            if (s0 * s3 - q * r) % N == 1:
                B = [s0, q, r, s3]
                break
        else:
            continue
        break
    comm = mm(mm(minv(A, N), minv(B, N), N), mm(A, B, N), N)
    P = [1, 0, 0, 1]
    for _ in range(n):
        P = mm(P, comm, N)
    assert P == [N - 1, 0, 0, N - 1], ("[a,b]^n", P)
    assert (comm[0] + comm[3]) % N == c
    print("mat %d 1 %s %s" % (N, " ".join(map(str, A)), " ".join(map(str, B))))


if __name__ == "__main__":
    main()
