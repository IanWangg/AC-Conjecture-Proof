#!/usr/bin/env python3
"""Round 40, track kfree: replay the arc certificates written by round40_kfree_certrun.py.

For every record (question q, boxes [t0, t1, m, v, rq, rho]) it re-runs the affine slanted-box Krawczyk test
(round40_kfree_affine.affine_step) on each stored box, checks contiguity (t1 of a box = t0 of the next) and the
gluing inclusion, recomputes K0 with mpmath interval arithmetic, re-checks the claimed arc crossings for K < K0
(round40_kfree_cert.covered_by_piece), and (with --kmode) re-runs the K-mode interval Krawczyk for the K listed
as K-mode.  No numerical search is involved except in --kmode.
Usage: python3 experiments/round40_kfree_replay.py QUESTIONS.json CERT.jsonl[.gz] [--kmode]
"""
import sys, json, gzip
import numpy as np
sys.path.insert(0, 'experiments')
from round40_kfree_affine import affine_step
from round40_kfree_cert import K0_of_piece, covered_by_piece, certify_K


def main():
    qs = json.load(open(sys.argv[1]))
    f = gzip.open(sys.argv[2], 'rt') if sys.argv[2].endswith('.gz') else open(sys.argv[2])
    kmode = '--kmode' in sys.argv
    nok = nbad = 0
    for line in f:
        rec = json.loads(line)
        if rec.get('status') not in ('ALLK', 'PARTIAL'):
            continue
        q = qs[rec['q']]
        W, u, v = q['W'], q['u'], q['v']
        ok = True
        boxes = []
        prev = None
        for (t0, t1, m, vt, rq, rho) in rec['boxes']:
            m = np.array(m); vt = np.array(vt); rq = np.array(rq)
            tm = (t0 + t1) / 2; h = (t1 - t0) / 2
            res = affine_step(W, u, v, tm, h, m, vt, rq)
            if res is None or not (res['side_ok'] and res['d_ok']):
                ok = False; break
            r = res['rho']
            if prev is not None:
                pt1, pm, pv, ph, prho = prev
                if pt1 != t0:
                    ok = False; break
                E_c = pm + pv * ph; S_c = m - vt * h
                if not np.all(np.abs(E_c - S_c) * (1 + 1e-9) + prho + 1e-12 < rq):
                    ok = False; break
            ph0 = (m[0] - vt[0] * h - r[0] - 1e-12, m[0] - vt[0] * h + r[0] + 1e-12)
            ph1 = (m[0] + vt[0] * h - r[0] - 1e-12, m[0] + vt[0] * h + r[0] + 1e-12)
            boxes.append(dict(t0=t0, t1=t1, ph0=ph0, ph1=ph1))
            prev = (t1, m, vt, h, r)
        K0 = K0_of_piece(boxes) if ok else None
        ok = ok and K0 is not None and K0 <= rec['K0']
        ok = ok and all(covered_by_piece(boxes, K) for K in rec['arcK'])
        if ok and kmode:
            ok = all(certify_K(W, u, v, K, None) for K in rec['kmode'])
        allk = ok and not rec['open'] and sorted(rec['arcK'] + rec['kmode']) == list(range(2, rec['K0']))
        print(f"Q{rec['q']} shape {rec['shape']} {rec['a']}/{rec['b']}: replay {'OK' if ok else 'FAIL'}; "
              f"{len(boxes)} boxes, K0 {K0}; all K >= 2: {allk}{'' if kmode else ' (K-mode list not re-run)'}")
        nok += ok; nbad += not ok
    print(f'TOTAL replay OK {nok}, FAIL {nbad}')


if __name__ == '__main__':
    main()
