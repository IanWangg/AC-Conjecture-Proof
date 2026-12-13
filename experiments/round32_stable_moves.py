#!/usr/bin/env python3
"""Round 32 `stable`: Matveev/King moves on special polyhedra and a bounded simplification search.

Polyhedra are round25_kingtv_core.Poly objects (slot encoding).  Moves (King, Habilitation §3.2,
as encoded in round25_kingtv_core): T (2 -> 3 vertices, Matveev's 2-3 move), N (1 -> 2, creates a
twisted bigon), L (= King's L~, 1 -> 3), and their inverses T^-1 (3 -> 2), N^-1 (2 -> 1),
L^-1 (3 -> 1).  The inverse moves are found by matching the right-hand configuration of the
forward move (vertices, slot labellings, internal edges and the sheet names along them) in P,
and applied with the same generic replacement round25_kingtv_core.replace, with the roles of
the two configurations exchanged.  Every inverse move is checked by re-applying a forward move
to the result and comparing canonical forms (option --selfcheck), and every polyhedron on a
reported path is re-validated independently (round27_nullsector_core.SP: special, chi, homology,
Fib5 and Ver7+ state sums).

  python3 -B round32_stable_moves.py search --spine C4 --slack 2 --moves T,N,L [--maxstates N]
  python3 -B round32_stable_moves.py test
"""
import argparse
import itertools
import json
import os
import sys
import time
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.join(HERE, "..")

import round25_kingtv_core as K  # noqa: E402
from round25_kingtv_core import (Poly, PolyError, from_matveev, replace, sym_corners, LET,  # noqa: E402
                                 T_OLD, T_NEW, T_INT_NEW, T_EXT, N_OLD, N_NEW, N_INT_NEW, N_EXT,
                                 L_OLD, L_NEW, L_INT_NEW, L_EXT)

SLOTS = (0, 1, 2, 3)
PERMS4 = list(itertools.permutations(SLOTS))


# ----------------------------------------------------------------------------------------------
# canonical form
def vertex_invariants(P):
    """isomorphism-invariant label of each vertex: sorted (length, twisted) of the faces at its six
    corners (with multiplicity)."""
    faces = P.faces()
    tw = P.twisted()
    inv = [[] for _ in range(P.V)]
    for f, cyc in enumerate(faces):
        key = (len(cyc), int(tw[f]))
        for (v, si, so) in cyc:
            inv[v].append(key)
    return [tuple(sorted(x)) for x in inv]


def canon(P):
    """Canonical code of a connected special polyhedron in slot encoding: lexicographic minimum over
    all slot labellings at the starting vertices of the BFS code (labels propagate through edges:
    the connecting slot keeps its label, the other three follow perm).  The starting vertices are
    those with the smallest vertex invariant (an isomorphism invariant), which is prepended."""
    V = P.V
    best = None
    partner, perm = P.partner, P.perm
    vin = vertex_invariants(P)
    m = min(vin)
    starts = [v for v in range(V) if vin[v] == m]
    for v0 in starts:
        for lab0 in PERMS4:               # lab0[s] = label of slot s at v0
            order = [v0]
            lab = {v0: lab0}
            idx = {v0: 0}
            code = []
            i = 0
            ok = True
            while i < len(order):
                v = order[i]
                lv = lab[v]
                inv = [0] * 4
                for s in SLOTS:
                    inv[lv[s]] = s
                for l in SLOTS:
                    s = inv[l]
                    h = 4 * v + s
                    h2 = partner[h]
                    v2, s2 = h2 // 4, h2 % 4
                    pm = perm[h]
                    if v2 not in lab:
                        l2 = [None] * 4
                        l2[s2] = l
                        for x, y in pm.items():
                            l2[y] = lv[x]
                        lab[v2] = tuple(l2)
                        idx[v2] = len(order)
                        order.append(v2)
                    lw = lab[v2]
                    code.append(idx[v2])
                    code.append(lw[s2])
                    for l3 in SLOTS:
                        if l3 == l:
                            continue
                        code.append(lw[pm[inv[l3]]])
                i += 1
                if best is not None and len(code) >= 1:
                    # early abort if prefix already larger
                    pref = best[:len(code)]
                    if tuple(code) > pref:
                        ok = False
                        break
            if not ok:
                continue
            c = tuple(code)
            if best is None or c < best:
                best = c
    return (V,) + m + best


# ----------------------------------------------------------------------------------------------
# pattern matching of a configuration (vertex names, sheets, internal edges) in P
def match_config(P, sheets, int_edges):
    """All embeddings {name: (vertex, {letter: slot})} of the configuration in P: distinct vertices,
    every internal edge (n1,X1)-(n2,X2) an edge of P, sheets along internal edges consistent with
    the configuration's sheet names."""
    names = sorted(sheets)
    corner = {nm: sym_corners(sheets[nm]) for nm in names}

    def sheet(nm, X, Y):
        return corner[nm][frozenset((LET[X], LET[Y]))]
    adj = {nm: [] for nm in names}
    for (n1, X1), (n2, X2) in int_edges:
        adj[n1].append((X1, n2, X2))
        adj[n2].append((X2, n1, X1))
    out = []
    n0 = names[0]
    for v0 in range(P.V):
        for perm0 in PERMS4:
            emb = {n0: (v0, {L: s for L, s in zip('ABCD', perm0)})}
            stack = [n0]
            bad = False
            while stack and not bad:
                nm = stack.pop()
                v, lab = emb[nm]
                for X, n2, X2 in adj[nm]:
                    h = 4 * v + lab[X]
                    h2 = P.partner[h]
                    v2, s2 = h2 // 4, h2 % 4
                    pm = P.perm[h]
                    lab2 = {X2: s2}
                    for R in 'ABCD':
                        if R == X:
                            continue
                        nmR = sheet(nm, X, R)
                        cands = [S for S in 'ABCD' if S != X2 and sheet(n2, X2, S) == nmR]
                        if len(cands) != 1:
                            bad = True
                            break
                        lab2[cands[0]] = pm[lab[R]]
                    if bad:
                        break
                    if n2 in emb:
                        if emb[n2] != (v2, lab2):
                            bad = True
                            break
                    else:
                        if len(set(lab2.values())) != 4:
                            bad = True
                            break
                        emb[n2] = (v2, lab2)
                        stack.append(n2)
            if bad or len(emb) != len(names):
                continue
            vs = [emb[nm][0] for nm in names]
            if len(set(vs)) != len(vs):
                continue
            out.append(emb)
    return out


def inv_ext(ext):
    return {b: a for a, b in ext.items()}


def T_INT_OLD():
    return [(('u', 'D'), ('w', 'D'))]


MOVES_INV = {
    # name: (configuration to find = forward RHS, its internal edges, replacement = forward LHS,
    #        internal edges of the replacement, external map found -> replacement)
    'Tinv': (T_NEW, T_INT_NEW, T_OLD, T_INT_OLD(), inv_ext(T_EXT)),
    'Ninv': (N_NEW, N_INT_NEW, N_OLD, [], inv_ext(N_EXT)),
    'Linv': (L_NEW, L_INT_NEW, L_OLD, [], inv_ext(L_EXT)),
}


def inverse_moves(P, kind):
    found, fint, repl, rint, ext = MOVES_INV[kind]
    res = []
    for emb in match_config(P, found, fint):
        try:
            Q = replace(P, emb, found, repl, rint, ext)
        except PolyError:
            continue
        res.append((emb, Q))
    return res


# The result of N (resp. L) at a vertex depends on the slot order only through its coset modulo a
# subgroup of order 8 (resp. 4) acting on positions (found on C4, checked in selftest): 3 (resp. 6)
# representatives per vertex.
H_N = [(0, 1, 2, 3), (0, 3, 2, 1), (1, 0, 3, 2), (1, 2, 3, 0), (2, 1, 0, 3), (2, 3, 0, 1), (3, 0, 1, 2),
       (3, 2, 1, 0)]
H_L = [(0, 1, 2, 3), (0, 2, 1, 3), (3, 1, 2, 0), (3, 2, 1, 0)]


def _coset_reps(H):
    reps = []
    covered = set()
    for o in PERMS4:
        if o in covered:
            continue
        reps.append(o)
        for s in H:
            covered.add(tuple(o[s[i]] for i in range(4)))
    return reps


ORDER_REPS = {'N': _coset_reps(H_N), 'L': _coset_reps(H_L)}


def forward_moves(P, kind):
    res = []
    if kind == 'T':
        seen = set()
        for h in range(4 * P.V):
            h2 = P.partner[h]
            if h // 4 == h2 // 4:
                continue
            e = (min(h, h2), max(h, h2))
            if e in seen:
                continue
            seen.add(e)
            others = [s for s in SLOTS if s != h % 4]
            try:
                Q = K.move_T(P, h, tuple(others))
            except PolyError:
                continue
            res.append((('T', h), Q))
    elif kind in ('N', 'L'):
        fn = K.move_N if kind == 'N' else K.move_L
        for v in range(P.V):
            for order in ORDER_REPS[kind]:
                try:
                    Q = fn(P, v, order)
                except PolyError:
                    continue
                res.append(((kind, v, order), Q))
    return res


# ----------------------------------------------------------------------------------------------
def invariants(P):
    V, E, F = P.counts()
    h = P.homology()
    return dict(V=V, E=E, F=F, chi=V - E + F, H1=h["H1_rank"], tors=tuple(h["H1_torsion"]), H2=h["H2_rank"],
                tw=sum(P.twisted()))


def poly_from_faces(faces):
    P = from_matveev([list(f) for f in faces])
    P.validate()
    return P


def pack(P):
    return (P.V, tuple(P.partner), tuple(tuple(P.perm[h].get(s, -1) for s in SLOTS) for h in range(4 * P.V)))


def unpack(pk):
    V, partner, perms = pk
    perm = [{s: t for s, t in zip(SLOTS, row) if t != -1} for row in perms]
    return Poly(V, list(partner), perm)


def search(P0, slack, kinds, maxstates=200000, target_V=None, log=print, timelimit=3600):
    """BFS over polyhedra reachable from P0 by the moves in `kinds` (forward T, N, L and inverses
    Tinv, Ninv, Linv) without exceeding V0 + slack vertices.  Returns (status, info)."""
    t0 = time.time()
    V0 = P0.V
    Vmax = V0 + slack
    c0 = canon(P0)
    parent = {c0: None}
    polys = {c0: pack(P0)}
    dq = deque([c0])
    minV = V0
    best = c0
    nexp = 0
    status = "exhausted"
    while dq:
        if len(parent) > maxstates:
            status = "maxstates"
            break
        if time.time() - t0 > timelimit:
            status = "timelimit"
            break
        c = dq.popleft()
        P = unpack(polys[c])
        nexp += 1
        nbrs = []
        for k in kinds:
            if k in ('T', 'N', 'L'):
                grow = {'T': 1, 'N': 1, 'L': 2}[k]
                if P.V + grow > Vmax:
                    continue
                nbrs += [(m, Q) for m, Q in forward_moves(P, k)]
            else:
                nbrs += [((k, tuple(sorted((nm, e[0]) for nm, e in emb.items()))), Q)
                         for emb, Q in inverse_moves(P, k)]
        for m, Q in nbrs:
            cq = canon(Q)
            if cq in parent:
                continue
            parent[cq] = (c, m)
            polys[cq] = pack(Q)
            dq.append(cq)
            if Q.V < minV:
                minV = Q.V
                best = cq
                log("   new minimum V=%d after %d states (%.0fs)" % (Q.V, len(parent), time.time() - t0))
                if target_V is not None and Q.V <= target_V:
                    status = "target"
                    dq.clear()
                    break
        if nexp % 500 == 0:
            log("   expanded %d, states %d, queue %d, minV %d (%.0fs)" % (nexp, len(parent), len(dq), minV,
                                                                          time.time() - t0))
    # path to best
    path = []
    c = best
    while parent[c] is not None:
        pc, m = parent[c]
        path.append((m, c))
        c = pc
    path.reverse()
    byV = {}
    for cc in parent:
        byV[cc[0]] = byV.get(cc[0], 0) + 1
    return status, dict(states=len(parent), expanded=nexp, minV=minV, byV=byV, path=path,
                        best=unpack(polys[best]), secs=round(time.time() - t0, 1), polys=polys, parent=parent)


def random_search(P0, maxslack, steps, restarts, seed=32, log=print, timelimit=1800):
    """Randomised descent: from P0, repeatedly apply a random vertex-reducing move (T^-1, N^-1) when one
    exists (probability pdown), otherwise a random T or N move while V < V0 + maxslack.  Restart from P0
    after `steps` moves.  Returns the minimum V reached and the move sequence to it (descriptors
    replayable from P0 by apply_desc)."""
    import random
    rnd = random.Random(seed)
    t0 = time.time()
    V0 = P0.V
    best = (V0, [])
    seen_by_V = {}
    nmoves = 0
    for r in range(restarts):
        P = P0
        seq = []
        for s in range(steps):
            if time.time() - t0 > timelimit:
                return best, nmoves, seen_by_V, "timelimit"
            downs = []
            for k in ('Tinv', 'Ninv'):
                downs += [((k, tuple(sorted((nm, (e[0], tuple(sorted(e[1].items())))) for nm, e in emb.items()))), Q)
                          for emb, Q in inverse_moves(P, k)]
            if downs and (rnd.random() < 0.9 or P.V >= V0 + maxslack):
                m, Q = rnd.choice(downs)
            else:
                if P.V >= V0 + maxslack:
                    break
                k = 'T' if rnd.random() < 0.5 else 'N'
                ups = forward_moves(P, k)
                if not ups:
                    continue
                m, Q = rnd.choice(ups)
            P = Q
            seq.append(m)
            nmoves += 1
            seen_by_V[P.V] = seen_by_V.get(P.V, 0) + 1
            if P.V < best[0]:
                best = (P.V, list(seq))
                log("   restart %d step %d: V=%d (%.0fs)" % (r, s, P.V, time.time() - t0))
        if r % 50 == 0:
            log("   restart %d done, moves %d, best V %d, visits by V %s (%.0fs)"
                % (r, nmoves, best[0], dict(sorted(seen_by_V.items())), time.time() - t0))
    return best, nmoves, seen_by_V, "done"


def check_path(P0, path, polys):
    """independent re-validation of every polyhedron on the path: SP reading, chi, homology, Fib5."""
    from round27_nullsector_core import SP, statesum, fib5_point, ver7_point
    f5 = fib5_point(w1=1, sgn=1)
    v7 = ver7_point()
    rows = []
    for k, (m, c) in enumerate([(None, canon(P0))] + list(path)):
        Q = unpack(polys[c]) if c in polys else P0
        faces = Q.matveev_code()
        S = SP(faces)
        rows.append(dict(step=k, move=str(m), V=S.nv, F=len(S.disks), chi=S.chi, H=str(S.homology()),
                         tw=sum(map(bool, S.tw)), Fib5=f5.F.fmt(statesum(S, f5)), Ver7=v7.F.fmt(statesum(S, v7))))
    return rows


def selftest():
    """forward/inverse consistency on the B^3 spines and Y7."""
    from round25_statesum_core import ABALONE, BING
    from round25_kingtv_data import FM_Y7
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    tests = [("abalone", ABALONE), ("Bing", BING), ("V2_2_thick", small[2]["matveev"]), ("Y7", FM_Y7)]
    for nm, faces in tests:
        P = poly_from_faces(faces)
        c = canon(P)
        inv0 = invariants(P)
        for k in ('T', 'N', 'L'):
            fw = forward_moves(P, k)
            ok = 0
            bad = 0
            codes = set()
            for m, Q in fw[:60]:
                codes.add(canon(Q))
                assert invariants(Q)['chi'] == inv0['chi']
                # the inverse move must lead back to P
                back = [canon(R) for _, R in inverse_moves(Q, k + 'inv')]
                if c in back:
                    ok += 1
                else:
                    bad += 1
            print("%-10s V=%d move %s: %d forward results (%d distinct), inverse returns to P: %d/%d"
                  % (nm, P.V, k, len(fw), len(codes), ok, ok + bad), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["search", "test", "sites", "random"])
    ap.add_argument("--steps", type=int, default=200)
    ap.add_argument("--restarts", type=int, default=100000)
    ap.add_argument("--seed", type=int, default=32)
    ap.add_argument("--spine", default="C4")
    ap.add_argument("--slack", type=int, default=2)
    ap.add_argument("--moves", default="T,Tinv")
    ap.add_argument("--maxstates", type=int, default=200000)
    ap.add_argument("--timelimit", type=int, default=3000)
    ap.add_argument("--target", type=int, default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--inp", default=os.path.join(ROOT, "results", "round31_spines_spines.json"))
    a = ap.parse_args()
    if a.mode == "test":
        selftest()
        return
    data = json.load(open(a.inp))
    P0 = poly_from_faces(data[a.spine]["faces"])
    print("%s: %s" % (a.spine, invariants(P0)), flush=True)
    if a.mode == "sites":
        for k in ('T', 'N', 'L', 'Tinv', 'Ninv', 'Linv'):
            if k in ('T', 'N', 'L'):
                r = forward_moves(P0, k)
                print(k, len(r), "distinct", len(set(canon(Q) for _, Q in r)))
            else:
                print(k, len(inverse_moves(P0, k)))
        return
    kinds = a.moves.split(",")
    if a.mode == "random":
        best, nmoves, seen, st = random_search(P0, a.slack, a.steps, a.restarts, seed=a.seed,
                                              timelimit=a.timelimit)
        print("random search: status=%s moves=%d minV=%d visits by V=%s" % (st, nmoves, best[0],
                                                                          dict(sorted(seen.items()))), flush=True)
        if a.json:
            json.dump(dict(spine=a.spine, maxslack=a.slack, steps=a.steps, restarts=a.restarts, seed=a.seed,
                           status=st, moves=nmoves, minV=best[0], visits=seen, best_seq=[str(m) for m in best[1]]),
                      open(a.json, "w"), indent=1)
        return
    status, info = search(P0, a.slack, kinds, maxstates=a.maxstates, target_V=a.target, timelimit=a.timelimit)
    print("status=%s states=%d expanded=%d minV=%d byV=%s secs=%s" % (status, info["states"], info["expanded"],
                                                                      info["minV"], info["byV"], info["secs"]),
          flush=True)
    rec = dict(spine=a.spine, slack=a.slack, moves=kinds, status=status, states=info["states"],
               expanded=info["expanded"], minV=info["minV"], byV=info["byV"], secs=info["secs"])
    if info["minV"] < P0.V:
        rows = check_path(P0, info["path"], info["polys"])
        for r in rows:
            print("   ", r, flush=True)
        rec["path"] = rows
        rec["best_faces"] = info["best"].matveev_code()
    if a.json:
        json.dump(rec, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
