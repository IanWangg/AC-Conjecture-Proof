#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §2): does G_W have an irreducible SL(2, C)-representation at all?
Writes one Singular script per relator W (input: one W per line, first field) computing, for eps = +1 and -1,
J_eps = I_eps : (kappa - 2)^oo with I_eps = (tr W - 2 eps, tr Wx - eps a, tr Wy - eps b, tr Wxy - eps c) in Q[a, b, c]
(Fricke coordinates a = tr x, b = tr y, c = tr xy; trace polynomials from round54_en_trpoly.py; method of round54_en_charvar.py).
Output line 'W eps dim vdim empty' where empty = 1 iff J_eps = (1), i.e. no irreducible pair (A, B) in SL(2, C)^2 with
W(A, B) = eps I.  G_W has no irreducible SL(2, C)-representation iff both lines say empty 1.
usage: round55_en_sl2empty.py WORDS OUTDIR [START COUNT]; then  Singular -q OUTDIR/eNNNN.sing"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round54_en_trpoly import trw, padd, sing
words = [l.split()[0] for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)
start = int(sys.argv[3]) if len(sys.argv) > 3 else 0; count = int(sys.argv[4]) if len(sys.argv) > 4 else len(words)
for idx in range(start, min(len(words), start + count)):
    W = words[idx]
    L = ['LIB "elim.lib";', 'option(redSB);', 'ring r = 0,(a,b,c),dp;', 'poly kap = a^2+b^2+c^2-a*b*c-4;']
    for eps in (1, -1):
        gens = [padd(trw(W), {(0, 0, 0): 2 * eps}, -1), padd(trw(W + 'x'), {(1, 0, 0): eps}, -1),
                padd(trw(W + 'y'), {(0, 1, 0): eps}, -1), padd(trw(W + 'xy'), {(0, 0, 1): eps}, -1)]
        L.append('ideal I = ' + ',\n'.join(sing(g) for g in gens) + ';')
        L.append('ideal J = std(sat(I, kap));')
        L.append(f'"RES {W} {eps}", dim(J), vdim(J), (J[1] == 1);')
        L.append('kill I, J;')
    L.append('quit;')
    with open(os.path.join(outdir, f'e{idx:04d}.sing'), 'w') as fo: fo.write('\n'.join(L) + '\n')
print(min(len(words), start + count) - start, 'scripts written to', outdir)
