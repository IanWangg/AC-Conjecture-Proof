#!/usr/bin/env python3
"""Round 27 `nullsector`: the GROUP-TYPE null-sector points of round-26 nogo, verified with the same
six checks as the Verlinde-type points (experiments/round27_nullsector_verify.py) and evaluated on the
test set, against homomorphism counts / mod-p homology:

  * RepS3_3: Rep(S_3)-type point over F_3 (round-26 nogo, RepS3 ansatz over F_3, type (ii) prime 15;
    prime 16 differs by the edge gauge sigma(022) = -1):  labels 0 = trivial, 1 = sign, 2 = standard;
    t = (1,-1,1), w = (-w2,-w2,w2), A := V122222 = -1/w2, V011222 = i A (i^2 = -1, in F_9),
    V000000 = V000111 = V011110 = A, V122221 = V022222 = V022221 = V022220 = -A, V000222 = V011222,
    V222222 = 0 and V = 0 off the Rep(S_3) fusion rules.
  * Z2_k (k = 1..5): the five type (ii) primes over F_2 for two labels (round-26 nogo section 7.3),
    t = (1,1), w = (1,1), 0/1-valued vertex weights.

usage: python3 -B experiments/round27_nullsector_groupeval.py [verify|eval|all] [--rand N3 N4] [--out FILE]
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import random
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import GF, Point, SP, statesum, test_set, _check_canon  # noqa: E402


def reps3_point(w2=1, sgn=1, gauge=1):
    F = GF(3, 2)                      # s^2 = 2 = -1
    assert F.nr == 2
    A = F.mul(F(-1), F.inv(F(w2)))
    i = F.s() if sgn > 0 else F.neg_t[F.s()]
    B = F.mul(i, A)                   # V011222, B^2 = -A^2
    mA = F.neg_t[A]
    Vv = {(0, 0, 0, 0, 0, 0): A, (0, 0, 0, 1, 1, 1): F.mul(F(gauge), A), (0, 1, 1, 1, 1, 0): A,
          (1, 2, 2, 2, 2, 2): A, (1, 2, 2, 2, 2, 1): mA, (0, 2, 2, 2, 2, 2): mA, (0, 2, 2, 2, 2, 1): mA,
          (0, 2, 2, 2, 2, 0): mA, (0, 1, 1, 2, 2, 2): B, (0, 0, 0, 2, 2, 2): F.mul(F(gauge), B)}
    _check_canon(Vv)
    return Point(F, 3, Vv, [F(-w2), F(-w2), F(w2)], [F(1), F(-1), F(1)], name="RepS3_3")


Z2_PRIMES = {   # nonzero vertex weights (all = 1/w1 = 1) of the five F_2 primes
    1: ["011110", "000111", "000000"],
    2: ["111111", "011110", "001100", "001011", "000111", "000000"],
    3: ["111111", "001100", "001011", "000000"],
    4: ["111111", "011110", "000111", "000000"],
    5: ["111111", "001100", "001011"],
}


def z2_point(k):
    F = GF(2)
    Vv = {tuple(int(c) for c in nm): 1 for nm in Z2_PRIMES[k]}
    _check_canon(Vv)
    return Point(F, 2, Vv, [1, 1], [1, 1], name=f"Z2_{k}")


# ---- homomorphism counts into S_3 (backtracking over generators, relators checked when closed)
S3 = [p for p in itertools.permutations(range(3))]
S3I = {p: k for k, p in enumerate(S3)}
MUL = [[S3I[tuple(a[b[x]] for x in range(3))] for b in S3] for a in S3]   # MUL[a][b] = a o b
INV = [S3I[tuple(sorted(range(3), key=lambda x: p[x]))] for p in S3]


def hom_count_S3(ngen, rels):
    rels = [r for r in rels if r]
    last = []
    for r in rels:
        last.append(max(abs(x) for x in r))
    by_last = defaultdict(list)
    for r, l in zip(rels, last):
        by_last[l].append(r)
    asg = [0] * (ngen + 1)

    def ev(r):
        g = 0
        for x in r:
            h = asg[abs(x)] if x > 0 else INV[asg[abs(x)]]
            g = MUL[g][h]
        return g

    def rec(j):
        if j > ngen:
            return 1
        tot = 0
        for g in range(6):
            asg[j] = g
            if all(ev(r) == 0 for r in by_last[j]):
                tot += rec(j + 1)
        return tot
    return rec(1)


def verify_all():
    from round27_nullsector_verify import run
    ok = True
    for (w2, sgn, gauge) in [(1, 1, 1), (1, -1, 1), (2, 1, 1), (1, 1, -1)]:
        ok &= run(reps3_point(w2, sgn, gauge), maxdisks=7)
    for k in range(1, 6):
        ok &= run(z2_point(k), maxdisks=9)
    print("GROUP-TYPE POINTS: ALL CHECKS PASSED" if ok else "GROUP-TYPE POINTS: SOME CHECK FAILED")
    return ok


def evaluate(nrand3, nrand4, seed, out):
    from round27_nullsector_eval import random_polyhedra
    from round25_statesum_core import ABALONE
    rng = random.Random(seed)
    t0 = time.time()
    polys = test_set(fqw_max=3)
    polys += random_polyhedra(3, nrand3, rng)
    polys += random_polyhedra(4, nrand4, rng, keep_per_class=2)
    pts = {"RepS3_3": reps3_point()}
    for k in range(1, 6):
        pts[f"Z2_{k}"] = z2_point(k)
    cst = {k: statesum(SP(ABALONE), pt) for k, pt in pts.items()}
    rows = []
    for name, d, meta in polys:
        try:
            P = SP(d, name)
        except Exception:
            continue
        if P.nv == 0:
            continue
        b1, tor, b2 = P.homology()
        ng, rels = P.presentation()
        hS3 = hom_count_S3(ng, rels)
        h2_2 = P.hdim(2)[1]
        z = {k: pt.F.fmt(statesum(P, pt)) for k, pt in pts.items()}
        rows.append(dict(name=name, nv=P.nv, chi=P.chi, b1=b1, tor=tor, b2=b2, homS3=hS3, h2F2=h2_2, Z=z))
    lines = [f"# group-type null-sector points on {len(rows)} polyhedra ({time.time() - t0:.0f} s); "
             f"Z(abalone) = {{{', '.join(f'{k}: {pts[k].F.fmt(v)}' for k, v in cst.items())}}}"]
    # RepS3: is Z a function of (chi, |Hom(pi1, S3)|)?  of (chi, |Hom| mod 3)?
    for key in ("RepS3_3",):
        tab = defaultdict(lambda: defaultdict(int))
        for r in rows:
            tab[(r["chi"], r["homS3"])][r["Z"][key]] += 1
        multi = {k: dict(v) for k, v in tab.items() if len(v) > 1}
        lines.append(f"## {key}: (chi, |Hom(pi1,S3)|) -> Z values; classes {len(tab)}, with >1 value: {len(multi)}")
        for k in sorted(tab):
            lines.append(f"   {k}: {dict(tab[k])}")
    for k in range(1, 6):
        key = f"Z2_{k}"
        tab = defaultdict(lambda: defaultdict(int))
        for r in rows:
            tab[(r["chi"] if r["chi"] <= 1 else ">=2", r["h2F2"] > 0)][r["Z"][key]] += 1
        lines.append(f"## {key}: (chi, H2(P;F2) != 0) -> Z values: " +
                     "; ".join(f"{kk}: {dict(v)}" for kk, v in sorted(tab.items(), key=str)))
    acyc = defaultdict(int)
    for r in rows:
        if r["chi"] == 1 and r["b1"] == 0 and not r["tor"] and r["b2"] == 0:
            acyc[tuple(sorted(r["Z"].items()))] += 1
    lines.append(f"## acyclic chi = 1: {dict(acyc)}")
    named = [r for r in rows if r["name"].startswith(("Y", "FQW_5", "BING", "ABALONE", "Bing", "abalone"))]
    for r in named[:20]:
        lines.append(f"   {r['name']}: chi={r['chi']} H=({r['b1']},{r['tor']},{r['b2']}) |Hom(.,S3)|={r['homS3']} Z={r['Z']}")
    txt = "\n".join(lines)
    print(txt)
    if out:
        with open(out, "w") as fh:
            fh.write(txt + "\n")
        with open(out.rsplit(".", 1)[0] + ".json", "w") as fh:
            json.dump(rows, fh)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", nargs="?", default="all")
    ap.add_argument("--rand", nargs=2, type=int, default=[20000, 20000])
    ap.add_argument("--seed", type=int, default=2028)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    ok = True
    if a.what in ("verify", "all"):
        ok = verify_all()
    if a.what in ("eval", "all"):
        evaluate(a.rand[0], a.rand[1], a.seed, a.out)
    sys.exit(0 if ok else 1)
