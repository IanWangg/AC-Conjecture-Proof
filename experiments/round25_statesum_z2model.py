#!/usr/bin/env python3
"""Round 25 `statesum`: the Z/2 homological models (V = indicator of even
node-star sums, w = 1, t = 1 or (-1)^c, E = indicator of even triples or
absent) satisfy every local move equation T, U, T1, L-tilde (checked mod a
large prime).  usage: python3 -B round25_statesum_z2model.py"""
import sys, itertools
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import Labels
from round25_statesum_equations import equations, eval_terms
p = 1000003
for with_E in (False, True):
    lab = Labels(2, with_E=with_E)
    for tw in ("t=1", "t=(-1)^c"):
        vals = [0]*lab.nvars
        for k, c in enumerate(lab.orbits):
            # admissible iff every node star has even sum (Z/2 cycle condition)
            NODES = [(0,1,2),(0,3,4),(1,3,5),(2,4,5)]
            vals[k] = 1 if all(sum(c[i] for i in nd) % 2 == 0 for nd in NODES) else 0
        for i in range(2):
            vals[lab.W(i)] = 1
            vals[lab.T(i)] = 1 if (tw == "t=1" or i == 0) else p - 1
        if with_E:
            for t in lab.triples:
                vals[lab.offE + lab.triple_index[t]] = 1 if sum(t) % 2 == 0 else 0
        bad = 0; n = 0
        for lhs, rhs, tag in equations(lab):
            n += 1
            if eval_terms(lhs, vals, p) != eval_terms(rhs, vals, p):
                bad += 1
        print("Z/2 homological model, E=%s, %s: %d equations (T,U,T1,Lt), failures %d" % (with_E, tw, n, bad))
