#!/usr/bin/env python3
"""Replay point certificates (JSON lines from pointsolve.py / spot.py) with the affine-jet arithmetic of cert3.py:
for each line, the point Krawczyk box for the K-specific system (x -> diag(e^{i th}), z -> x^K, y -> Y0 exp(S(s)))
must certify a unique zero with W = I and tr u not in {tr v, conj tr v}.  (The independent mpmath check is
ivcheck.py.)  Usage: pointcheck.py FILE.jsonl"""
import sys, json, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_cert3 as C3
from round42_kfree_chart import Chart

n = bad = 0
for l in open(sys.argv[1]):
    r = json.loads(l)
    q = {'W': r['W'], 'u': r['u'], 'v': r['v']}
    ch = Chart(r['s0'], r['t'])
    ok, info = C3.point_box(q, ch, r['K'], np.array(r['thc']), np.array(r['sc']), np.array(r['r']))
    n += 1
    if not ok:
        bad += 1
    print('Q%d K=%d %s (contraction %.3g, sep lower bounds %.3f %.3f, Re tr W >= %.4f)' % (r['qi'], r['K'], 'OK' if ok else 'FAIL',
          info['contr'], info['d1'], info['d2'], info['trW']))
print(('ALL OK (%d lines)' % n) if bad == 0 else '%d FAILED of %d' % (bad, n))
