"""Round 45 twfam, report section 5.4: exact length of c5 on the {1,2}-funnel for the four sign-preserving orderings.

Claim (proved modulo the Christoffel-pair property, see the report): for every edge e below {1,2},
  ||rho0 Phi_e eps (c5)|| = 2 (40 n_x + 15 n_y + 2),
where (n_x, n_y) = (n_L, n_U) for eps in {x,y; X,Y} and (n_U, n_L) for eps in {y,x; Y,X}, and n_L, n_U are the numbers of
syllables (= number of y's) of the funnel words c(L), c(U).  This script checks the formula for all edges of depth <= D
with the independent Python implementation of round45_twfam_funnel.py (syllable stacks in Z/5 * Z/2).

usage: python3 round45_twfam_exact.py [D]      (D = 9 takes about 4 minutes)
"""
import os
import sys
import importlib.util

DARG = int(sys.argv[1]) if len(sys.argv) > 1 else 8
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.argv = [sys.argv[0], 'none']          # round45_twfam_funnel.py does not parse argv at import, but be safe
spec = importlib.util.spec_from_file_location('f45', os.path.join(HERE, 'round45_twfam_funnel.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
from round38_twinf_partners import c1     # c5

bad = tot = 0
for path, L, U in m.funnel_edges('12', DARG):
    G, H = m.g_word(L[0]), m.g_word(U[0])
    nL, nU = L[0].count('y'), U[0].count('y')
    for en, (GG, HH) in m.eps_pairs(G, H).items():
        if en not in ('x,y', 'X,Y', 'y,x', 'Y,X'):
            continue
        nk = m.g_cyc(m.g_eval(c1, GG, HH))
        ln = 0 if nk[0] == 'ELL' else 2 * len(nk)
        nx, ny = (nL, nU) if en in ('x,y', 'X,Y') else (nU, nL)
        pred = 2 * (40 * nx + 15 * ny + 2)
        tot += 1
        if ln != pred:
            bad += 1
            if bad <= 5:
                print('MISMATCH', path, en, ln, pred)
print(f'depth <= {DARG}: {tot} (edge, sign-preserving ordering) pairs, mismatches {bad}')
