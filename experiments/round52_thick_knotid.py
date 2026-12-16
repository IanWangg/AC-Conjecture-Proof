#!/usr/bin/env python3
"""Round 52 (track thick): Alexander polynomials of reference knot families, for comparison with the knots K_1, K_2,
K_3 of genus-3 S^3 diagrams (research/round-52-thick.md section 4).  Written for this round.

Families (all tunnel number one, so all can occur as a knot K_k of a genus-3 diagram of S^3 with the other two
beta-curves a tunnel system):
  * torus knots T(p, q), 2 <= p < q, gcd 1                 closure of (s_1 ... s_{p-1})^q on p strands
  * twisted torus knots T(p, q; 2, s), s != 0              closure of (s_1 ... s_{p-1})^q s_1^{2s} on p strands
  * (-2, 3, 2n+1) pretzel knots                            closure of the 3-braid s_1^{2n+1} ... see PRETZEL below
The Alexander polynomial of a braid closure is det(I - B(t)) (1 - t) / (1 - t^n) with B the reduced Burau matrix
(computed exactly over Z[t] with t^{-1} cleared by the determinant normalisation).  Polynomials are normalised as in
experiments/round49_thick_knotscan.py (lowest degree 0, the smaller of the coefficient tuple and its reverse, leading
coefficient positive), so they can be compared with the `Delta` fields of experiments/round51_thick_knots.py.

The (-2, 3, 2n+1) pretzel knots: the closure of (s_1 s_2)^4 s_1^{2s} reproduces the Alexander polynomials of
T(2,5), T(3,4), T(3,5) and Lehmer's L(-t) for s = -1, 0, 1, 2, i.e. of P(-2,3,2n+1) for n = s + 1 = 0..3 (computed by
this script; P(-2,3,1) = T(2,5), P(-2,3,3) = T(3,4), P(-2,3,5) = T(3,5) are classical, P(-2,3,7) has L(-t), external:
Hironaka).  We therefore label T(3,4;2,s) "P(-2,3,2s+3)"; the identification for all s is heuristic.

Matching is on demand: for a given normalised polynomial of degree d the script lists the torus knots T(p,q) with
(p-1)(q-1) = d (closed formula (t^{pq}-1)(t-1)/((t^p-1)(t^q-1))) and the twisted torus knots T(p,q;2,s), p <= 6,
s >= 1 with (p-1)q + 2s - p + 1 = d (positive braids: the degree is the genus formula), or s in -6..-1 with q < 30,
whose Burau polynomial equals it.  A match of Alexander polynomials is evidence, not a proof of the knot type.

Usage: python3 -I -B round52_thick_knotid.py --match < KNOTS.txt   (output lines of round51_thick_knots.py:
       '... Delta d1 | d2 | d3'); appends 'knots n1 | n2 | n3' (names of matching reference knots, '?' if none)
"""
import itertools
import sys
from math import gcd

import sympy as sp

t = sp.symbols('t')


def burau(n, i, sign):
    """reduced Burau matrix of sigma_i^{sign} (1 <= i <= n-1), (n-1) x (n-1), entries in Z[t, 1/t]"""
    M = sp.eye(n - 1)
    # standard reduced Burau: sigma_i acts on rows i-1, i (0-based i-1)
    k = i - 1
    if sign > 0:
        if k > 0:
            M[k, k - 1] = t
        M[k, k] = -t
        if k < n - 2:
            M[k, k + 1] = 1
    else:
        if k > 0:
            M[k, k - 1] = 1
        M[k, k] = -1 / t
        if k < n - 2:
            M[k, k + 1] = 1 / t
    return M


def normalise(c):
    while c and c[0] == 0:
        c = c[1:]
    while c and c[-1] == 0:
        c = c[:-1]
    if not c:
        return ()
    if c[-1] < 0:
        c = [-v for v in c]
    r = c[::-1]
    if r[-1] < 0:
        r = [-v for v in r]
    return min(tuple(c), tuple(r))


def alex_braid(n, word):
    """word: list of nonzero ints (+i = sigma_i, -i = sigma_i^{-1}); the closure must be a knot"""
    if n == 1:
        return (1,)
    B = sp.eye(n - 1)
    for a in word:
        B = B * burau(n, abs(a), 1 if a > 0 else -1)
    d = sp.factor(sp.simplify((sp.eye(n - 1) - B).det() * (1 - t) / (1 - t ** n)))
    num, den = sp.fraction(sp.together(d))
    p = sp.Poly(sp.expand(num), t)
    q = sp.Poly(sp.expand(den), t)
    # den is a monomial up to sign
    coeffs = p.all_coeffs()[::-1]
    return normalise([int(c) for c in coeffs])


def perm_of(n, word):
    p = list(range(n))
    for a in word:
        i = abs(a) - 1
        p[i], p[i + 1] = p[i + 1], p[i]
    return p


def is_knot(n, word):
    p = perm_of(n, word)
    seen, x, c = set(), 0, 0
    while x not in seen:
        seen.add(x)
        x = p[x]
        c += 1
    return c == n


def torus_word(p, q):
    return list(range(1, p)) * q


def torus_poly(p, q):
    """(t^{pq}-1)(t-1)/((t^p-1)(t^q-1)) by exact integer polynomial division"""
    num = [0] * (p * q + 2)
    # (t^{pq} - 1)(t - 1) = t^{pq+1} - t^{pq} - t + 1
    num[p * q + 1] += 1
    num[p * q] -= 1
    num[1] -= 1
    num[0] += 1
    def div(a, b):
        a = a[:]
        q_ = [0] * (len(a) - len(b) + 1)
        for k in range(len(a) - len(b), -1, -1):
            c = a[k + len(b) - 1] // b[-1]
            q_[k] = c
            for m in range(len(b)):
                a[k + m] -= c * b[m]
        assert all(v == 0 for v in a), 'not divisible'
        return q_
    den1 = [-1] + [0] * (p - 1) + [1]
    den2 = [-1] + [0] * (q - 1) + [1]
    return normalise(div(div(num, den1), den2))


def pretzel_poly(n):
    """(-2,3,2n+1) pretzel knot: (t^{2n+5} - t^{2n+3} + t^{2n+2} + t^3 - t^2 + 1)/(t + 1) (external: the
    twisted-torus-knot formula quoted in arXiv:2511.10606 and arXiv:1803.06470; checked here against T(2,5), T(3,4),
    T(3,5) and L(-t) for n = 0..3)"""
    num = [0] * (2 * n + 6)
    for e, c in ((2 * n + 5, 1), (2 * n + 3, -1), (2 * n + 2, 1), (3, 1), (2, -1), (0, 1)):
        num[e] += c
    # divide by (t + 1)
    q_ = [0] * (len(num) - 1)
    a = num[:]
    for k in range(len(num) - 2, -1, -1):
        c = a[k + 1]
        q_[k] = c
        a[k + 1] -= c
        a[k] -= c
    assert all(v == 0 for v in a), 'pretzel formula not divisible'
    return normalise(q_)


CACHE = {}


def candidates(d):
    """reference knots with Alexander polynomials of degree d"""
    if d in CACHE:
        return CACHE[d]
    out = []
    for p in range(2, d + 2):
        for q in range(p + 1, d + 3):
            if gcd(p, q) == 1 and (p - 1) * (q - 1) == d:
                out.append(('T(%d,%d)' % (p, q), torus_poly(p, q)))
    for n in range(0, 60):
        pl = pretzel_poly(n)
        if len(pl) - 1 == d:
            out.append(('P(-2,3,%d)' % (2 * n + 1), pl))
    for p in range(3, 7):
        for q in range(p + 1, 40):
            for s_ in list(range(1, 40)) + list(range(-6, 0)):
                if s_ > 0 and (p - 1) * q + 2 * s_ - p + 1 != d:
                    continue
                if s_ < 0 and (q >= 30 or (p - 1) * q - 2 * abs(s_) - p + 1 > d + 4 * abs(s_)):
                    continue
                w = torus_word(p, q) + ([1] if s_ > 0 else [-1]) * (2 * abs(s_))
                if not is_knot(p, w):
                    continue
                if s_ < 0 and (p - 1) * q - p + 1 < d:
                    continue
                poly = alex_braid(p, w)
                if len(poly) - 1 == d:
                    name = 'T(%d,%d;2,%d)' % (p, q, s_)
                    if (p, q) == (3, 4):
                        name += '=P(-2,3,%d)?' % (2 * s_ + 3)
                    out.append((name, poly))
    CACHE[d] = out
    return out


def main():
    if sys.argv[1] == '--match':
        for line in sys.stdin:
            if 'Delta' not in line:
                continue
            head, ds = line.rstrip('\n').split('Delta', 1)
            names = []
            for d in ds.split('|'):
                d = d.strip()
                if d == '1':
                    names.append('Delta=1')
                    continue
                if d in ('', 'NA', '()'):
                    names.append('NA')
                    continue
                poly = tuple(int(v) for v in d.split(','))
                hit = [n for n, pl in candidates(len(poly) - 1) if pl == poly]
                names.append('/'.join(hit[:3]) if hit else '?deg%d' % (len(poly) - 1))
            print(line.rstrip('\n') + '\tknots\t' + ' | '.join(names), flush=True)


if __name__ == '__main__':
    main()
