#!/usr/bin/env python3
"""Round 34 `stable`: twisted cells, the orientation character of the singular-graph thickening, and the
branched orientation double cover of a special polyhedron.

Input: canonical codes written by `round33_stable_mm search ... --dump FILE` (one code per line, decoded as in
round33_stable_mm.cpp `decode`), or a slot-encoding file of round33_stable_export.py (`--slots`).

For every polyhedron P (slot encoding: 4 slots per vertex = the 4 vertices of the tetrahedron K4 on the
boundary of the vertex ball; partner/perm per half-edge) this computes, independently of the C++ code:
  * the faces (corner cycles) and their twistedness by Round 25's side transport;
  * the edge character w(e) = [the slot bijection pi_h of the edge (s -> s2, t -> perm[h][t]) is an
    EVEN permutation of {0,1,2,3}]; Lemma 1.1 of round-34-stable says: tw(f) = sum_{e in boundary f} w(e) mod 2
    (w = w_1 of the 3-dimensional thickening H(P) of the singular graph, with the vertex balls oriented by
    the slot order 0123); both conventions (even / odd) are tested and the matching one is reported;
  * the branched orientation double cover P~ (vertices (v, s), partner (v2, s + w(e))): a special
    polyhedron with 2V vertices, two lifts of every untwisted face and one lift (double length) of every
    twisted face; Proposition 1.4: P~ is UNTWISTED, chi(P~) = 2 chi(P) - tw(P);
  * H_1(P~; Z) by Smith normal form, H_1(P; Z), and the number of components of P~;
  * a histogram of (tw, H_1(P~)) over the component.

  python3 -B round34_stable_twist.py CODES [--slots FILE --names A,B] [--limit N] [--json OUT]
"""
import argparse
import itertools
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import snf_diag  # noqa: E402


def decode(code):
    c = [int(x) for x in code.split()]
    V = c[0]
    partner = [-1] * (4 * V)
    perm = [[-1] * 4 for _ in range(4 * V)]
    base = 13
    for i in range(V):
        for l in range(4):
            b = base + (4 * i + l) * 5
            partner[4 * i + l] = 4 * c[b] + c[b + 1]
            k = 2
            for l3 in range(4):
                if l3 == l:
                    continue
                perm[4 * i + l][l3] = c[b + k]
                k += 1
    return V, partner, perm


def read_slots(fn):
    out = {}
    lines = open(fn).read().split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i].split()
        if len(ln) == 2:
            nm, V = ln[0], int(ln[1])
            partner, perm = [], []
            for h in range(4 * V):
                row = [int(x) for x in lines[i + 1 + h].split()]
                partner.append(row[0])
                perm.append(row[1:5])
            out[nm] = (V, partner, perm)
            i += 1 + 4 * V
        else:
            i += 1
    return out


def faces(V, partner, perm):
    """list of (cycle, twisted); cycle = list of (v, in_slot, out_slot); traversal of edge h=4v+out."""
    used = set()
    out = []
    for v in range(V):
        for a in range(4):
            for b in range(4):
                if a == b or (v, a, b) in used or (v, b, a) in used:
                    continue
                cyc = []
                cv, ci, co = v, a, b
                while True:
                    used.add((cv, ci, co))
                    cyc.append((cv, ci, co))
                    h = 4 * cv + co
                    h2 = partner[h]
                    nv, ns, no = h2 // 4, h2 % 4, perm[h][ci]
                    if (nv, ns, no) == (v, a, b):
                        break
                    cv, ci, co = nv, ns, no
                lab0 = next(s for s in range(4) if s not in (a, b))
                lab = lab0
                for (cv2, ci2, co2) in cyc:
                    lab = perm[4 * cv2 + co2][lab]
                out.append((cyc, lab != lab0))
    return out


def perm_sign(p):
    s = 1
    p = list(p)
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                s = -s
    return s


def edge_even(V, partner, perm):
    """w_even[h] = 1 iff the slot bijection along half-edge h is an even permutation."""
    w = []
    for h in range(4 * V):
        s, h2 = h % 4, partner[h]
        pi = [None] * 4
        pi[s] = h2 % 4
        for t in range(4):
            if t != s:
                pi[t] = perm[h][t]
        w.append(1 if perm_sign(pi) == 1 else 0)
    return w


def cover(V, partner, perm, w):
    """double cover of the singular-graph neighbourhood along the edge character w."""
    P2 = [-1] * (8 * V)
    M2 = [None] * (8 * V)
    for s in (0, 1):
        for h in range(4 * V):
            v, sl = h // 4, h % 4
            h2 = partner[h]
            v2, sl2 = h2 // 4, h2 % 4
            s2 = s ^ w[h]
            P2[4 * (v + s * V) + sl] = 4 * (v2 + s2 * V) + sl2
            M2[4 * (v + s * V) + sl] = list(perm[h])
    return 2 * V, P2, M2


def homology(V, partner, perm, fcs):
    """(b0, b1, torsion of H1, b2) over Z from the cellular chain complex."""
    edges = {}
    for h in range(4 * V):
        h2 = partner[h]
        if h < h2:
            edges[h] = len(edges)
    E = len(edges)
    d1 = [[0] * E for _ in range(V)]
    for h, k in edges.items():
        d1[partner[h] // 4][k] += 1
        d1[h // 4][k] -= 1
    F = len(fcs)
    d2 = [[0] * F for _ in range(E)]
    for j, (cyc, _) in enumerate(fcs):
        for (cv, ci, co) in cyc:
            h = 4 * cv + co
            h2 = partner[h]
            if h < h2:
                d2[edges[h]][j] += 1
            else:
                d2[edges[h2]][j] -= 1
    s1 = snf_diag(d1)
    s2 = snf_diag(d2)
    r1, r2 = len(s1), len(s2)
    return V - r1, E - r1 - r2, tuple(sorted(x for x in s2 if x != 1)), F - r2


def components(V, partner):
    seen = [False] * V
    n = 0
    for v0 in range(V):
        if seen[v0]:
            continue
        n += 1
        st = [v0]
        seen[v0] = True
        while st:
            v = st.pop()
            for s in range(4):
                u = partner[4 * v + s] // 4
                if not seen[u]:
                    seen[u] = True
                    st.append(u)
    return n


def analyse(V, partner, perm):
    fcs = faces(V, partner, perm)
    tw = [t for _, t in fcs]
    we = edge_even(V, partner, perm)
    ok_even = all((sum(we[4 * cv + co] for (cv, ci, co) in cyc) % 2) == int(t) for cyc, t in fcs)
    ok_odd = all((sum(1 - we[4 * cv + co] for (cv, ci, co) in cyc) % 2) == int(t) for cyc, t in fcs)
    w = we if ok_even else [1 - x for x in we]
    h = homology(V, partner, perm, fcs)
    V2, P2, M2 = cover(V, partner, perm, w)
    f2 = faces(V2, P2, M2)
    tw2 = sum(t for _, t in f2)
    nlift_tw = len(f2)
    h2 = homology(V2, P2, M2, f2)
    return dict(V=V, F=len(fcs), tw=sum(tw), ok_even=ok_even, ok_odd=ok_odd, H=h,
                cover_F=len(f2), cover_tw=tw2, cover_comp=components(V2, P2), cover_H=h2,
                cover_chi=V2 - 2 * V2 + len(f2), expect_F=2 * (len(fcs) - sum(tw)) + sum(tw))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("codes", nargs="?")
    ap.add_argument("--slots", default=None)
    ap.add_argument("--names", default=None)
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    items = []
    if a.slots:
        d = read_slots(a.slots)
        for nm in (a.names.split(",") if a.names else list(d)):
            items.append((nm, d[nm]))
    if a.codes:
        for k, ln in enumerate(open(a.codes)):
            if k >= a.limit:
                break
            if ln.strip():
                items.append(("c%d" % k, decode(ln)))
    hist = Counter()
    conv = Counter()
    bad = []
    rows = []
    for nm, (V, partner, perm) in items:
        r = analyse(V, partner, perm)
        conv[("even" if r["ok_even"] else "") + ("odd" if r["ok_odd"] else "")] += 1
        good = (r["cover_tw"] == 0 and r["cover_F"] == r["expect_F"]
                and r["cover_chi"] == 2 * (r["V"] - 2 * r["V"] + r["F"]) - r["tw"])
        if not good or not (r["ok_even"] or r["ok_odd"]):
            bad.append(nm)
        hist[(r["tw"], r["cover_comp"], r["cover_H"][1], r["cover_H"][2], r["cover_H"][3])] += 1
        if a.slots or len(items) <= 40:
            print(nm, r, flush=True)
        rows.append(dict(name=nm, **{k: (list(v) if isinstance(v, tuple) else v) for k, v in r.items()}))
    print("polyhedra: %d" % len(items))
    print("Lemma 1.1 convention (tw = sum of w over the boundary): %s" % dict(conv))
    print("Proposition 1.4 failures (cover twisted / wrong face count / wrong chi): %d %s" % (len(bad), bad[:5]))
    print("histogram (tw, components of cover, b1(P~), torsion H1(P~), b2(P~)) -> count")
    for k in sorted(hist):
        print("  %s: %d" % (k, hist[k]))
    if a.json:
        json.dump(dict(hist={str(k): v for k, v in hist.items()}, conv=dict(conv), bad=bad), open(a.json, "w"),
                  indent=1)


if __name__ == "__main__":
    main()
