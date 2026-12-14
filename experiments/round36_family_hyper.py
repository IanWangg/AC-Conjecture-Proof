#!/usr/bin/env python3
"""Round 36, track family: irreducible PGL(n,C) images of the census classes C1, C2 through hypergeometric
(Levelt) triples.

C1 = (x^4 y x^-3 y, x y^7 x y^-4), C2 = (x^5 y x^-2 y, x y^7 x y^-6) are perfect with central x^p, y^q
(p = 7; q = 11 resp. 13).  An absolutely irreducible G -> PGL(n,F) has trivial centraliser, so it kills x^p, y^q
and factors through H = <x,y | x^p, y^q, (x^-b y)^2, (y^-d x)^2>.  In H put A = image of x, C = image of y:
A^p, C^q scalar, (A^-b C)^2 scalar, (C^-d A)^2 scalar.

n = 3 (complete for irreducible images).  Put a = x^-b (a generates <x> since gcd(b,p)=1), c = y.  Then ac is an
involution in PGL(3), i.e. (up to a scalar) a reflection diag(1,1,-1).  Katz' rigidity bound for an irreducible
triple (a, c, (ac)^-1) in GL(3): sum dim Z(C_i) <= n^2 + 2 = 11.  An involution of PGL(3) has dim Z = 5, so a and c
must both be regular semisimple (dim Z = 3); then the triple is rigid and, by Levelt's theorem (Beukers-Heckman,
Invent. Math. 95 (1989), Thm 3.5), conjugate to the companion-matrix pair: A0 = companion(prod (t - alpha_i)),
B0 = companion(prod (t - beta_j)), with alpha = eigenvalues of a^-1, beta = eigenvalues of c, A0^-1 B0 a
pseudo-reflection with special eigenvalue prod(beta)/prod(alpha), irreducible iff alpha_i != beta_j.
We normalise a^p = 1 (alpha_i = zeta_p^{-i}), so beta_j = mu zeta_q^{j} with mu^n prod zeta_q^{j} = -prod alpha.
For every n-subset I of Z/p, J of Z/q and every admissible mu we build a = A0^-1, c = B0 and test whether
g = (y^-d x)(a,c) has g^2 scalar.  For n >= 4 the same test covers only the rigid (hypergeometric) part.

usage: python3 -B experiments/round36_family_hyper.py [nmax]
"""
import itertools
import sys

import numpy as np


def companion(roots):
    c = np.poly(roots)  # monic, highest degree first
    n = len(roots)
    M = np.zeros((n, n), dtype=complex)
    for i in range(1, n):
        M[i, i - 1] = 1
    M[:, n - 1] = -c[::-1][:n]
    return M


def word_eval(w, mats):
    n = next(iter(mats.values())).shape[0]
    R = np.eye(n, dtype=complex)
    for ch in w:
        R = R @ mats[ch]
    return R


def scalar_defect(M):
    n = M.shape[0]
    s = np.trace(M) / n
    return np.linalg.norm(M - s * np.eye(n)) / max(np.linalg.norm(M), 1e-300)


def run_class(name, a_, b_, c_, d_, nmax, control=False):
    p, q = a_ + b_, c_ + d_
    # x = a^e with a = x^-b  =>  x = a^{e}, e = -(b^-1) mod p
    e = (-pow(b_, -1, p)) % p
    best = []
    count = 0
    hits = []
    for n in range(3, nmax + 1):
        if n > p:
            break
        zp = np.exp(2j * np.pi / p)
        zq = np.exp(2j * np.pi / q)
        for I in itertools.combinations(range(p), n):
            alpha = [zp ** (-i) for i in I]          # eigenvalues of a^-1 (a^p = 1)
            for J in itertools.combinations(range(q), n):
                bj = [zq ** j for j in J]
                # need prod(beta)/prod(alpha) = -1 with beta = mu * bj
                target = -np.prod(alpha) / np.prod(bj)
                r0 = target ** (1.0 / n)
                for l in range(n):
                    mu = r0 * np.exp(2j * np.pi * l / n)
                    beta = [mu * z for z in bj]
                    if min(abs(x - y) for x in alpha for y in beta) < 1e-9:
                        continue  # reducible
                    A0 = companion(alpha)
                    B0 = companion(beta)
                    a = np.linalg.inv(A0)
                    c = B0
                    X = np.linalg.matrix_power(a, e)          # image of x
                    Xi = np.linalg.inv(X)
                    Yv = c
                    Yi = np.linalg.inv(c)
                    mats = {'x': X, 'X': Xi, 'y': Yv, 'Y': Yi}
                    # sanity: relators of the triangle part
                    g = word_eval(('Y' + 'x' * b_) if control else ('Y' * d_ + 'x'), mats)
                    dfct = scalar_defect(g @ g)
                    count += 1
                    if dfct < 1e-7:
                        hits.append((n, I, J, l, dfct))
                    best.append((dfct, n, I, J, l))
        best.sort()
        print(f'{name} n={n}: tested so far {count}; smallest defect {best[0][0]:.3e} at {best[0][1:]}', flush=True)
        best = best[:5]
    print(f'{name}: total {count} hypergeometric triples, hits with (y^-d x)^2 scalar: {len(hits)}')
    for h in hits:
        pass
    return hits


def selftest():
    """Check the construction on a class with a known PSL(2) image lifted to PGL(3) via Sym^2:
    (6,3,6,5) has an image in PSL(2,307) (char p), so no char-0 check; instead verify the triangle relations."""
    p, q = 7, 11
    zp = np.exp(2j * np.pi / p)
    zq = np.exp(2j * np.pi / q)
    alpha = [zp ** (-i) for i in (0, 1, 3)]
    bj = [zq ** j for j in (0, 2, 5)]
    target = -np.prod(alpha) / np.prod(bj)
    mu = target ** (1 / 3)
    beta = [mu * z for z in bj]
    a = np.linalg.inv(companion(alpha))
    c = companion(beta)
    ac = a @ c
    assert scalar_defect(np.linalg.matrix_power(a, 7)) < 1e-9
    assert scalar_defect(np.linalg.matrix_power(c, 11)) < 1e-9
    ev = np.sort_complex(np.linalg.eigvals(ac))
    assert scalar_defect(ac @ ac) < 1e-9, ev
    print('selftest ok: a^7, c^11, (ac)^2 scalar; eigenvalues of ac', np.round(ev, 6))


if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    selftest()
    # positive control: the word y^-1 x^b = (x^-b y)^-1 is an involution in every triple, so all must hit
    hc = run_class('control(C1 data, word y^-1 x^3)', 4, 3, 7, 4, 3, control=True)
    run_class('C1', 4, 3, 7, 4, nmax)
    run_class('C2', 5, 2, 7, 6, nmax)
