#!/usr/bin/env python3
"""Round 31 `spines`: state sums by variable elimination (bucket elimination with a greedy
min-scope order), applicable to either polyhedron reading:
  * round27_nullsector_core.SP      (vertex cells = SP.arcs,   twistedness = SP.tw)
  * round30_nullsector_lib.FacePairing (vertex cells = fp.vcells, twistedness = fp.tw)
Z = sum_c prod_f w(c_f) t(c_f)^{tw f} prod_v V(c|v), exactly as the backtracking evaluators.

  python3 -B round31_spines_ve.py [--only NAMES] [--points Ver7,Ver11] [--json out]
"""
import argparse
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def ve_statesum(vcells, tw, nc, pt):
    F = pt.F
    m = pt.m
    factors = []
    for c in range(nc):
        tab = {}
        for a in range(m):
            x = F.mul(pt.w[a], pt.t[a]) if tw[c] else pt.w[a]
            if x != 0:
                tab[(a,)] = x
        factors.append(((c,), tab))
    for arcs in vcells:
        scope = tuple(sorted(set(arcs)))
        idx = {c: k for k, c in enumerate(scope)}
        tab = {}
        for asg in itertools.product(range(m), repeat=len(scope)):
            v = pt.V(tuple(asg[idx[c]] for c in arcs))
            if v != 0:
                tab[asg] = v
        factors.append((scope, tab))

    def join(f1, f2):
        s1, t1 = f1
        s2, t2 = f2
        scope = tuple(sorted(set(s1) | set(s2)))
        shared = [c for c in s2 if c in s1]
        p1 = [s1.index(c) for c in shared]
        p2 = [s2.index(c) for c in shared]
        extra = [c for c in s2 if c not in s1]
        pe = [s2.index(c) for c in extra]
        index = {}
        for a2, v2 in t2.items():
            index.setdefault(tuple(a2[k] for k in p2), []).append((tuple(a2[k] for k in pe), v2))
        pos1 = {c: k for k, c in enumerate(s1)}
        order = [(0, pos1[c]) if c in pos1 else (1, extra.index(c)) for c in scope]
        out = {}
        for a1, v1 in t1.items():
            key = tuple(a1[k] for k in p1)
            for ae, v2 in index.get(key, ()):
                full = tuple(a1[j] if src == 0 else ae[j] for src, j in order)
                out[full] = F.mul(v1, v2)
        return (scope, out)

    def sumout(f, c):
        s, t = f
        k = s.index(c)
        ns = s[:k] + s[k + 1:]
        out = {}
        for a, v in t.items():
            na = a[:k] + a[k + 1:]
            out[na] = F.add(out.get(na, 0), v)
        return (ns, {a: v for a, v in out.items() if v != 0})
    remaining = set(range(nc))
    maxscope = 0
    while remaining:
        best = None
        for c in remaining:
            sc = set()
            for s, _ in factors:
                if c in s:
                    sc |= set(s)
            key = (len(sc), c)
            if best is None or key < best[0]:
                best = (key, c)
        c = best[1]
        maxscope = max(maxscope, best[0][0])
        inv = [f for f in factors if c in f[0]]
        rest = [f for f in factors if c not in f[0]]
        g = inv[0]
        for f in inv[1:]:
            g = join(g, f)
        g = sumout(g, c)
        factors = rest + [g]
        remaining.discard(c)
    total = 1
    for s, t in factors:
        assert s == ()
        total = F.mul(total, t.get((), 0))
    return total, maxscope


def main():
    from round27_nullsector_core import SP
    import round30_nullsector_lib as L
    from round30_nullsector_ac import points
    from round25_statesum_core import ABALONE, BING
    ROOT = os.path.join(HERE, "..")
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default=None)
    ap.add_argument("--points", default="Fib5,Ver7")
    ap.add_argument("--json", default=None)
    ap.add_argument("--inp", default=os.path.join(ROOT, "results", "round31_spines_spines.json"))
    a = ap.parse_args()
    pts_all = points()
    pts = {k: pts_all[k] for k in a.points.split(",")}
    data = json.load(open(a.inp))
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    items = [("V2_2_thick", small[2]["matveev"]), ("Bing", BING), ("abalone", ABALONE)]
    names = a.only.split(",") if a.only else list(data)
    items += [(nm, data[nm]["faces"]) for nm in names]
    out = {}
    for nm, disks in items:
        S = SP(disks, nm)
        fp = L.facepairing_from_disks(disks)
        rec = {"V": S.nv, "F": len(S.disks), "Z_SP": {}, "Z_FP": {}, "maxscope": {}, "secs": {}}
        for k, pt in pts.items():
            t0 = time.time()
            z1, ms1 = ve_statesum(S.arcs, S.tw, len(S.disks), pt)
            z2, ms2 = ve_statesum(fp.vcells, fp.tw, fp.nc, pt)
            rec["Z_SP"][k] = pt.F.fmt(z1)
            rec["Z_FP"][k] = pt.F.fmt(z2)
            rec["maxscope"][k] = (ms1, ms2)
            rec["secs"][k] = round(time.time() - t0, 1)
        rec["agree"] = rec["Z_SP"] == rec["Z_FP"]
        out[nm] = rec
        print("%-10s V=%d F=%d  Z(SP)=%s  Z(FP)=%s  agree=%s  maxscope=%s  secs=%s" % (
            nm, rec["V"], rec["F"], rec["Z_SP"], rec["Z_FP"], rec["agree"], rec["maxscope"], rec["secs"]), flush=True)
        if a.json:
            json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
