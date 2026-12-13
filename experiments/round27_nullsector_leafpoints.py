#!/usr/bin/env python3
"""Round 27 nullsector: identify the points of the zero-dimensional leaves of the CRT splitting tree
of the triv3 chart (-++) at w(0) = 1 over F_7 (report §5).

Ver7+ has t = (+,-,+).  Relabel it by a permutation pi (new label n = old label pi(n)) with
pi(0) = 1, so that t = (-,+,+), and rescale (V, w) -> (lambda V, w/lambda), lambda = w_old(pi(0)),
so that w(0) = 1.  For all 8 sign variants (sgn, e2, e3) and both such permutations we
  * check that every generator of the chart vanishes (the relabelled point is a chart point);
  * evaluate every element of every leaf basis (leaf_<tag>.txt of round26_nilpotent_split.py),
    with the leaf's substitutions, and report which leaf contains the point.
Together with vdim = 8 and radical (Singular, reported separately), 8 distinct points in a leaf
identify the leaf completely.

  python3 -B experiments/round27_nullsector_leafpoints.py <chart.sing> <splitdir> [--statesums]
"""
import itertools
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import ver7_point, canon, Point  # noqa: E402
from round27_nullsector_ver7lift import parse_poly, primitive_integer, evaluate  # noqa: E402
from round27_nullsector_verify import vals_for_names  # noqa: E402


def parse_chart_any(path):
    txt = open(path).read()
    cls = {int(m.group(1)): m.group(2) for m in re.finditer(r"^//   W(\d+) = (\|[^|]*\|)\s*$", txt, re.M)}
    m = re.search(r"^ring r = (\d+), \(([^)]*)\), (\w+);", txt, re.M)
    names = m.group(2).split(",")
    m2 = re.search(r"^ideal I = (.*?);\s*$", txt, re.M | re.S)
    gens = [g.strip() for g in m2.group(1).split(",\n")]
    return int(m.group(1)), cls, names, gens, txt.splitlines()[0]


def relabel(pt, pi):
    F = pt.F
    lam = pt.w[pi[0]]
    Vv = {}
    for col in itertools.product(range(pt.m), repeat=6):
        c = canon(col)
        if c == col:
            Vv[c] = F.mul(lam, pt.V(tuple(pi[x] for x in col)))
    linv = F.inv(lam)
    w = [F.mul(pt.w[pi[n]], linv) for n in range(pt.m)]
    t = [pt.t[pi[n]] for n in range(pt.m)]
    return Point(F, pt.m, Vv, w, t, name=pt.name + "^pi")


def chart_values(pt, names, cls):
    from round25_kingtv_core import ColourSet, VarTable
    from round26_nogo_oriented import OLab
    Fc = ColourSet([0, 1, 2])
    VT = VarTable(Fc)
    for i, key in enumerate(VT.Wclasses):
        assert Fc.class_name(key) == cls[i]
    lab = OLab(3, [0, 1, 2])
    vl = vals_for_names(pt, lab.names)
    val = {"W%d" % i: vl[lab.V(tuple(Fc.labels[j] for j in key))] for i, key in enumerate(VT.Wclasses)}
    val["w1"], val["w2"] = pt.w[1], pt.w[2]
    assert pt.w[0] == 1
    return [val[n] for n in names]


def main():
    chart, sdir = sys.argv[1], sys.argv[2]
    ch, cls, names, gens, head = parse_chart_any(chart)
    print(head)
    assert ch == 7 and "t-signs -++" in head and "weights 1,x,x" in head
    idx = {n: i for i, n in enumerate(names)}
    gpolys = [primitive_integer(parse_poly(g, idx)) for g in gens]
    tree = json.load(open(os.path.join(sdir, "tree.json")))
    leaves = []
    for nd in tree["nodes"]:
        if "leaf" in nd and nd["leaf"].get("gb_size", 0) > 1:
            txt = open(nd["leaf"]["leaf_file"]).read().strip()
            polys = [primitive_integer(parse_poly(g, idx)) for g in txt.split(",")]
            leaves.append((nd["tag"], nd["leaf"]["dim"], polys))
    found = {}
    for pi in ({0: 1, 1: 0, 2: 2}, {0: 1, 1: 2, 2: 0}):
        for sgn, e2, e3 in itertools.product((1, -1), repeat=3):
            pt = relabel(ver7_point(w2=5, sgn=sgn, e2=e2, e3=e3), pi)
            F = pt.F
            assert [pt.t[c] for c in range(3)] == [F.neg_t[1], 1, 1]
            vals = chart_values(pt, names, cls)
            bad = sum(1 for g in gpolys if evaluate(F, g, vals) != 0)
            inl = [tag for tag, d, polys in leaves if all(evaluate(F, g, vals) == 0 for g in polys)]
            key = tuple(vals)
            print("pi=%s (sgn,e2,e3)=(%d,%d,%d): w=%s; generators not vanishing: %d; in leaves: %s" % (
                pi, sgn, e2, e3, pt.w, bad, inl))
            if bad == 0:
                for tag in inl:
                    found.setdefault(tag, set()).add(key)
    # the "Ver7 + trivial sector" points: relabelled Ver7 (pi = 3-cycle) with V111111 := 2.  The only
    # non-zero vertex containing the triad (1,1,1) is then V111111 itself, so (connectedness of the
    # singular graph) the only extra colouring of a special polyhedron is the constant colouring 1:
    # Z = Z_base + w(1)^f V111111^v = Z_base + 4^chi 8^v = Z_base + 4^chi in F_7, where Z_base is the
    # state sum of the relabelled, rescaled Ver7 point (= 3^-chi Z_Ver7).
    pi = {0: 1, 1: 2, 2: 0}
    plus = {}
    from round27_nullsector_verify import check_automatic
    for sgn, e2, e3 in itertools.product((1, -1), repeat=3):
        base = relabel(ver7_point(w2=5, sgn=sgn, e2=e2, e3=e3), pi)
        F = base.F
        Vv = {col: base.V(col) for col in itertools.product(range(3), repeat=6) if canon(col) == col}
        Vv[(1, 1, 1, 1, 1, 1)] = F(2)
        pt = Point(F, 3, Vv, base.w, base.t, name="Ver7+triv")
        vals = chart_values(pt, names, cls)
        bad = sum(1 for g in gpolys if evaluate(F, g, vals) != 0)
        inl = [tag for tag, d, polys in leaves if all(evaluate(F, g, vals) == 0 for g in polys)]
        if bad == 0:
            for tag in inl:
                plus.setdefault(tag, set()).add(tuple(vals))
        if (sgn, e2, e3) == (1, 1, 1):
            cnt, viol, bub = check_automatic(pt)
            print("Ver7+triv (1,1,1): automatic equations %s, violated %s; B on support %s" % (
                cnt, viol, {k: v for k, v in bub.items() if any(pt.V(c) for c in itertools.product(range(3), repeat=6)
                                                               if tuple(sorted(c[:3])) == k) or v}))
    for tag, d, _ in leaves:
        print("leaf %s (dim %d): %d distinct Ver7 variants, %d distinct Ver7+triv variants" % (
            tag, d, len(found.get(tag, ())), len(plus.get(tag, ()))))
    if "--statesums" in sys.argv:
        # Z(Ver7+triv) - Z(Ver7 relabelled) = 4^chi on the test polyhedra with <= 8 vertices
        from round27_nullsector_core import statesum, test_set, SP
        base = relabel(ver7_point(w2=5), pi)
        F = base.F
        Vv = {col: base.V(col) for col in itertools.product(range(3), repeat=6) if canon(col) == col}
        Vv[(1, 1, 1, 1, 1, 1)] = F(2)
        new = Point(F, 3, Vv, base.w, base.t)
        n = bad = 0
        for item in test_set(fqw_max=2):
            try:
                P = SP(item[1], item[0])
            except Exception:
                continue
            if len(P.edges) > 16:
                continue
            chi = P.chi if isinstance(P.chi, int) else P.chi()
            pred = F(pow(4, chi % 6, 7))
            n += 1
            bad += F.sub(statesum(P, new), statesum(P, base)) != pred
        print("Z(Ver7+triv) - Z(Ver7) = 4^chi: %d polyhedra, %d mismatches" % (n, bad))


if __name__ == "__main__":
    main()
