#!/usr/bin/env python3
"""Round 26 (routes): computational check of Theorem 3.6 (research/round-26-routes.md)
on a NON-COMMUTATIVE infinitesimal group scheme.

G = B_(e) = e-th Frobenius kernel of the Borel group {(a,b)} of 'ax+b' maps over F_p,
group law (a,b)(a',b') = (aa', b + a b'),  O(G) = F_p[t,b]/(t^q, b^q), a = 1+t, q = p^e.
(Height e; non-commutative; not unimodular -- Theorem 3.6 does not need unimodularity.)

For a balanced presentation P = <x_1..x_n | r_1..r_n> we compute
   rho_P^*(delta^{(x)n}) in O(G^n),  delta = t^(q-1) b^(q-1)  (the integral of O(G)),
and test whether it equals c * delta^{(x)n}.  Theorem 3.6 predicts c = 1 whenever P presents
the trivial group (and Z_G(P) = c).  Controls: presentations of non-trivial groups give
something that is not c*delta (or c = 0).

Elements of O(G^n) are numpy arrays of shape (q,)*(2n) over Z/p (exponents of t_1,b_1,...).
Usage: python3 -B round26_routes_groupscheme_check.py p e
"""
import sys
import itertools
import numpy as np


def make_ring(p, q, nvar):
    shape = (q,) * nvar

    def zero():
        return np.zeros(shape, dtype=np.int64)

    def const(c):
        z = zero()
        z[(0,) * nvar] = c % p
        return z

    def var(k):
        z = zero()
        idx = [0] * nvar
        idx[k] = 1
        z[tuple(idx)] = 1
        return z

    def mul(f, g):
        out = zero()
        nz = np.argwhere(f % p != 0)
        for idx in nz:
            c = int(f[tuple(idx)]) % p
            # shift g by idx, truncating exponents >= q
            src = tuple(slice(0, q - i) for i in idx)
            dst = tuple(slice(i, q) for i in idx)
            out[dst] = (out[dst] + c * g[src]) % p
        return out % p

    return zero, const, var, mul


def run(p, e, pres, n=2):
    q = p ** e
    nvar = 2 * n
    zero, const, var, mul = make_ring(p, q, nvar)

    def power(f, k):
        r = const(1)
        for _ in range(k):
            r = mul(r, f)
        return r

    gens = []
    for i in range(n):
        A = (const(1) + var(2 * i)) % p
        B = var(2 * i + 1)
        Ainv = power(A, q - 1)               # A^q = 1
        gens.append(((A, B), (Ainv, (-mul(Ainv, B)) % p)))

    def word_map(w):
        A, B = const(1), zero()
        for ch in w:
            i = "xyzw".index(ch.lower())
            (Ag, Bg) = gens[i][0] if ch.islower() else gens[i][1]
            A, B = mul(A, Ag), (B + mul(A, Bg)) % p
        return A, B

    res = const(1)
    for r in pres:
        A, B = word_map(r)
        T = (A - const(1)) % p
        res = mul(res, mul(power(T, q - 1), power(B, q - 1)))
    top = (q - 1,) * nvar
    c = int(res[top]) % p
    rest = res.copy()
    rest[top] = 0
    is_multiple = not np.any(rest % p)
    return c, is_multiple


def det_exp(pres):
    E = [[sum(1 if ch == g else -1 if ch == g.upper() else 0 for ch in r) for g in "xy"] for r in pres]
    return E[0][0] * E[1][1] - E[0][1] * E[1][0]


TESTS = [
    ("std", ["x", "y"], True),
    ("AK2", ["xxYYY", "xyxYXY"], True),
    ("AK2 r1 inverted (det -1)", ["yyyXX", "xyxYXY"], True),
    ("AK3", ["xxxYYYY", "xyxYXY"], True),
    ("AK3 r1 inverted (det -1)", ["yyyyXXX", "xyxYXY"], True),
    ("U18b", ["xxxyy", "xyyyyyyxYYYYY"], True),
    ("U17", ["xxxyXYXy", "xyyyyxYYY"], True),
    ("C4", ["xxxxyXy", "xyyyxYY"], True),
    ("ctrl Z = <x,y|x,x>", ["x", "x"], False),
    ("ctrl Z/2*Z/3 = <x,y|xx,yyy>", ["xx", "yyy"], False),
    ("ctrl Z^2 = <x,y|xyXY,xyXY>", ["xyXY", "xyXY"], False),
    ("ctrl trefoil-ish <x,y|xyxYXY, xyxYXY>", ["xyxYXY", "xyxYXY"], False),
]


def main():
    p, e = int(sys.argv[1]), int(sys.argv[2])
    print(f"G = B_({e}) over F_{p}, q = {p**e}, dim O(G) = {p**(2*e)}")
    for name, pres, trivial in TESTS:
        c, mult = run(p, e, pres)
        verdict = ""
        if trivial:
            verdict = "OK (c=1 as predicted)" if (mult and c == 1) else "FAIL"
        else:
            verdict = "control: " + ("multiple of delta, c=%d" % c if mult else "not a multiple of delta")
        print(f"  {name:40s} det E = {det_exp(pres):+d}  c = {c}  multiple = {mult}  {verdict}")


if __name__ == "__main__":
    main()
