#!/usr/bin/env python3
"""Round 25 `statesum`: independent implementation B of the state sum.

The special polyhedron P is converted to its dual face-pairing of tetrahedra
(one tetrahedron per true vertex, one glued face pair per true edge).  The
2-cells of P are recovered as edge classes of the gluing (union-find), the
twisted 2-cells as edge classes glued to themselves with reversed orientation
(union-find with a parity bit), and the state sum is evaluated by summing
over colourings of edge classes, with the vertex weight read from the
complementary edge of each tetrahedron edge (tetrahedron edge {k,l} is dual
to the corner joining ends i,j with {i,j,k,l} = {0,1,2,3}).

Shares with implementation A only the input disk words and the variable
naming (orbit representatives); the corner/stripe machinery of A is not used.
"""
from __future__ import annotations

import itertools
import random
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])


def dep(x):
    return (x, 0) if x > 0 else (-x, 1)


def arr(x):
    return (x, 1) if x > 0 else (-x, 0)


def face_pairing(disks):
    """Return (ntet, gluings, end_index) where gluings is a list of
    ((u,i),(w,i'),perm) with perm a dict on tetrahedron vertex labels."""
    # vertices = classes of ends under corners (recomputed here independently)
    parent = {}

    def find(a):
        while parent.setdefault(a, a) != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    corners = []
    for di, d in enumerate(disks):
        L = len(d)
        for p in range(L):
            a, b = arr(d[p]), dep(d[(p + 1) % L])
            corners.append((a, (di, p), b, (di, (p + 1) % L)))
            parent[find(a)] = find(b)
    ends = sorted({e for c in corners for e in (c[0], c[2])})
    cls = defaultdict(list)
    for e in ends:
        cls[find(e)].append(e)
    verts = sorted(sorted(v) for v in cls.values())
    pos = {}
    for t, v in enumerate(verts):
        assert len(v) == 4
        for k, e in enumerate(v):
            pos[e] = (t, k)
    # for each (end, occurrence): far end index at that vertex
    far = {}
    for (a, oi, b, oo) in corners:
        far[(a, oi)] = pos[b][1]
        far[(b, oo)] = pos[a][1]
    occ = defaultdict(list)
    for di, d in enumerate(disks):
        for p, x in enumerate(d):
            occ[abs(x)].append((di, p))
    gl = []
    for e in sorted(occ):
        (u, i), (w, i2) = pos[(e, 0)], pos[(e, 1)]
        perm = {i: i2}
        for o in occ[e]:
            perm[far[((e, 0), o)]] = far[((e, 1), o)]
        assert sorted(perm) == [0, 1, 2, 3] and sorted(perm.values()) == [0, 1, 2, 3]
        gl.append(((u, i), (w, i2), perm, e))
    return len(verts), gl


def edge_classes(ntet, gl):
    """Union-find with parity on oriented tetrahedron edges (t,k,l), k<l."""
    parent = {}
    par = {}

    def find(x):
        if parent.setdefault(x, x) == x:
            par.setdefault(x, 0)
            return x, 0
        r, p = find(parent[x])
        parent[x] = r
        par[x] = (par[x] + p) % 2
        return r, par[x]
    twisted_roots = set()

    def union(x, y, flip):
        (rx, px), (ry, py) = find(x), find(y)
        if rx == ry:
            if (px + py + flip) % 2:
                twisted_roots.add(rx)
            return
        parent[rx] = ry
        par[rx] = (px + py + flip) % 2
        if rx in twisted_roots:
            twisted_roots.discard(rx)
            twisted_roots.add(ry)
    for t in range(ntet):
        for k, l in itertools.combinations(range(4), 2):
            find((t, k, l))
    for (u, i), (w, i2), perm, e in gl:
        for k, l in itertools.combinations([x for x in range(4) if x != i], 2):
            a, b = perm[k], perm[l]
            flip = 0 if a < b else 1
            union((u, k, l), (w, min(a, b), max(a, b)), flip)
    roots = sorted({find((t, k, l))[0] for t in range(ntet) for k, l in itertools.combinations(range(4), 2)})
    rid = {r: n for n, r in enumerate(roots)}
    label = {}
    for t in range(ntet):
        for k, l in itertools.combinations(range(4), 2):
            label[(t, k, l)] = rid[find((t, k, l))[0]]
    tw = [False] * len(roots)
    for r in twisted_roots:
        tw[rid[find(r)[0]]] = True
    return label, tw


def statesum_poly_B(disks, lab):
    ntet, gl = face_pairing(disks)
    label, tw = edge_classes(ntet, gl)
    ncls = len(tw)
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    comp = {(i, j): tuple(sorted(set(range(4)) - {i, j})) for (i, j) in pairs}
    tet_cls = [[label[(t,) + comp[p]] for p in pairs] for t in range(ntet)]
    tri = []
    for (u, i), (w, i2), perm, e in gl:
        oth = [x for x in range(4) if x != i]
        tri.append([label[(u,) + tuple(sorted(pq))] for pq in itertools.combinations(oth, 2)])
    poly = defaultdict(int)
    for col in itertools.product(range(lab.m), repeat=ncls):
        ex = [0] * lab.nvars
        for c in range(ncls):
            ex[lab.W(col[c])] += 1
            if tw[c]:
                ex[lab.T(col[c])] ^= 1
        for cl in tet_cls:
            ex[lab.V([col[x] for x in cl])] += 1
        if lab.with_E:
            for tr in tri:
                ex[lab.E(*[col[x] for x in tr])] += 1
        poly[tuple(ex)] += 1
    return dict(poly), tw


def main():
    from round25_statesum_core import ABALONE, BING, Y7, Labels, Poly, all_moves, statesum_poly
    from round25_statesum_fqwdata import disks_of, rows
    rng = random.Random(7)
    tests = [("abalone", ABALONE), ("Bing", BING), ("Y7", Y7())]
    for n in (1, 2, 3):
        for r in rows(n):
            tests.append((r["surface"], disks_of(r)))
    # also polyhedra after random T, U, T1, Lt moves
    extra = []
    for name, d in tests[:20]:
        P = Poly(d)
        for _ in range(2):
            mv = rng.choice(all_moves(P))
            P = mv[1]()
        extra.append((name + "+moves", P.disks))
    tests += extra
    bad = 0
    count = 0
    for lab in (Labels(2, with_E=True), Labels(3, with_E=False)):
        for name, d in tests:
            P = Poly(d)
            if len(P.disks) > (8 if lab.m == 2 else 6):
                continue
            pa = statesum_poly(P, lab)
            pb, twb = statesum_poly_B(d, lab)
            count += 1
            if pa != pb or twb.count(True) != P.twisted().count(True):
                bad += 1
                print("MISMATCH", name, lab.m)
    print("implementation A vs B: compared", count, "polynomials, mismatches", bad)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
