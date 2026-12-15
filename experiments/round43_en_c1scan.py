#!/usr/bin/env python3
"""Round 43, track en: chart A1 (or any charts) of C1 type (4,4,8) over F_l(zeta_77) for every prime l in a range
(research/round-43-en.md, section 1.5).  For each prime l (not 2, 7, 11) and each of the 150 data up to the Frobenius
(multiplication by l), the chart system of experiments/round43_en_c1chart.py is solved by an exact Groebner basis over
F_l[w]/(m), m an irreducible factor of Phi_77 mod l; UNIT for all data = no tuple in these charts in characteristic l.
usage: python3 -B experiments/round43_en_c1scan.py L0 L1 [CHART ...] [--trace]   (default chart A1; work files in $EN43;
       --trace adds trace(h) = 0, valid because the rigid subcase is excluded over every field, R42 section 2.3)
"""
import os
import sys
import time

import sympy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round43_en_c1chart as cc  # noqa: E402

g = cc.g
N = 77


def scan(ell, names):
    mp, deg = g.factor_mod(N, ell)
    reps = g.orbits([ell % N])                   # all 150 data up to the Frobenius
    parts = []
    for (A, C), sz in reps:
        for name, rows in cc.charts():
            if name not in names:
                continue
            parts += ['ring r=(%d,w),(%s),dp; minpoly=%s; option(redSB);' % (ell, cc.varlist(name == 'A1', rows), mp)]
            body = cc.chart_body(rows, g.diag_entries(['w^%d' % e for e in C]), g.diag_entries(['w^%d' % ((N - e) % N) for e in C]),
                                 [g.W(e) for e in A])
            parts += [l.replace('W)', 'w)').replace('W^', 'w^').replace('W*', 'w*') if l.startswith('ideal I=') else l for l in body]
            parts += ['ideal G=std(I); if (size(G)==1 && G[1]==1) {print("UNIT");} else {print("NONUNIT %s dim "+string(dim(G)));}' % name,
                      'kill r;']
    t0 = time.time()
    out = cc.run_singular('\n'.join(parts), 'scan_%d' % ell)
    bad = [l for l in out if l != 'UNIT']
    print('characteristic %d over F_{%d^%d}: %d data up to Frobenius x charts %s%s: UNIT %d, other %s [%.1f s]'
          % (ell, ell, deg, len(reps), ','.join(names), ' (+trace)' if cc.TRACE else '', out.count('UNIT'), bad[:3], time.time() - t0), flush=True)
    return out.count('UNIT') == len(reps) * len(names) and not bad


if __name__ == '__main__':
    l0, l1 = int(sys.argv[1]), int(sys.argv[2])
    cc.TRACE = '--trace' in sys.argv          # add trace(h) = 0 (doubly non-rigid subcase; rigid subcase excluded by R42 2.3)
    names = [a for a in sys.argv[3:] if not a.startswith('--')] or ['A1']
    ok = True
    for ell in sympy.primerange(l0, l1):
        if ell in (2, 7, 11):
            continue
        ok = scan(ell, names) and ok
    print('ALL UNIT' if ok else 'NOT ALL UNIT', flush=True)
