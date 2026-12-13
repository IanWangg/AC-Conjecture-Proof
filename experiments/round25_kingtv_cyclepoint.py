#!/usr/bin/env python3
"""Round 25 kingtv: the "cycle-counting" (abelian Dijkgraaf-Witten type) numerical solutions of
King's equations, and what they compute.

Colour set F = an abelian group G (triv2: G = Z/2 = {0,1}, involution trivial; inv3: G = Z/3 =
{-1,0,1}, involution x -> -x).  For a 6j-class with corner colours col(i->j) define
    phi(W) = mu   if at every slot s the sum over j != s of col(s->j) is 0 in G,   else 0,
and phi(w(x)) = omega, phi(t(x)) = tau for all x.  We test exactly (rational arithmetic) whether
phi kills every generator of I_F^AC, and evaluate phi(TV_F(P)) on all test polyhedra.  For such a
solution phi(TV(P)) = omega^F mu^V * #(2-cycles of P with coefficients in G) = omega^F mu^V |H_2(P;G)|
(colourings satisfying the slot conditions at both ends of every edge are exactly the cellular
2-cycles), and for chi(P) = 1, |H_2(P;G)| = |H^1(P;G)|.

  python3 round25_kingtv_cyclepoint.py <colourset> [--mu m] [--omega o] [--tau t]
"""
import argparse
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, state_sum
from round25_kingtv_pipeline import colourset
from round25_kingtv_eval import load_polys

PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset', choices=['triv2', 'inv3'])
    ap.add_argument('--mu', default='1')
    ap.add_argument('--omega', default='1')
    ap.add_argument('--tau', default='1')
    a = ap.parse_args()
    F = colourset(a.colourset)
    order = 2 if a.colourset == 'triv2' else 3
    val = {x: (x % order) for x in F.labels}            # group element of a colour
    VT = VarTable(F, Wclasses=F.all_classes())
    mu, omega, tau = Fraction(a.mu), Fraction(a.omega), Fraction(a.tau)
    point = {}
    for i, k in enumerate(VT.Wclasses):
        col = {}
        for (x, y), ci in zip(PAIRS, k):
            c = F.labels[ci]
            col[(x, y)] = c
            col[(y, x)] = F.inv[c]
        ok = all(sum(val[col[(s, j)]] for j in range(4) if j != s) % order == 0 for s in range(4))
        point[i] = mu if ok else Fraction(0)
    for o in VT.worbs:
        point[VT.widx[o]] = omega
        point[VT.tidx[o]] = tau

    def ev(P):
        tot = Fraction(0)
        for m, c in P.items():
            term = Fraction(c)
            for i, e in m:
                term *= point[i] ** e
            tot += term
        return tot

    gens = dedupe(king_ideal(VT))
    bad = [(kind, lab) for kind, lab, P in gens if ev(P) != 0]
    print("%s, mu=%s omega=%s tau=%s: %d generators, %d not killed%s" % (
        a.colourset, mu, omega, tau, len(gens), len(bad), (": " + str(bad[:3])) if bad else " -> a numerical solution"))
    for nm, P in load_polys():
        h = P.homology()
        v = ev(state_sum(P, VT))
        print("  %-16s V=%d F=%d H=%s  phi(TV) = %s" % (nm, P.V, len(P.faces()), h, v))


if __name__ == '__main__':
    main()
