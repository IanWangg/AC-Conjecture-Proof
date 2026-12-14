#!/usr/bin/env python3
"""Round 35 `stable`: the orbifold group Gamma(P) and pi_1 of the branched orientation double cover P~.

For a special polyhedron P (slot encoding) with twisted 2-cells f_1..f_k (k = tw):
  * Gamma(P) = < edges of S(P) mod a spanning tree | boundary words of the untwisted cells,
                 squares of the boundary words of the twisted cells >
    is the orbifold fundamental group of the 3-orbifold O(P) = M~(P)/iota (round-35-stable section 1);
    the orientation character w : Gamma -> Z/2 (Lemma 1.1 of round-34-stable) is a homomorphism, and
    pi_1(P~) = ker w (proved in section 1 of the report);
  * pi_1(P~) is also presented directly from the cover P~ (as in round34_stable_alex.py), which is an
    independent second computation of the same group (the two are compared by GAP: index-2 subgroup of
    Gamma vs the direct presentation);
  * fast necessary tests that pi_1(P~) is free of rank k-1 (the hypothesis of Theorem 1.3):
      - H_1 of the cyclic covers of P~ along pi_1(P~) -> Z for k = 2 (torsion => not Z),
      - H_1(Gamma) (must be (Z/2)^k for a free product of k copies of Z/2).
  * a GAP file with both presentations for the slow tests (round35_stable_cover.g).

Input: lines "tw V code" written by round35_stable_mm --dumptw, or plain codes (round33 --dump).

  python3 -B round35_stable_cover.py LT_FILE [--tw 2] [--limit N] [--gap OUT.g] [--n 2,3,4,5] [--json OUT]
"""
import argparse
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces, edge_even, cover, homology, read_slots  # noqa: E402
from round34_stable_alex import int_kernel_vector, cyclic_cover  # noqa: E402
from round27_nullsector_core import snf_diag  # noqa: E402


def spanning_tree(V, partner):
    """set of edges (min half-edge) of a spanning tree of the singular graph, BFS from vertex 0."""
    parent = {0: None}
    st = [0]
    tree = set()
    while st:
        v = st.pop()
        for s in range(4):
            h = 4 * v + s
            u = partner[h] // 4
            if u not in parent:
                parent[u] = v
                tree.add(min(h, partner[h]))
                st.append(u)
    return tree, len(parent)


def face_words(V, partner, fcs, tree):
    """generators = non-tree edges; returns (g, list of words (lists of +-(index+1)))."""
    gens = [h for h in range(4 * V) if h < partner[h] and h not in tree]
    gidx = {h: i for i, h in enumerate(gens)}
    words = []
    for cyc, _ in fcs:
        wd = []
        for (cv, ci, co) in cyc:
            h = 4 * cv + co
            h2 = partner[h]
            if h < h2 and h in gidx:
                wd.append(gidx[h] + 1)
            elif h2 < h and h2 in gidx:
                wd.append(-(gidx[h2] + 1))
        words.append(wd)
    return len(gens), words


def abelianisation(g, words):
    rows = []
    for wd in words:
        r = [0] * g
        for x in wd:
            r[abs(x) - 1] += 1 if x > 0 else -1
        rows.append(r)
    if g == 0:
        return 0, ()
    # SNF of the relation matrix (rows = relators); snf_diag expects a list of rows
    d = snf_diag([list(col) for col in zip(*rows)]) if rows else []
    r = len([x for x in d if x != 0])
    return g - r, tuple(sorted(x for x in d if x not in (0, 1)))


def free_reduce(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    while len(out) >= 2 and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def analyse(V, pa, pe, ns):
    fcs = faces(V, pa, pe)
    twl = [t for _, t in fcs]
    tw = sum(twl)
    we = edge_even(V, pa, pe)
    # orbifold group Gamma(P)
    tree, nv = spanning_tree(V, pa)
    assert nv == V
    g, words = face_words(V, pa, fcs, tree)
    orb = []
    for wd, t in zip(words, twl):
        orb.append(free_reduce(wd + wd if t else wd))
    # orientation character on the generators of Gamma: w(e) on the non-tree edges, corrected by the tree
    # (w is a cochain on S(P); w restricted to Gamma's generators = w(e) + (potential difference), we
    # compute it as the sum of w along the loop tree-path + e + tree-path)
    gens = [h for h in range(4 * V) if h < pa[h] and h not in tree]
    # potential: parity of w along the tree path from 0
    pot = {0: 0}
    st = [0]
    while st:
        v = st.pop()
        for s in range(4):
            h = 4 * v + s
            if min(h, pa[h]) in tree:
                u = pa[h] // 4
                if u not in pot:
                    pot[u] = pot[v] ^ we[h]
                    st.append(u)
    wgen = [pot[h // 4] ^ we[h] ^ pot[pa[h] // 4] for h in gens]
    # sanity: w(boundary of f) = tw(f)
    for wd, t in zip(words, twl):
        assert sum(wgen[abs(x) - 1] for x in wd) % 2 == int(t)
    ab = abelianisation(g, orb)
    # cover P~
    V2, P2, M2 = cover(V, pa, pe, we)
    f2 = faces(V2, P2, M2)
    assert not any(t for _, t in f2)
    tree2, nv2 = spanning_tree(V2, P2)
    res = dict(tw=tw, V=V, g=g, orb=orb, wgen=wgen, twisted=[i for i, t in enumerate(twl) if t], gab=ab)
    if nv2 != V2:
        res["cover_connected"] = False
        return res
    res["cover_connected"] = True
    g2, words2 = face_words(V2, P2, f2, tree2)
    res["g2"] = g2
    res["cov"] = [free_reduce(w) for w in words2]
    b0, b1, tors, b2 = homology(V2, P2, M2, f2)
    res["H1cov"] = (b1, tors)
    cyc = []
    if tw == 2 and b1 == 1 and not tors:
        R = []
        for wd in words2:
            row = [0] * g2
            for x in wd:
                row[abs(x) - 1] += 1 if x > 0 else -1
            R.append(row)
        phi = int_kernel_vector(R, g2)
        gens2 = [h for h in range(4 * V2) if h < P2[h] and h not in tree2]
        gidx2 = {h: i for i, h in enumerate(gens2)}
        phi_half = [0] * (4 * V2)
        for h in range(4 * V2):
            h2 = P2[h]
            if h < h2 and h in gidx2:
                phi_half[h] = phi[gidx2[h]]
            elif h2 < h and h2 in gidx2:
                phi_half[h] = -phi[gidx2[h2]]
        for n in ns:
            V3, P3, M3 = cyclic_cover(V2, P2, M2, phi_half, n)
            f3 = faces(V3, P3, M3)
            c0, c1, ct, c2 = homology(V3, P3, M3, f3)
            cyc.append((n, c1, ct))
    res["cyc"] = cyc
    return res


def gapword(w):
    return "[" + ",".join(map(str, w)) + "]"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--tw", default="2", help="comma list of tw values to analyse")
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--gap", default=None)
    ap.add_argument("--n", default="2,3,4,5")
    ap.add_argument("--json", default=None)
    ap.add_argument("--slots", action="store_true", help="input is a slot-encoding file")
    a = ap.parse_args()
    tws = set(int(x) for x in a.tw.split(","))
    ns = [int(x) for x in a.n.split(",") if x]
    items = []
    if a.slots:
        for nm, P in read_slots(a.inp).items():
            items.append((nm, P))
    else:
        for k, ln in enumerate(open(a.inp)):
            parts = ln.split()
            if not parts:
                continue
            if len(parts) > 2 and int(parts[0]) < 64 and int(parts[1]) == int(parts[2]):
                tw, code = int(parts[0]), " ".join(parts[2:])
                if tw not in tws:
                    continue
            else:
                code = ln
            items.append(("c%d" % k, decode(code)))
    gapf = open(a.gap, "w") if a.gap else None
    if gapf:
        gapf.write("# Round 35 stable: [name, tw, V, g, orbifold relators, w on generators, twisted cell indices,"
                   " g2, cover relators]\nCOV := [];;\n")
    hist = Counter()
    rows = []
    cnt = 0
    for nm, (V, pa, pe) in items:
        r = analyse(V, pa, pe, ns)
        if r["tw"] not in tws:
            continue
        key = (r["tw"], r["gab"], r.get("H1cov"), tuple(r.get("cyc", [])))
        hist[key] += 1
        if gapf and r["cover_connected"]:
            gapf.write("Add(COV, [\"%s\", %d, %d, %d, [%s], %s, %s, %d, [%s]]);;\n" % (
                nm, r["tw"], r["V"], r["g"], ",".join(gapword(w) for w in r["orb"] if w), gapword(r["wgen"]),
                gapword(r["twisted"]), r["g2"], ",".join(gapword(w) for w in r["cov"] if w)))
        rows.append(dict(name=nm, tw=r["tw"], V=r["V"], gab=list(r["gab"]), H1cov=r.get("H1cov"),
                         cyc=r.get("cyc")))
        cnt += 1
        if cnt >= a.limit:
            break
    if gapf:
        gapf.close()
    print("%s: %d classes analysed (tw in %s)" % (os.path.basename(a.inp), cnt, sorted(tws)))
    print("histogram (tw, H_1(Gamma) = (b1, torsion), H_1(P~) = (b1, torsion), cyclic covers (n, b1, torsion)) -> count")
    for k, c in sorted(hist.items(), key=lambda x: (x[0][0], -x[1])):
        print("  %6d  %s" % (c, k))
    if a.json:
        json.dump(rows, open(a.json, "w"))


if __name__ == "__main__":
    main()
