#!/usr/bin/env python3
"""Round 25 kingtv: evaluate tv_F on the test polyhedra.

  python3 round25_kingtv_eval.py <colourset> <gbfile> <workdir> [--char p] [--moves k]

For every polyhedron (FM's Y7, the acyclic special polyhedra with <= 2 vertices, King's lens
spaces, and polyhedra obtained by random T, N, L~ moves) computes King's state sum TV_F and its
normal form modulo the Groebner basis in <gbfile> (Singular format, ring as in the pipeline).
Prints normal forms grouped by value.
"""
import argparse
import json
import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round25_kingtv_core import (VarTable, state_sum, from_matveev, poly_to_singular, move_T, move_N,
                                 move_L, PolyError, SLOTS)
from round25_kingtv_data import FM_Y7, KING_L72, KING_L83
from round25_kingtv_pipeline import colourset

HERE = os.path.dirname(os.path.abspath(__file__))


def load_polys(include_lens=True):
    out = [("Y7_AK3_FM", from_matveev(FM_Y7))]
    with open(os.path.join(HERE, '..', 'results', 'round25_kingtv_small_polyhedra.json')) as fh:
        small = json.load(fh)
    for i, d in enumerate(small):
        tag = "V%d_%d_%s" % (d["V"], i, "thick" if d["n_twisted"] == 0 else "tw%d" % d["n_twisted"])
        out.append((tag, from_matveev(d["matveev"])))
    ympath = os.path.join(HERE, '..', 'results', 'round25_kingtv_ym_surfaces.json')
    if os.path.exists(ympath):
        with open(ympath) as fh:
            ym = json.load(fh)
        for nm in ("Y3", "Y5", "Y9"):
            out.append(("%s_AK%d_FM" % (nm, ym[nm]["n"]), from_matveev(ym[nm]["matveev"])))
    torpath = os.path.join(HERE, '..', 'results', 'round25_kingtv_torsion_polyhedra.json')
    if os.path.exists(torpath):
        with open(torpath) as fh:
            tor = json.load(fh)
        for d in tor:
            out.append(("C%d_H1_%s_tw%d" % (d["V"], "x".join(str(t) for t in d["H1_torsion"]), d["n_twisted"]),
                        from_matveev(d["matveev"])))
    if include_lens:
        out.append(("L72_King", from_matveev(KING_L72)))
        out.append(("L83_King", from_matveev(KING_L83)))
    return out


def random_moves(P, k, rng, kinds=('T', 'N', 'L'), maxV=9):
    hist = []
    for _ in range(k):
        for _attempt in range(50):
            kind = rng.choice(kinds)
            try:
                if kind == 'T':
                    h = rng.randrange(4 * P.V)
                    if P.partner[h] // 4 == h // 4:
                        continue
                    others = [s for s in SLOTS if s != h % 4]
                    rng.shuffle(others)
                    Q = move_T(P, h, others)
                else:
                    if P.V + (1 if kind == 'N' else 2) > maxV:
                        continue
                    v = rng.randrange(P.V)
                    order = list(SLOTS)
                    rng.shuffle(order)
                    Q = move_N(P, v, order) if kind == 'N' else move_L(P, v, order)
            except PolyError:
                continue
            if Q.V > maxV:
                continue
            hist.append(kind)
            P = Q
            break
    return P, hist


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('gbfile')
    ap.add_argument('workdir')
    ap.add_argument('--char', type=int, default=0)
    ap.add_argument('--moves', type=int, default=0)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--maxV', type=int, default=8)
    ap.add_argument('--nomoved', type=int, default=6)
    ap.add_argument('--json', default=None)
    args = ap.parse_args()
    F = colourset(args.colourset)
    VT = VarTable(F)
    names = VT.names()
    polys = load_polys()
    rng = random.Random(args.seed)
    if args.moves:
        base = [p for p in polys if p[0].startswith('V2_') or p[0].startswith('Y7') or p[0].startswith('L')]
        extra = []
        for nm, P in base[:args.nomoved]:
            for rep in range(2):
                Q, hist = random_moves(P, args.moves, rng, maxV=args.maxV)
                # invariants must be preserved
                assert Q.euler() == P.euler()
                assert Q.homology() == P.homology(), (nm, hist)
                extra.append(("%s+%s" % (nm, "".join(hist)), Q))
        polys += extra
    sums = {}
    info = {}
    for nm, P in polys:
        if len(P.faces()) > 12 and len(F.labels) > 2:
            continue
        TV = state_sum(P, VT)
        sums[nm] = poly_to_singular(TV, names)
        info[nm] = {"V": P.V, "chi": P.euler(), "twisted": sum(P.twisted()), "terms": len(TV)}
    with open(args.gbfile) as fh:
        gb = fh.read().strip()
    script = ["option(redSB); option(redTail);",
              "ring r = %d, (%s), dp;" % (args.char, ",".join(names)),
              "ideal G = " + gb + ";", "attrib(G,\"isSB\",1);"]
    order = list(sums)
    for nm in order:
        script.append("poly p = %s;" % sums[nm])
        script.append('print("@@%s"); print(reduce(p,G));' % nm)
    script.append("quit;")
    path = os.path.join(args.workdir, "eval_%s.sing" % args.colourset)
    with open(path, 'w') as fh:
        fh.write("\n".join(script) + "\n")
    out = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True).stdout
    nf = {}
    cur = None
    for line in out.splitlines():
        if line.startswith("@@"):
            cur = line[2:]
            nf[cur] = ""
        elif cur is not None:
            nf[cur] += line.strip()
    groups = {}
    for nm in order:
        groups.setdefault(nf.get(nm, "?"), []).append(nm)
    for val, nms in groups.items():
        print("NF =", val)
        for nm in nms:
            print("     ", nm, info[nm])
    if args.json:
        with open(args.json, 'w') as fh:
            json.dump({"colourset": args.colourset, "labels": [str(x) for x in F.labels],
                       "char": args.char, "normal_forms": nf, "info": info,
                       "variables": names,
                       "W_classes": {"W%d" % i: F.class_name(k) for i, k in enumerate(VT.Wclasses)}},
                      fh, indent=1)
