#!/usr/bin/env python3
"""Round 39, track collapse: Theorem S1 (research/round-39-collapse.md §4.4), independent checks.

1. The non-cyclotomic factors of P(n) (from experiments/round39_collapse_s1family.sing) are compared with every
   cyclotomic polynomial of the same degree (sympy): none is cyclotomic, so P vanishes at a root of unity only at
   n = +-1, +-i.
2. Numerical check (mpmath, 60 digits, independent of the Singular computation): for K = 2..KMAX put
   nu = exp(i pi K/(2K-1)), C = diag(nu, 1/nu), A = -C^2, and for both roots b4 of G2 build B; evaluate the relator
   W = x^K y^-1 x^-1 y x^-1 y^-1 x^-K x y^2 letter by letter with x -> A (x^K = A^K computed as a power of A, not
   as C) and the traces of C0, C1, C2.
Usage: python3 experiments/round39_collapse_s1check.py [KMAX]
"""
import sys
import sympy as sp
from mpmath import mp, mpc, exp, pi, matrix, eye, mnorm, sqrt

n = sp.symbols('n')
FACTORS = [n**8 - n**6 - n**4 - n**2 + 1, 3*n**8 + 8*n**6 + 7*n**4 + 8*n**2 + 3,
           n**24 + n**22 - 4*n**20 - 11*n**18 - 23*n**16 - 35*n**14 - 37*n**12 - 35*n**10 - 23*n**8 - 11*n**6
           - 4*n**4 + n**2 + 1]


def part1():
    ok = True
    for f in FACTORS:
        deg = sp.degree(f, n)
        ms = [m for m in range(1, 2000) if sp.totient(m) == deg]
        hit = [m for m in ms if sp.expand(sp.cyclotomic_poly(m, n) - f) == 0]
        irr = sp.Poly(f, n).is_irreducible
        print(f'factor of degree {deg}: irreducible over Q: {irr}; cyclotomic of the same degree: m in {ms}; equal to one: {hit}')
        ok = ok and irr and not hit
    return ok


def part2(kmax):
    mp.dps = 60
    worst, mind = mp.mpf(0), None
    for K in range(2, kmax + 1):
        nu = exp(mpc(0, 1) * pi * K / (2 * K - 1))
        a = (nu ** 2 - 1) ** 2 * (nu ** 2 + 1)
        b = nu ** 10 - 2 * nu ** 6 + 1
        c = nu ** 4
        disc = sqrt(b * b - 4 * a * c)
        for b4 in ((-b + disc) / (2 * a), (-b - disc) / (2 * a)):
            b1 = -1 - nu ** -2 - nu ** -4 - b4 * nu ** -4
            B = matrix([[b1, 1], [b1 * b4 - 1, b4]])
            C = matrix([[nu, 0], [0, 1 / nu]])
            A = -C * C
            Ai, Bi = A ** -1, B ** -1
            AK = A ** K
            L = {'x': A, 'X': Ai, 't': B, 'T': Bi, 'z': AK, 'Z': AK ** -1}

            def ev(w):
                M = eye(2)
                for ch in w:
                    M = M * L[ch]
                return M
            W = ev('zTXtXTZxtt')
            worst = max(worst, mnorm(W - eye(2), 1))
            t0, t1, t2 = (ev(w)[0, 0] + ev(w)[1, 1] for w in ('TZxTz', 'TxTxTxTZxtz', 'TXtXXtxTxtXtxTxtZTz'))
            d = min(abs(t0 - t1), abs(t1 - t2))
            mind = d if mind is None else min(mind, d)
    print(f'K = 2..{kmax}, both points over nu_K: max |W(A,B) - I| = {mp.nstr(worst, 3)}; '
          f'min |tr C0 - tr C1|, |tr C1 - tr C2| = {mp.nstr(mind, 6)}')
    return worst < mp.mpf(10) ** -40 and mind > mp.mpf(10) ** -10


if __name__ == '__main__':
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    a = part1()
    b = part2(kmax)
    print('ALL OK' if a and b else 'FAILED')
