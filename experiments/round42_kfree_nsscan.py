#!/usr/bin/env python3
"""Numerical SU(3) K-free scan of the 18 lifted NOSHAPE family questions (nslift.py output): random points on the
surface W(A, C, Y) = I (theta random, phi and Y solved), count points with tr u not in {tr v, conj tr v}.
Heuristic only (no certificate).  Usage: nsscan.py nslift.json starts seed"""
import sys, json, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from round42_kfree_scanlib import solve_free, basis, mats, word
import round42_kfree_s3num as S

L = json.load(open(sys.argv[1])); starts = int(sys.argv[2]); seed = int(sys.argv[3])
J = np.array([1., 1., 1.]); B = basis(J)
for n, c in enumerate(L):
    rng = np.random.default_rng(seed + n)
    q = {'W': c['W'], 'u': c['u'], 'v': c['v']}
    npts = nsep = 0; best = 0.0; good = 0
    for st in range(starts):
        th = rng.uniform(-np.pi, np.pi, 2); ph = rng.uniform(-np.pi, np.pi, 2)
        Y = S.expm(sum(rng.normal(0, 1.0) * b for b in B))
        r = solve_free(q['W'], th, ph, Y, J, B)
        if r is None:
            continue
        ph, Y = r
        npts += 1
        M = mats(th, ph, Y)
        tu = np.trace(word(q['u'], M)); tv = np.trace(word(q['v'], M))
        d = min(abs(tu - tv), abs(tu - np.conj(tv)))
        if d > 1e-3:
            nsep += 1
            ch = S.Chart(Y); xi = np.concatenate([ph, np.zeros(8)])
            f, Jx, Jt = S.jac(q, ch, th, xi)
            smin = np.linalg.svd(Jx, compute_uv=False)[-1]
            if smin > 0.05:
                good += 1
            best = max(best, min(d, smin))
    print('shape %d K=%d W=%s u=%s v=%s: %d surface points, %d separating, %d separating with regular chart (best min(sep, smin) %.3f)'
          % (c['shape'], c['K'], c['W'], c['u'], c['v'], npts, nsep, good, best))
    sys.stdout.flush()
