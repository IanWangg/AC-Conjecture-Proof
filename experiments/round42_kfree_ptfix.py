#!/usr/bin/env python3
"""Replace point certificates that the independent checker rejected.  For every K reported as FAIL in IVOUT
(output of round42_kfree_ivcheck.py on PTS), search new random starts (a different random stream from
round42_kfree_pointsolve.py) and accept a point only if the jet Krawczyk box (cert3.point_box, radius 1e-10 or 3e-10)
AND the independent mpmath check (round42_kfree_ivcheck.check) both pass.  PTS is rewritten in place (failing lines
replaced, others kept).  Run round42_kfree_ivcheck.py on PTS again afterwards: that run is the record.
Usage: round42_kfree_ptfix.py Q.json qi PTS.jsonl IVOUT.txt starts"""
import sys, os, json, re, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round42_kfree_pointsolve as PS, round42_kfree_ivcheck as IV
import round42_kfree_cert3 as C3, round42_kfree_drive as D
from round42_kfree_scanlib import basis, expm as gexpm

def search(q, qi, K, starts):
    J = np.array([1., 1., 1.]); Bas = basis(J)
    rng = np.random.default_rng(777000 + 1000 * qi + K)
    for st in range(starts):
        th = rng.uniform(-np.pi, np.pi, 2)
        Y = gexpm(sum(rng.normal(0, 1.0) * b for b in Bas))
        r = PS.solveK(q['W'], K, th, Y, J, Bas)
        if r is None:
            continue
        th, Y = r
        M = PS.mats_K(th, K, Y)
        tu = np.trace(PS.word(q['u'], M)); tv = np.trace(PS.word(q['v'], M))
        if min(abs(tu - tv), abs(tu - np.conj(tv))) < 0.05:
            continue
        ev = np.exp(1j * np.array([th[0], th[1], -th[0] - th[1]]))
        if min(abs(ev[0] - ev[1]), abs(ev[1] - ev[2]), abs(ev[0] - ev[2])) < 1e-3:
            continue
        try:
            ch = D.make_chart(Y); nch = D.NumChart(ch)
            x = PS.newtonK(q, nch, K, th, np.zeros(8))
            if not np.all(np.isfinite(x)) or np.abs(x[2:]).max() > 0.5:
                continue
            if np.abs(x[2:]).max() > 1e-9:
                ch = D.make_chart(nch.Y(x[2:])); nch = D.NumChart(ch)
                x = PS.newtonK(q, nch, K, x[:2], np.zeros(8))
                if not np.all(np.isfinite(x)) or np.abs(x[2:]).max() > 1e-6:
                    continue
            for rr in (1e-10, 3e-10):
                ok, info = C3.point_box(q, ch, K, x[:2], x[2:], np.full(10, rr))
                if ok:
                    break
        except (np.linalg.LinAlgError, OverflowError, FloatingPointError, ValueError):
            continue
        if not ok:
            continue
        rec = dict(qi=qi, K=K, s0=ch.s0.tolist(), t=ch.t.tolist(), thc=x[:2].tolist(), sc=x[2:].tolist(),
                   r=[rr] * 10, d1=info['d1'], d2=info['d2'], W=q['W'], u=q['u'], v=q['v'])
        try:
            okiv = IV.check(json.loads(json.dumps(rec)))[0]
        except AssertionError:
            okiv = False
        if okiv:
            return rec, st
    return None, starts

def main():
    qs = json.load(open(sys.argv[1])); qi = int(sys.argv[2]); pts = sys.argv[3]; ivout = sys.argv[4]; starts = int(sys.argv[5])
    q = qs[qi]
    bad = sorted({int(m) for m in re.findall(r'^Q\d+ K=(\d+) FAIL', open(ivout).read(), re.M)})
    lines = [l for l in open(pts) if l.strip()]
    keep = [l for l in lines if json.loads(l)['K'] not in bad]
    new = []
    for K in bad:
        t0 = time.time()
        rec, st = search(q, qi, K, starts)
        if rec is None:
            print('Q%d K=%d replacement NOT FOUND (%d starts, %.1fs)' % (qi, K, starts, time.time() - t0))
        else:
            new.append(json.dumps(rec) + '\n')
            print('Q%d K=%d replaced (start %d, %.1fs, r %.0e) d1lb %.3f d2lb %.3f' % (qi, K, st, time.time() - t0, rec['r'][0], rec['d1'], rec['d2']))
    out = keep + new
    out.sort(key=lambda l: json.loads(l)['K'])
    with open(pts + '.tmp', 'w') as f:
        f.writelines(out)
    os.replace(pts + '.tmp', pts)
    print('rewrote %s: %d lines (%d replaced, %d removed)' % (pts, len(out), len(new), len(bad) - len(new)))

if __name__ == '__main__':
    main()
