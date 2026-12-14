#!/usr/bin/env python3
"""Round 34 `stable`: the permutation orbifold of a two-label King solution A, written as a King datum on the five
labels of (A x A)^{Z/2}, from the local derivation of round-34-stable section 2.2.

Labels: 0 = (00, +), 4 = (00, -), 2 = (11, +), 3 = (11, -), 1 = the free orbit {01, 10}.  colour c(l) in L^2, character
beta(l) = 1 for l = 3, 4.  For a K4 colouring l (arcs in PAIRS order, nodes 0..3):

  V_orb(l) = sqrt(2)^{#nodes with three fixed arcs} * [beta-sum 0 at those nodes]
             * sum_{z in {0,1}^{free arcs}} V_A(first components) V_A(second components) * sign(l, z)

where a free arc with chirality z carries the pair (z, 1-z), a fixed arc (c, c), and
  sign = prod_{arcs k with l_k = 4} (-1)^{phi4(p)+phi4(q)}  (p, q the nodes of k; phi4(x) = z of a free arc at x if
         both other arcs at x are free, else 0)
       * prod_{arcs k with l_k = 3} (-1)^{mu_k + phi1(p) + phi1(q)}  (phi1(x) = z of the free arc at x if exactly one
         other arc at x is free; mu_k = [ref(p) != ref(q)], ref(x) = the far node of the other arc at x that has
         chirality z = 0 if both are free, else of the other arc with the smaller label).
Face weights w_orb(l) = (1/4) w_A(c1) w_A(c2) (times 2 for the free label), twists t_orb(l) = t_A(c1) t_A(c2), times -1
for l = 3.

Checks: S4-symmetry of V_orb; King's equations (Round 27 check_small_templates on all 3*5^6 U/T1/L~ colourings and
Round 32's random T-check); state sums on Round 27's test set against the chart point (new) and the orbifold formula
(1/2) 2^{-chi} sum_a Z_A(X~_a).

  python3 -B round34_stable_orbpoint.py results/round33_stable_chart_r5p5_t10.txt [--enum] [--templates]
"""
import argparse
import itertools
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import Point, SP, canon, fib5_point, test_set, PAIRS  # noqa: E402
from round31_spines_ve import ve_statesum  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402
from round34_stable_orbifold import load_new, h1_classes, double_cover, zz  # noqa: E402

COL = {0: (0, 0), 4: (0, 0), 2: (1, 1), 3: (1, 1), 1: None}
BETA = {0: 0, 4: 1, 2: 0, 3: 1, 1: 0}


def arcs_at(x):
    return [k for k, (u, v) in enumerate(PAIRS) if x in (u, v)]


def other(k, x):
    u, v = PAIRS[k]
    return v if u == x else u


def v_orb(A, lab):
    F = A.F
    free = [k for k in range(6) if lab[k] == 1]
    nfixed_nodes = 0
    for x in range(4):
        ks = arcs_at(x)
        if all(lab[k] != 1 for k in ks):
            if sum(BETA[lab[k]] for k in ks) % 2:
                return 0
            nfixed_nodes += 1
    tot = 0
    for zs in itertools.product((0, 1), repeat=len(free)):
        z = dict(zip(free, zs))
        c1 = [z[k] if lab[k] == 1 else COL[lab[k]][0] for k in range(6)]
        c2 = [1 - z[k] if lab[k] == 1 else COL[lab[k]][1] for k in range(6)]
        val = F.mul(A.V(tuple(c1)), A.V(tuple(c2)))
        if val == 0:
            continue
        sgn = 0
        for k in range(6):
            if lab[k] not in (3, 4):
                continue
            p, q = PAIRS[k]
            for x in (p, q):
                oth = [j for j in arcs_at(x) if j != k]
                fr = [j for j in oth if lab[j] == 1]
                if lab[k] == 4 and len(fr) == 2:
                    sgn += z[fr[0]]
                if lab[k] == 3 and len(fr) == 1:
                    sgn += z[fr[0]]
            if lab[k] == 3:
                refs = []
                for x in (p, q):
                    oth = [j for j in arcs_at(x) if j != k]
                    fr = [j for j in oth if lab[j] == 1]
                    if len(fr) == 2:
                        j0 = [j for j in fr if z[j] == 0]
                        if len(j0) != 1:
                            j0 = [fr[0]]          # inadmissible (val would be 0); any choice
                        refs.append(other(j0[0], x))
                    else:
                        j = min(oth, key=lambda jj: lab[jj])
                        refs.append(other(j, x))
                sgn += 1 if refs[0] != refs[1] else 0
        if sgn % 2:
            val = F.neg(val) if hasattr(F, "neg") else F.sub(0, val)
        tot = F.add(tot, val)
    if tot and nfixed_nodes:
        r2 = F.sqrt(F(2))
        tot = F.mul(tot, F.pow(r2, nfixed_nodes))
    return tot


def build(A):
    F = A.F
    Vall = {}
    for lab in itertools.product(range(5), repeat=6):
        Vall[lab] = v_orb(A, lab)
    # S4 symmetry
    bad = 0
    Vc = {}
    for lab, v in Vall.items():
        c = canon(lab)
        if c in Vc and Vc[c] != v:
            bad += 1
        Vc.setdefault(c, v)
    q = F.inv(F(4))
    w = []
    t = []
    for l in range(5):
        c = COL[l] if l != 1 else (0, 1)
        x = F.mul(F.mul(A.w[c[0]], A.w[c[1]]), q)
        if l == 1:
            x = F.mul(x, F(2))
        w.append(x)
        tt = F.mul(A.t[c[0]], A.t[c[1]])
        if l == 3:
            tt = F.sub(0, tt)
        t.append(tt)
    Vvals = {c: v for c, v in Vc.items() if v}
    return Point(F, 5, Vvals, w, t, name="orb"), bad, Vc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gb")
    ap.add_argument("--enum", action="store_true")
    ap.add_argument("--templates", action="store_true")
    ap.add_argument("--maxpoly", type=int, default=10 ** 9)
    ap.add_argument("--gauge", action="store_true", help="only: is every chart point a triad sign gauge of V_orb?")
    a = ap.parse_args()
    t0 = time.time()
    if a.gauge:
        res, n = gauge_compare(a.gb)
        print("chart points: %d; triad-sign-gauge equivalent to V_orb: %d (%.0fs)" % (n, sum(res), time.time() - t0))
        return
    A = fib5_point()
    F = A.F
    orb, bad, Vc = build(A)
    print("V_orb: %d non-zero classes; S4-symmetry violations: %d; w = %s; t = %s (%.1fs)"
          % (len(orb.supported_triads()) and sum(1 for v in Vc.values() if v), bad,
             [F.fmt(x) for x in orb.w], [F.fmt(x) for x in orb.t], time.time() - t0), flush=True)
    print("supported triads:", orb.supported_triads())
    _, news, _ = load_new(a.gb, [0])
    new = news[0]
    if a.templates:
        from round27_nullsector_verp import check_small_templates
        from round32_stable_verp import t_spot
        print("King U/T1/L~ templates:", check_small_templates(orb), flush=True)
        print("King T random:", t_spot(orb, 20000), flush=True)
    stats = {}
    half = F.inv(F(2))
    for k, (nm, d, meta) in enumerate(test_set(fqw_max=4, with_enum=a.enum)):
        if k >= a.maxpoly:
            break
        try:
            S = SP(d, nm)
        except Exception:  # noqa: BLE001
            continue
        fp = L.facepairing_from_disks(d)
        zo = [ve_statesum(S.arcs, S.tw, len(S.disks), orb)[0], ve_statesum(fp.vcells, fp.tw, fp.nc, orb)[0]]
        zn = ve_statesum(S.arcs, S.tw, len(S.disks), new)[0]
        h1, classes = h1_classes(S, 4)
        tot = 0
        for j, cl in enumerate(classes):
            if j == 0:
                z1 = ve_statesum(S.arcs, S.tw, len(S.disks), A)[0]
                tot = F.add(tot, F.mul(z1, z1))
            else:
                tot = F.add(tot, zz(double_cover(d, cl), A)[0])
        rhs = F.mul(half, F.mul(F.pow(half, S.chi % 24), tot))
        key = ("orb=new" if zo[0] == zn else "orb!=new", "orb=rhs" if zo[0] == rhs else "orb!=rhs",
               "readings ok" if zo[0] == zo[1] else "READINGS DIFFER")
        stats[key] = stats.get(key, 0) + 1
        if zo[0] != zn or zo[0] != rhs:
            print("%-20s chi=%d h1=%d  orb %s/%s  new %s  rhs %s" % (nm, S.chi, h1, F.fmt(zo[0]), F.fmt(zo[1]),
                                                                   F.fmt(zn), F.fmt(rhs)), flush=True)
    print("summary:", stats)
    print("total %.0fs" % (time.time() - t0))



def gauge_compare(gb, A=None):
    """for every chart point: is it a triad sign gauge transform of V_orb?  Solve, over F_2, for
    h: supported triads -> {+-1} with V_new(col) = V_orb(col) * prod_{nodes} h(node triad)."""
    from round27_nullsector_core import node_triads, GF
    from round32_stable_chartpoints import parse_poly, solve
    from round33_stable_newpoint import read_gb
    from round34_stable_orbifold import rref_mod2
    A = A or fib5_point()
    F = A.F
    orb, bad, Vc = build(A)
    polys_s, vdim = read_gb(gb)
    polys_s += ["t%d%s" % (i + 1, "-1" if s == 1 else "+1") for i, s in enumerate([-1, 1, -1, 1])]
    sols = solve(F, [parse_poly(s, 5) for s in polys_s])
    tri = orb.supported_triads()
    tidx = {t: i for i, t in enumerate(tri)}
    results = []
    for k, s in enumerate(sols):
        Vn = {canon(tuple(int(ch) for ch in v[1:])): x for v, x in s.items() if v.startswith("V")}
        rows = []
        ok = True
        for c, vo in Vc.items():
            vn = Vn.get(c, 0)
            if (vo == 0) != (vn == 0):
                ok = False
                break
            if vo == 0:
                continue
            if vn == vo:
                rhs = 0
            elif vn == F.sub(0, vo):
                rhs = 1
            else:
                ok = False
                break
            row = [0] * (len(tri) + 1)
            for t in node_triads(c):
                row[tidx[t]] ^= 1
            row[-1] = rhs
            rows.append(row)
        if ok:
            piv, R = rref_mod2(rows, len(tri) + 1)
            ok = len(tri) not in piv          # consistent system
        results.append(ok)
    return results, len(sols)


if __name__ == "__main__":
    main()
