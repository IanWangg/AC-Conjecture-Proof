#!/usr/bin/env python3
"""Round 30 `nullsector` (report §3): pure-null state sums on AC-relevant special polyhedra.

  python3 -B round30_nullsector_ac.py [--ym N] [--nrand K] [--tets a,b] [--seed S] [--big F]
         [--gap] [--json out.json]

Points: Fib5, Ver7+, Ver11+, Ver13+ (Round 27), the Round 29 twisted component in its exact form
T_{tau g}(Fib5 x VecZ2) (report §1), Fib5 x VecZ2 and Fib5 x Fib5.
Polyhedra:
  * the B^3 spines V2_2_thick (2 vertices), Bing's house, the abalone (reference values);
  * the Fagan-McCammond spines Y_{2n+1} of AK(n), n = 1..N (round25_kingtv_ym.build_Y);
  * random special polyhedra from face pairings (all six gluing maps) with chi = 1, H_1 = 0 and at
    least one twisted 2-cell (so not a spine of a 3-manifold); with --gap, pi_1 = 1 is proved by
    GAP's Tietze simplification when it reaches the trivial presentation.
Every state sum is computed twice: round27_nullsector_core.statesum on the disk words, and
FacePairing.statesum on the face pairing read off the disk words by facepairing_from_disks
(independent corner tracing, cells, twistedness and vertex colourings).  Ver11+/Ver13+ only on
polyhedra with at most --big 2-cells.
"""
import argparse
import json
import os
import random
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round29_fourlabel_points as P29  # noqa: E402
from round27_nullsector_core import SP, fib5_point, ver7_point, statesum  # noqa: E402
from round27_nullsector_verp import verp_point  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402
from round25_statesum_core import ABALONE, BING  # noqa: E402
import round25_kingtv_ym as YM  # noqa: E402
from round25_kingtv_data import FM_Y7  # noqa: E402

ROOT = os.path.join(HERE, "..")


def points():
    pts = {}
    pts["Fib5"] = fib5_point(w1=1, sgn=1)
    pts["Ver7"] = ver7_point()
    A = fib5_point(w1=3, sgn=1)
    prod = L.relabel(P29.product_pt(A, P29.vecz2_pt(A.F, 1, 1)), (0, 1, 3, 2))
    pts["twisted"] = L.grading_twist(prod, [1, 2], [2])
    pts["Fib5xVecZ2"] = prod
    pts["Fib5xFib5"] = P29.product_pt(fib5_point(w1=1, sgn=1), fib5_point(w1=1, sgn=1))
    pts["Ver11"] = verp_point(11)
    pts["Ver13"] = verp_point(13)
    return pts


BIG = ("Ver11", "Ver13")


def gap_trivial(pres_list, timeout=600):
    """pres_list: list of (ngens, rels); returns list of True (Tietze reaches 0 generators) / False."""
    lines = []
    for ng, rels in pres_list:
        if ng == 0:
            lines.append('Print("R 0\\n");')
            continue
        rs = []
        for r in rels:
            if not r:
                continue
            rs.append("*".join(("f.%d" % x) if x > 0 else ("f.%d^-1" % (-x)) for x in r))
        lines.append("f := FreeGroup(%d);; G := f / [%s];; H := SimplifiedFpGroup(G);; "
                     "Print(\"R \", Length(GeneratorsOfGroup(H)), \"\\n\");" % (ng, ", ".join(rs) if rs else ""))
    src = "\n".join(lines) + "\nQUIT;\n"
    path = os.environ.get("TMPDIR", "/tmp") + "/r30_nullsector_gap_%d.g" % os.getpid()
    open(path, "w").write(src)
    try:
        out = subprocess.run(["gap", "-q", "-o", "2g", path], capture_output=True, text=True, timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        return [None] * len(pres_list)
    res = [ln.split()[1] == "0" for ln in out.splitlines() if ln.startswith("R ")]
    if len(res) != len(pres_list):
        return [None] * len(pres_list)
    return res


def evaluate(nm, disks, pts, big, rec):
    S = SP(disks, nm)
    fp = L.facepairing_from_disks(disks)
    h = S.homology()
    rec.update(nm=nm, V=S.nv, F=len(S.disks), chi=S.chi, homology=str(h), twisted=sum(map(bool, S.tw)),
               fp_twisted=sum(map(bool, fp.tw)))
    vals = {}
    agree = True
    for k, pt in pts.items():
        if k in BIG and len(S.disks) > big:
            continue
        t0 = time.time()
        z1 = statesum(S, pt)
        z2 = fp.statesum(pt)
        if z1 != z2:
            agree = False
        vals[k] = pt.F.fmt(z1)
        rec.setdefault("secs", {})[k] = round(time.time() - t0, 2)
    rec["Z"] = vals
    rec["evaluators_agree"] = agree
    return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ym", type=int, default=8)
    ap.add_argument("--nrand", type=int, default=200)
    ap.add_argument("--tets", default="3,7")
    ap.add_argument("--seed", type=int, default=3030)
    ap.add_argument("--big", type=int, default=10)
    ap.add_argument("--gap", action="store_true")
    ap.add_argument("--seq", type=int, default=0, help="all trefoil+disc strip sequences of odd length <= SEQ")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    pts = points()
    out = {"ref": [], "Y": [], "rand": [], "seq": []}
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    refs = [("V2_2_thick", small[2]["matveev"]), ("Bing", BING), ("abalone", ABALONE)]
    for nm, d in refs:
        rec = {}
        evaluate(nm, d, pts, 99, rec)
        out["ref"].append(rec)
        print("ref", rec["nm"], rec["Z"], "agree", rec["evaluators_agree"], flush=True)
    b3 = out["ref"][0]["Z"]
    # Fagan-McCammond spines of AK(n)
    relab = None
    for rl in [(0, 1, 2), (0, 2, 1)]:
        if YM.same_faces(YM.build_Y(3, rl)[0], FM_Y7):
            relab = rl
    pres = []
    for n in range(1, a.ym + 1):
        faces, sig = YM.build_Y(n, relab)
        rec = {"n": n}
        S = evaluate("Y%d" % (2 * n + 1), faces, pts, a.big, rec)
        rec["equal_B3"] = {k: v == b3[k] for k, v in rec["Z"].items()}
        pres.append(S.presentation())
        out["Y"].append(rec)
        print("Y%d (AK(%d)) V=%d F=%d chi=%d H=%s tw=%d  Z=%s  =B3: %s  agree=%s  secs=%s" % (
            2 * n + 1, n, rec["V"], rec["F"], rec["chi"], rec["homology"], rec["twisted"], rec["Z"],
            all(rec["equal_B3"].values()), rec["evaluators_agree"], rec["secs"]), flush=True)
    if a.gap:
        triv = gap_trivial(pres)
        for rec, t in zip(out["Y"], triv):
            rec["pi1_trivial_tietze"] = t
        print("Y_m: pi_1 trivial by Tietze:", triv, flush=True)
    # trefoil spine + one disc, all strip sequences (FM construction generalised)
    if a.seq:
        import itertools
        seqs = []
        seen = set()
        for m in range(3, a.seq + 1, 2):
            for sig in itertools.product(range(3), repeat=m):
                try:
                    faces = L.build_trefoil_disc(list(sig))
                except ValueError:
                    continue
                key = tuple(sorted(L.canon_cyclic(d) for d in faces))
                if key in seen:
                    continue
                seen.add(key)
                S = SP(faces, "s")
                seqs.append((list(sig), faces, S.presentation(), S.homology()))
        triv = gap_trivial([q[2] for q in seqs]) if a.gap else [None] * len(seqs)
        nbad = 0
        for (sig, faces, prs, hom), t in zip(seqs, triv):
            rec = {"seq": "".join(map(str, sig)), "pi1_trivial_tietze": t}
            evaluate("seq", faces, pts, a.big, rec)
            rec["equal_B3"] = {k: v == b3[k] for k, v in rec["Z"].items()}
            if hom == (0, [], 0) and not all(rec["equal_B3"].values()):
                nbad += 1
                print("  DIFFERENCE", rec, flush=True)
            out["seq"].append(rec)
        nac = sum(1 for r in out["seq"] if r["homology"] == "(0, [], 0)")
        ntr = sum(1 for r in out["seq"] if r["pi1_trivial_tietze"])
        nag = sum(1 for r in out["seq"] if r["evaluators_agree"])
        nbig = sum(1 for r in out["seq"] if "Ver11" in r["Z"])
        print("trefoil+disc: %d distinct polyhedra (lengths 3..%d), %d acyclic, %d with pi_1 = 1 proved by Tietze, "
              "%d with Ver11/Ver13, %d acyclic ones differ from B^3, evaluators agree on %d"
              % (len(out["seq"]), a.seq, nac, ntr, nbig, nbad, nag), flush=True)
        out["seq_summary"] = dict(n=len(out["seq"]), acyclic=nac, pi1_trivial=ntr, with_big=nbig, differ=nbad,
                                  evaluators_agree=nag)
    # random contractible non-thickenable special polyhedra from face pairings
    rng = random.Random(a.seed)
    lo, hi = map(int, a.tets.split(","))
    cand = []
    tries = 0
    seen = set()
    while len(cand) < a.nrand and tries < 2000000:
        tries += 1
        n = rng.randint(lo, hi)
        pair = L.random_face_pairing(n, rng)
        if not L.connected(n, pair):
            continue
        fp = L.FacePairing(n, pair)
        if fp.chi != 1 or not any(fp.tw):
            continue
        S = SP(fp.disks, "r")
        b1, tors, b2 = S.homology()
        if b1 or tors or b2:
            continue
        key = tuple(sorted(L.canon_cyclic(d) for d in fp.disks))
        if key in seen:
            continue
        seen.add(key)
        cand.append((n, fp.disks, S.presentation()))
    print("random: %d acyclic non-thickenable candidates after %d face pairings" % (len(cand), tries), flush=True)
    triv = gap_trivial([c[2] for c in cand]) if a.gap else [None] * len(cand)
    nbad = 0
    nagree = 0
    for (n, disks, prs), t in zip(cand, triv):
        rec = {"tets": n, "disks": disks, "pi1_trivial_tietze": t}
        evaluate("rand", disks, pts, a.big, rec)
        rec["equal_B3"] = {k: v == b3[k] for k, v in rec["Z"].items()}
        if not all(rec["equal_B3"].values()):
            nbad += 1
            print("  DIFFERENCE", rec, flush=True)
        nagree += rec["evaluators_agree"]
        out["rand"].append(rec)
    ntriv = sum(1 for r in out["rand"] if r["pi1_trivial_tietze"])
    nbig = sum(1 for r in out["rand"] if "Ver11" in r["Z"])
    print("random: %d polyhedra (%d with pi_1 = 1 proved by Tietze; %d also with Ver11, Ver13), "
          "%d differ from B^3, evaluators agree on %d" % (len(out["rand"]), ntriv, nbig, nbad, nagree), flush=True)
    out["summary"] = dict(n_rand=len(out["rand"]), n_pi1_trivial=ntriv, n_with_big=nbig, n_differ=nbad,
                          n_evaluators_agree=nagree, tries=tries)
    if a.json:
        json.dump(out, open(a.json, "w"))


if __name__ == "__main__":
    main()
