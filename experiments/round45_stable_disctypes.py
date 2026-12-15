#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, Lemma 1.2): normal disc types in a truncated tetrahedron and their
least combinatorial area over the polytope of pi-angle assignments.

The boundary of a truncated tetrahedron is the truncated-tetrahedron graph: vertices v[i][j] (i != j; the end at
truncation triangle tri_i of the tetrahedron edge {i, j}), 6 interior edges v[i][j]-v[j][i] (pieces of the tetrahedron's
edges) and 12 truncation edges v[i][j]-v[i][k] (sides of the truncation triangles, which lie on dM).  Its faces are the
4 hexagons (faces of the tetrahedron) and the 4 truncation triangles.

A normal disc d is determined by the set A of graph vertices on one side of its boundary curve; the curve crosses
exactly the edges of the cut delta(A), each once.  This program enumerates ALL nonempty proper subsets A (up to
complement), keeps those whose cut is ONE simple closed curve (the arcs inside the faces close up into a single
cycle), and computes, for each:
    k = number of interior edges crossed, t = number of arcs in truncation triangles,
    a(d) = sum_{crossed interior edges} (pi - theta_e) + pi t - 2 pi        (combinatorial area),
and its minimum over all theta in [0, pi]^6 with every truncation-triangle sum <= pi:
    min a / pi = k - nu*(S) + t - 2,   nu*(S) = max sum_{e in S} theta_e / pi
(S = crossed interior edges; nu* is the fractional matching number of S in K_4 = the tetrahedron's 1-skeleton, whose
fractional matching polytope has the matchings and the half-weighted triangles as vertices).

Claim checked: the ONLY disc types with min a < 0 are the 12 edge-end discs (|A| = 1 or |B| = 1: the small disc around
the point where an interior edge meets dM), with min a = -pi (a = -theta_e).

  python3 -B round45_stable_disctypes.py
"""
import itertools
from fractions import Fraction

V4 = range(4)
VERTS = [(i, j) for i in V4 for j in V4 if i != j]
VI = {v: n for n, v in enumerate(VERTS)}
INTERIOR = [((i, j), (j, i)) for i in V4 for j in V4 if i < j]
TRUNC = [((i, j), (i, k)) for i in V4 for j in V4 for k in V4 if len({i, j, k}) == 3 and j < k]
EDGES = [(VI[a], VI[b], 'I', tuple(sorted(a))) for a, b in INTERIOR] + [(VI[a], VI[b], 'B', a[0]) for a, b in TRUNC]
# faces as cyclic vertex lists
HEX = []
for l in V4:
    i, j, k = [x for x in V4 if x != l]
    HEX.append([(i, j), (j, i), (j, k), (k, j), (k, i), (i, k)])
TRI = [[(i, j) for j in V4 if j != i] for i in V4]
FACES = [[VI[v] for v in f] for f in HEX] + [[VI[v] for v in f] for f in TRI]
assert len(EDGES) == 18 and len(FACES) == 8


def edge_id(a, b):
    for n, (x, y, _, _) in enumerate(EDGES):
        if {x, y} == {a, b}:
            return n
    raise KeyError


def curve_components(A):
    """number of closed curves of the boundary of the A-region (crossing points = cut edges; inside every face the
    crossing points on its sides are joined in pairs along the runs of A-vertices)"""
    cut = [n for n, (x, y, _, _) in enumerate(EDGES) if (x in A) != (y in A)]
    if not cut:
        return 0, cut
    adj = {c: [] for c in cut}
    for f in FACES:
        m = len(f)
        sides = [edge_id(f[q], f[(q + 1) % m]) for q in range(m)]
        crossed = [q for q in range(m) if sides[q] in adj]
        # walking around the face, crossing points alternate between "entering A" and "leaving A"; the arc inside
        # the face joins the crossing that leaves an A-run... pair consecutive crossings around the A-runs
        if not crossed:
            continue
        # start at a crossing whose next vertex (f[q+1]) is in A: the A-run starts after side q and ends at the
        # next crossed side
        for idx, q in enumerate(crossed):
            if f[(q + 1) % m] in A:
                q2 = crossed[(idx + 1) % len(crossed)]
                adj[sides[q]].append(sides[q2])
                adj[sides[q2]].append(sides[q])
    # every crossing point lies on exactly 2 faces -> degree 2
    assert all(len(v) == 2 for v in adj.values()), adj
    seen, comps = set(), 0
    for c in adj:
        if c in seen:
            continue
        comps += 1
        stack = [c]
        while stack:
            x = stack.pop()
            if x in seen:
                continue
            seen.add(x)
            stack.extend(adj[x])
    return comps, cut


K4E = [tuple(sorted(p)) for p in itertools.combinations(V4, 2)]
MATCH = [[]] + [[e] for e in K4E] + [[a, b] for a, b in itertools.combinations(K4E, 2) if not set(a) & set(b)]
TRIS = [list(itertools.combinations(t, 2)) for t in itertools.combinations(V4, 3)]


def nu_star(S):
    best = Fraction(0)
    for M in MATCH:
        best = max(best, Fraction(sum(1 for e in M if e in S)))
    for T in TRIS:
        best = max(best, Fraction(sum(1 for e in T if e in S), 2))
    return best


def main():
    n = len(VERTS)
    types = {}
    negative = []
    total = 0
    for mask in range(1, 2 ** n - 1):
        if mask & 1:          # up to complement: vertex 0 always in B
            continue
        A = {i for i in range(n) if mask >> i & 1}
        comps, cut = curve_components(A)
        if comps != 1:
            continue
        total += 1
        S = [EDGES[c][3] for c in cut if EDGES[c][2] == 'I']
        k = len(S)
        t = sum(1 for f in TRI if 0 < len({VI[v] for v in f} & A) < 3)
        mina = k - nu_star(set(S)) + t - 2
        types[(k, t, mina)] = types.get((k, t, mina), 0) + 1
        if mina < 0:
            negative.append((sorted(VERTS[i] for i in A), k, t, mina))
    print("normal disc types (one simple closed curve, up to complement):", total)
    for key in sorted(types):
        print("  k=%d t=%d  min a/pi=%s : %d types" % (key[0], key[1], key[2], types[key]))
    print("types with min a < 0:", len(negative))
    for A, k, t, m in negative:
        print("  A=%s k=%d t=%d min a/pi=%s" % (A, k, t, m))
    ok = len(negative) == 12 and all(len(A) in (1, 11) and k == 1 and t == 1 and m == -1 for A, k, t, m in negative)
    print("CLAIM (only the 12 edge-end discs are negative, min a = -pi):", "VERIFIED" if ok else "FAILED")


if __name__ == "__main__":
    main()
