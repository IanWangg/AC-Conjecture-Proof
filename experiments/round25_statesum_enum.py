#!/usr/bin/env python3
"""Round 25 `statesum`: enumerate special polyhedra with n = 1, 2 true
vertices as duals of face pairings of n tetrahedra, and compute homology and
pi_1 fingerprints (#Hom(pi_1, G) for small G by brute force over edge labels).

usage: round25_statesum_enum.py n out.json
"""
import itertools
import json
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import InvalidPolyhedron, Poly


def disks_from_pairing(n, glue):
    """glue: dict (t,f) -> ((t2,f2), perm) with perm a tuple image of 0..3
    (perm[f] = f2).  Dual edge for each unordered face pair, oriented from the
    smaller (t,f) to the larger.  Disks = edge classes, walked around."""
    pairs = sorted({tuple(sorted([k, v[0]])) for k, v in glue.items()})
    eid = {}
    for k, (a, b) in enumerate(pairs):
        eid[a] = (k + 1, +1)   # leaving tet a[0] through face a[1] runs +edge
        eid[b] = (k + 1, -1)
    seen = set()
    disks = []
    for t in range(n):
        for k, l in itertools.combinations(range(4), 2):
            if (t, k, l) in seen:
                continue
            # walk: current tet t, edge {k,l}; leave through face f (one of the two faces containing it)
            word = []
            cur_t, cur_e = t, (k, l)
            f = [x for x in range(4) if x not in cur_e][0]
            start = (cur_t, cur_e, f)
            while True:
                seen.add((cur_t,) + tuple(sorted(cur_e)))
                e, s = eid[(cur_t, f)]
                word.append(s * e)
                (t2, f2), perm = glue[(cur_t, f)]
                e2 = tuple(sorted((perm[cur_e[0]], perm[cur_e[1]])))
                # leave t2 through the other face containing e2
                fo = [x for x in range(4) if x not in e2 and x != f2][0]
                cur_t, cur_e, f = t2, e2, fo
                if (cur_t, tuple(sorted(cur_e)), f) == (start[0], tuple(sorted(start[1])), start[2]):
                    break
                if len(word) > 200:
                    raise RuntimeError("walk did not close")
            disks.append(word)
    return disks


def all_pairings(n):
    faces = [(t, f) for t in range(n) for f in range(4)]
    perms = list(itertools.permutations(range(4)))

    def matchings(rest):
        if not rest:
            yield []
            return
        a = rest[0]
        for i in range(1, len(rest)):
            b = rest[i]
            for m in matchings(rest[1:i] + rest[i + 1:]):
                yield [(a, b)] + m
    for m in matchings(faces):
        choices = []
        for (a, b) in m:
            choices.append([p for p in perms if p[a[1]] == b[1]])
        for sel in itertools.product(*choices):
            glue = {}
            for (a, b), p in zip(m, sel):
                inv = [0] * 4
                for i in range(4):
                    inv[p[i]] = i
                glue[a] = (b, p)
                glue[b] = (a, tuple(inv))
            yield glue


def hom_count(P, G):
    """#Hom(pi_1(P), G) for G given as a list of permutation tuples."""
    # spanning tree of the 1-skeleton
    V = P.nv
    adj = {}
    tree = set()
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for e in P.edges:
            a, b = P.vertex_of_end[(e, 0)], P.vertex_of_end[(e, 1)]
            for (x, y) in ((a, b), (b, a)):
                if x == u and y not in seen:
                    seen.add(y)
                    tree.add(e)
                    stack.append(y)
    free = [e for e in P.edges if e not in tree]
    ident = tuple(range(len(G[0])))

    def mul(p, q):  # p then q
        return tuple(q[p[i]] for i in range(len(p)))

    def inv(p):
        r = [0] * len(p)
        for i, x in enumerate(p):
            r[x] = i
        return tuple(r)
    cnt = 0
    for labs in itertools.product(G, repeat=len(free)):
        lab = dict(zip(free, labs))
        ok = True
        for d in P.disks:
            g = ident
            for x in d:
                h = lab.get(abs(x), ident)
                g = mul(g, h if x > 0 else inv(h))
            if g != ident:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def group(name):
    if name == "Z2":
        return [(0, 1), (1, 0)]
    if name == "Z3":
        return [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    if name == "S3":
        return list(itertools.permutations(range(3)))
    if name == "A4":
        out = []
        for p in itertools.permutations(range(4)):
            inv = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
            if inv % 2 == 0:
                out.append(p)
        return out
    raise ValueError


def main():
    n = int(sys.argv[1])
    out = {}
    for glue in all_pairings(n):
        try:
            d = disks_from_pairing(n, glue)
            P = Poly(d)
        except (InvalidPolyhedron, RuntimeError, KeyError, AssertionError):
            continue
        if not P.connected:
            continue
        h = P.homology_Z()
        tw = P.twisted()
        key_inv = (tuple(sorted(len(x) for x in P.disks)), tuple(sorted(tw)), h["b1"], tuple(h["torsion_H1"]), h["b2"])
        sig = str(key_inv)
        if sig in out and len(out[sig]) >= 3:
            continue
        homs = {g: hom_count(P, group(g)) for g in ("Z2", "Z3", "S3", "A4")}
        rec = {"disks": P.disks, "H": h, "twisted": sum(tw), "homs": homs, "chi": P.euler}
        lst = out.setdefault(sig, [])
        if all(r["disks"] != rec["disks"] for r in lst):
            lst.append(rec)
    flat = [r for v in out.values() for r in v]
    json.dump(flat, open(sys.argv[2], "w"))
    print(n, "vertices: kept", len(flat), "records in", len(out), "signature classes")


if __name__ == "__main__":
    main()
