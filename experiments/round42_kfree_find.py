#!/usr/bin/env python3
"""Usage: round42_kfree_find.py Q.json qi starts seed OUT.npy
Find separating SU(3) points on the K-free surface and explore a theta-grid around each by continuation."""
import sys, json, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_s3num as S
from round42_kfree_scanlib import solve_free, basis

def main():
    qs = json.load(open(sys.argv[1])); qi = int(sys.argv[2]); starts = int(sys.argv[3]); seed = int(sys.argv[4])
    q = qs[qi]
    rng = np.random.default_rng(seed)
    J = np.array([1., 1., 1.]); B = basis(J)
    found = []
    for st in range(starts):
        th = rng.uniform(-np.pi, np.pi, 2); ph = rng.uniform(-np.pi, np.pi, 2)
        Y = S.expm(sum(rng.normal(0, 1.0) * b for b in B))
        r = solve_free(q['W'], th, ph, Y, J, B)
        if r is None:
            continue
        ph, Y = r
        ch = S.Chart(Y)
        xi = np.concatenate([ph, np.zeros(8)])
        tu, tv, tw = S.traces(q, ch, th, xi)
        d1, d2 = abs(tu - tv), abs(tu - np.conj(tv))
        if min(d1, d2) < 1e-3:
            continue
        f, Jx, Jt = S.jac(q, ch, th, xi)
        sv = np.linalg.svd(Jx, compute_uv=False)
        try:
            V = -np.linalg.solve(Jx, Jt)
        except np.linalg.LinAlgError:   # singular chart at this point: skip it
            continue
        found.append((min(d1, d2), sv[-1], np.abs(V).max(), th, ph, Y))
        print('pt %d: dmin=%.3f smin=%.2e |V|=%.2f th=%s ph=%s trW=%.6f' % (st, min(d1, d2), sv[-1], np.abs(V).max(),
              np.round(th, 4), np.round(ph, 4), tw.real)); sys.stdout.flush()
    np.save(sys.argv[5], np.array([(f[0], f[1], f[2], f[3], f[4], f[5]) for f in found], dtype=object), allow_pickle=True)

main()
