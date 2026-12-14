#!/usr/bin/env python3
"""Round 40, track kfree: numerical scan of the real K-free curve for each open collapse question (heuristic).

For each question (u, v on relator W): find real solutions at a few th, track the branches in th, split them where
tr u - tr v changes sign, and list the K in [2, KMAX] for which a branch piece crosses a line ph = K th (mod 2 pi)
(the crossing gives a representation of G_K with tr u != tr v, once certified: round40_kfree_cert.py).
Usage: python3 experiments/round40_kfree_scan.py QUESTIONS.json [i,j,...|all] [--kmax 60] [--out FILE.json]
"""
import sys, json, time
import numpy as np
sys.path.insert(0, 'experiments')
from round40_kfree_lib import *


_CACHE = {}


def arcs_for(W, u, v, ths=(0.15, 0.4, 0.7, 1.0, 1.3, 1.6, 1.9, 2.2, 2.5, 2.8), rng=None):
    if W not in _CACHE:
        _CACHE[W] = arcs_W(W, ths, rng)
    arcs = []
    for a in _CACHE[W]:
        th, P = a['th'], a['p']
        b = P[:, 1] + 1j * P[:, 2]
        tu, tv = traces([u, v], th, P[:, 0], b)
        arcs.append(dict(th=th, p=P, d=(tu - tv).real))
    return arcs


def arcs_W(W, ths, rng=None):
    rng = rng or np.random.default_rng(7)
    arcs = []
    for th0 in ths:
        for s in seeds(W, th0, rng=rng):
            # skip seeds already on a known arc
            dup = False
            for a in arcs:
                th_a = a['th']
                k = np.argmin(np.abs(th_a - th0))
                if abs(th_a[k] - th0) < 0.03:
                    q = a['p'][k]
                    if abs(np.angle(np.exp(1j * (q[0] - s[0])))) < 0.05 and np.abs(q[1:] - s[1:]).max() < 0.05:
                        dup = True; break
            if dup:
                continue
            left = continue_arc(W, th0, s, -1)
            right = continue_arc(W, th0, s, +1)
            pts = left[::-1] + right[1:]
            th = np.array([t for t, _ in pts]); P = np.array([p for _, p in pts])
            P[:, 0] = np.unwrap(P[:, 0])
            arcs.append(dict(th=th, p=P))
    return arcs


def coverage(arcs, kmax, dmin=1e-3):
    """K values with a crossing ph = K th mod 2pi on an arc piece where |d| > dmin (no sign change of d)"""
    cov = {}
    for ai, a in enumerate(arcs):
        th, ph, d = a['th'], a['p'][:, 0], a['d']
        good = np.abs(d) > dmin
        # pieces: maximal runs of good points with constant sign of d
        pieces, start = [], None
        for i in range(len(th)):
            ok = good[i] and (start is None or np.sign(d[i]) == np.sign(d[start]))
            if ok and start is None:
                start = i
            elif not ok and start is not None:
                pieces.append((start, i - 1)); start = i if good[i] else None
        if start is not None:
            pieces.append((start, len(th) - 1))
        for (i0, i1) in pieces:
            if i1 <= i0:
                continue
            for K in range(2, kmax + 1):
                h = K * th[i0:i1 + 1] - ph[i0:i1 + 1]
                f = np.floor(h / TWO_PI)
                if f.max() > f.min():
                    cov.setdefault(K, (ai, i0, i1))
    return cov


def main():
    qs = json.load(open(sys.argv[1]))
    sel = sys.argv[2] if len(sys.argv) > 2 else 'all'
    idx = range(len(qs)) if sel == 'all' else [int(t) for t in sel.split(',')]
    kmax = int(sys.argv[sys.argv.index('--kmax') + 1]) if '--kmax' in sys.argv else 60
    out = {}
    for i in idx:
        q = qs[i]
        t0 = time.time()
        arcs = arcs_for(q['W'], q['u'], q['v'])
        cov = coverage(arcs, kmax)
        miss = [K for K in range(2, kmax + 1) if K not in cov]
        ext = max([a['th'][-1] - a['th'][0] for a in arcs], default=0)
        dmax = max([np.abs(a['d']).max() for a in arcs], default=0)
        print(f"Q{i} shape {q['shape']} {q['kind']} {q['a']}/{q['b']} cases {q['cases']} K {q['Ks']}: arcs {len(arcs)}"
              f" max th-extent {ext:.3f} max|d| {dmax:.3f}; K in [2,{kmax}] not covered: {miss if len(miss) < 25 else str(len(miss)) + ' values'}"
              f" ({time.time() - t0:.1f}s)")
        sys.stdout.flush()
        out[i] = dict(miss=miss, arcs=[dict(th=a['th'].tolist(), p=a['p'].tolist(), d=a['d'].tolist()) for a in arcs])
    if '--out' in sys.argv:
        json.dump(out, open(sys.argv[sys.argv.index('--out') + 1], 'w'))


if __name__ == '__main__':
    main()
