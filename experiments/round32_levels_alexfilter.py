#!/usr/bin/env python3
"""Round 32 (levels): coordinates u of AK(3)'s AC class with trivial Alexander polynomial.

TH05 Theorem 1+ (Lean `pair_metabelian_cokernel`) closes level m of the tower <x,y | R^m> as soon as
some pair (u, v) with AK(3) ~AC (u, v) in F2 has a METABELIAN cokernel Q_m/<<u>> = <x,y | u, R^m>
(the exponent condition is automatic: (ev u, ev v) is a basis).  The flip coordinates u = W c of
Corollary D2 are one family; Round 28's BS(3,4) coordinate sBS34 is another.  Since R in F2'' maps into
G_u'' (G_u = <x,y | u>), the cokernel surjects onto G_u/G_u''; if the Alexander polynomial Delta_u is not
a unit, G_u'/G_u'' != 0 and the cokernel is not cyclic.  Conversely, for Delta_u = +-t^k, G_u' is perfect
and the cokernel is metabelian iff it is cyclic (same argument as Round 29 Lemma D1).
This script lists the coordinates (both entries, all 8 signed letter images) of the exhausted cap-CAP
AK(3) component dump with Delta_u = +-t^k, one per cyclic class of u^{+-1}, together with a partner v.
Delta_u (ev u = (a, b) primitive, x -> t^b, y -> t^-a) = phi(d u/d y) * (t - 1)/(t^b - 1) (b != 0), or the
x-analogue; computed exactly with integer Laurent polynomials.
Usage: python3 -B round32_levels_alexfilter.py PAIRS OUT
"""
import sys
from math import gcd

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
SIGNED = []
for sw in (0, 1):
    for sx in (0, 1):
        for sy in (0, 1):
            a, b = ('y', 'x') if sw else ('x', 'y')
            A, B = a.upper(), b.upper()
            if sx: a, A = A, a
            if sy: b, B = B, b
            SIGNED.append({'x': a, 'X': A, 'y': b, 'Y': B})


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def cclass(w):
    wi = inv(w)
    return min([w[i:] + w[:i] for i in range(len(w))] + [wi[i:] + wi[:i] for i in range(len(wi))])


def ev(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def fox_image(w, var, px, py):
    """phi(d w / d var) as dict exponent -> coeff, phi(x) = t^px, phi(y) = t^py"""
    out = {}
    e = 0  # exponent of phi(prefix)
    for ch in w:
        step = {'x': px, 'X': -px, 'y': py, 'Y': -py}[ch]
        if ch == var:
            out[e] = out.get(e, 0) + 1
        elif ch == INV[var]:
            out[e - step * 0 + step] = out.get(e + step, 0) - 1  # d(v^-1) = -v^-1
        e += step
    return {k: v for k, v in out.items() if v}


def divide(num, den):
    """exact division of a Laurent polynomial num by a polynomial den with den[0] = +-1 (dicts
    exponent -> coeff); returns the quotient or None if the division is not exact"""
    if not num:
        return {}
    s = min(num)
    N = {e - s: v for e, v in num.items()}
    deg = max(N)
    dd = max(den)
    if deg < dd:
        return None
    coeffs = [N.get(i, 0) for i in range(deg + 1)]
    dl = den[dd]
    q = {}
    for i in range(deg - dd, -1, -1):
        c = coeffs[i + dd]
        if c % dl:
            return None
        qc = c // dl
        if qc:
            q[i + s] = qc
            for e, v in den.items():
                coeffs[i + e] -= qc * v
    if any(coeffs):
        return None
    return q


def alexander(w):
    a, b = ev(w)
    if gcd(abs(a), abs(b)) != 1:
        return None
    px, py = b, -a
    if b != 0:
        F = fox_image(w, 'y', px, py)
        # (t^b - 1)/(t - 1) with b possibly negative: t^b - 1 = -t^b (t^-b - 1)
        n = abs(b)
        cyc = {i: 1 for i in range(n)}
        D = divide(F, cyc)
    else:
        F = fox_image(w, 'x', px, py)
        n = abs(a)
        cyc = {i: 1 for i in range(n)}
        D = divide(F, cyc)
    return D


def main():
    pairs, outf = sys.argv[1], sys.argv[2]
    found = {}
    tot = 0
    for line in open(pairs):
        A, B = line.split()
        for s in SIGNED:
            a = ''.join(s[c] for c in A)
            b = ''.join(s[c] for c in B)
            for u, v in ((a, b), (b, a)):
                tot += 1
                k = cclass(u)
                if k in found:
                    continue
                D = alexander(u)
                if D is not None and len(D) == 1 and abs(next(iter(D.values()))) == 1:
                    found[k] = (u, v)
    with open(outf, 'w') as f:
        for k, (u, v) in sorted(found.items(), key=lambda t: (len(t[0]), t[0])):
            f.write('%s %s\n' % (u, v))
    print('coordinates scanned', tot, 'distinct classes with trivial Alexander polynomial', len(found), file=sys.stderr)


if __name__ == '__main__':
    main()
