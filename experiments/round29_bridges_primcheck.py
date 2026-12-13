#!/usr/bin/env python3
"""Round 29, track `bridges`: primitive and proper-power junctions of torus families, at all lengths.
A primitive (resp. k-th power of a primitive) word w with ab(w) = +-u is conjugate to c(u)^{+-1} (resp. c(u)^{+-k})
(primitive elements of F2 are determined up to conjugacy by their abelianisation; Osborne-Zieschang).  Stab0
moves u into F or onto a cusp (R27 Lemma 4.5(b)) without changing the Zbar-image, and at u in F the image of
c(u) is cyclically reduced of length 2 min(|u1|,|u2|) (R28 Lemma 3.1); at a cusp it has length <= 1.  So a
primitive or power Zbar-solution of a family with L = |cbar| >= 2 exists iff some u in F with
2k min(|u1|,|u2|) = L has necklace(c(u)^k) = necklace(cbar).  Usage: primcheck.py FAMFILE"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP, basis_for_slope
for line in open(sys.argv[1]):
    if not line.startswith('FAMILY '): continue
    t = line.split(); lab, P, Q, rep = t[1], int(t[2]), int(t[3]), t[4]
    G = FP(P, Q); _, core = G.cyc(G.word(rep)); L = len(core); neck = G.necklace(core); hits = []; ns = 0
    for k in range(1, L // 2 + 1):
        for a in range(1, L + 1):
            for b in range(1, L + 1):
                if math.gcd(a, b) != 1 or 2 * k * min(a, b) != L or not (2 * b <= Q * a and 2 * a <= P * b): continue
                for sg in (1, -1):
                    ns += 1; p, _ = basis_for_slope(a, sg * b); _, c = G.cyc(G.pw(G.word(p), k))
                    if len(c) == L and G.necklace(c) == neck: hits.append((k, a, sg * b))
    print(f'{lab} L={L}: slopes tested {ns}, primitive/power Zbar-solutions {hits}')
