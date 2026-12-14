#!/usr/bin/env python3
"""Round 41, track en: linear representations of H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4> with rho(q) NOT semisimple
(research/round-41-en.md, section 3).  Any such representation over a field of characteristic 0 proves that q has infinite
order in H4 (rho(q) is conjugate to rho(q)^2, so its eigenvalues are roots of unity and a non-trivial unipotent part has
infinite order).  Dimension <= 3 is impossible (proved in the report).  In dimension 4 the Jordan type of rho(q) is
(A) J2(1) + (w) + (w^2) or (B) J2(w) + J2(w^2), w = exp(2 pi i / 3).  Put X = rho(p^-1 q) (X^4 = 1, so X = diag(i^e) up to
conjugation; multiplying all e by a common 4th root of unity preserves the equations), Q = rho(q) (16 unknowns), P = Q X^-1:
the relation p^2 q p^-2 = q^2 becomes X^-1 Q X^-1 Q = Q^2 X^-1 Q X^-1.  The power sums tr(Q^k), k = 1..4, fix the spectrum;
semisimple solutions are removed by saturating with the entries of m(Q) (m = minimal polynomial of the semisimple matrix with
that spectrum).  Field Q(z), z^4 - z^2 + 1 = 0 (z = zeta_12, i = z^3, w = z^4).
`Singular -q FILE` prints RESULT name 1 when the saturated ideal is the unit ideal (no non-semisimple solution).
usage: python3 -B experiments/round41_en_h4rep.py OUTDIR
"""
import itertools
import os
import sys

out = sys.argv[1]
reps = sorted({min(tuple(sorted((x + s) % 4 for x in e)) for s in range(4))
               for e in itertools.combinations_with_replacement(range(4), 4)})
IPOW = ['1', '-z^3', '-1', 'z^3']   # i^-k for k = 0..3
os.makedirs(out, exist_ok=True)
n = 0
for case, psums, mq in (('A', [1, 1, 4, 1], '(Q-E)*(Q*Q+Q+E)'), ('B', [-2, -2, 4, -2], 'Q*Q+Q+E')):
    for e in reps:
        name = f'{case}_{"".join(map(str, e))}'
        xinv = ', '.join((IPOW[e[i]] if i == j else '0') for i in range(4) for j in range(4))
        s = f'''LIB "elim.lib";
ring r = (0,z),(q(1..16)),dp;
minpoly = z^4-z^2+1;
matrix E[4][4]; E = 1;
matrix Q[4][4] = q(1..16);
matrix Xi[4][4] = {xinv};
matrix R = Xi*Q*Xi*Q - Q*Q*Xi*Q*Xi;
ideal J = R;
matrix Q2 = Q*Q; matrix Q3 = Q2*Q; matrix Q4 = Q3*Q;
J = J, trace(Q) - ({psums[0]}), trace(Q2) - ({psums[1]}), trace(Q3) - ({psums[2]}), trace(Q4) - ({psums[3]});
matrix M = {mq};
ideal S = M;
ideal G = sat(J, S)[1];
G = std(G);
if (size(G) == 1 and deg(G[1]) == 0) {{ print("RESULT {name} 1"); }} else {{ print("RESULT {name} dim " + string(dim(G))); }}
quit;
'''
        open(os.path.join(out, name + '.sing'), 'w').write(s)
        n += 1
print(n, 'files in', out)
