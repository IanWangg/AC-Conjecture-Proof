#!/usr/bin/env python3
"""Round 41, track en: focused numerical follow-up to round41_en_h4num.py (HEURISTIC; superseded by the proof in
research/round-41-en.md section 3 and experiments/round41_en_h4dim4.py that no such representation exists).
12 Levenberg-Marquardt starts x 1500 iterations on the four (type, e) cases with the smallest residuals in the first run;
prints the 4 best (residual, max|Q_ij|, cond Q).  Residuals that shrink only while |Q| and cond Q grow indicate minimising
sequences escaping to infinity, not solutions.  About 4 minutes.
usage: python3 -B experiments/round41_en_h4focus.py   (run from the repository root)
"""
import sys, itertools
import numpy as np
sys.argv = ['x', '1', '1']
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'round41_en_h4num.py')).read().split("reps = sorted")[0])
rng = np.random.default_rng(7)
targets = [('A', (0, 0, 1, 3)), ('A', (0, 1, 2, 3)), ('A', (0, 0, 1, 2)), ('B', (0, 1, 2, 3))]
cases = {'A': ([1, 1, 4, 1], lambda Q: (Q - E) @ (Q @ Q + Q + E)), 'B': ([-2, -2, 4, -2], lambda Q: Q @ Q + Q + E)}
for case, e in targets:
    ps, mfun = cases[case]
    Xi = np.diag([(1j) ** (-k) for k in e])
    V = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    f = lambda z: residual(z, Xi, ps, mfun, V)
    res = []
    for s in range(12):
        z0 = rng.normal(size=32) * 1.5
        z, r = lm(z0, f, 1500)
        Q = (z[:16] + 1j * z[16:]).reshape(4, 4)
        res.append((float(np.sqrt(r @ r)), float(np.abs(Q).max()), float(np.linalg.cond(Q))))
    res.sort()
    print(case, e, 'best (residual, max|Q_ij|, cond Q):', [(f'{a:.2e}', f'{b:.1e}', f'{c:.1e}') for a, b, c in res[:4]], flush=True)
