#!/usr/bin/env python3
"""Round 34, track twisted: generate tampered METASEP lines for the soundness test of the checkers.
Each line carries a TRUE conjugacy (W, u, t) with genuine module data (q, f) and a random ell, so a sound checker
must reject it.  Inputs are the control lines of results/round34_twisted_controls.txt (split by prefix).
Usage:
  python3 experiments/round34_twisted_mktamper.py fibred CTRL_TRUE46 CTRL_RANDOM > tamper_fibred.txt   (seed 3)
  python3 experiments/round34_twisted_mktamper.py asc CTRL_ASC > tamper_asc.txt                         (seed 5)
(CTRL_* = files with lines 'W u t ...', e.g. grep '^CTRL_true46 ' results/round34_twisted_controls.txt | cut -d' ' -f2-.)
Round 34 used every 4th line of CTRL_RANDOM in the fibred mode; output in results/round34_twisted_tamper.txt.
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round34_twisted_meta import Fibre, module_candidates, fpoly_from_M
from round33_collins_fbc import FBC, inv

mode = sys.argv[1]
if mode == 'fibred':
    rng = random.Random(3)
    lines = [l.split()[:3] for l in open(sys.argv[2])] + [l.split()[:3] for l in open(sys.argv[3])][::4]
    cache = {}
    for W, u, t in lines:
        if W not in cache:
            cache[W] = Fibre(W)
        F = cache[W]
        if not F.ok or F.asc:      # fibred relators only (the ascending ones are handled by mode asc)
            continue
        cands = []
        for q in (2, 3, 5, 7, 11, 13):
            for (P, M) in module_candidates(F, q, 64, rng):
                cands.append((q, fpoly_from_M(M, q)))
        rng.shuffle(cands)
        for (q, f) in cands[:3]:
            ell = rng.choice((2, 3, 5, 7))
            print('METASEP %s %s %s q=%d f=%s ell=%d' % (W, u, t, q, ','.join(map(str, f)), ell))
elif mode == 'asc':
    rng = random.Random(5)
    for l in open(sys.argv[2]):
        W, u, t = l.split()[:3]
        W2 = W if FBC(W).asc_up else inv(W)
        F = Fibre(W2)
        cands = []
        for q in (2, 3, 5, 7, 11, 13):
            for (P, M) in module_candidates(F, q, 128, rng):
                cands.append((q, fpoly_from_M(M, q)))
        rng.shuffle(cands)
        for (q, f) in cands[:3]:
            print('METASEP %s %s %s q=%d f=%s ell=%d' % (W2, u, t, q, ','.join(map(str, f)), rng.choice((2, 3, 5, 7))))
