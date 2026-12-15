#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 1.4): a falsification test of Theorem A on ideal
triangulations built by Regina, independently of the programme's T(P) construction.

Theorem A: if an ideal triangulation of int M (all vertices ideal, every vertex link of genus >= 1) carries angles
theta in [0, pi] with every edge sum 2 pi and every truncation-triangle sum <= pi, then dM is incompressible.
So no ideal triangulation of a handlebody (genus >= 1) may carry such angles.

For every test triangulation the program checks that it is ideal with no finite vertices and no boundary triangles,
then decides existence by the exact LP of round44_stable_angles.lp_min (maximise the common slack s:
theta >= s, theta + s <= pi, triangle sum + s <= pi, edge sums = 2 pi), re-checking the returned point or the Farkas
certificate exactly.  Each base triangulation is also randomised by random 2-3 / 3-2 / 4-4 Pachner moves (which keep
the vertices ideal and the manifold fixed) to give many different triangulations of the same manifold.

  PYTHONPATH=PYLIB python3 -B round45_stable_regcheck.py [--walks N] [--steps K] [--seed S]
"""
import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round44_stable_angles as ang  # noqa: E402
import regina  # noqa: E402

EV = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]   # Regina's edge numbering of a tetrahedron


def check_edge_numbering():
    for e, (a, b) in enumerate(EV):
        assert (regina.Edge3.edgeVertex[e][0], regina.Edge3.edgeVertex[e][1]) == (a, b)


def lp_for(tri):
    n6 = 6 * tri.size()
    n = n6 + 1
    S = n6
    A, b = [], []

    def row(d, rhs):
        r = [0] * n
        for j, c in d.items():
            r[j] += c
        A.append(r)
        b.append(rhs)
    for j in range(n6):
        row({j: -1, S: 1}, 0)
        row({j: 1, S: 1}, 1)
    for i in range(tri.size()):
        for v in range(4):
            d = {6 * i + e: 1 for e, p in enumerate(EV) if v in p}
            d[S] = 1
            row(d, 1)
    row({S: 1}, 1)
    Aeq, beq = [], []
    for E in tri.edges():
        r = [0] * n
        for emb in E.embeddings():
            r[6 * emb.simplex().index() + emb.face()] += 1
        Aeq.append(r)
        beq.append(2)
    c = [0] * n
    c[S] = -1
    st, val, x = ang.lp_min(c, A, b, Aeq, beq)
    if st == "INFEASIBLE":
        y, z = x[:len(A)], x[len(A):]
        assert all(v >= 0 for v in y)
        for j in range(n):
            assert (sum(y[i] * A[i][j] for i in range(len(A)) if A[i][j])
                    + sum(z[i] * Aeq[i][j] for i in range(len(Aeq)) if Aeq[i][j])) >= 0
        assert sum(yi * bi for yi, bi in zip(y, b)) + sum(zi * bi for zi, bi in zip(z, beq)) < 0
        return "NONE"
    assert st == "OPT"
    for r, rhs in zip(A, b):
        assert sum(a * xi for a, xi in zip(r, x) if a) <= rhs
    for r, rhs in zip(Aeq, beq):
        assert sum(a * xi for a, xi in zip(r, x) if a) == rhs
    return "STRICT" if -val > 0 else "NONSTRICT"


def ideal_ok(tri):
    if tri.hasBoundaryTriangles():
        return False
    for v in tri.vertices():
        if not v.isIdeal():
            return False
    return True


def randomise(tri, steps, rng):
    t = regina.Triangulation3(tri)
    for _ in range(steps):
        moves = []
        for e in t.edges():
            if t.hasPachner(e):                      # 3-2
                moves.append(('e', e.index()))
        for f in t.triangles():
            if t.hasPachner(f):                      # 2-3
                moves.append(('f', f.index()))
        if not moves:
            break
        # bias towards 2-3 moves so that the triangulations do not collapse back
        kind, idx = rng.choice(moves)
        if kind == 'e' and rng.random() < 0.6:
            fs = [m for m in moves if m[0] == 'f']
            if fs:
                kind, idx = rng.choice(fs)
        if kind == 'e':
            t.pachner(t.edge(idx))
        else:
            t.pachner(t.triangle(idx))
    return t


def main():
    check_edge_numbering()
    walks = int(sys.argv[sys.argv.index('--walks') + 1]) if '--walks' in sys.argv else 20
    steps = int(sys.argv[sys.argv.index('--steps') + 1]) if '--steps' in sys.argv else 6
    seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 45
    rng = random.Random(seed)
    bases = []
    t = regina.Example3.idealGenusTwoHandlebody()
    bases.append(('ideal genus-2 handlebody (Regina idealGenusTwoHandlebody)', 'handlebody', t))
    for g in (1, 2, 3):
        h = regina.Example3.handlebody(g)
        h.finiteToIdeal()
        h.minimiseVertices() if hasattr(h, 'minimiseVertices') else None
        h.intelligentSimplify()
        bases.append(('genus-%d handlebody (handlebody(g), finiteToIdeal, simplified)' % g, 'handlebody', h))
    st = regina.Example3.ballBundle()
    st.finiteToIdeal()
    st.intelligentSimplify()
    bases.append(('solid torus (ballBundle, finiteToIdeal, simplified)', 'handlebody', st))
    bases.append(('figure-eight knot complement', 'hyperbolic', regina.Example3.figureEight()))
    bases.append(('Whitehead link complement', 'hyperbolic', regina.Example3.whiteheadLink()))
    bases.append(('cusped genus-2 torus (Regina cuspedGenusTwoTorus)', 'other', regina.Example3.cuspedGenusTwoTorus()))
    tally = {}
    for name, kind, base in bases:
        h1 = base.homology()
        print("== %s: %d tetrahedra, ideal-only=%s, H1=%s, orientable=%s" % (
            name, base.size(), ideal_ok(base), h1, base.isOrientable()), flush=True)
        if not ideal_ok(base):
            print("   skipped (finite vertices or boundary triangles)")
            continue
        res = {}
        verdict = lp_for(base)
        res[verdict] = res.get(verdict, 0) + 1
        for w in range(walks):
            t = randomise(base, steps, rng)
            assert ideal_ok(t)
            assert str(t.homology()) == str(h1)
            v = lp_for(t)
            res[v] = res.get(v, 0) + 1
        print("   base: %s; base + %d random Pachner walks of %d steps: %s" % (verdict, walks, steps, res), flush=True)
        for v, c in res.items():
            tally[(kind, v)] = tally.get((kind, v), 0) + c
    print("TALLY", tally)
    bad = sum(c for (kind, v), c in tally.items() if kind == 'handlebody' and v != 'NONE')
    print("handlebody triangulations with a structure (Theorem A predicts 0):", bad)


if __name__ == "__main__":
    main()
