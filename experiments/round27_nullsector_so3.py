#!/usr/bin/env python3
"""Round 27 `nullsector`: the SO(3)_k Turaev-Viro points (k = 3: Fibonacci, k = 5: the char-0 partner
of Ver_7^+) evaluated against the automatic move equations T, U, T1, Lt -- floating point (IEEE
double; residual threshold 1e-9), plus an exact identification of the squares V^2 in Q(2cos(2pi/(k+2))) via the Galois
conjugates q -> q^m, and their reduction at the prime above k+2 (q^2 = 1, c -> 2), compared with the
null-sector points of round27_nullsector_core (fib5_point for k = 3, ver7_point for k = 5).

Vertex values: V(col) = (-1)^(j1+...+j6) {j1 j2 j3; j4 j5 j6}_q (Racah-Wigner, q = exp(i pi m/(k+2)),
Kirillov-Reshetikhin formula) with spins j = label (labels 0..(k-1)/2, i.e. the integer spins), and
the project's convention (wings = edges of K4, triads = stars):
    (j1, j2, j3; j4, j5, j6) = (c01, c02, c03; c23, c13, c12);
w_j = [2j+1]_q;  t_j = (-1)^j  (the sign pattern of fib5_point / ver7_point).
The sign (-1)^(sum of spins) makes Biedenharn-Elliott and orthogonality sign-free for integer spins.

usage: python3 -B experiments/round27_nullsector_so3.py
"""
from __future__ import annotations

import itertools
import os
import sys

import cmath
import math

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import canon, fib5_point, ver7_point  # noqa: E402

TOL = 1e-9


def qint(n, q):
    return (q ** n - q ** (-n)) / (q - 1 / q)


def qfact(n, q):
    r = 1.0
    for i in range(1, n + 1):
        r *= qint(i, q)
    return r


def adm(a, b, c, k):
    return (a + b >= c and b + c >= a and c + a >= b and a + b + c <= k and (a + b + c) == int(a + b + c))


def delta(a, b, c, q):
    x = (qfact(a + b - c, q) * qfact(a - b + c, q) * qfact(-a + b + c, q) / qfact(a + b + c + 1, q)).real
    return math.sqrt(x) if x >= 0 else 1j * math.sqrt(-x)


def sixj(j1, j2, j3, j4, j5, j6, q, k):
    tri = [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]
    if not all(adm(*t, k) for t in tri):
        return 0.0
    pre = 1.0
    for t in tri:
        pre *= delta(*t, q)
    a = [sum(t) for t in tri]
    b = [j1 + j2 + j4 + j5, j2 + j3 + j5 + j6, j3 + j1 + j6 + j4]
    s = 0.0
    for z in range(max(a), min(b) + 1):
        den = qfact(b[0] - z, q) * qfact(b[1] - z, q) * qfact(b[2] - z, q)
        for ai in a:
            den *= qfact(z - ai, q)
        s += (-1) ** z * qfact(z + 1, q) / den
    v = complex(pre * s)
    return v          # at Galois conjugates of q, V may be purely imaginary; V^2 is real


class MF:
    """floats with the GF interface used by ev_dict_poly."""
    p = 0

    def __call__(self, n):
        return float(n)

    def add(self, x, y):
        return x + y

    def sub(self, x, y):
        return x - y

    def mul(self, x, y):
        return x * y

    def pow(self, x, e):
        return x ** e


def so3_values(k, m=1):
    q = cmath.exp(1j * math.pi * m / (k + 2))
    labels = list(range((k - 1) // 2 + 1))          # integer spins 0..(k-1)/2
    V = {}
    for col in itertools.product(labels, repeat=6):
        if canon(col) != col:
            continue
        c01, c02, c03, c12, c13, c23 = col
        v = sixj(c01, c02, c03, c23, c13, c12, q, k)
        V[col] = (-1) ** sum(col) * v
    w = [qint(2 * j + 1, q).real for j in labels]
    t = [(-1) ** j for j in labels]
    return labels, V, w, t


def check_equations(k):
    from round26_nogo_oriented import OLab, build_ideal
    from round27_nullsector_verify import ev_dict_poly
    labels, V, w, t = so3_values(k)
    assert all(abs(complex(v).imag) < TOL for v in V.values())     # real at q = exp(i pi/(k+2))
    V = {c: complex(v).real for c, v in V.items()}
    lab = OLab(len(labels), labels)
    gens, inst = build_ideal(lab, ("T", "U", "T1", "Lt"))
    vals = []
    for n in lab.names:
        if n.startswith("V"):
            vals.append(V[tuple(int(ch) for ch in n[1:])])
        elif n.startswith("w"):
            vals.append(w[int(n[1:])])
        else:
            vals.append(float(t[int(n[1:])]))
    F = MF()
    res = {}
    for kind, pl in gens:
        r = abs(ev_dict_poly(F, pl, vals))
        n, big, mx = res.get(kind, (0, 0, 0.0))
        res[kind] = (n + 1, big + (r > TOL), max(mx, r))
    return res


def galois_identify(k):
    """V^2 and w in Q(c), c = 2cos(2pi/(k+2)) -- via the (k+1)/2 real conjugates q = exp(i pi m/(k+2)),
    m odd, 1 <= m < k+2 with gcd(m, k+2) = 1 (for k+2 prime: m = 1, 3, ..., k), solving the Vandermonde
    system in the conjugates of c, rounding to rationals with small denominators."""
    n = k + 2
    deg = (n - 1) // 2
    ms = [m for m in range(1, n, 2)][:deg]
    cs = [2 * math.cos(2 * math.pi * m / n) for m in ms]
    data = [so3_values(k, m) for m in ms]
    labels = data[0][0]
    M = [[c ** e for e in range(deg)] for c in cs]

    def solve(A, b):
        A = [row[:] + [bb] for row, bb in zip(A, b)]
        nn = len(A)
        for col in range(nn):
            piv = max(range(col, nn), key=lambda i: abs(A[i][col]))
            A[col], A[piv] = A[piv], A[col]
            for i in range(nn):
                if i != col:
                    f = A[i][col] / A[col][col]
                    A[i] = [x - f * y for x, y in zip(A[i], A[col])]
        return [A[i][nn] / A[i][i] for i in range(nn)]

    def ident(vals):
        coeffs = solve(M, [complex(v).real for v in vals])
        out = []
        for x in coeffs:
            num = round(x * 64)
            if abs(x * 64 - num) > 1e-6:
                raise ValueError(f"not in (1/64) Z[c]: {x}")
            out.append(int(num))
        return out                                   # coefficients times 64
    Vsq = {}
    for col in data[0][1]:
        sq = [complex(d[1][col]) ** 2 for d in data]
        assert all(abs(x.imag) < TOL for x in sq)
        Vsq[col] = ident([x.real for x in sq])
    W = [ident([d[2][j] for d in data]) for j in range(len(labels))]
    return labels, Vsq, W


def reduce_at_q1(coeffs64, p):
    """element (1/64) sum a_e c^e  ->  F_p with c -> 2 (q^2 = 1 at the prime above p = k+2)."""
    tot = sum(a * 2 ** e for e, a in enumerate(coeffs64))
    return (tot * pow(64, -1, p)) % p


def main():
    ok = True
    for k in (3, 5):
        res = check_equations(k)
        print(f"== SO(3)_{k} Turaev-Viro point, q = exp(i pi/{k + 2}), labels = integer spins, t_j = (-1)^j:")
        for kind, (n, big, mx) in res.items():
            print(f"   {kind}: {n} equations, {big} with |residual| > {TOL}, max |residual| = {mx:.3g}")
        ok &= all(res[kd][1] == 0 for kd in ("T", "T1", "Lt")) and res["U"][1] > 0
        labels, Vsq, W = galois_identify(k)
        p = k + 2
        Wred = [reduce_at_q1(x, p) for x in W]
        if k == 3:
            pt = fib5_point(w1=3, sgn=1)
        else:
            pt = ver7_point(w2=5, sgn=1)
        F = pt.F
        # compare V^2 (gauge-invariant up to the sign choices of square roots) and w after normalising w0 = 1
        wpt = [F.mul(x, F.inv(pt.w[0])) for x in pt.w]
        same_w = [F(x) for x in Wred] == wpt
        same_V = all(F(reduce_at_q1(Vsq[col], p)) == F.mul(pt.V(col), pt.V(col)) for col in Vsq)
        print(f"   exact: w in Z[c] reduces mod {p} (c -> 2) to {Wred}, point's w/w0 = {wpt}: {same_w}")
        print(f"   exact: V^2 in (1/64)Z[c] reduce mod {p} to the point's V^2 on all {len(Vsq)} classes: {same_V}")
        ok &= same_w and same_V
    print("ALL SO3 CHECKS PASSED" if ok else "SOME SO3 CHECK FAILED")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
