#!/usr/bin/env python3
"""Round 55, track exact (research/round-55-exact.md sections 1-2): Round 53's escape-free Lemma 1L' / S0 program
(experiments/round53_exact_nf4.py, which at sigma <= 3 is Round 52's round52_exact_nofold.py unchanged) with Theorem G's
applicability extended to equality 2 g_max = n for 1 <= sigma <= 3 (Theorem G=, section 1: at 2 g_max = n a one-region bead forces
>= 6 shells in every other bead, so the tile list and the budget of Theorem G and Lemma NP hold verbatim).
Nothing else changes.  Modes and output exactly as round53_exact_nf4.py (test FILE SIGMA TMAX / controls / cover / regress); the
extra mode `geqcontrols` runs the sigma = 2 controls of Round 46 and prints 2 g_max - n for each, so the equality cases are visible.
"""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_exact_nf4 as NF4

_orig, _np4 = NF4.ORIG_APPLICABLE, NF4.applicable_np4


def app_geq(self, sigma):
    if 1 <= sigma <= 3 and 2 * self.gmax == self.n: return True
    return _orig(self, sigma)


def np4_geq(self, sigma):
    if 1 <= sigma <= 3 and 2 * self.gmax == self.n: return True
    return _np4(self, sigma)


NF4.ORIG_APPLICABLE = app_geq
NF4.applicable_np4 = np4_geq

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'geqcontrols':
        NF4.install(True)
        OL = NF4.OL
        tot = collections.Counter()
        fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'round46_exact_validate.txt')
        for ln in open(fn):
            if not ln.startswith('PAIR'): continue
            f = ln.split()
            if '2P2<n' not in f[1]: continue
            W = f[f.index('W') + 1]; u = f[f.index('u') + 1]; v = f[f.index('v') + 1]; R = OL.Rel(W)
            if not (R.c7() and not R.p3()): continue
            gm = len(v) - 2 * (R.n - R.P[3])
            st, info = OL.analyse(W, u, v, 2)
            tot[(st, (2 * gm > R.n) - (2 * gm < R.n))] += 1
            print('GEQCTRL', st, '2gmax-n', 2 * gm - R.n, W, u, v, info, flush=True)
        print('# geqcontrols (verdict, sign(2 gmax - n)):', dict(tot))
    else:
        NF4.main()
