#!/usr/bin/env python3
"""Round 34 `stable`: the permutation-orbifold formula for the (Fib x Fib)^{Z/2} King solution at p = 5.

Formula tested (sharpening Round 33's  Z_new = c^chi Z_Fib5^2  on H^1(X;Z/2) = 0, c = 1/4):

    Z_new(X) = (1/2) * 2^(-chi(X)) * sum_{a in H^1(X; Z/2)} Z_Fib5(X~_a)          (--norm half, default)

(for connected X; at chi = 1 the factor is 1/4 = c).  --norm c4 tests Round 33's normalisation
c^chi * sum_a instead (it fails at chi != 1).

where X~_a is the double cover of X classified by a (X~_0 = X disjoint-union X, so the a = 0 term is
Z_Fib5(X)^2).  This is the classical permutation-orbifold formula: the twisted sector of the swap
orbifold of A x A along a is the A-theory on the double cover.

For every polyhedron of Round 27's test set (optionally with the enumerated ones) this
  * computes H^1(X; F_2) = Z^1/B^1 on the cellular 1-skeleton (edges of the singular graph),
  * builds the double cover X~_a as disk words for every class a (lift of edge e at tail sheet i is
    a new edge; a letter +e read on sheet s uses lift s and moves to sheet s + a(e); a letter -e read
    on sheet s uses lift s + a(e) and moves to sheet s + a(e)),
  * re-reads every cover with Round 27's SP (which recomputes vertices, K4 links and twistedness from
    scratch) and checks V, F, chi double,
  * evaluates Fib5 on every cover and the new point on X by Round 31's variable elimination on two
    readings (Round 27 SP arcs, Round 30 FacePairing vertex cells),
  * compares Z_new(X) with c^chi * sum_a Z_Fib5(X~_a).

  python3 -B round34_stable_orbifold.py results/round33_stable_chart_r5p5_t10.txt [--points 0,1,40]
          [--enum] [--json OUT] [--h1max 4]
"""
import argparse
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round27_nullsector_core import GF, Point, SP, canon, fib5_point, test_set  # noqa: E402
from round31_spines_ve import ve_statesum  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402
from round32_stable_chartpoints import parse_poly, solve  # noqa: E402
from round33_stable_newpoint import read_gb  # noqa: E402


def rref_mod2(rows, ncols):
    """row-reduce a list of 0/1 lists; return (pivot columns, reduced rows)."""
    rows = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    return piv, rows[:r]


def kernel_mod2(M, ncols):
    """basis of {x : M x = 0} over F_2 (M: list of rows)."""
    piv, R = rref_mod2(M, ncols)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for i, pc in enumerate(piv):
            if R[i][f]:
                x[pc] = 1
        basis.append(x)
    return basis


def h1_classes(S, h1max):
    """representatives of all classes of H^1(X; F_2) as dicts edge -> 0/1 (first one = 0)."""
    E = len(S.edges)
    eidx = {e: k for k, e in enumerate(S.edges)}
    # cocycle condition: for each disk, sum of a over its letters = 0
    M = []
    for d in S.disks:
        row = [0] * E
        for x in d:
            row[eidx[abs(x)]] ^= 1
        M.append(row)
    Z = kernel_mod2(M, E)
    # coboundaries
    B = []
    for v in range(S.nv):
        row = [0] * E
        for e in S.edges:
            if S.vof[(e, 1)] == v:
                row[eidx[e]] ^= 1
            if S.vof[(e, 0)] == v:
                row[eidx[e]] ^= 1
        B.append(row)
    pivB, RB = rref_mod2(B, E)
    rB = len(RB)
    # extend a basis of B^1 by cocycles to a basis of Z^1: greedy
    cur = RB[:]
    reps = []
    for z in Z:
        piv, R = rref_mod2(cur + [z], E)
        if len(R) > len(cur):
            cur = R
            reps.append(z)
    h1 = len(reps)
    assert h1 == len(Z) - rB, (h1, len(Z), rB)
    if h1 > h1max:
        return h1, None
    out = []
    for coeffs in itertools.product((0, 1), repeat=h1):
        a = [0] * E
        for c, z in zip(coeffs, reps):
            if c:
                a = [x ^ y for x, y in zip(a, z)]
        out.append({e: a[eidx[e]] for e in S.edges})
    return h1, out


def double_cover(disks, a):
    """disk words of the double cover classified by the cocycle a (dict edge -> 0/1)."""
    edges = sorted(set(abs(x) for d in disks for x in d))
    lab = {}
    for k, e in enumerate(edges):
        lab[(e, 0)] = 2 * k + 1
        lab[(e, 1)] = 2 * k + 2
    out = []
    for d in disks:
        for s0 in (0, 1):
            s = s0
            w = []
            for x in d:
                e = abs(x)
                if x > 0:
                    w.append(lab[(e, s)])
                    s ^= a[e]
                else:
                    s ^= a[e]
                    w.append(-lab[(e, s)])
            if s != s0:
                raise ValueError("not a cocycle")
            out.append(w)
    return out


def zz(disks, pt):
    S = SP(disks)
    fp = L.facepairing_from_disks(disks)
    z1 = ve_statesum(S.arcs, S.tw, len(S.disks), pt)[0]
    z2 = ve_statesum(fp.vcells, fp.tw, fp.nc, pt)[0]
    return z1, z2, S


def load_new(gb, idxs):
    p, m, dims, tsg = 5, 5, [1, 1, 4, 4, 1], [-1, 1, -1, 1]
    polys_s, vdim = read_gb(gb)
    polys_s += ["t%d%s" % (i + 1, "-1" if s == 1 else "+1") for i, s in enumerate(tsg)]
    F = GF(p, 2)
    sols = solve(F, [parse_poly(s, p) for s in polys_s])
    pts = []
    for i in idxs:
        s = sols[i]
        Vvals = {canon(tuple(int(ch) for ch in v[1:])): x for v, x in s.items() if v.startswith("V")}
        t = [F.join(1)] + [s["t%d" % j] for j in range(1, m)]
        pts.append(Point(F, m, Vvals, [F.join(d) for d in dims], t, name="new%d" % i))
    return F, pts, len(sols)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gb")
    ap.add_argument("--points", default="0")
    ap.add_argument("--enum", action="store_true")
    ap.add_argument("--json", default=None)
    ap.add_argument("--h1max", type=int, default=4)
    ap.add_argument("--only-h1", action="store_true", help="only polyhedra with H^1(X;F_2) != 0")
    ap.add_argument("--timelimit", type=float, default=3000)
    ap.add_argument("--norm", default="half", choices=["half", "c4"])
    a = ap.parse_args()
    t0 = time.time()
    idxs = [int(x) for x in a.points.split(",")]
    F, news, npts = load_new(a.gb, idxs)
    fib = fib5_point()
    assert fib.F.nr == F.nr and fib.F.q == F.q
    c = F.inv(F(4))
    print("%d chart points; testing points %s; c = %s" % (npts, idxs, F.fmt(c)), flush=True)
    stats = {}
    rows = []
    for nm, d, meta in test_set(fqw_max=4, with_enum=a.enum):
        if time.time() - t0 > a.timelimit:
            print("time limit reached", flush=True)
            break
        try:
            S = SP(d, nm)
        except Exception as exc:  # noqa: BLE001
            print("%-22s skipped (%s)" % (nm, exc), flush=True)
            continue
        h1, classes = h1_classes(S, a.h1max)
        if a.only_h1 and h1 == 0:
            continue
        if classes is None:
            print("%-22s h1=%d > h1max, skipped" % (nm, h1), flush=True)
            continue
        chi = S.chi
        zx1, zx2, _ = zz(d, fib)
        terms = []
        ok_read = zx1 == zx2
        for k, cl in enumerate(classes):
            if k == 0:
                terms.append(F.mul(zx1, zx1))
                continue
            cov = double_cover(d, cl)
            z1, z2, Sc = zz(cov, fib)
            assert Sc.nv == 2 * S.nv and len(Sc.disks) == 2 * len(S.disks) and Sc.chi == 2 * chi
            assert sum(Sc.tw) == 2 * sum(S.tw)
            ok_read = ok_read and z1 == z2
            terms.append(z1)
        tot = 0
        for x in terms:
            tot = F.add(tot, x)
        if a.norm == "c4":
            pred = F.mul(F.pow(c, chi % 24), tot)
        else:
            half = F.inv(F(2))
            pred = F.mul(half, F.mul(F.pow(half, chi % 24), tot))
        zn = []
        for pt in news:
            n1, n2, _ = zz(d, pt)
            ok_read = ok_read and n1 == n2
            zn.append(n1)
        rel = "ok" if all(x == pred for x in zn) else "DIFF"
        key = ("h1=0" if h1 == 0 else "h1>0", rel)
        stats[key] = stats.get(key, 0) + 1
        rows.append(dict(name=nm, V=S.nv, tw=sum(S.tw), chi=chi, h1=h1, Zfib=F.fmt(zx1),
                         covers=[F.fmt(x) for x in terms], pred=F.fmt(pred), Znew=[F.fmt(x) for x in zn],
                         rel=rel, readings_agree=ok_read))
        if h1 > 0 or rel != "ok":
            print("%-22s V=%2d tw=%2d chi=%2d h1=%d  Fib5 %s  sectors %s  pred %s  new %s  %s%s"
                  % (nm, S.nv, sum(S.tw), chi, h1, F.fmt(zx1), ",".join(F.fmt(x) for x in terms),
                     F.fmt(pred), ",".join(F.fmt(x) for x in zn), rel,
                     "" if ok_read else "  READINGS DISAGREE"), flush=True)
    print("summary: %s" % {"%s %s" % k: v for k, v in sorted(stats.items())})
    print("total %.0fs" % (time.time() - t0))
    if a.json:
        json.dump(dict(points=idxs, c=F.fmt(c), rows=rows,
                       stats={"%s %s" % k: v for k, v in stats.items()}), open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
