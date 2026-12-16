#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §2): SL(2, C)-blindness test on the irreducible character variety of G_W.
For every survivor pair (W, s, t) (input lines 'W s t'), writes one Singular script per W that, for eps = +1 and -1,
  * builds I_eps = (tr W - 2 eps, tr Wx - eps a, tr Wy - eps b, tr Wxy - eps c) in Q[a, b, c] (a = tr x, b = tr y, c = tr xy;
    trace polynomials from round54_en_trpoly.py) -- for an irreducible pair (A, B), W(A, B) = eps I iff these vanish
    ({I, A, B, AB} is a basis of M_2 and the trace form is non-degenerate);
  * saturates by kappa - 2 = a^2 + b^2 + c^2 - abc - 4 (= tr[A, B] - 2, zero exactly on reducible pairs): J = I : (kappa-2)^oo
    is the ideal of the Zariski closure of the irreducible characters with W -> eps I;
  * prints dim J, vdim J, whether f = (a^2 - 1)(a^2 - 3) vanishes on V(J) (x of PSL-order 3 or 6), and for each t whether
    g = tr(t)^2 - tr(s)^2 vanishes on V(J) (sat(J, g) = (1)): 'blind 1' means tr t = +- tr s on EVERY irreducible SL(2, C)
    character of G_W (so no SL(2)-trace test over a field of characteristic 0, and none over F_p for all but finitely many p,
    separates t from s); 'plus' / 'minus' record which sign.
Singular 4.3: sat(I, J) returns an ideal (not a list).
usage: round54_en_charvar.py PAIRS OUTDIR ; then  Singular -q OUTDIR/wNN.sing"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round54_en_trpoly import trw, padd, sing
from collections import defaultdict
pairs = defaultdict(list); sW = {}
for l in open(sys.argv[1]):
    if not l.strip() or l.startswith('#'): continue
    W, s, t = l.split()[:3]; pairs[W].append(t); sW[W] = s
outdir = sys.argv[2]
for idx, (W, ts) in enumerate(pairs.items()):
    s = sW[W]
    L = ['LIB "primdec.lib";', 'option(redSB);', 'ring r = 0,(a,b,c),dp;', 'poly kap = a^2+b^2+c^2-a*b*c-4;', 'poly f = (a^2-1)*(a^2-3);',
         f'poly ts = {sing(trw(s))};']
    for j, t in enumerate(ts): L.append(f'poly tt{j} = {sing(trw(t))};')
    for eps in (1, -1):
        gens = [padd(trw(W), {(0, 0, 0): 2 * eps}, -1), padd(trw(W + 'x'), {(1, 0, 0): eps}, -1),
                padd(trw(W + 'y'), {(0, 1, 0): eps}, -1), padd(trw(W + 'xy'), {(0, 0, 1): eps}, -1)]
        L.append('ideal I = ' + ',\n'.join(sing(g) for g in gens) + ';')
        L.append('ideal J = std(sat(I, kap));')
        L.append(f'"EPS {eps} dim", dim(J), "vdim", vdim(J);')
        L.append('"  f_vanishes", (std(sat(J, f))[1] == 1);')
        for j, t in enumerate(ts):
            L.append(f'"  T {t} blind", (std(sat(J, tt{j}^2 - ts^2))[1] == 1), "plus", (std(sat(J, tt{j} - ts))[1] == 1), "minus", (std(sat(J, tt{j} + ts))[1] == 1);')
        L.append('kill I, J;')
    L.append('quit;')
    with open(os.path.join(outdir, f'w{idx:02d}.sing'), 'w') as fo:
        fo.write(f'// W = {W} s = {s}\n"W {W} s {s}";\n' + '\n'.join(L) + '\n')
print(len(pairs), 'scripts written to', outdir)
