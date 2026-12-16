#!/usr/bin/env python3
"""Round 51 (track thick): Whitehead minimality of the family R_k = (Z^{k-1}x, yZ, xY^k) and of its dual reading
(zx, Z^k y, XYX^{k-2}) (research/round-51-thick.md section 4.1).  For k = 4..30 the length change of every one of the 84
Whitehead automorphisms (own implementation in round51_thick_lemmas.py) is computed exactly; the script checks that
every delta is affine in k on 5..30 (the Whitehead-graph multiplicities are affine in k, and delta is linear in them),
and prints the minimum delta at k = 5 and the minimum slope: both >= 0 means both readings are Whitehead-minimal for
every k >= 5.
Usage: python3 -I -B round51_thick_rkfamily.py
"""
import importlib.util
import os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('lem', os.path.join(here, 'round51_thick_lemmas.py'))
lem = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lem)


def R(k):
    return ['Z' * (k - 1) + 'x', 'yZ', 'x' + 'Y' * k]


def D(k):
    return ['zx', 'Z' * k + 'y', 'XY' + 'X' * (k - 2)]


def deltas(ws):
    L = sum(len(w) for w in ws)
    return [sum(len(lem.apply(a, w)) for w in ws) - L for a in lem.AUTS]


for name, F in (('R_k', R), ('dual R_k', D)):
    rows = {k: deltas(F(k)) for k in range(4, 31)}
    n = len(lem.AUTS)
    aff = all(rows[k + 1][i] - rows[k][i] == rows[k][i] - rows[k - 1][i] for k in range(6, 30) for i in range(n))
    slopes = [rows[6][i] - rows[5][i] for i in range(n)]
    print(name, 'automorphisms', n, 'affine on 5..30:', aff, 'min delta at k=5:', min(rows[5]),
          'min slope:', min(slopes), 'min delta by k=4..12:', [min(rows[k]) for k in range(4, 13)],
          'zero-delta automorphisms at k=5:', sum(1 for v in rows[5] if v == 0))
