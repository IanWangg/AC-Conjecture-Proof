#!/usr/bin/env python3
"""Round 26 `nogo`: second check of the automatically derived (oriented) local
move equations of experiments/round26_nogo_oriented.py against the ideal of
round-25-kingtv, which was hand-coded from King's relations (BE, N, L~) in
experiments/round25_kingtv_core.py (independent move code, independent
derivation).  Variables are matched by mapping King's canonical S4-classes to
ours; t-exponents are reduced mod 2 (t^2 = 1); generator SETS are compared up
to sign.

usage: python3 -B experiments/round26_nogo_kingcmp.py
Expected output (computed 2026-12-13): every line ends with 'equal True':
  triv2 121/121, inv2 50/50, inv3: T<->BE 1661, U<->N 101, Lt<->L~ 192, all 1954.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round26_nogo_oriented import OLab, build_ideal, PAIRS
from round25_kingtv_core import ColourSet, VarTable, king_ideal, dedupe

def compare(name, F, m, inv, lmap, kinds_mine, which_king):
    lab = OLab(m, inv)
    gens, _ = build_ideal(lab, kinds_mine)
    VT = VarTable(F)
    kg = dedupe(king_ideal(VT, which=which_king))
    # variable map king index -> my index
    vm = {}
    for k, key in enumerate(VT.Wclasses):
        col = tuple(lmap[F.labels[i]] for i in key)
        vm[VT.Widx[key]] = lab.V(col)
    for o in VT.worbs:
        c = lmap[F.labels[o]]
        vm[VT.widx[o]] = lab.W(c)
        vm[VT.tidx[o]] = lab.T(c)
    tset = {VT.tidx[o] for o in VT.worbs}
    def conv(Pl):
        out = {}
        for mono, c in Pl.items():
            ex = [0] * lab.nvars
            for i, e in mono:
                ex[vm[i]] += e
            for i in tset:
                ex[vm[i]] %= 2
            ex = tuple(ex)
            out[ex] = out.get(ex, 0) + c
        out = {a: b for a, b in out.items() if b}
        key = tuple(sorted(out.items())); neg = tuple(sorted((a, -b) for a, b in out.items()))
        return min(key, neg) if out else None
    K = {conv(Pl) for _, _, Pl in kg} - {None}
    M = {conv_m for conv_m in (min(tuple(sorted(pl.items())), tuple(sorted((a, -b) for a, b in pl.items()))) for _, pl in gens)}
    print(f"{name}: mine({','.join(kinds_mine)}) {len(M)}  king({','.join(which_king)}) {len(K)}  common {len(M & K)}  equal {M == K}")
    return M, K, gens, kg

compare("triv2", ColourSet([0, 1]), 2, [0, 1], {0: 0, 1: 1}, ("T", "U", "Lt"), ("BE", "N", "L"))
compare("inv2", ColourSet([1, -1], {1: -1, -1: 1}), 2, [1, 0], {1: 0, -1: 1}, ("T", "U", "Lt"), ("BE", "N", "L"))
for kinds, which in [(("T",), ("BE",)), (("U",), ("N",)), (("Lt",), ("L",))]:
    compare("inv3", ColourSet([-1, 0, 1], {-1: 1, 0: 0, 1: -1}), 3, [0, 2, 1], {0: 0, 1: 1, -1: 2}, kinds, which)
compare("inv3", ColourSet([-1, 0, 1], {-1: 1, 0: 0, 1: -1}), 3, [0, 2, 1], {0: 0, 1: 1, -1: 2}, ("T", "U", "Lt"), ("BE", "N", "L"))
