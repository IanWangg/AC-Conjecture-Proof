#!/usr/bin/env python3
"""Round 44 `stable` (research/round-44-stable.md, section 3.3): hyperideal angle structures with cone angle pi on the
dual triangulation T(P) of a special polyhedron P.

T(P) has one tetrahedron per vertex v of P; the corner {a, b} of v is the tetrahedron edge {0,1,2,3} - {a, b}, so the
edges of T(P) are the cells of P (round-44-stable Lemma 2.2).  A *pi-angle structure* assigns to every corner (v, {a, b})
an angle x in (0, pi) such that
  * for every tetrahedron v and vertex t of it (= end t of v), the three angles at the tetrahedron edges through t, i.e.
    at the three corners {a, b} with t not in {a, b}, sum to less than pi (hyperideal / truncated vertex), and
  * around every edge of T(P) the angles sum to pi if the cell is twisted (the edge is folded at a cone point of order 2)
    and to 2 pi if it is untwisted.
Its lift to the double cover T~(P) is an ordinary hyperideal angle structure (edge sums 2 pi, truncation triangles
< pi) on an ideal triangulation of int M~(P).  The program maximises the common slack s (angles >= s, pi - angle >= s,
pi - triangle sum >= s) by exact rational linear programming (a two-phase simplex in
Fractions, Bland's rule; every returned point is re-checked against all constraints) and prints, per class: STRICT (s > 0, a strict
structure exists), NONSTRICT (feasible only with s = 0) or NONE (the equations have no solution with angles in [0, pi]
and triangle sums <= pi).  Angles are in units of pi.  A NONE verdict comes with a Farkas certificate read off the
final phase-1 tableau (y >= 0 on the inequality rows, z on the equations, y A + z Aeq >= 0 and y b + z beq < 0), which
is re-checked exactly and independently of the simplex code; such lines end in "farkas=ok".

  python3 -B round44_stable_angles.py GLUE [--maxn N] [--cells]
GLUE is the output of `band44 glue LT` (one block per class: "classI_twT V", then 4V lines "partner p0 p1 p2 p3").
"""
import sys
from fractions import Fraction


def lp_min(c, A, b, Aeq, beq):
    """exact two-phase simplex with Bland's rule: minimise c.x subject to A x <= b (b >= 0), Aeq x = beq (beq >= 0),
    x >= 0.  Returns ("OPT", value, x), ("INFEASIBLE", None, yz) with a
    Farkas certificate yz (checked in solve) or ("UNBOUNDED", None, None).
    (Written here because sympy 1.14's linprog returned infeasible points on these systems.)"""
    n, m1, m2 = len(c), len(A), len(Aeq)
    N = n + m1 + m2                       # columns: x, slacks, artificials
    T = []
    for i in range(m1):
        r = [Fraction(v) for v in A[i]] + [Fraction(0)] * (m1 + m2) + [Fraction(b[i])]
        r[n + i] = Fraction(1)
        T.append(r)
    for i in range(m2):
        r = [Fraction(v) for v in Aeq[i]] + [Fraction(0)] * (m1 + m2) + [Fraction(beq[i])]
        r[n + m1 + i] = Fraction(1)
        T.append(r)
    basis = list(range(n, n + m1 + m2))

    def pivot(r, col):
        pr = T[r]
        pv = pr[col]
        if pv != 1:
            T[r] = pr = [v / pv for v in pr]
        for i in range(len(T)):
            if i != r and T[i][col] != 0:
                f = T[i][col]
                Ti = T[i]
                T[i] = [a - f * bb for a, bb in zip(Ti, pr)]
        basis[r] = col

    def run(obj, allowed):
        # obj: cost vector over all N columns; minimise.  Reduced costs computed from the basis each iteration.
        while True:
            cb = [obj[j] for j in basis]
            enter = -1
            for j in range(N):
                if not allowed[j] or j in basis:
                    continue
                rc = obj[j] - sum(cb[i] * T[i][j] for i in range(len(T)) if T[i][j] != 0)
                if rc < 0:
                    enter = j
                    break
            if enter < 0:
                return "OPT"
            best, br = None, -1
            for i in range(len(T)):
                a = T[i][enter]
                if a > 0:
                    q = T[i][-1] / a
                    if best is None or q < best or (q == best and basis[i] < basis[br]):
                        best, br = q, i
            if br < 0:
                return "UNBOUNDED"
            pivot(br, enter)

    allowed = [True] * N
    obj1 = [Fraction(0)] * (n + m1) + [Fraction(1)] * m2
    run(obj1, allowed)
    if sum(T[i][-1] for i in range(len(T)) if basis[i] >= n + m1) != 0:
        # phase-1 duals pi = c_B B^{-1}; B^{-1} is the block of slack and artificial columns of the tableau
        pi = [sum(obj1[basis[i]] * T[i][n + k] for i in range(len(T)) if obj1[basis[i]] != 0)
              for k in range(m1 + m2)]
        return "INFEASIBLE", None, [-p for p in pi]
    # drive remaining artificials (at value 0) out of the basis where possible, then forbid artificials
    for i in range(len(T)):
        if basis[i] >= n + m1:
            for j in range(n + m1):
                if T[i][j] != 0 and j not in basis:
                    pivot(i, j)
                    break
    for j in range(n + m1, N):
        allowed[j] = False
    obj2 = [Fraction(v) for v in c] + [Fraction(0)] * (m1 + m2)
    st = run(obj2, allowed)
    if st != "OPT":
        return st, None, None
    x = [Fraction(0)] * n
    for i, j in enumerate(basis):
        if j < n:
            x[j] = T[i][-1]
    return "OPT", sum(Fraction(ci) * xi for ci, xi in zip(c, x)), x

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
PIDX = {p: i for i, p in enumerate(PAIRS)}


def read_glue(fn):
    lines = [l.split() for l in open(fn) if l.strip()]
    i = 0
    while i < len(lines):
        name, V = lines[i][0], int(lines[i][1])
        partner, perm = [], []
        for k in range(4 * V):
            f = [int(x) for x in lines[i + 1 + k]]
            partner.append(f[0])
            perm.append(f[1:5])
        yield name, V, partner, perm
        i += 1 + 4 * V


def cells(V, partner, perm):
    """the cells of P as lists of corners (v, pair index), and twistedness (as round44_stable_band.cpp cell_corners)"""
    used = set()
    out = []
    for v in range(V):
        for a in range(4):
            for b in range(4):
                if a == b or (v, a, b) in used or (v, b, a) in used:
                    continue
                corners = []
                cv, ci, co = v, a, b
                lab = min(s for s in range(4) if s not in (a, b))
                lab0 = lab
                while True:
                    used.add((cv, ci, co))
                    corners.append((cv, PIDX[tuple(sorted((ci, co)))]))
                    h = 4 * cv + co
                    lab = perm[h][lab]
                    h2 = partner[h]
                    nv, ns, no = h2 >> 2, h2 & 3, perm[h][ci]
                    if (nv, ns, no) == (v, a, b):
                        break
                    cv, ci, co = nv, ns, no
                out.append((corners, lab != lab0))
    return out


def solve(V, cl):
    n = 6 * V + 1          # angles x[6v + p], slack s last
    S = n - 1
    A, b = [], []

    def row(d, rhs):
        r = [0] * n
        for j, c in d.items():
            r[j] += c
        A.append(r)
        b.append(rhs)
    for j in range(6 * V):
        row({j: -1, S: 1}, 0)          # x >= s
        row({j: 1, S: 1}, 1)           # x + s <= 1
    for v in range(V):
        for t in range(4):
            d = {6 * v + PIDX[p]: 1 for p in PAIRS if t not in p}
            d[S] = 1
            row(d, 1)                  # triangle sum + s <= 1
    row({S: 1}, 1)
    Aeq, beq = [], []
    for corners, tw in cl:
        r = [0] * n
        for (v, p) in corners:
            r[6 * v + p] += 1
        Aeq.append(r)
        beq.append(1 if tw else 2)
    c = [0] * n
    c[S] = -1
    st, val, x = lp_min(c, A, b, Aeq, beq)
    if st == "INFEASIBLE":
        # exact check of the Farkas certificate: for x >= 0 with A x <= b, Aeq x = beq we would get
        # 0 <= (y A + z Aeq) x <= y b + z beq < 0
        y, z = x[:len(A)], x[len(A):]
        assert len(z) == len(Aeq) and all(v >= 0 for v in y)
        for j in range(n):
            assert (sum(y[i] * A[i][j] for i in range(len(A)) if A[i][j])
                    + sum(z[i] * Aeq[i][j] for i in range(len(Aeq)) if Aeq[i][j])) >= 0
        assert sum(yi * bi for yi, bi in zip(y, b)) + sum(zi * bi for zi, bi in zip(z, beq)) < 0
        return "NONE", "farkas"
    if st != "OPT":
        return st, None
    # independent check of the returned point (exact arithmetic)
    for r, rhs in zip(A, b):
        assert sum(a * xi for a, xi in zip(r, x) if a) <= rhs
    for r, rhs in zip(Aeq, beq):
        assert sum(a * xi for a, xi in zip(r, x) if a) == rhs
    assert all(xi >= 0 for xi in x)
    s = -val
    return ("STRICT" if s > 0 else "NONSTRICT"), (s, x)


def main():
    fn = sys.argv[1]
    maxn = int(sys.argv[sys.argv.index("--maxn") + 1]) if "--maxn" in sys.argv else 10 ** 9
    tally = {}
    for k, (name, V, partner, perm) in enumerate(read_glue(fn)):
        if k >= maxn:
            break
        cl = cells(V, partner, perm)
        tw = sum(1 for _, t in cl if t)
        st, sol = solve(V, cl)
        extra = ""
        if sol == "farkas":
            extra = " farkas=ok"
        elif sol is not None:
            extra = " slack=%s" % sol[0]
        if "--cells" in sys.argv:
            extra += " cells=" + ",".join("%d%s" % (len(c), "t" if t else "u") for c, t in cl)
        print("%s V=%d F=%d tw=%d %s%s" % (name, V, len(cl), tw, st, extra), flush=True)
        key = (V, tw, st)
        tally[key] = tally.get(key, 0) + 1
    for key in sorted(tally):
        print("# (V, tw) = (%d, %d): %s %d" % (key[0], key[1], key[2], tally[key]))


if __name__ == "__main__":
    main()
