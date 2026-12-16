#!/usr/bin/env python3
"""Round 52 twfam: where does the (i)-coset of a T(2,7)-partner t2 lie (P = 7 core or a funnel)?
For each frame beta = (X, Y) with beta(t2) ~ T7^{+-1} (found by experiments/round52_twfam_edges.py: Stern-Brocot edges of depth <= 7,
8 orderings, x-reflection), compare its abelianised matrix with the 48 core (edge, ordering) pairs of
experiments/round49_twfam_p7theory.py up to Gamma_7 (round45_twfam_funnel.in_gamma, the pipeline's own class test).
A frame Gamma_7-equivalent to a core ordering gives a core (i)-coset; otherwise the coset lies in a funnel (R51 cover).
usage: python3 experiments/round52_twfam_corecheck.py T2WORD [T2WORD ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round45_twfam_funnel import in_gamma, mmul, minv
from round47_twfam_effc5 import matrix
import round49_twfam_p7theory as T7
from round52_twfam_edges import search
for t2 in sys.argv[1:]:
    res = search(t2)
    print(f'{t2}: {len(res)} frames with beta(t2) ~ T7^+-1')
    for (X, Y, _, _) in res:
        M = matrix(X, Y)
        hits = [(enm, a, b) for enm, (c1, c2) in T7.CORE.items() for (a, b) in T7.orderings(c1, c2)
                if in_gamma(mmul(M, minv(matrix(a, b))), 7)]
        print(f'   frame {(X, Y)} matrix {M} -> ' + (f'core: {hits}' if hits else 'outside the core (funnel)'))
