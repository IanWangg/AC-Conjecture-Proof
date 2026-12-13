#!/usr/bin/env python3
"""Round 25 kingtv: build the Fagan-McCammond fake surfaces Y_m (m = 2n+1) for AK(n)
from their geometric description (arXiv 2611.31420, Example 1.2, Remarks 2.9, 4.4, 4.7,
Definitions 4.1, 4.5, 4.6) and validate against Table 1 (m = 7).

Model.  S = R/2Z.  M = [0,1] x R modulo (x,y) ~ (1-x, y+3); the boundary point (0,y) goes to
y mod 2 in S (hence (1,y) goes to y+1 mod 2).  Height h(x,y) = y mod 1.  The loop gamma runs
through the strips sigma_0, ..., sigma_{m-1} (strip labels r,s,t = 0,1,2), the palindrome whose
first n+1 letters are a prefix of (r s t)^N and whose last n+1 letters are a suffix of (t s r)^N.
Edge e_i (v_i -> v_{i+1}) lies in strip j_i = sigma_i and, in M-coordinates, is the segment from
(x_i, i/m - j_i) to (1-x_i, (i+1)/m - j_i) with x_i = (i + j_i) mod 2, so that v_i sits at the
point c_i = i/m + (i mod 2) of S.  The vertical edges s_i: v_i -> v_{i+2} subdivide S.
Faces: the m regions of M between consecutive lifts of the arcs, plus the m-gon along gamma.
Edge numbering as in FM: e_i -> i+1, s_i -> m+i+1.

  python3 round25_kingtv_ym.py            # validates m=7 against Table 1, prints Y3, Y5, Y7, Y9
"""
import json
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def strip_sequence(n):
    m = 2 * n + 1
    pre = [i % 3 for i in range(n + 1)]                       # r s t r s ...
    suf = list(reversed([i % 3 for i in range(n + 1)]))       # last n+1 letters of (t s r)^N (ends in r)
    seq = pre + suf[1:]
    assert len(seq) == m and seq == seq[::-1], seq
    return seq


def build_Y(n, relabel=(0, 1, 2)):
    m = 2 * n + 1
    sig = [relabel[j] for j in strip_sequence(n)]
    arcs = []   # (edge number, start point (x,y), end point (x,y)) in M-coordinates, all lifts
    for i in range(m):
        j = sig[i]
        x0 = (i + j) % 2
        for k in range(-3, 4):
            xs = x0 if k % 2 == 0 else 1 - x0
            ys = Fr(i, m) - j + 3 * k
            ye = Fr(i + 1, m) - j + 3 * k
            arcs.append((i + 1, (xs, ys), (1 - xs, ye), k))
    # vertex positions on S
    c = {}
    for i in range(m):
        c[i] = (Fr(i, m) + (i % 2)) % 2

    def svertex(x, y):
        pos = (y + x) % 2
        for i in range(m):
            if c[i] == pos:
                return i
        raise ValueError("not a vertex", x, y)
    # each arc endpoint must be the right vertex
    for (num, (xs, ys), (xe, ye), k) in arcs:
        assert svertex(xs, ys) == num - 1
        assert svertex(xe, ye) == num % m
    # sort arcs by mid height
    arcs.sort(key=lambda a: (a[1][1] + a[2][1]) / 2)
    # disjointness: on each side the endpoint heights must be increasing with the order
    for side in (0, 1):
        hs = [a[1][1] if a[1][0] == side else a[2][1] for a in arcs]
        assert all(hs[q] < hs[q + 1] for q in range(len(hs) - 1)), "arcs cross"

    def side_path(side, y1, y2):
        """S-edges along side x=side from height y1 up to y2 (signed edge numbers, upward)."""
        out = []
        y = y1
        while y < y2:
            v = svertex(side, y)
            out.append(m + v + 1)             # s_v : v -> v+2, upward
            y += Fr(2, m)
        assert y == y2
        return out
    faces = []
    # take consecutive pairs whose lower arc has k == 0 (one fundamental domain of height 3)
    for q in range(len(arcs) - 1):
        lo, hi = arcs[q], arcs[q + 1]
        if lo[3] != 0:
            continue
        # point on side 0 / side 1 for each arc
        def ends(a):
            p = {a[1][0]: a[1][1], a[2][0]: a[2][1]}
            return p[0], p[1]
        lo0, lo1 = ends(lo)
        hi0, hi1 = ends(hi)
        # boundary: along lo from side0 to side1, up side1, along hi from side1 to side0, down side0
        word = []
        word.append(lo[0] if lo[1][0] == 0 else -lo[0])
        word += side_path(1, lo1, hi1)
        word.append(hi[0] if hi[1][0] == 1 else -hi[0])
        word += [-e for e in reversed(side_path(0, lo0, hi0))]
        faces.append(word)
    assert len(faces) == m, len(faces)
    faces.append(list(range(1, m + 1)))
    return faces, sig


def canon_cyclic(word):
    """canonical form of a cyclic word up to rotation and inversion."""
    n = len(word)
    cands = []
    for w in (word, [-x for x in reversed(word)]):
        for r in range(n):
            cands.append(tuple(w[r:] + w[:r]))
    return min(cands)


def same_faces(A, B):
    return sorted(canon_cyclic(f) for f in A) == sorted(canon_cyclic(f) for f in B)


if __name__ == '__main__':
    from round25_kingtv_data import FM_Y7
    import round25_kingtv_core as core
    out = {}
    ok7 = None
    for rl in [(0, 1, 2), (0, 2, 1)]:
        Y7, sig = build_Y(3, rl)
        print("m=7 strip relabel", rl, "sequence", sig, "matches Table 1:", same_faces(Y7, FM_Y7))
        if same_faces(Y7, FM_Y7):
            ok7 = rl
    assert ok7 is not None
    for n in (1, 2, 3, 4):
        faces, sig = build_Y(n, ok7)
        P = core.from_matveev(faces)
        P.validate()
        V, E, F = P.counts()
        tw = P.twisted()
        hom = P.homology()
        print("Y%d (AK(%d)): strips %s  V,E,F = %d,%d,%d  chi = %d  homology %s  twisted 2-cells %d  face sizes %s"
              % (2 * n + 1, n, sig, V, E, F, P.euler(), hom, sum(tw), sorted(len(f) for f in faces)))
        out["Y%d" % (2 * n + 1)] = {"n": n, "matveev": faces, "strips": sig, "V": V, "twisted": sum(tw)}
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'w') as fh:
            json.dump(out, fh, indent=1)
