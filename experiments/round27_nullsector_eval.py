#!/usr/bin/env python3
"""Round 27 `nullsector`: evaluate the null-sector points (Fibonacci mod 5 = Ver_5^+, Ver_7^+) on
the full test set and on random 3- and 4-vertex special polyhedra (duals of random face pairings
of tetrahedra), and compare with
   (BQ)  Bobtcheva-Quinn, Prop. 1.3 (arXiv math/0012212): for chi >= 1 the class-0 SL(2)
         invariant is 0 if b2 > 0 or p | t1, and t1^(-2) mod p otherwise (t1 = |Tors H_1|),
   (Leg) the Legendre-symbol fit of round-26 nogo:  c * (t1 / p).
For p = 5 these agree (t^(-2) = t^2 = (t/5) mod 5); for p = 7 they differ (e.g. t1 = 2:
2^(-2) = 2 mod 7, (2/7) = +1), so Ver_7^+ discriminates between them.

usage: python3 -B experiments/round27_nullsector_eval.py [--rand N3 N4] [--seed S] [--out FILE]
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
from round27_nullsector_core import SP, fib5_point, ver7_point, statesum, test_set  # noqa: E402


def random_pairing(n, rng):
    faces = [(t, f) for t in range(n) for f in range(4)]
    rng.shuffle(faces)
    glue = {}
    for i in range(0, len(faces), 2):
        a, b = faces[i], faces[i + 1]
        perms = [p for p in itertools.permutations(range(4)) if p[a[1]] == b[1]]
        p = rng.choice(perms)
        inv = [0] * 4
        for k in range(4):
            inv[p[k]] = k
        glue[a] = (b, p)
        glue[b] = (a, tuple(inv))
    return glue


def random_polyhedra(n, count, rng, keep_per_class=4, chi_range=(-2, 3)):
    from round25_statesum_enum import disks_from_pairing
    out = []
    per = defaultdict(int)
    tries = 0
    while tries < count:
        tries += 1
        glue = random_pairing(n, rng)
        try:
            d = disks_from_pairing(n, glue)
            P = SP(d)
        except Exception:
            continue
        # connected singular graph?
        if P.nv != n or len(P.disks) > 11:
            continue
        if not connected(P):
            continue
        b1, tor, b2 = P.homology()
        if not (chi_range[0] <= P.chi <= chi_range[1]):
            continue
        key = (P.chi, b1, tuple(tor), b2, sum(P.tw) > 0)
        if per[key] >= keep_per_class:
            continue
        per[key] += 1
        out.append((f"rand{n}_{tries}", d, {"src": f"rand{n}"}))
    return out


def connected(P):
    adj = defaultdict(set)
    for e in P.edges:
        u, w = P.vof[(e, 0)], P.vof[(e, 1)]
        adj[u].add(w)
        adj[w].add(u)
    seen = {0}
    st = [0]
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                st.append(w)
    return len(seen) == P.nv


def bq_pred(F, p, chi, b1, tor, b2, c):
    """c * t1^(-2) mod p, or 0 (BQ Prop. 1.3), only for chi >= 1."""
    if chi < 1:
        return None
    t1 = 1
    for x in tor:
        t1 *= x
    if b2 > 0 or t1 % p == 0:
        return 0
    return F.mul(c, F.inv(F(pow(t1, 2, p))))


def leg_pred(F, p, chi, b1, tor, b2, c):
    if chi != 1:
        return None
    t1 = 1
    for x in tor:
        t1 *= x
    if b1 > 0 or t1 % p == 0:
        return 0
    ls = pow(t1, (p - 1) // 2, p)
    return c if ls == 1 else F.neg_t[c]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rand", nargs=2, type=int, default=[30000, 30000])
    ap.add_argument("--seed", type=int, default=2027)
    ap.add_argument("--fqw", type=int, default=4)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    t0 = time.time()
    polys = test_set(fqw_max=a.fqw)
    polys += random_polyhedra(3, a.rand[0], rng)
    polys += random_polyhedra(4, a.rand[1], rng, keep_per_class=2)
    pts = {"Fib5": fib5_point(), "Ver7": ver7_point()}
    # normalisation constants: Z on the abalone (a special spine of B^3, chi = 1)
    from round25_statesum_core import ABALONE
    cst = {k: statesum(SP(ABALONE), pt) for k, pt in pts.items()}
    rows = []
    for name, d, meta in polys:
        try:
            P = SP(d, name)
        except Exception as exc:
            print("skip", name, exc)
            continue
        if P.nv == 0:
            continue
        b1, tor, b2 = P.homology()
        z = {k: statesum(P, pt) for k, pt in pts.items()}
        rows.append(dict(name=name, src=meta.get("src"), nv=P.nv, chi=P.chi, b1=b1, tor=tor, b2=b2,
                         ntw=sum(P.tw), contractible=meta.get("contractible"), homs=meta.get("homs"),
                         Z={k: pts[k].F.fmt(v) for k, v in z.items()}, zraw=z))
    out = []
    pr = out.append
    pr(f"# Round 27 nullsector: null-sector state sums on {len(rows)} special polyhedra "
       f"({time.time() - t0:.0f} s)")
    pr(f"# normalisation: Z(abalone) = {{Fib5: {pts['Fib5'].F.fmt(cst['Fib5'])}, Ver7: {pts['Ver7'].F.fmt(cst['Ver7'])}}}")
    # 1. chi = 1 contractible / acyclic
    for k, pt in pts.items():
        F = pt.F
        p = F.p
        mis_bq = mis_leg = n_bq = 0
        for r in rows:
            pb = bq_pred(F, p, r["chi"], r["b1"], r["tor"], r["b2"], cst[k])
            if pb is not None:
                n_bq += 1
                if pb != r["zraw"][k]:
                    mis_bq += 1
            pl = leg_pred(F, p, r["chi"], r["b1"], r["tor"], r["b2"], cst[k])
            if pl is not None and pl != r["zraw"][k]:
                mis_leg += 1
        pr(f"## {k} (p = {p}): BQ Prop 1.3 formula c*t1^-2 (chi >= 1) checked on {n_bq} polyhedra: "
           f"mismatches {mis_bq};  Legendre fit c*(t1/p) (chi = 1): mismatches {mis_leg}")
    # 2. table by homology
    groups = defaultdict(lambda: defaultdict(int))
    for r in rows:
        key = (r["chi"], r["b1"], tuple(r["tor"]), r["b2"])
        groups[key][(r["Z"]["Fib5"], r["Z"]["Ver7"])] += 1
    pr("## (chi, b1, Tors H1, b2) -> {(Z_Fib5, Z_Ver7): count}")
    for key in sorted(groups):
        pr(f"  {key}: {dict(groups[key])}")
    # 3. contractible/acyclic named
    pr("## named contractible / acyclic polyhedra (chi = 1, H_* = 0):")
    for r in rows:
        if r["src"] in ("named", "FM", "kingtv_small") or r["name"].startswith("FQW_5"):
            pr(f"  {r['name']}: V={r['nv']} tw={r['ntw']} H=({r['b1']},{r['tor']},{r['b2']}) Z={r['Z']}")
    acyc = defaultdict(int)
    for r in rows:
        if r["chi"] == 1 and r["b1"] == 0 and not r["tor"] and r["b2"] == 0:
            acyc[(r["Z"]["Fib5"], r["Z"]["Ver7"], r["nv"] >= 2)] += 1
    pr(f"## all acyclic chi = 1 polyhedra: {{(Z_Fib5, Z_Ver7, >=2 vertices): count}} = {dict(acyc)}")
    # 4. chi <= 0 with hom data: is Z a function of (chi, H, homs)?
    finer = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if r["chi"] <= 0 and r["homs"]:
            key = (r["chi"], r["b1"], tuple(r["tor"]), r["b2"], tuple(sorted(r["homs"].items())))
            finer[key][(r["Z"]["Fib5"], r["Z"]["Ver7"])].append(r["name"])
    pr("## chi <= 0 classes (homology + hom counts to Z2,Z3,S3,A4) with several Z values:")
    for key in sorted(finer):
        if len(finer[key]) > 1:
            pr(f"  {key}: " + "; ".join(f"{v}: {len(l)} e.g. {l[:3]}" for v, l in finer[key].items()))
    txt = "\n".join(out)
    print(txt)
    if a.out:
        with open(a.out, "w") as fh:
            fh.write(txt + "\n")
        js = a.out.rsplit(".", 1)[0] + ".json"
        with open(js, "w") as fh:
            json.dump([{k: v for k, v in r.items() if k != "zraw"} for r in rows], fh)


if __name__ == "__main__":
    main()
