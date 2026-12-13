#!/usr/bin/env python3
"""Round 27 `nullsector`: characteristic-0 lifts of the group-type null-sector points.

Theorem 3.2 of research/round-26-nogo.md (specialisation): if phi is an A-valued solution of the local
equations (A an integral domain, K = Frac A) whose generic fibre phi_K has B(tau) != 0 for every
supported triad, then every specialisation A -> k of phi is a function of (pi_1, chi) on special
polyhedra with >= 2 true vertices.  Here we exhibit such lifts EXPLICITLY and check them exactly
(exact arithmetic in Q(sqrt d), d = 2), with the same three equation derivations used for the
characteristic-p points (automatic T/U/T1/Lt equations, round-25 templates, King's BE/N/L~):

  * RepS3 lift: over A = Z[sqrt2]_(3) (3 is inert in Q(sqrt2), residue field F_9):
      t = (1,-1,1), w = (2,2,4), V000000 = V000111 = V011110 = 1/2, V122222 = -1/4,
      V122221 = V022222 = V022221 = V022220 = 1/4, V011222 = V000222 = sqrt2/4, V222222 = 0.
    (found as a minimal prime of the RepS3-ansatz T+U ideal at w = (2,2,4) over Q; see lift.sing)
    Its reduction mod 3 is the point RepS3_3 of round27_nullsector_groupeval (w2 = 1, sgn and gauge
    as chosen by the square root).
  * Z/2 lifts: over A = Z_(2) (rational points), reducing mod 2 to the round-26 F_2 primes; see
    z2_lifts() below.

usage: python3 -B experiments/round27_nullsector_lift.py
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import Point, SP, statesum, test_set, _check_canon  # noqa: E402


class QE:
    """a + b sqrt(d) with a, b rational."""
    __slots__ = ("a", "b", "d")

    def __init__(self, a, b=0, d=2):
        self.a, self.b, self.d = Fraction(a), Fraction(b), d

    def __eq__(self, o):
        if isinstance(o, QE):
            return self.a == o.a and self.b == o.b
        return self.b == 0 and self.a == o

    def __ne__(self, o):
        return not self.__eq__(o)

    def __bool__(self):
        return self.a != 0 or self.b != 0

    def __hash__(self):
        return hash((self.a, self.b))

    def __repr__(self):
        if self.b == 0:
            return str(self.a)
        return f"({self.a}{'+' if self.b >= 0 else '-'}{abs(self.b)}*sqrt{self.d})"


class QSqrt:
    """the field Q(sqrt d), with the interface of round27_nullsector_core.GF used by the checks."""

    def __init__(self, d=2):
        self.d, self.p, self.deg = d, 0, 2

    def __call__(self, n):
        return QE(n, 0, self.d)

    def _c(self, x):
        return x if isinstance(x, QE) else QE(x, 0, self.d)

    def add(self, x, y):
        x, y = self._c(x), self._c(y)
        return QE(x.a + y.a, x.b + y.b, self.d)

    def sub(self, x, y):
        x, y = self._c(x), self._c(y)
        return QE(x.a - y.a, x.b - y.b, self.d)

    def mul(self, x, y):
        x, y = self._c(x), self._c(y)
        return QE(x.a * y.a + self.d * x.b * y.b, x.a * y.b + x.b * y.a, self.d)

    def inv(self, x):
        x = self._c(x)
        n = x.a * x.a - self.d * x.b * x.b
        assert n != 0
        return QE(x.a / n, -x.b / n, self.d)

    def pow(self, x, e):
        r = QE(1, 0, self.d)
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


def reps3_lift(sgn=1):
    F = QSqrt(2)
    h, q = F(Fraction(1, 2)), F(Fraction(1, 4))
    r = QE(0, Fraction(sgn, 4), 2)          # sqrt2 / 4
    Vv = {(0, 0, 0, 0, 0, 0): h, (0, 0, 0, 1, 1, 1): h, (0, 1, 1, 1, 1, 0): h,
          (1, 2, 2, 2, 2, 2): F(Fraction(-1, 4)), (1, 2, 2, 2, 2, 1): q, (0, 2, 2, 2, 2, 2): q,
          (0, 2, 2, 2, 2, 1): q, (0, 2, 2, 2, 2, 0): q, (0, 1, 1, 2, 2, 2): r, (0, 0, 0, 2, 2, 2): r}
    _check_canon(Vv)
    return Point(F, 3, Vv, [F(2), F(2), F(4)], [F(1), F(-1), F(1)], name="RepS3_lift")


def reduce_mod(x, p, Fp, root):
    """reduce a + b sqrt(d) (p-integral) to Fp, sqrt(d) |-> root."""
    def r(fr):
        assert fr.denominator % p != 0, "not p-integral"
        return Fp.mul(Fp(fr.numerator % p), Fp.inv(Fp(fr.denominator % p)))
    x = x if isinstance(x, QE) else QE(x)
    return Fp.add(r(x.a), Fp.mul(r(x.b), root))


def main():
    from round27_nullsector_verify import check_automatic, check_templates, check_king
    from round27_nullsector_groupeval import reps3_point, hom_count_S3
    from round27_nullsector_core import GF
    ok = True
    for sgn in (1, -1):
        pt = reps3_lift(sgn)
        F = pt.F
        print(f"== {pt.name} (sgn {sgn}) over Q(sqrt2): w = {pt.w}, t = {pt.t}")
        sup = pt.supported_triads()
        Bs = {"".join(map(str, t)): pt.bubble(t) for t in sup}
        print("   supported triads and bubble weights B:", Bs)
        cnt, bad, _ = check_automatic(pt)
        print(f"   automatic equations {cnt}: violated {bad or 'none'}")
        cnt2, bad2 = check_templates(pt)
        print(f"   templates {cnt2}: violated {bad2 or 'none'}")
        cnt3, bad3 = check_king(pt)
        print(f"   King {cnt3}: violated {bad3 or 'none'}")
        allB = all(b != 0 for b in Bs.values())
        print("   B != 0 on every supported triad (hypothesis of Theorem 1(3) over K = Q(sqrt2)):", allB)
        # reduction mod 3 versus the F_9 point
        F9 = GF(3, 2)
        tgt = reps3_point(w2=1, sgn=1, gauge=1)
        same = False
        for root in (F9.s(), F9.neg_t[F9.s()]):     # sqrt2 |-> one of the two square roots of -1 in F_9
            red = {k: reduce_mod(v, 3, F9, root) for k, v in pt.Vc.items()}
            if all(red[k] == tgt.Vc[k] for k in red) and \
                    [reduce_mod(x, 3, F9, root) for x in pt.w] == tgt.w and \
                    [reduce_mod(x, 3, F9, root) for x in pt.t] == tgt.t:
                same = True
                print(f"   reduction mod 3 (sqrt2 |-> {F9.fmt(root)}) equals RepS3_3 (w2 = 1): True")
        if not same:
            print("   reduction mod 3 does not match RepS3_3")
        ok &= (not bad and not bad2 and not bad3 and allB and same)
    # Z/2 lifts: the round-26 F_2 points are literally reductions of integer points (same 0/1 values,
    # t = (1,1), w = (1,1)); found as minimal primes of the two-label T+U ideal at w = (1,1) over Q
    from round27_nullsector_groupeval import z2_point, Z2_PRIMES
    F2 = GF(2)
    for k in range(1, 6):
        F = QSqrt(2)
        Vv = {tuple(int(c) for c in nm): F(1) for nm in Z2_PRIMES[k]}
        pt = Point(F, 2, Vv, [F(1), F(1)], [F(1), F(1)], name=f"Z2_{k}_lift")
        sup = pt.supported_triads()
        Bs = {"".join(map(str, t)): pt.bubble(t) for t in sup}
        cnt, bad, _ = check_automatic(pt)
        cnt2, bad2 = check_templates(pt)
        cnt3, bad3 = check_king(pt)
        allB = all(b != 0 for b in Bs.values())
        tgt = z2_point(k)
        same = all(reduce_mod(v, 2, F2, 0) == tgt.Vc[kk] for kk, v in pt.Vc.items())
        print(f"== {pt.name} over Q: B = {Bs}; violated: automatic {bad or 'none'}, templates {bad2 or 'none'}, "
              f"King {bad3 or 'none'}; B != 0 on support: {allB}; reduction mod 2 = Z2_{k}: {same}")
        ok &= (not bad and not bad2 and not bad3 and allB and same)
    # state sums of the lift versus |Hom(pi1,S3)|: the ratio Z_lift(P) / (|Hom(pi1,S3)| 6^(chi-1)) must be
    # c^(-chi) for one constant c (the (V,w) -> (lambda V, w/lambda) normalisation), i.e. depend on chi only
    pt = reps3_lift(1)
    ratios = {}
    n = 0
    for name, d, meta in test_set(fqw_max=2, with_enum=True):
        try:
            P = SP(d, name)
        except Exception:
            continue
        if P.nv == 0 or len(P.disks) > 7:
            continue
        z = statesum(P, pt)
        ng, rels = P.presentation()
        h = hom_count_S3(ng, rels)
        r = pt.F.mul(z, pt.F.inv(pt.F(Fraction(h) * Fraction(6) ** (P.chi - 1))))
        ratios.setdefault(P.chi, set()).add(repr(r))
        n += 1
    print(f"   Z_lift(P) / (|Hom(pi1,S3)| 6^(chi-1)) on {n} polyhedra, by chi: {ratios}")
    ok &= all(len(v) == 1 for v in ratios.values())
    print("ALL LIFT CHECKS PASSED" if ok else "SOME LIFT CHECK FAILED")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
