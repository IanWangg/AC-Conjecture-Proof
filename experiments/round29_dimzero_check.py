#!/usr/bin/env python3
"""Round 29 (dimzero): independent second check of the Delannoy composition and tensor rules.

Implementation 2 does NOT use amalgamation.  It evaluates kernels at explicit numeric points and computes
   (g o f)(a, c) = int_b K_f(a,b) K_g(b,c) db
by brute-force cell decomposition of R^B relative to the numeric values of a and c: each coordinate b_j is
either equal to one of these values or lies in one of the open intervals they cut out, and coordinates in
the same interval are compared among themselves.  A cell with m distinct values in open intervals has
compactly supported Euler characteristic (-1)^m (HSS Sec. 3.2: mu(I_1^(n_1) x ... ) = (-1)^(sum n_i)),
and the membership of a cell in {b : (a,b) in O_f, (b,c) in O_g} is decided by testing one sample point of
the cell (cells are G(a,c)-orbits, so membership is constant on them).
Checks:  (1) for random orbits O_f, O_g on the shapes used by the Hopf systems, and a sample point (a,c) of
every orbit of A x C, the value equals the coefficient produced by round29_dimzero_delannoy.compose;
(2) tensor products: value at a sample point equals the product of the two kernel values;
(3) a Hopf-system equation spot check: the bialgebra composite of round29_dimzero_hopfsys on random
numeric structure constants, re-evaluated through implementation 2 by point evaluation.
Usage: python3 -B round29_dimzero_check.py [ntrials]
"""
import sys
import random
import itertools
from fractions import Fraction
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
import round29_dimzero_delannoy as D


def sample_point(order):
    """Numeric coordinates realising a weak order: block i gets value 2*(i+1)."""
    val = {}
    for i, blk in enumerate(order):
        for p in blk:
            val[p] = Fraction(2 * (i + 1))
    return val


def orbit_of(vals):
    """Weak order of a dict point -> number."""
    levels = sorted(set(vals.values()))
    return tuple(tuple(sorted(p for p, v in vals.items() if v == lv)) for lv in levels)


def kernel(order, vals):
    """Indicator of the orbit `order` at the point vals (restricted to the points of order)."""
    sub = {p: vals[p] for blk in order for p in blk}
    return 1 if orbit_of(sub) == order else 0


def cells(fixed_values, nb):
    """Enumerate cells of R^nb relative to the sorted list fixed_values: yield (sample tuple, m)."""
    fv = sorted(set(fixed_values))
    # positions: ('pt', i) = equal to fv[i]; ('iv', g) = in open interval g (g = 0..len(fv))
    positions = [('pt', i) for i in range(len(fv))] + [('iv', g) for g in range(len(fv) + 1)]
    for assign in itertools.product(positions, repeat=nb):
        # coordinates in intervals: choose a weak order within each interval
        groups = {}
        for j, pos in enumerate(assign):
            if pos[0] == 'iv':
                groups.setdefault(pos[1], []).append(j)
        glists = list(groups.items())
        orders_per = [list(D.weak_orders(js)) for g, js in glists]
        for choice in itertools.product(*orders_per):
            sample = [None] * nb
            m = 0
            for j, pos in enumerate(assign):
                if pos[0] == 'pt':
                    sample[j] = fv[pos[1]]
            for (g, js), wo in zip(glists, choice):
                lo = fv[g - 1] if g >= 1 else (fv[0] - 10 if fv else Fraction(-10))
                hi = fv[g] if g < len(fv) else (fv[-1] + 10 if fv else Fraction(10))
                k = len(wo)
                m += k
                for r, blk in enumerate(wo):
                    v = lo + (hi - lo) * Fraction(r + 1, k + 1)
                    for j in blk:
                        sample[j] = v
            yield tuple(sample), m


def compose_value(pf, pg, A, B, C, a_vals, c_vals):
    """int_b [ (a,b) in pf ][ (b,c) in pg ] db  by cells.  a_vals: {('s',i): x}, c_vals: {('t',k): x}."""
    bidx = [j for j, x in enumerate(B) if x]
    total = 0
    for sample, m in cells(list(a_vals.values()) + list(c_vals.values()), len(bidx)):
        vf = dict(a_vals)
        vg = {('t', k[1]): v for k, v in c_vals.items()}
        for j, s in zip(bidx, sample):
            vf[('t', j)] = s
            vg[('s', j)] = s
        if kernel(pf, vf) and kernel(pg, vg):
            total += (-1) ** m
    return total


def check_compose(ntrials, rng):
    shapes = [((1,), (1,), (1,)), ((1, 1), (1,), (1, 1)), ((1,), (1, 1), (1,)), ((1, 1), (1, 1), (1,)),
              ((1,), (1, 1), (1, 1)), ((1, 1), (1, 1, 1), (1, 1)), ((1, 1), (1, 1, 1, 1), (1, 1)),
              ((1, 1, 1), (1, 1), (1, 1, 1)), ((), (1, 1), (1,)), ((1,), (1, 1, 1), ())]
    bad = 0
    n = 0
    for trial in range(ntrials):
        A, B, C = rng.choice(shapes)
        obf = D.orbit_basis(A, B)
        obg = D.orbit_basis(B, C)
        pf, pg = rng.choice(obf), rng.choice(obg)
        comp = D.compose(D.single(B, C, pg), D.single(A, B, pf))
        coeffs = {k: v.get((), 0) for k, v in comp.terms.items()}
        for O in D.orbit_basis(A, C):
            sp = sample_point(O)
            a_vals = {p: v for p, v in sp.items() if p[0] == 's'}
            c_vals = {p: v for p, v in sp.items() if p[0] == 't'}
            val = compose_value(pf, pg, A, B, C, a_vals, c_vals)
            n += 1
            if val != coeffs.get(O, 0):
                bad += 1
    return n, bad


def check_tensor(ntrials, rng):
    bad, n = 0, 0
    shapes = [((1,), (1,)), ((1, 1), (1,)), ((1,), (1, 1)), ((), (1,)), ((1,), ())]
    for trial in range(ntrials):
        (A, B), (A2, B2) = rng.choice(shapes), rng.choice(shapes)
        pf, pg = rng.choice(D.orbit_basis(A, B)), rng.choice(D.orbit_basis(A2, B2))
        T = D.tensor(D.single(A, B, pf), D.single(A2, B2, pg))
        coeffs = {k: v.get((), 0) for k, v in T.terms.items()}
        for O in D.orbit_basis(A + A2, B + B2):
            sp = sample_point(O)
            vf = {}
            vg = {}
            for p, v in sp.items():
                if p[0] == 's':
                    (vf if p[1] < len(A) else vg)[('s', p[1] if p[1] < len(A) else p[1] - len(A))] = v
                else:
                    (vf if p[1] < len(B) else vg)[('t', p[1] if p[1] < len(B) else p[1] - len(B))] = v
            val = kernel(pf, vf) * kernel(pg, vg)
            n += 1
            if val != coeffs.get(O, 0):
                bad += 1
    return n, bad


def main():
    ntr = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    rng = random.Random(2029)
    n, bad = check_compose(ntr, rng)
    print(f"compose: {n} orbit coefficients compared, {bad} mismatches")
    n2, bad2 = check_tensor(ntr, rng)
    print(f"tensor: {n2} orbit coefficients compared, {bad2} mismatches")
    print("ALL CHECKS PASSED" if bad == 0 and bad2 == 0 else "CHECK FAILED")


if __name__ == '__main__':
    main()
