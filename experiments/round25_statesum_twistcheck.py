#!/usr/bin/env python3
"""Round 25 `statesum`: cross-check of implementation A (round25_statesum_core)
against the Fagan-Qiu-Wang tables: number of true vertices, connectedness,
the twisted/untwisted flag of every 2-cell (FQW's trivial T-bundle column),
and acyclicity, for all fake surfaces of complexity 1-4.
usage: FQW_DATA=<clone>/data python3 -B round25_statesum_twistcheck.py"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import Poly  # noqa: E402
from round25_statesum_fqwdata import disks_of, rows, trivial_flags  # noqa: E402

tot = bad = 0
for n in (1, 2, 3, 4):
    for r in rows(n):
        P = Poly(disks_of(r))
        tw = P.twisted()
        triv = trivial_flags(r)
        tot += 1
        if [not x for x in tw] != triv or P.nv != n or not P.connected:
            bad += 1
            print("MISMATCH", r["surface"], tw, triv)
        h = P.homology_Z()
        if h["b1"] != 0 or h["torsion_H1"] or h["b2"] != 0:
            bad += 1
            print("HOMOLOGY", r["surface"], h)
print("checked", tot, "surfaces; mismatches", bad)
sys.exit(1 if bad else 0)
