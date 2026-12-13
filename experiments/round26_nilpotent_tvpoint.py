#!/usr/bin/env python3
"""Round 26 nilpotent: is a genuine Turaev-Viro theory a numerical point of King's equations?

For SO(3)_k (integer spins 0..m of SU(2)_k, q = exp(i pi/(k+2)), quantum dimensions [2j+1]) we put
    W(class) = mu * s(class) * {6j}_q        (tetrahedrally symmetric quantum 6j-symbol,
                                              King's |a b c; f e d| = {a b d; f e c})
    w(x) = [2x+1],  t(x) = tau
with s = 1 or s = (-1)^(sum of the six spins), evaluate every generator (BE), (N), (L~), t^2-1 of
I_F^AC (round25_kingtv_core.king_ideal, trivial involution, colours 0..m = spins), and report the
largest residual after the best choice of the scale mu (fitted from the generators themselves;
by Lemma E the scale of w can be absorbed into mu).  Positive control: --group 2 uses the
Z/2 cycle-counting point of Round 25 Proposition G (W = 1 on G-admissible classes, w = t = 1),
which must kill every generator.

Floating point (complex128); a residual < 1e-9 is reported as "solution".

  python3 -B round26_nilpotent_tvpoint.py --k 3            (Fibonacci = SO(3)_3, colours {0,1})
  python3 -B round26_nilpotent_tvpoint.py --k 4            (SO(3)_4, colours {0,1,2})
  python3 -B round26_nilpotent_tvpoint.py --k 6 --rule so3_6   (colours {0,1,2,3}, fusion zeros)
  python3 -B round26_nilpotent_tvpoint.py --group 2        (positive control)
"""
import argparse
import cmath
import itertools
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe  # noqa: E402
from round25_kingtv_pipeline import colourset  # noqa: E402

PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))


def qint(n, r):
    return math.sin(n * math.pi / r) / math.sin(math.pi / r)


def qfact(n, r):
    out = 1.0
    for i in range(1, n + 1):
        out *= qint(i, r)
    return out


def admissible(a, b, c, k):
    return a + b >= c and b + c >= a and c + a >= b and a + b + c <= k


def delta(a, b, c, r):
    return math.sqrt(qfact(a + b - c, r) * qfact(a - b + c, r) * qfact(-a + b + c, r) / qfact(a + b + c + 1, r))


def sixj(j1, j2, j3, j4, j5, j6, k):
    """symmetric quantum 6j-symbol {j1 j2 j3; j4 j5 j6} for SU(2)_k, integer spins (Racah formula)."""
    r = k + 2
    tri = [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]
    if not all(admissible(*t, k) for t in tri):
        return 0.0
    A = [sum(t) for t in tri]
    B = [j1 + j2 + j4 + j5, j1 + j3 + j4 + j6, j2 + j3 + j5 + j6]
    s = 0.0
    for z in range(max(A), min(B) + 1):
        num = (-1) ** z * qfact(z + 1, r)
        den = 1.0
        for x in A:
            den *= qfact(z - x, r)
        for y in B:
            den *= qfact(y - z, r)
        s += num / den
    pre = 1.0
    for t in tri:
        pre *= delta(*t, r)
    return pre * s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--k', type=int, default=3)
    ap.add_argument('--group', type=int, default=0)
    ap.add_argument('--rule', default='none')
    ap.add_argument('--tau', type=float, default=1.0)
    a = ap.parse_args()
    if a.group:
        m = a.group - 1
    else:
        m = a.k // 2
    cs = {1: 'triv2', 2: 'triv3', 3: 'triv4'}[m]
    F = colourset(cs)
    VT = VarTable(F, Wclasses=F.all_classes())
    gens = dedupe(king_ideal(VT))
    results = []
    for sign_conv in (['none'] if a.group else ['plain', 'parity']):
        base = {}
        for i, key in enumerate(VT.Wclasses):
            c = {}
            for (x, y), ci in zip(PAIRS, key):
                c[(x, y)] = F.labels[ci]
            c01, c02, c03, c12, c13, c23 = (c[p] for p in PAIRS)
            if a.group:
                ok = all(sum(c[tuple(sorted((s, j)))] for j in range(4) if j != s) % a.group == 0 for s in range(4))
                base[i] = 1.0 if ok else 0.0
            else:
                v = sixj(c01, c02, c03, c23, c13, c12, a.k)
                if sign_conv == 'parity':
                    v *= (-1) ** (c01 + c02 + c03 + c12 + c13 + c23)
                base[i] = v
        wval = {}
        for o in VT.worbs:
            wval[VT.widx[o]] = 1.0 if a.group else qint(2 * F.labels[o] + 1, a.k + 2)
            wval[VT.tidx[o]] = a.tau

        def ev(P, mu):
            tot = 0.0
            for mono, coef in P.items():
                term = float(coef)
                for i, e in mono:
                    if i in base:
                        term *= (mu * base[i]) ** e
                    else:
                        term *= wval[i] ** e
                tot += term
            return tot

        # fit mu from the (N) generators: W = sum w t.. W W  ->  mu*A = mu^2*B
        cands = []
        for kind, lab, P in gens:
            if kind != 'N':
                continue
            lin = ev({mm: cc for mm, cc in P.items() if sum(e for i, e in mm if i in base) == 1}, 1.0)
            quad = ev({mm: cc for mm, cc in P.items() if sum(e for i, e in mm if i in base) == 2}, 1.0)
            if abs(quad) > 1e-12 and abs(lin) > 1e-12:
                cands.append(-lin / quad)
        mus = sorted(set(round(x, 9) for x in cands))
        if a.group:
            mus = [1.0]
        best = None
        r1 = {}
        for kind, lab, P in gens:
            r1[kind] = max(r1.get(kind, 0.0), abs(ev(P, 1.0)))
        print("   residuals at mu = 1 (%s): %s" % (sign_conv, {kk: "%.2e" % vv for kk, vv in r1.items()}), flush=True)
        for mu in (mus[:20] if mus else [1.0]):
            res = {}
            for kind, lab, P in gens:
                r = abs(ev(P, mu))
                res[kind] = max(res.get(kind, 0.0), r)
            worst = max(res.values())
            if best is None or worst < best[1]:
                best = (mu, worst, res)
        mu, worst, res = best
        line = "%s k=%s signs=%s: %d generators; N-fitted scales %s; best mu=%.9g residuals %s -> %s" % (
            cs, a.group and ("Z/%d" % a.group) or a.k, sign_conv, len(gens),
            (mus[:6] + (['...'] if len(mus) > 6 else [])), mu,
            {kk: "%.2e" % vv for kk, vv in res.items()}, "solution" if worst < 1e-9 else "NOT a solution")
        print(line, flush=True)
        results.append(line)


if __name__ == '__main__':
    main()
