#!/usr/bin/env python3
"""Round 31 `spines`: build, verify and evaluate special spines of the chirality candidates.

  python3 -B round31_spines_run.py build  [--only NAMES] [--out results/round31_spines_spines.json]
  python3 -B round31_spines_run.py eval   [--only NAMES] [--big F] [--points Fib5,Ver7,...]
                                          [--in results/round31_spines_spines.json]

build: for each candidate (r1, r2) with r1 a T(2,P) relator, an automorphism phi of F2 with
phi(r1) ~ (u^2 v^-P)^{+-1} is fixed by hand (checked here); FM strip sequences realising phi(r2) are
found by round31_spines_build.search_strips, the resolution of the P-fold line (fan vertex, flip
times) minimising the number of vertices is chosen, and the polyhedron is built.  Verification
(independent of the construction): the cellular presentation of the polyhedron is read off its
disk words (round27_nullsector_core.SP), Tietze-reduced to two generators by Q**-eliminations, an
automorphism taking one relator to u^2 v^-P is found by Whitehead reduction, and the other relator
is tested for conjugacy to phi(r2)^{+-1} in <u,v | u^2 = v^P> (normal forms in the amalgam).
eval: Fib5, Ver7+, (Ver11+, Ver13+ if at most --big 2-cells) and the Round 29/30 derived points,
each computed by two evaluators (round27 backtracking on disk words; round30 face pairing).
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round31_spines_build as B  # noqa: E402
from round27_nullsector_core import SP, statesum  # noqa: E402

ROOT = os.path.join(HERE, "..")

# name: (r1, r2, P, phi with x, y as words in u = 1, v = 2, note)
U = 1
V = 2
CANDS = {
    "C4":   ("xxxxyXy", "xyyyxYY", 5, {1: [V], 2: [V, -U]}, "C4 = F(4,1,3,2) up to eps_y; T(2,5)+T(2,5)"),
    "R107": ("xxxxyXy", "yyyyxYYYx", 5, {1: [V], 2: [V, -U]}, "F_3 = F(4,1,4,3) (R107 class); T(2,5)+T(2,7)"),
    "R137": ("xxxYXXY", "xyyxYYYYY", 5, {1: [V], 2: [U, -V, -V]}, "R137; T(2,5)+T(2,7)"),
    "U18a": ("xxxYXXY", "xyyyxYYYYYY", 5, {1: [V], 2: [U, -V, -V]}, "U18a; T(2,5)+T(2,9)"),
    "V20b": ("xxxxyXy", "yyyyyyxYYYYYx", 5, {1: [V], 2: [V, -U]}, "F_5 = F(4,1,6,5) (V20b class); T(2,5)+T(2,11)"),
    "V20c": ("xxxYXXY", "xyyyyxYYYYYYY", 5, {1: [V], 2: [U, -V, -V]}, "V20c; T(2,5)+T(2,11)"),
    "V22":  ("xxxxyXy", "yyyyyyyxYYYYYYx", 5, {1: [V], 2: [V, -U]}, "F_6 = F(4,1,7,6) (V22 class); T(2,5)+T(2,13)"),
    "F8":   ("xxxxyXy", "y" * 9 + "x" + "Y" * 8 + "x", 5, {1: [V], 2: [V, -U]}, "F(4,1,9,8); T(2,5)+T(2,17)"),
    "V20a": ("xxxxYXXXY", "xyyyxYYYYYY", 7, {1: [V], 2: [U, -V, -V, -V]}, "V20a; T(2,7)+T(2,9)"),
    # controls: acyclic, pi_1 = binary icosahedral group (order 120) for c = 1 mod 3
    "F4ctl": ("xxxxyXy", "yyyyyxYYYYx", 5, {1: [V], 2: [V, -U]}, "control F(4,1,5,4): H_1 = 0, |pi_1| = 120"),
    "F7ctl": ("xxxxyXy", "y" * 8 + "x" + "Y" * 7 + "x", 5, {1: [V], 2: [V, -U]}, "control F(4,1,8,7): H_1 = 0, |pi_1| = 120"),
}


def build_one(name, limit=400):
    r1, r2, P, phi, note = CANDS[name]
    r1uv = B.subst(B.parse(r1), phi)
    r2uv = B.subst(B.parse(r2), phi)
    torus = [1, 1] + [-2] * P
    assert B.cycred(r1uv) in [B.cycred(B.winv(torus))] or B.torus_conj_key(r1uv, P) == (0, ()), r1uv
    # phi(r1) must be conjugate to (u^2 v^-P)^{+-1} as a word: check by cyclic equality
    cw = B.cycred(r1uv)
    ok_r1 = any(cw == (t + t)[k:k + len(t)] for t in (B.cycred(torus), B.cycred(B.winv(torus)))
                for k in range(len(t))) if len(cw) == P + 2 else False
    t0 = time.time()
    sols, nodes = B.search_strips(P, r2uv, limit=limit)
    best = None
    for seq in sols:
        arcs = B.strip_arcs(P, list(seq))
        br = B.best_resolution(P, arcs)
        if br and (best is None or (br[0], seq) < (best[0], best[1])):
            best = (br[0], seq, br[1], br[2])
    Vb, seq, a, times = best
    arcs = B.strip_arcs(P, list(seq))
    faces, info = B.build_spine(P, arcs, fan_vertex=a, flip_times=times)
    S = SP(faces, name)
    res = B.verify_spine(faces, P, r2uv, SP)
    rec = dict(name=name, note=note, r1=r1, r2=r2, P=P, phi={str(k): B.wstr(v, "uv") for k, v in phi.items()},
               phi_r1_uv=B.wstr(r1uv, "uv"), phi_r1_is_torus_word=ok_r1, phi_r2_uv=B.wstr(r2uv, "uv"),
               n_strip_solutions=len(sols), strips=list(seq), fan_vertex=a, flip_times=[str(t) for t in times],
               gamma_uv=B.wstr(B.gamma_word(arcs, P), "uv"),
               V=S.nv, F=len(S.disks), chi=S.chi, homology=str(S.homology()), twisted=sum(map(bool, S.tw)),
               faces=faces, verify={k: v for k, v in res.items() if k not in ("cell_presentation", "tietze_log")},
               cell_presentation=res.get("cell_presentation"), tietze_log=res.get("tietze_log"),
               secs=round(time.time() - t0, 1))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["build", "eval", "reverify"])
    ap.add_argument("--only", default=None)
    ap.add_argument("--out", default=os.path.join(ROOT, "results", "round31_spines_spines.json"))
    ap.add_argument("--inp", default=os.path.join(ROOT, "results", "round31_spines_spines.json"))
    ap.add_argument("--big", type=int, default=10)
    ap.add_argument("--points", default="Fib5,Ver7,twisted,Fib5xVecZ2,Fib5xFib5,Ver11,Ver13")
    ap.add_argument("--maxF", type=int, default=99)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    names = a.only.split(",") if a.only else list(CANDS)
    if a.mode == "reverify":
        data = json.load(open(a.out))
        for nm in names:
            rec = data[nm]
            P = rec["P"]
            r2uv = B.parse(rec["phi_r2_uv"], "uv")
            res = B.verify_spine(rec["faces"], P, r2uv, SP, tries=3000)
            rec["verify"] = {k: v for k, v in res.items() if k not in ("cell_presentation", "tietze_log")}
            rec["cell_presentation"] = res.get("cell_presentation")
            rec["tietze_log"] = res.get("tietze_log")
            print("%-6s verified=%s attempts=%s rels2=%s auto=%s" % (nm, res["ok"], res.get("attempts"),
                                                                    res.get("rels2"), res.get("auto")), flush=True)
            json.dump(data, open(a.out, "w"), indent=0)
        return
    if a.mode == "build":
        data = {}
        if os.path.exists(a.out):
            data = json.load(open(a.out))
        for nm in names:
            rec = build_one(nm)
            data[nm] = rec
            print("%-6s P=%d strips=%s fan=%d V=%d F=%d chi=%d H=%s tw=%d verified=%s (attempts %s) rels2=%s %.1fs"
                  % (nm, rec["P"], "".join(map(str, rec["strips"])), rec["fan_vertex"], rec["V"], rec["F"],
                     rec["chi"], rec["homology"], rec["twisted"], rec["verify"]["ok"],
                     rec["verify"].get("attempts"), rec["verify"].get("rels2"), rec["secs"]), flush=True)
            json.dump(data, open(a.out, "w"), indent=0)
        return
    # eval
    import round30_nullsector_lib as L
    from round30_nullsector_ac import points
    from round25_statesum_core import ABALONE, BING
    pts_all = points()
    want = a.points.split(",")
    pts = {k: pts_all[k] for k in want}
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    refs = [("V2_2_thick", small[2]["matveev"]), ("Bing", BING), ("abalone", ABALONE)]
    data = json.load(open(a.inp))
    out = {"ref": {}, "spines": {}}

    def ev(nm, disks, big):
        S = SP(disks, nm)
        fp = L.facepairing_from_disks(disks)
        rec = dict(V=S.nv, F=len(S.disks), chi=S.chi, homology=str(S.homology()), twisted=sum(map(bool, S.tw)),
                   fp_twisted=sum(map(bool, fp.tw)), Z={}, Z2={}, secs={})
        for k, pt in pts.items():
            if k in ("Ver11", "Ver13") and len(S.disks) > big:
                continue
            t0 = time.time()
            z1 = statesum(S, pt)
            z2 = fp.statesum(pt)
            rec["Z"][k] = pt.F.fmt(z1)
            rec["Z2"][k] = pt.F.fmt(z2)
            rec["secs"][k] = round(time.time() - t0, 2)
            print("   %s %s: %s / %s (%.1fs)" % (nm, k, rec["Z"][k], rec["Z2"][k], rec["secs"][k]), flush=True)
        rec["evaluators_agree"] = rec["Z"] == rec["Z2"]
        return rec
    for nm, d in refs:
        out["ref"][nm] = ev(nm, d, 99)
        print("ref", nm, out["ref"][nm]["Z"], flush=True)
    b3 = out["ref"]["V2_2_thick"]["Z"]
    for nm in names:
        if nm not in data:
            continue
        rec0 = data[nm]
        if rec0["F"] > a.maxF:
            continue
        rec = ev(nm, rec0["faces"], a.big)
        rec["equal_B3"] = {k: v == b3[k] for k, v in rec["Z"].items()}
        rec["verified_spine"] = rec0["verify"]["ok"]
        out["spines"][nm] = rec
        print("%-6s V=%d F=%d H=%s tw=%d Z=%s  =B3: %s  agree=%s  verified=%s" % (
            nm, rec["V"], rec["F"], rec["homology"], rec["twisted"], rec["Z"], all(rec["equal_B3"].values()),
            rec["evaluators_agree"], rec["verified_spine"]), flush=True)
        if a.json:
            json.dump(out, open(a.json, "w"), indent=1)
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
