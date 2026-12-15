#!/usr/bin/env python3
"""Round 44 `stable` (research/round-44-stable.md): the orientation double cover M~(P) of the orbifold O(P) of a special
polyhedron P as an ideal triangulation, and its geometry (Regina + SnapPy).

Duality: a special polyhedron P is dual to a pseudo-triangulation T(P): vertex v of P <-> tetrahedron v, end a at v
<-> face a of tetrahedron v (opposite vertex a), the corner {a, b} at v <-> the tetrahedron edge {0,1,2,3} - {a, b},
a 2-cell of P <-> an edge of T(P).  The edge of P joining end a of v to end b' of w (write_poly data
"partner p0 p1 p2 p3", p_a = -1) glues face a of tetrahedron v to face b' of tetrahedron w by the vertex map p
(p_a := b').  A twisted cell is an edge of T(P) identified with itself in reverse (its midpoint is the cone point of
O(P)); the orientable double cover of T(P) is a valid ideal triangulation of M~(P) with 2V tetrahedra
(round-42-stable Theorem 2.1: one ideal vertex, whose link is the closed orientable surface of genus tw - 1).

  python3 round44_stable_orbcover.py GLUEFILE [--pylib DIR] [--maxn N] [--sig] [--brief]
    GLUEFILE: output of `band44 glue LT`.  Prints per class: V, tw, orientability of T(P), validity and vertex link of
    the double cover, then (SnapPy, for tw = 2: one torus cusp) solution type, volume, H_1, and with --sig the
    isometry signature (a complete isometry invariant of a cusped hyperbolic manifold) and the homological-longitude
    filling (the homology sphere Sigma of round-42-stable Theorem 2.2) with |H_1| and its fundamental group (needs Sage
    in SnapPy 3.3; reported as an error otherwise).  --brief: one short line per class (name, V, tw, solution type,
    volume, H_1) for classes whose cover is valid with one orientable vertex link.
"""
import sys


def read_glue(fn):
    out = []
    with open(fn) as f:
        lines = [l.split() for l in f if l.strip()]
    i = 0
    while i < len(lines):
        name, V = lines[i][0], int(lines[i][1])
        rows = [list(map(int, r)) for r in lines[i + 1:i + 1 + 4 * V]]
        out.append((name, V, rows))
        i += 1 + 4 * V
    return out


def build(regina, V, rows):
    T = regina.Triangulation3()
    tets = [T.newTetrahedron() for _ in range(V)]
    for h in range(4 * V):
        p = rows[h]
        h2 = p[0]
        if h2 < h:
            continue
        v, a = divmod(h, 4)
        w, b = divmod(h2, 4)
        img = [p[1 + i] for i in range(4)]
        img[a] = b
        if sorted(img) != [0, 1, 2, 3]:
            raise ValueError("bad gluing permutation %s at end %d" % (img, h))
        tets[v].join(a, tets[w], regina.Perm4(*img))
    return T


def main():
    args = sys.argv[1:]
    pylib = None
    maxn = None
    sig = "--sig" in args
    brief = "--brief" in args
    files = []
    i = 0
    while i < len(args):
        if args[i] == "--pylib":
            pylib = args[i + 1]
            i += 2
        elif args[i] == "--maxn":
            maxn = int(args[i + 1])
            i += 2
        elif args[i] in ("--sig", "--brief"):
            i += 1
        else:
            files.append(args[i])
            i += 1
    if pylib:
        sys.path.insert(0, pylib)
    import regina
    import snappy
    for fn in files:
        for k, (name, V, rows) in enumerate(read_glue(fn)):
            if maxn is not None and k >= maxn:
                break
            T = build(regina, V, rows)
            tw = int(name.split("_tw")[1]) if "_tw" in name else -1
            ori = T.isOrientable()
            badE = sum(1 for e in T.edges() if not e.isValid())
            D = regina.Triangulation3(T)
            if not ori:
                D.makeDoubleCover()
            links = []
            for vx in D.vertices():
                L = vx.buildLink()
                links.append("%s(chi=%d)" % ("or" if L.isOrientable() else "nor", L.eulerCharTri()))
            line = "%s V=%d tw=%d T(P): orientable=%s invalid_edges=%d | cover: tets=%d valid=%s vertices=%d links=%s" % (
                name, V, tw, ori, badE, D.size(), D.isValid(), D.countVertices(), ",".join(links))
            if D.isValid() and D.countVertices() == 1 and D.isOrientable():
                try:
                    M = snappy.Manifold(D.isoSig())
                    st = M.solution_type()
                    if brief:
                        print("%s V=%d tw=%d sol=%s vol=%.10f H1=%s" % (name, V, tw, st.replace(" ", "_"), float(M.volume()),
                                                                       str(M.homology()).replace(" ", "")), flush=True)
                        continue
                    line += " | snappy: %s vol=%.10f H1=%s" % (st, float(M.volume()), M.homology())
                    if sig and M.num_cusps() == 1:
                        try:
                            line += " isosig=%s" % M.isometry_signature()
                        except Exception as ex:  # noqa: BLE001
                            line += " isosig=ERR(%s)" % type(ex).__name__
                        # homological longitude: the peripheral curve that dies in H_1(M~; Q)
                        try:
                            cs = M.cusp_neighborhood if False else None  # noqa: F841
                            M.set_peripheral_curves("shortest")
                            hl = M.homological_longitude()
                            N = M.copy()
                            N.dehn_fill(tuple(hl))
                            G = N.fundamental_group()
                            line += " hlong=%s fillH1=%s fillpi1_gens=%d rels=%d" % (tuple(hl), N.homology(), G.num_generators(),
                                                                                   len(G.relators()))
                        except Exception as ex:  # noqa: BLE001
                            line += " fill=ERR(%s)" % type(ex).__name__
                except Exception as ex:  # noqa: BLE001
                    line += " | snappy ERR %s" % ex
            print(line, flush=True)


if __name__ == "__main__":
    main()
