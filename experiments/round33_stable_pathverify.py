#!/usr/bin/env python3
"""Round 33 `stable`: independent verification of a move path written by round33_stable_mm (search/descend --path).

The path file lists polyhedra in slot encoding, named stepK_KIND (KIND = move producing step K).  For every
step P -> Q (kind k) this script, using only Round 25/27/31/32 Python code:
  * validates P and Q as special polyhedra (round25 Poly.validate) and re-reads them with Round 27's SP
    (chi = 1, H1 = H2 = 0);
  * confirms the step in BOTH directions: Q is among the k-moves of P and P among the opposite moves of Q
    (forward moves with all 24 / 6 slot orderings as in round32_stable_pathcheck.all_forward; inverse moves by
    round32_stable_moves.inverse_moves), up to isomorphism (round32 canon);
then applies Round 31's certifier verify_spine (round31_spines_build; Proposition 1.3 of round-31-spines) to the
first and the last polyhedron against the presentation of --cand, and reports whether the last one is a B^3
spine (abalone, Bing).  Optionally (--json) writes the Matveev codes of start and end.

  python3 -B round33_stable_pathverify.py PATHFILE --cand R107 [--json OUT] [--every K]
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round25_kingtv_core import Poly  # noqa: E402
from round32_stable_moves import canon, inverse_moves, invariants, poly_from_faces  # noqa: E402
from round32_stable_pathcheck import all_forward  # noqa: E402
from round27_nullsector_core import SP  # noqa: E402


def read_path(fn):
    out = []
    lines = open(fn).read().split("\n")
    i = 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        name, V = lines[i].split()
        V = int(V)
        partner, perm = [], []
        for h in range(4 * V):
            row = list(map(int, lines[i + 1 + h].split()))
            partner.append(row[0])
            perm.append({s: t for s, t in zip(range(4), row[1:]) if t != -1})
        out.append((name, Poly(V, partner, perm)))
        i += 1 + 4 * V
    return out


def certify(faces, cand):
    import round31_spines_build as B
    r31 = json.load(open(os.path.join(ROOT, "results", "round31_spines_spines.json")))[cand]
    r2uv = B.parse(r31["phi_r2_uv"], "uv")
    return B.verify_spine(faces, r31["P"], r2uv, SP, tries=3000)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--cand", required=True)
    ap.add_argument("--json", default=None)
    ap.add_argument("--nocert", action="store_true")
    a = ap.parse_args()
    steps = read_path(a.path)
    from round25_statesum_core import ABALONE, BING
    b3 = {canon(poly_from_faces(ABALONE)): "abalone", canon(poly_from_faces(BING)): "Bing"}
    nok = 0
    for k in range(len(steps)):
        nm, Q = steps[k]
        Q.validate()
        S = SP(Q.matveev_code())
        assert S.chi == 1 and S.homology() == (0, [], 0), "step %d not acyclic" % k
        if k == 0:
            continue
        P = steps[k - 1][1]
        kind = nm.split("_", 1)[1]
        cP, cQ = canon(P), canon(Q)
        if kind in ('T', 'N', 'L'):
            fw = cQ in set(canon(R) for R in all_forward(P, kind))
            bw = cP in set(canon(R) for _, R in inverse_moves(Q, kind + 'inv'))
        else:
            fw = cQ in set(canon(R) for _, R in inverse_moves(P, kind))
            bw = cP in set(canon(R) for R in all_forward(Q, kind[0]))
        assert fw and bw, "step %d (%s) not confirmed: forward %s backward %s" % (k, kind, fw, bw)
        nok += 1
    P0, PE = steps[0][1], steps[-1][1]
    print("path: %d moves, every step confirmed in both directions; V %d -> %d; kinds %s"
          % (nok, P0.V, PE.V, " ".join(nm.split("_", 1)[1] for nm, _ in steps[1:])), flush=True)
    end_b3 = b3.get(canon(PE))
    print("end polyhedron: %s%s" % (invariants(PE), ("; B^3 spine " + end_b3) if end_b3 else ""), flush=True)
    rec = dict(path=a.path, cand=a.cand, moves=nok, startV=P0.V, endV=PE.V,
               kinds=[nm.split("_", 1)[1] for nm, _ in steps[1:]], start_faces=P0.matveev_code(),
               end_faces=PE.matveev_code(), end_inv=invariants(PE), end_b3=end_b3)
    if not a.nocert:
        for lab, X in (("start", P0), ("end", PE)):
            res = certify(X.matveev_code(), a.cand)
            print("Round 31 certifier on %s (V=%d): verified=%s attempts=%s rels2=%s auto=%s"
                  % (lab, X.V, res["ok"], res.get("attempts"), res.get("rels2"), res.get("auto")), flush=True)
            rec["cert_" + lab] = bool(res["ok"])
    if a.json:
        json.dump(rec, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
