"""Round 32 (stable): iterated descent by Matveev/King moves.

From a spine P, run the breadth-first search of round32_stable_moves.search with slack 1 (then 2) and
target V(P) - 1; when a polyhedron with fewer vertices is found, re-validate the path (round27 SP reading:
V, F, chi, homology, twisted cells, Fib5, Ver7 along the path), continue from it, and stop when no
improvement is found within the caps, or when a B^3 spine (abalone or Bing's house) is reached.
Every stage is written to the JSON (moves, the Matveev code of the start and end polyhedron).

usage: round32_stable_descent.py --spine R107 [--kinds T,Tinv,N,Ninv] [--tl1 240 --tl2 400] --json OUT
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round32_stable_moves import poly_from_faces, search, check_path, invariants, canon  # noqa: E402
from round25_statesum_core import ABALONE, BING  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spine", default="R107")
    ap.add_argument("--inp", default=os.path.join(ROOT, "results", "round31_spines_spines.json"))
    ap.add_argument("--kinds", default="T,Tinv,N,Ninv")
    ap.add_argument("--tl1", type=int, default=240)
    ap.add_argument("--tl2", type=int, default=400)
    ap.add_argument("--maxslack", type=int, default=2)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    data = json.load(open(a.inp))
    P = poly_from_faces(data[a.spine]["faces"])
    kinds = a.kinds.split(",")
    b3 = {canon(poly_from_faces(ABALONE)): "abalone", canon(poly_from_faces(BING)): "Bing"}
    rec = dict(spine=a.spine, kinds=kinds, start=invariants(P), start_faces=P.matveev_code(), stages=[],
               bounds=[])
    t0 = time.time()
    print("%s: %s" % (a.spine, invariants(P)), flush=True)
    while True:
        if canon(P) in b3:
            rec["reached"] = b3[canon(P)]
            print("reached the B^3 spine %s" % b3[canon(P)], flush=True)
            break
        improved = False
        for slack in range(1, a.maxslack + 1):
            tl = a.tl1 if slack == 1 else a.tl2
            status, info = search(P, slack, kinds, target_V=P.V - 1, timelimit=tl,
                                  log=lambda s: None)
            print("  from V=%d slack %d: status=%s states=%d minV=%d (%.0fs)"
                  % (P.V, slack, status, info["states"], info["minV"], info["secs"]), flush=True)
            if info["minV"] < P.V:
                rows = check_path(P, info["path"], info["polys"])
                for r in rows:
                    print("     ", r, flush=True)
                Q = info["best"]
                rec["stages"].append(dict(fromV=P.V, toV=Q.V, slack=slack, states=info["states"],
                                          secs=info["secs"], path=rows, faces_from=P.matveev_code(),
                                          faces_to=Q.matveev_code(), inv_to=invariants(Q)))
                P = Q
                improved = True
                break
            rec["bounds"].append(dict(V=P.V, slack=slack, status=status, states=info["states"],
                                      secs=info["secs"], faces=P.matveev_code()))
        json.dump(rec, open(a.json, "w"), indent=1)
        if not improved:
            break
    rec["final"] = invariants(P)
    rec["final_faces"] = P.matveev_code()
    rec["secs"] = round(time.time() - t0, 1)
    json.dump(rec, open(a.json, "w"), indent=1)
    print("final: %s after %d stages (%.0fs)%s" % (invariants(P), len(rec["stages"]), time.time() - t0,
                                                   ("; reached " + rec["reached"]) if "reached" in rec else ""),
          flush=True)


if __name__ == "__main__":
    main()
