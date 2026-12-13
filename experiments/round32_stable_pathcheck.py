"""Round 32 (stable): re-check a descent certificate of round32_stable_descent.py move by move.

For every stage the (deterministic) search is re-run from the stored start polyhedron to recover the
intermediate polyhedra; the stored start/end Matveev codes must be reproduced.  Then every step P -> Q is
confirmed by the code path of the OPPOSITE direction:
  * a forward step (T, N, L) is confirmed by finding Q -> P among the inverse moves of Q (pattern
    matching of the right-hand configuration);
  * an inverse step (Tinv, Ninv, Linv) is confirmed by finding P among the forward moves of Q (Round 25
    move_T / move_N / move_L, all slot orderings), up to isomorphism (canonical form).
Every polyhedron is validated as a special polyhedron (Poly.validate) and re-read by Round 27's SP
(Euler characteristic, homology).  Consecutive stages must chain (end of one = start of the next, up to
isomorphism).

usage: round32_stable_pathcheck.py results/round32_stable_descent_R107.json
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round32_stable_moves import (poly_from_faces, search, canon, unpack, inverse_moves,  # noqa: E402
                                  invariants)
import round25_kingtv_core as K  # noqa: E402
from round27_nullsector_core import SP  # noqa: E402


def all_forward(P, kind):
    """all forward moves of the given kind, every slot ordering (no coset reduction)."""
    import itertools
    out = []
    if kind == 'T':
        for h in range(4 * P.V):
            u, w = h // 4, P.partner[h] // 4
            if u == w:
                continue
            others = [s for s in range(4) if s != h % 4]
            for order in itertools.permutations(others):
                try:
                    out.append(K.move_T(P, h, order))
                except Exception:
                    pass
    else:
        f = K.move_N if kind == 'N' else K.move_L
        for v in range(P.V):
            for order in itertools.permutations(range(4)):
                try:
                    out.append(f(P, v, order))
                except Exception:
                    pass
    return out


def main(path):
    rec = json.load(open(path))
    kinds = rec["kinds"]
    prev_end = None
    nsteps = 0
    for si, st in enumerate(rec["stages"]):
        P0 = poly_from_faces(st["faces_from"])
        if prev_end is not None:
            assert canon(P0) == prev_end, "stage %d does not start where the previous one ended" % si
        status, info = search(P0, st["slack"], kinds, target_V=P0.V - 1, timelimit=10 ** 6, log=lambda s: None)
        Qend = info["best"]
        assert canon(Qend) == canon(poly_from_faces(st["faces_to"])), "stage %d end not reproduced" % si
        chain = [P0] + [unpack(info["polys"][c]) for _, c in info["path"]]
        moves = [m for m, _ in info["path"]]
        for k, m in enumerate(moves):
            P, Q = chain[k], chain[k + 1]
            for X in (P, Q):
                X.validate()
                S = SP(X.matveev_code())
                assert S.chi == 1 and S.homology() == (0, [], 0), "polyhedron not acyclic"
            kind = m[0]
            if kind in ('T', 'N', 'L'):
                ok = canon(P) in set(canon(R) for _, R in inverse_moves(Q, kind + 'inv'))
            else:
                ok = canon(P) in set(canon(R) for R in all_forward(Q, kind[0]))
            assert ok, "stage %d step %d (%s) not confirmed" % (si, k, kind)
            nsteps += 1
        print("stage %d: V %d -> %d, %d moves %s, every step confirmed by the opposite direction"
              % (si, P0.V, Qend.V, len(moves), [m[0] for m in moves]), flush=True)
        prev_end = canon(Qend)
    print("certificate OK: %d stages, %d moves, from %s to %s%s" % (
        len(rec["stages"]), nsteps, rec["start"], invariants(poly_from_faces(rec["final_faces"]))
        if "final_faces" in rec else "?", ("; end = " + rec["reached"]) if "reached" in rec else ""))


if __name__ == "__main__":
    main(sys.argv[1])
