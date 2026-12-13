#!/usr/bin/env python3
"""Round 27 `nullsector`: first-order (nilpotent) structure of the move scheme at the null-sector points.

For a point x over F_q, the Zariski tangent space of Spec(F_q[vars]/I) at x is
        T_x = ker J(x),   J = Jacobian of the generators of I
(I = all automatically derived T, U, T1, Lt equations of round26_nogo_oriented.build_ideal, ALL vertex
classes, weights and twist variables, plus t_a^2 - 1).  The scaling (V, w) -> (lambda V, w/lambda) gives
the tangent vector (V, -w, 0).  If dim T_x = 1, the point lies on the one-dimensional scaling orbit
and the local ring there is regular of dimension 1.  So x is a reduced isolated point of every Lemma-H
chart w(a) = 1 containing it, and no nilpotent (e.g. dual-number-valued) solution is concentrated at
x.  If dim T_x > 1, we compute the first-order variation of Z(X) - Z(B^3) along a basis of T_x by
evaluating the state sum over F_q[eps]/(eps^2).  A non-zero variation for a contractible X would be a
first-order separation; it would still need an extension to a genuine solution over F_q[eps]/(eps^2),
which T_x provides by definition.

usage: python3 -B experiments/round27_nullsector_tangent.py
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import Point, SP, statesum, fib5_point, ver7_point, canon  # noqa: E402


def rank_and_kernel(F, rows, n):
    """row-reduce over F (list of lists of field elements); return rank and a kernel basis."""
    M = [list(r) for r in rows if any(r)]
    piv_cols = []
    r = 0
    for c in range(n):
        pr = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = F.inv(M[r][c])
        M[r] = [F.mul(inv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [F.sub(a, F.mul(f, b)) for a, b in zip(M[i], M[r])]
        piv_cols.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(n) if c not in piv_cols]
    ker = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, pc in enumerate(piv_cols):
            v[pc] = F.sub(0, M[i][fc])
        ker.append(v)
    return r, ker


def jacobian_rows(F, gens, vals):
    rows = []
    n = len(vals)
    for _kind, pl in gens:
        row = [0] * n
        for ex, c in pl.items():
            for k, e in enumerate(ex):
                if e:
                    x = F(c * e)
                    for j, ej in enumerate(ex):
                        ee = ej - (1 if j == k else 0)
                        if ee:
                            x = F.mul(x, F.pow(vals[j], ee))
                    row[k] = F.add(row[k], x)
        rows.append(row)
    return rows


class Dual:
    """F[eps]/(eps^2) with elements (a, b), interface as GF for the state sum."""

    def __init__(self, F):
        self.F, self.p, self.deg = F, F.p, F.deg

    def __call__(self, n):
        return (self.F(n), 0)

    def _c(self, x):
        return x if isinstance(x, tuple) else (x, 0)

    def add(self, x, y):
        x, y = self._c(x), self._c(y)
        return (self.F.add(x[0], y[0]), self.F.add(x[1], y[1]))

    def mul(self, x, y):
        x, y = self._c(x), self._c(y)
        F = self.F
        return (F.mul(x[0], y[0]), F.add(F.mul(x[0], y[1]), F.mul(x[1], y[0])))


class DualPoint(Point):
    def __init__(self, D, pt, vec, names):
        self.F, self.m, self.name = D, pt.m, pt.name + "+eps*v"
        idx = {n: k for k, n in enumerate(names)}
        self.Vc = {}
        for col, v in pt.Vc.items():
            nm = "V" + "".join(map(str, canon(col)))
            d = vec[idx[nm]]
            self.Vc[col] = (v, d) if (v != 0 or d != 0) else 0
        self.w = [(pt.w[a], vec[idx[f"w{a}"]]) for a in range(pt.m)]
        self.t = [(pt.t[a], vec[idx[f"t{a}"]]) for a in range(pt.m)]


def analyse(pt, polys):
    from round26_nogo_oriented import OLab, build_ideal
    from round27_nullsector_verify import vals_for_names, ev_dict_poly
    F = pt.F
    lab = OLab(pt.m, list(range(pt.m)))
    gens, _ = build_ideal(lab, ("T", "U", "T1", "Lt"))
    names = lab.names
    n = len(names)
    # t_a^2 - 1
    for a in range(pt.m):
        ex = [0] * n
        ex[names.index(f"t{a}")] = 2
        gens.append(("T2", {tuple(ex): 1, tuple([0] * n): -1}))
    vals = vals_for_names(pt, names)
    assert all(ev_dict_poly(F, pl, vals) == 0 for _, pl in gens), "not a solution"
    rows = jacobian_rows(F, gens, vals)
    rk, ker = rank_and_kernel(F, rows, n)
    # the scaling vector
    sc = [0] * n
    for k, nm in enumerate(names):
        if nm.startswith("V"):
            sc[k] = vals[k]
        elif nm.startswith("w"):
            sc[k] = F.sub(0, vals[k])
    sc_ok = all(sum_row(F, r, sc) == 0 for r in rows)
    print(f"== {pt.name} over GF({F.p}^{F.deg}): {len(gens)} equations, {n} variables, Jacobian rank {rk}, "
          f"dim T = {len(ker)}; scaling vector tangent: {sc_ok}")
    if len(ker) > 1:
        D = Dual(F)
        for j, v in enumerate(ker):
            dp = DualPoint(D, pt, v, names)
            zs = {nm: D._c(statesum(P, dp)) for nm, P in polys}
            ref = zs["abalone"]
            diff = {nm: F.fmt(F.sub(z[1], ref[1])) for nm, z in zs.items() if nm != "abalone"}
            nz = {k: v for k, v in diff.items() if v != "0"}
            print(f"   tangent vector {j}: first-order Z(X) - Z(abalone) on {len(diff)} acyclic polyhedra: "
                  f"non-zero {nz or 'none'}")
    return len(ker)


def sum_row(F, r, v):
    s = 0
    for a, b in zip(r, v):
        if a != 0 and b != 0:
            s = F.add(s, F.mul(a, b))
    return s


def main():
    from round25_statesum_core import ABALONE, BING, Y7
    from round27_nullsector_groupeval import reps3_point, z2_point
    from round27_nullsector_core import test_set
    polys = [("abalone", SP(ABALONE)), ("Bing", SP(BING)), ("Y7", SP(Y7()))]
    for name, d, meta in test_set(fqw_max=0, with_enum=False):
        if (meta.get("contractible") or name.startswith("FQW_5")) and name not in ("abalone", "Bing"):
            try:
                P = SP(d, name)
            except Exception:
                continue
            if P.nv >= 1 and P.chi == 1:
                b1, tor, b2 = P.homology()
                if b1 == 0 and not tor and b2 == 0:
                    polys.append((name, P))
    dims = {}
    for pt in [fib5_point(), ver7_point(), reps3_point()] + [z2_point(k) for k in range(1, 6)]:
        dims[pt.name] = analyse(pt, polys)
    print("tangent dimensions:", dims)


if __name__ == "__main__":
    main()
