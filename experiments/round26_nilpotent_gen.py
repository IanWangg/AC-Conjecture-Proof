#!/usr/bin/env python3
"""Round 26 nilpotent: generate a CRT component of King's ideal I_F^AC (weights kept as variables
unless --wvals is given) together with the state sums of the test polyhedra, as a Singular
library file that defines

    ring r = <char>, (W0,...,W_{n-1}, w..), dp;     (twist variables substituted: t := eps)
    ideal I = <generators>;
    poly TV_<name> = <state sum>;   for every test polyhedron
    string ALLNAMES = "...";        names of the state sums defined

The generators and state sums are produced by experiments/round25_kingtv_core.py (first
implementation) or, with --second, by experiments/round25_kingtv_second.py (independent
implementation).  Nothing is computed here; the Singular scripts of this track load the file.

  python3 -B round26_nilpotent_gen.py <colourset> <signs> <out.sing> [--char p] [--wvals 1,x]
          [--rule none|unit|...] [--second] [--polys all|core]
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, state_sum, poly_to_singular  # noqa: E402
from round25_kingtv_pipeline import colourset  # noqa: E402
from round25_kingtv_eval import load_polys  # noqa: E402

# Extra test polyhedron (not in Round 25's list): the dodecahedral spine 5.28.136 of the Poincare
# homology sphere from the Fagan-Qiu-Wang tables (https://github.com/lucasfagan/fake-surfaces,
# data/complexity_5.csv.gz, row 5.28.136; as used by research/round-25-statesum.md).  5 vertices,
# chi = 1, H_1 = H_2 = 0, no twisted 2-cell, pi_1 = binary icosahedral group (perfect, order 120).
POINCARE = ("P120_FQW_5_28_136", [[1, 5, 8, 10, -4], [1, 6, 10, -9, -2], [1, 7, -9, 8, -3], [2, -5, 7, -10, -3],
                                  [2, 8, -6, 7, -4], [3, -6, 5, 9, -4]])

CORE = ["P120_FQW_5_28_136", "V2_2_thick", "V2_9_thick", "V2_10_thick", "Y7_AK3_FM", "Y5_AK2_FM", "Y3_AK1_FM", "Y9_AK4_FM",
        "V2_15_tw3", "C2_H1_2_tw0", "C2_H1_2_tw1", "C2_H1_2x2_tw0", "C2_H1_3_tw0", "C1_H1_4_tw0",
        "C1_H1_5_tw0", "C2_H1_6_tw1", "C2_H1_7_tw0", "L72_King", "L83_King"]


# Fusion-rule ansaetze for four colours (trivial involution), in addition to the rules of
# round25_kingtv_admiss.py.  A slot triple (unordered multiset of the three wing colours at an edge
# end) is allowed iff it is an admissible triple of the fusion ring.
FUSION4 = {
    # SO(3)_6 = integer spins {0,1,2,3} of SU(2)_6: triangle inequality and j1+j2+j3 <= 6
    'so3_6': {(0, 0, 0), (0, 1, 1), (0, 2, 2), (0, 3, 3), (1, 1, 1), (1, 1, 2), (1, 2, 2), (1, 2, 3), (2, 2, 2)},
    # Fib x Fib: 0 = 1, 1 = a, 2 = b, 3 = ab (a*a = 1+a, b*b = 1+b, a*b = ab)
    'fibfib': {(0, 0, 0), (0, 1, 1), (0, 2, 2), (0, 3, 3), (1, 1, 1), (2, 2, 2), (1, 2, 3), (1, 3, 3), (2, 3, 3),
               (3, 3, 3)},
}


def forbidden_any(rule, trip):
    if rule in FUSION4:
        return tuple(sorted(trip)) not in FUSION4[rule]
    from round25_kingtv_admiss import forbidden
    return forbidden(rule, trip)


def sname(nm):
    return "TV_" + nm.replace("-", "m")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('signs')
    ap.add_argument('out')
    ap.add_argument('--char', type=int, default=0)
    ap.add_argument('--wvals', default=None)
    ap.add_argument('--rule', default='none')
    ap.add_argument('--second', action='store_true')
    ap.add_argument('--polys', default='all')
    ap.add_argument('--order', default='dp')
    a = ap.parse_args()
    F = colourset(a.colourset)
    allk = F.all_classes()
    zero = set()
    if a.rule != 'none':
        from round25_kingtv_admiss import forbidden, SLOT_PAIRS
        for k in allk:
            cols = [F.labels[i] for i in k]
            if any(forbidden_any(a.rule, [cols[i] for i in SLOT_PAIRS[s]]) for s in range(4)):
                zero.add(k)
    keep = [k for k in allk if k not in zero]
    VT = VarTable(F, Wclasses=keep)
    assert len(a.signs) == len(VT.worbs)
    fixed = {VT.tidx[o]: (1 if sg == '+' else -1) for o, sg in zip(VT.worbs, a.signs)}
    if a.wvals:
        vals = a.wvals.split(',')
        assert len(vals) == len(VT.worbs)
        for o, v in zip(VT.worbs, vals):
            if v != 'x':
                fixed[VT.widx[o]] = int(v)
    names = VT.names()
    polys = load_polys()
    from round25_kingtv_core import from_matveev
    polys.append((POINCARE[0], from_matveev(POINCARE[1])))
    if a.polys == 'core':
        polys = [(nm, P) for nm, P in polys if nm in CORE]
    if a.second:
        # independent implementation: generators and state sums from round25_kingtv_second.py
        import round25_kingtv_second as S2
        gstr, sums = S2_component(S2, a.colourset, names, VT, fixed, zero, polys)
    else:
        gens = dedupe(king_ideal(VT, zero_classes=frozenset(zero), one_classes=frozenset(), fixed=fixed))
        gstr = sorted({poly_to_singular(g, names) for _, _, g in gens} - {"0"})
        sums = {}
        for nm, P in polys:
            TV = state_sum(P, VT, zero_classes=frozenset(zero), one_classes=frozenset(), fixed=fixed)
            sums[nm] = poly_to_singular(TV, names)
    vars_ = [n for i, n in enumerate(names) if i not in fixed]
    lines = ["// King ideal CRT component: colourset %s, t-signs %s, weights %s, rule %s, %s implementation" % (
        a.colourset, a.signs, a.wvals or "free", a.rule, "second" if a.second else "first")]
    for i, k in enumerate(VT.Wclasses):
        lines.append("//   W%d = %s" % (i, F.class_name(k)))
    for o in VT.worbs:
        lines.append("//   w%d = w(%s)" % (o, F.labels[o]))
    lines.append("ring r = %d, (%s), %s;" % (a.char, ",".join(vars_), a.order))
    lines.append("ideal I = " + ",\n".join(gstr) + ";")
    for nm, s in sums.items():
        lines.append("poly %s = %s;" % (sname(nm), s))
    lines.append('string ALLNAMES = "%s";' % ",".join(sname(nm) for nm in sums))
    with open(a.out, 'w') as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote %s: %d variables, %d generators, %d state sums" % (a.out, len(vars_), len(gstr), len(sums)))


def S2_component(S2, csname, names, VT, fixed, zero, polys):
    """Generators and state sums from the independent implementation (round25_kingtv_second.py:
    its own canonicalisation of King symbols, own vertex reconstruction, own twistedness, own
    Fraction arithmetic), then translated to the first implementation's variable names through
    King's printed symbol |a b c; f e d| and specialised (t := eps, fixed weights).  Only the
    translation table uses the first implementation's class list."""
    from fractions import Fraction
    from collections import defaultdict
    assert not zero, "--second is implemented for rule 'none' only"
    labels, inv = S2.colourset(csname)
    C = S2.Canon(labels, inv)
    F = VT.F
    mp = {}                                   # second-impl name -> first-impl name
    for i, k in enumerate(VT.Wclasses):
        c01, c02, c03, c12, c13, c23 = [F.labels[j] for j in k]
        a, b, c, f, e, d = F.inv[c01], c02, F.inv[c12], F.inv[c23], c13, F.inv[c03]
        n2 = C.canon((a, b, c, f, e, d))
        assert n2 not in mp, "class map not injective"
        mp[n2] = "W%d" % i
    for o in VT.worbs:
        mp["w%d" % o] = "w%d" % o
        mp["t%d" % o] = "t%d" % o
    fixed_by_name = {names[i]: v for i, v in fixed.items()}

    def spec(P):
        out = defaultdict(Fraction)
        for m, c in P.items():
            cc = Fraction(c)
            keep = []
            for v, e in m:
                v1 = mp[v]
                if v1 in fixed_by_name:
                    cc *= Fraction(fixed_by_name[v1]) ** e
                else:
                    keep.append((v1, e))
            if cc != 0:
                out[tuple(sorted(keep))] += cc
        return {m: c for m, c in out.items() if c != 0}

    def to_sing(P):
        if not P:
            return "0"
        idx = {n: i for i, n in enumerate(names)}
        Q = {}
        for m, c in P.items():
            assert c.denominator == 1
            Q[tuple(sorted((idx[v], e) for v, e in m))] = int(c)
        return poly_to_singular(Q, names)
    gens = S2.ideal_generators(labels, inv, C)
    gstr = sorted({to_sing(spec(P)) for P in gens} - {"0"})
    # remove sign duplicates (Singular ideal membership is insensitive to them, but keep the
    # generator list canonical): keep the lexicographically smaller of g, -g
    seen = set()
    gout = []
    for g in gstr:
        neg = to_sing({m: -c for m, c in spec_parse(g, names).items()})
        key = min(g, neg)
        if key not in seen:
            seen.add(key)
            gout.append(key)
    sums = {}
    for nm, P in polys:
        TV2 = S2.Spine(P.matveev_input).state_sum(labels, inv, C)
        sums[nm] = to_sing(spec(TV2))
    return sorted(gout), sums


def spec_parse(s, names):
    """parse a polynomial string produced by poly_to_singular back into {monomial: Fraction}
    with monomials as tuples of (name, exponent)."""
    from fractions import Fraction
    import round25_kingtv_second as S2
    return {tuple(m): Fraction(c) for m, c in S2.parse_poly(s).items()}


if __name__ == '__main__':
    main()
