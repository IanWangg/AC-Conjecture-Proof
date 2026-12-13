#!/usr/bin/env python3
"""Round 27 `nullsector`: the Fibonacci-mod-5 point Fib5 is the reduction, at the ramified prime above 5,
of the characteristic-0 Fibonacci Turaev-Viro point -- which satisfies the T-equations but NOT the
U-equations (King's N).  So Fib5 is a null-sector solution of the full move set whose characteristic-0
lift solves only part of it: the U-defect of the lift is divisible by the uniformiser.

Exact arithmetic in K = Q(u), u^4 = u^2 + 1 (u = sqrt(phi), phi = golden ratio = u^2):
    w = (1, phi),  t = (1, -1),
    V000000 = 1,  V111111 = -phi^-2 = u^2 - 2,  V011110 = V011111 = phi^-1 = u^2 - 1,
    V000111 = sgn * phi^-1/2 = sgn * (u^3 - u),   all other vertex values 0
(the symmetric 6j-symbols of the Fibonacci category in the project's convention: wings = edges of K4,
triads = stars of K4).  All coordinates lie in Z[u]; the prime above 5 is P = (5, u^2 - 3)
(u^4 - u^2 - 1 = (u^2 - 3)^2 mod 5, so 5 ramifies: sqrt5 = 2u^2 - 1), Z[u]/P = F_25, u -> r, r^2 = 3.

Checks:
  (a) every automatic move equation (T, U, T1, Lt; round26_nogo_oriented.build_ideal) evaluated exactly
      at the char-0 point: which families vanish, which do not; for the non-vanishing ones the
      P-adic valuation (all must lie in P since the reduction is Fib5);
  (b) the reduction of the point mod P equals round27_nullsector_core.fib5_point(w1=3, sgn) exactly;
  (c) bubble weights B over K (non-zero) and mod P (zero);
  (d) state sums Z_Fib0(X) in Z[u] on the named and small test polyhedra, their reductions mod P versus
      Z_Fib5(X) (must agree), and whether Z_Fib0 itself separates acyclic polyhedra (it is NOT a
      3-deformation invariant, so this carries no AC information; it illustrates that the
      thickening dependence disappears mod P).

usage: python3 -B experiments/round27_nullsector_fibred.py [--maxdisks N]   |   [--second]
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import (GF, SP, Point, canon, fib5_point, statesum,  # noqa: E402
                                     test_set, _check_canon)


class KE:
    """a0 + a1 u + a2 u^2 + a3 u^3 in Q(u), u^4 = u^2 + 1."""
    __slots__ = ("c",)

    def __init__(self, c):
        self.c = tuple(Fraction(x) for x in c)

    def __eq__(self, o):
        if isinstance(o, KE):
            return self.c == o.c
        return self.c[1:] == (0, 0, 0) and self.c[0] == o

    def __ne__(self, o):
        return not self.__eq__(o)

    def __bool__(self):
        return any(self.c)

    def __hash__(self):
        return hash(self.c)

    def __repr__(self):
        names = ["", "u", "u^2", "u^3"]
        out = []
        for k, a in enumerate(self.c):
            if a:
                out.append(f"{a}{('*' + names[k]) if k else ''}")
        return "(" + " + ".join(out) + ")" if out else "0"


class QU:
    """the field Q(u), with the interface of round27_nullsector_core.GF used by the checks."""
    p, deg = 0, 4

    def __call__(self, n):
        return KE((n, 0, 0, 0))

    def _c(self, x):
        return x if isinstance(x, KE) else KE((x, 0, 0, 0))

    def add(self, x, y):
        x, y = self._c(x), self._c(y)
        return KE(tuple(a + b for a, b in zip(x.c, y.c)))

    def sub(self, x, y):
        x, y = self._c(x), self._c(y)
        return KE(tuple(a - b for a, b in zip(x.c, y.c)))

    def mul(self, x, y):
        x, y = self._c(x), self._c(y)
        r = [Fraction(0)] * 7
        for i, a in enumerate(x.c):
            if a:
                for j, b in enumerate(y.c):
                    if b:
                        r[i + j] += a * b
        # u^6 = 2u^2 + 1, u^5 = u^3 + u, u^4 = u^2 + 1
        for k in (6, 5, 4):
            a = r[k]
            if a:
                r[k] = 0
                r[k - 2] += a
                r[k - 4] += a
        return KE(r[:4])

    def inv(self, x):
        x = self._c(x)
        # multiplication matrix of x on the basis 1,u,u^2,u^3; solve M y = e0
        cols = []
        for k in range(4):
            e = [0, 0, 0, 0]
            e[k] = 1
            cols.append(self.mul(x, KE(e)).c)
        M = [[cols[k][i] for k in range(4)] + [Fraction(1 if i == 0 else 0)] for i in range(4)]
        for col in range(4):
            piv = next(i for i in range(col, 4) if M[i][col] != 0)
            M[col], M[piv] = M[piv], M[col]
            pv = M[col][col]
            M[col] = [a / pv for a in M[col]]
            for i in range(4):
                if i != col and M[i][col] != 0:
                    f = M[i][col]
                    M[i] = [a - f * b for a, b in zip(M[i], M[col])]
        return KE([M[i][4] for i in range(4)])

    def pow(self, x, e):
        r = KE((1, 0, 0, 0))
        if e < 0:
            x, e = self.inv(x), -e
        for _ in range(e):
            r = self.mul(r, x)
        return r

    @property
    def neg_t(self):
        F = self

        class _N:
            def __getitem__(self, x):
                return F.sub(0, x)
        return _N()

    def fmt(self, x):
        return repr(self._c(x))


K = QU()
U = KE((0, 1, 0, 0))
PHI = KE((0, 0, 1, 0))
SQRT5 = KE((-1, 0, 2, 0))          # 2 phi - 1


def fib0_point(sgn=1, tsign=-1):
    Vv = {(0, 0, 0, 0, 0, 0): K(1),
          (1, 1, 1, 1, 1, 1): KE((-2, 0, 1, 0)),
          (0, 1, 1, 1, 1, 0): KE((-1, 0, 1, 0)),
          (0, 1, 1, 1, 1, 1): KE((-1, 0, 1, 0)),
          (0, 0, 0, 1, 1, 1): KE((0, -sgn, 0, sgn))}
    _check_canon(Vv)
    return Point(K, 2, Vv, [K(1), PHI], [K(1), K(tsign)], name=f"Fib0(sgn={sgn},t1={tsign})")


def p_valuation_sqrt5(x):
    """largest k with x / sqrt5^k in Z_(P)[u]-ish: we test 5-integrality of the coefficients of x/sqrt5^k
    (Z[u] localised at P: coefficients with denominators prime to 5 suffice since u is integral and
    Z_(5)[u] is the valuation-relevant order; sqrt5^2 = 5)."""
    if not x:
        return None
    k = 0
    inv5 = K.inv(SQRT5)
    y = x
    while all(c.denominator % 5 != 0 for c in K.mul(y, inv5).c) and k < 40:
        y = K.mul(y, inv5)
        k += 1
    return k


def reducer(sgn_target):
    """ring map Z_(5)[u] -> F_25, u -> r with r^2 = 3 and 2r = s or -s (s^2 = 2, Fib5's sqrt)."""
    F = GF(5, 2)
    s = F.s()
    target = s if sgn_target > 0 else F.neg_t[s]
    r = F.mul(F(3), target)            # r = s/2 = 3s, (3s)^2 = 18 = 3
    assert F.mul(r, r) == F(3)

    def red(x):
        x = K._c(x)
        tot = 0
        rp = F(1)
        for a in x.c:
            assert a.denominator % 5 != 0, "not 5-integral"
            tot = F.add(tot, F.mul(F(a.numerator % 5), F.mul(F.inv(F(a.denominator % 5)), rp)))
            rp = F.mul(rp, r)
        return tot
    return F, red


def main(maxdisks=12):
    from round26_nogo_oriented import OLab, build_ideal, bubble_weights
    from round27_nullsector_verify import ev_dict_poly, vals_for_names
    ok = True
    for tsign in (-1, 1):
        pt = fib0_point(1, tsign)
        lab = OLab(2, [0, 1])
        gens, inst = build_ideal(lab, ("T", "U", "T1", "Lt"))
        vals = vals_for_names(pt, lab.names)
        counts, bad, vals_bad = {}, {}, {}
        for kind, pl in gens:
            counts[kind] = counts.get(kind, 0) + 1
            v = ev_dict_poly(K, pl, vals)
            if v:
                bad[kind] = bad.get(kind, 0) + 1
                vals_bad.setdefault(kind, []).append(v)
        print(f"== {pt.name}: equations per family {counts}; NOT satisfied: {bad or 'none'}")
        for kind, vs in vals_bad.items():
            vals_k = sorted({p_valuation_sqrt5(v) for v in vs})
            print(f"   {kind}: sqrt5-adic valuations of the defects: {vals_k}; e.g. {vs[0]}")
        B = bubble_weights(lab, inst)
        Bv = {t: ev_dict_poly(K, pl, vals) for t, pl in B.items()}
        print(f"   bubble weights B: { {t: K.fmt(v) for t, v in Bv.items() if v} }")
        if tsign == -1:
            for sgn in (1, -1):
                ptc = fib0_point(sgn, -1)
                F, red = reducer(1)          # one ring map u -> r = 3s; sgn flips V000111 on both sides
                f5 = fib5_point(w1=3, sgn=sgn)
                # Point.Vc lists every colouring; w: Fib5(w1=3) has w = (6, 3) = (1, 3) and Fib0 has
                # (1, phi) -> (1, r^2) = (1, 3); t = (1, -1) for both
                same = all(red(ptc.V(col)) == f5.V(col) for col in f5.Vc)
                same &= [red(x) for x in ptc.w] == list(f5.w) and [red(x) for x in ptc.t] == list(f5.t)
                print(f"   reduction mod P of Fib0(sgn={sgn}) == fib5_point(w1=3, sgn={sgn}): {same}")
                ok &= same
                Bred = {t: red(v) for t, v in Bv.items()}
                print(f"   B mod P: {Bred}")
    # (d) state sums
    pt0 = fib0_point(1, -1)
    F, red = reducer(1)
    f5 = fib5_point(w1=3, sgn=1)
    rows = []
    for name, d, meta in test_set(fqw_max=5, with_enum=False):
        try:
            P = SP(d, name)
        except Exception:
            continue
        if P.nv > maxdisks:
            continue
        z0 = statesum(P, pt0)
        z5 = statesum(P, f5)
        agree = red(z0) == z5
        ok &= agree
        b1, tor, b2 = P.homology()
        rows.append((name, P.chi, b1, tor, b2, K.fmt(z0), F.fmt(z5), agree))
    print(f"\n(d) state sums on {len(rows)} polyhedra with <= {maxdisks} vertices: Z_Fib0 in Z[u], "
          f"Z_Fib5 in F_25, reduction agrees on all: {all(r[-1] for r in rows)}")
    acyc = {}
    for r in rows:
        if r[1] == 1 and r[2] == 0 and not r[3] and r[4] == 0:
            acyc.setdefault(r[5], []).append(r[0])
    print(f"   acyclic chi = 1 polyhedra: {sum(len(v) for v in acyc.values())}, distinct Z_Fib0 values: "
          f"{len(acyc)}")
    for z, names in sorted(acyc.items(), key=lambda kv: -len(kv[1]))[:12]:
        print(f"     Z_Fib0 = {z}: {len(names)} polyhedra, e.g. {names[:4]}")
    for r in rows:
        if r[0] in ("abalone", "Bing", "Y3", "Y5", "Y7", "Y9", "Y7_AK3_FM") or r[0].startswith("Y"):
            print(f"   {r[0]}: chi {r[1]}, Z_Fib0 = {r[5]}, Z_Fib5 = {r[6]}")
    print("ALL FIBRED CHECKS PASSED" if ok else "SOME CHECK FAILED")
    return ok


def second_checks(nsteps=30, seed=27, maxdisks=12):
    """(e) Round-25 hand templates for Fib0 (a second derivation of T, U, T1, Lt), and random move sequences:
    Z_Fib0 must be invariant along T/T1/Lt moves, and U-moves must be able to change it."""
    import random
    from round27_nullsector_verify import check_templates
    from round25_statesum_core import Poly, all_moves, ABALONE, BING, Y7
    pt = fib0_point(1, -1)
    cnt, bad = check_templates(pt)
    print(f"(e) Round-25 templates for Fib0: {cnt}; violated: {bad or 'none'}")
    ok = not any(k in bad for k in ("T", "T1", "Lt")) and bad.get("U", 0) > 0
    rng = random.Random(seed)
    tested, viol = 0, 0
    uchg = 0
    for start in (Y7(), BING, ABALONE):
        P = Poly(start)
        z0 = statesum(SP(P.disks), pt)
        for _ in range(nsteps):
            mv = all_moves(P, kinds=("T", "T1", "Lt"))
            cand = rng.choice(mv)[1]()
            if len(cand.disks) > maxdisks:
                continue
            P = cand
            tested += 1
            if statesum(SP(P.disks), pt) != z0:
                viol += 1
        # U-moves from the final polyhedron: does any change Z_Fib0?
        for _, mk in all_moves(P, kinds=("U",))[:6]:
            Q = mk()
            if len(Q.disks) <= maxdisks + 2 and statesum(SP(Q.disks), pt) != z0:
                uchg += 1
    print(f"    random T/T1/Lt sequences: {tested} moved polyhedra, invariance violations {viol}; "
          f"U-moves that change Z_Fib0 (of <= 18 tried): {uchg}")
    ok &= viol == 0
    print("SECOND FIBRED CHECKS PASSED" if ok else "SECOND FIBRED CHECKS FAILED")
    return ok


if __name__ == "__main__":
    if "--second" in sys.argv:
        sys.exit(0 if second_checks() else 1)
    md = 12
    if "--maxdisks" in sys.argv:
        md = int(sys.argv[sys.argv.index("--maxdisks") + 1])
    sys.exit(0 if main(md) else 1)
