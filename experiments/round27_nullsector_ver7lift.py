#!/usr/bin/env python3
"""Round 27 nullsector: is Ver7+ the specialisation of a characteristic-0 solution of King's
relations?  (Control: RepS3_3, which is, by Proposition 3.1.)

Argument (report, Proposition 3.2 and Lemma F).  Ver7+ and RepS3_3 both have t = (+,-,+) and,
after rescaling, w(0) = 1, so both are points of the triv3 chart (+-+) at w(0) = 1.  If phi is a
solution over a domain D of characteristic 0 specialising to such a point x (over F_{p^2}), then
t(phi) = (+,-,+) (t^2 = 1 in a domain, p odd), w(0)(phi) is invertible in D[1/w(0)], and the
rescaling (V, w) -> (lambda V, w/lambda) puts phi into the chart.  Hence every integer polynomial
g in the chart ideal I (over Q) satisfies g(phi) = 0, and so g(x) = 0 in F_{p^2}.  A single
primitive integer element of I that does not vanish at x proves that x is NOT such a
specialisation.

Input: the chart file (round26_nilpotent_gen.py triv3 +-+ ... --char 0 --wvals 1,x,x) and the
Groebner basis of its ideal over Q written by Singular, one element per line as
"<leadcoef> ; <poly>".

  python3 -B experiments/round27_nullsector_ver7lift.py <chart.sing> <gb.txt>

The same test for Fib5 runs on the two-label chart (triv2 +- at w(0) = 1) when the chart file is
a triv2 file.

Sanity checks: the chart generators (King's BE, N, L~ relations with t and w(0) substituted)
vanish at every point (mapping check), and every Groebner element vanishes at the liftable
control RepS3_3.
"""
import os
import re
import sys
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import ver7_point  # noqa: E402
from round27_nullsector_groupeval import reps3_point  # noqa: E402
from round27_nullsector_verify import vals_for_names  # noqa: E402


def parse_chart(path):
    txt = open(path).read()
    cls = {}
    for m in re.finditer(r"^//   W(\d+) = (\|[^|]*\|)\s*$", txt, re.M):
        cls[int(m.group(1))] = m.group(2)
    m = re.search(r"^ring r = (\d+), \(([^)]*)\), (\w+);", txt, re.M)
    assert m and m.group(1) == "0", "chart must be over Q"
    names = m.group(2).split(",")
    m2 = re.search(r"^ideal I = (.*?);\s*$", txt, re.M | re.S)
    gens = [g.strip() for g in m2.group(1).split(",\n")]
    head = txt.splitlines()[0]
    return cls, names, gens, head


TERM = re.compile(r"[+-]?[^+-]+")


def parse_poly(s, idx):
    """Singular polynomial string -> list of (Fraction coefficient, [(var index, exponent)])."""
    s = s.replace(" ", "")
    out = []
    for tok in TERM.findall(s):
        sign = -1 if tok[0] == "-" else 1
        tok = tok.lstrip("+-")
        coef = Fraction(1)
        mono = []
        for fac in tok.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", fac):
                coef *= Fraction(fac)
            else:
                if "^" in fac:
                    v, e = fac.split("^")
                    mono.append((idx[v], int(e)))
                else:
                    mono.append((idx[fac], 1))
        out.append((sign * coef, mono))
    return out


def primitive_integer(terms):
    den = 1
    for c, _ in terms:
        den = den * c.denominator // gcd(den, c.denominator)
    ints = [int(c * den) for c, _ in terms]
    g = 0
    for a in ints:
        g = gcd(g, abs(a))
    return [(a // g, mono) for a, (_, mono) in zip(ints, terms)]


def evaluate(F, iterms, vals):
    tot = 0
    for a, mono in iterms:
        x = F(a)
        if x == 0:
            continue
        for i, e in mono:
            x = F.mul(x, F.pow(vals[i], e))
            if x == 0:
                break
        tot = F.add(tot, x)
    return tot


def point_values(pt, names, cls):
    """value of every ring variable at the point (King's classes matched as in
    round27_nullsector_verify.check_king)."""
    from round25_kingtv_core import ColourSet, VarTable
    from round26_nogo_oriented import OLab
    m = pt.m
    Fc = ColourSet(list(range(m)))
    VT = VarTable(Fc)
    assert len(VT.Wclasses) == len(cls)
    for i, key in enumerate(VT.Wclasses):
        assert Fc.class_name(key) == cls[i], ("class mismatch", i, Fc.class_name(key), cls[i])
    lab = OLab(m, list(range(m)))
    vals_lab = vals_for_names(pt, lab.names)
    val = {}
    for i, key in enumerate(VT.Wclasses):
        col = tuple(Fc.labels[j] for j in key)
        val["W%d" % i] = vals_lab[lab.V(col)]
    for o in VT.worbs:
        val["w%d" % o] = pt.w[Fc.labels[o]]
    assert pt.w[0] == 1, "point must be normalised to w(0) = 1"
    assert [pt.t[c] for c in range(m)] == [1, pt.F.neg_t[1], 1][:m], "point must have t = (+,-,+) or (+,-)"
    return [val[n] for n in names]


def main():
    chart, gbfile = sys.argv[1], sys.argv[2]
    cls, names, gens, head = parse_chart(chart)
    print(head)
    idx = {n: i for i, n in enumerate(names)}
    points = []
    if "colourset triv2" in head:
        # two labels: Fib5 (= Ver5+) normalised to w(0) = 2 w1 = 1, i.e. w1 = 3; no liftable control
        # with t = (+,-) is needed for the logic (the mapping is checked by the generators)
        assert "t-signs +-," in head and "weights 1,x," in head
        from round27_nullsector_core import fib5_point
        for sgn in (1, -1):
            points.append(("Fib5(w1=3,sgn=%d)" % sgn, fib5_point(w1=3, sgn=sgn), 5))
    else:
        assert "colourset triv3" in head and "t-signs +-+" in head and "weights 1,x,x" in head
        for sgn, e2, e3 in [(1, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1), (1, -1, -1)]:
            points.append(("Ver7(sgn=%d,e2=%d,e3=%d)" % (sgn, e2, e3), ver7_point(w2=5, sgn=sgn, e2=e2, e3=e3), 7))
        for sgn, gauge in [(1, 1), (-1, 1), (1, -1)]:
            points.append(("RepS3_3(sgn=%d,gauge=%d)" % (sgn, gauge), reps3_point(w2=2, sgn=sgn, gauge=gauge), 3))
    vals = {nm: point_values(pt, names, cls) for nm, pt, _ in points}
    # 1. mapping check: generators vanish
    gpolys = [primitive_integer(parse_poly(g, idx)) for g in gens]
    ok = True
    for nm, pt, p in points:
        bad = sum(1 for g in gpolys if evaluate(pt.F, g, vals[nm]) != 0)
        print("generators (%d) not vanishing at %s: %d" % (len(gpolys), nm, bad))
        ok &= bad == 0
    # negative control of the mapping: negate one non-zero vertex value of Ver7
    nm0, pt0, _ = points[0]
    pert = list(vals[nm0])
    j = next(i for i, n in enumerate(names) if n.startswith("W") and pert[i] != 0)
    pert[j] = pt0.F.neg_t[pert[j]]
    badp = sum(1 for g in gpolys if evaluate(pt0.F, g, pert) != 0)
    print("negative control (%s with %s negated): %d generators do not vanish" % (nm0, names[j], badp))
    ok &= badp > 0
    # 2. Groebner basis over Q
    G = []
    for line in open(gbfile):
        line = line.strip()
        if not line:
            continue
        lc, poly = line.split(";")
        G.append((int(lc.strip()) if re.fullmatch(r"-?\d+", lc.strip()) else Fraction(lc.strip()),
                  primitive_integer(parse_poly(poly, idx)), poly.strip()))
    print("Groebner basis over Q: %d elements, max terms %d" % (len(G), max(len(g) for _, g, _ in G)))
    for p in sorted({q for _, _, q in points}):
        # Singular prints the terms in decreasing order, so the first term is the leading term;
        # g/lc(g) is p-integral iff p does not divide the leading coefficient of the primitive g
        nonint = sum(1 for _, g, _ in G if g[0][0] % p == 0)
        print("elements whose primitive leading coefficient is divisible by %d: %d%s" % (
            p, nonint, " (the monic basis is %d-integral)" % p if nonint == 0 else ""))
    for nm, pt, p in points:
        wit = [(len(g), s) for _, g, s in G if evaluate(pt.F, g, vals[nm]) != 0]
        wit.sort()
        print("%s over F_%d^2: %d of %d Groebner elements do not vanish%s" % (
            nm, p, len(wit), len(G), ("; shortest: " + wit[0][1][:300]) if wit else ""))
        if nm.startswith("RepS3"):
            ok &= not wit
        else:
            ok &= bool(wit)
    tested = "Fib5" if "colourset triv2" in head else "Ver7"
    print("RESULT:", "%s not a specialisation of a characteristic-0 solution%s" % (
        tested, "; control liftable" if tested == "Ver7" else "") if ok else "INCONCLUSIVE OR CHECK FAILED")


if __name__ == "__main__":
    main()
