#!/usr/bin/env python3
"""For given question and K values: find rho: G_K -> SU(3), x -> diag(e^{i th1}, e^{i th2}, ...), with
tr u not in {tr v, conj tr v}, numerically (random starts), then certify by a point Krawczyk box (cert3.point_box).
Writes JSON lines {K, s0, t, thc, sc, r, d1, d2} for pointcheck.py.  Usage: pointsolve.py Q.json qi K1,K2,.. starts out.jsonl"""
import sys, json, time, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_s3num as S, round42_kfree_cert3 as C3, round42_kfree_drive as D
from round42_kfree_scanlib import basis, expm as gexpm, proj

def mats_K(th, K, Y):
    a = np.exp(1j * np.array([th[0], th[1], -th[0] - th[1]]))
    c = a ** K
    return {'x': np.diag(a), 'X': np.diag(a.conj()), 'z': np.diag(c), 'Z': np.diag(c.conj()), 't': Y, 'T': Y.conj().T}

def word(w, M):
    R = np.eye(3, dtype=complex)
    for ch in w:
        R = R @ M[ch]
    return R

def solveK(Wt, K, th, Y, J, B, it=80):
    for _ in range(it):
        f = proj(word(Wt, mats_K(th, K, Y)), J)
        if np.abs(f).max() < 1e-13:
            break
        Jac = np.zeros((8, 10)); h = 1e-7
        for j in range(2):
            t2 = th.copy(); t2[j] += h
            Jac[:, j] = (proj(word(Wt, mats_K(t2, K, Y)), J) - f) / h
        for j in range(8):
            Jac[:, 2 + j] = (proj(word(Wt, mats_K(th, K, Y @ gexpm(h * B[j]))), J) - f) / h
        st = np.linalg.lstsq(Jac, -f, rcond=None)[0]
        n = np.abs(st).max()
        if n > 0.3:
            st *= 0.3 / n
        th = th + st[:2]
        Y = Y @ gexpm(sum(st[2 + j] * B[j] for j in range(8)))
    if np.abs(word(Wt, mats_K(th, K, Y)) - np.eye(3)).max() < 1e-10:
        return th, Y
    return None

def Fk(q, nch, K, th, s):
    Y = nch.Y(s)
    W = word(q['W'], mats_K(th, K, Y))
    return np.concatenate([S.Pvec(W), nch.t @ s])

def newtonK(q, nch, K, th, s, it=30):
    x = np.concatenate([th, s])
    for _ in range(it):
        f = Fk(q, nch, K, x[:2], x[2:])
        if np.abs(f).max() < 1e-14:
            break
        J = np.zeros((10, 10)); h = 1e-7
        for j in range(10):
            e = x.copy(); e[j] += h
            J[:, j] = (Fk(q, nch, K, e[:2], e[2:]) - f) / h
        x = x - np.linalg.solve(J, f)
    return x

def main():
    qs = json.load(open(sys.argv[1])); qi = int(sys.argv[2]); Ks = [int(k) for k in sys.argv[3].split(',')]
    starts = int(sys.argv[4]); outp = open(sys.argv[5], 'a')
    q = qs[qi]
    J = np.array([1., 1., 1.]); Bas = basis(J)
    rng = np.random.default_rng(1000 + qi)
    for K in Ks:
        done = False
        t0 = time.time()
        for st in range(starts):
            th = rng.uniform(-np.pi, np.pi, 2)
            Y = gexpm(sum(rng.normal(0, 1.0) * b for b in Bas))
            r = solveK(q['W'], K, th, Y, J, Bas)
            if r is None:
                continue
            th, Y = r
            M = mats_K(th, K, Y)
            tu = np.trace(word(q['u'], M)); tv = np.trace(word(q['v'], M))
            if min(abs(tu - tv), abs(tu - np.conj(tv))) < 0.02:
                continue
            ev = np.exp(1j * np.array([th[0], th[1], -th[0] - th[1]]))
            if min(abs(ev[0] - ev[1]), abs(ev[1] - ev[2]), abs(ev[0] - ev[2])) < 1e-3:
                continue
            ok = False
            try:
                ch = D.make_chart(Y); nch = D.NumChart(ch)
                x = newtonK(q, nch, K, th, np.zeros(8))
                if not np.all(np.isfinite(x)) or np.abs(x[2:]).max() > 0.5:   # diverged (the chart is centred at Y)
                    continue
                if np.abs(x[2:]).max() > 1e-9:   # re-centre the chart at the Newton solution (ivcheck needs s ~ 0)
                    ch = D.make_chart(nch.Y(x[2:])); nch = D.NumChart(ch)
                    x = newtonK(q, nch, K, x[:2], np.zeros(8))
                    if not np.all(np.isfinite(x)) or np.abs(x[2:]).max() > 1e-6:
                        continue
                for rr in (1e-10, 1e-8, 1e-6):
                    ok, info = C3.point_box(q, ch, K, x[:2], x[2:], np.full(10, rr))
                    if ok:
                        break
            except (np.linalg.LinAlgError, OverflowError, FloatingPointError, ValueError):   # degenerate start: skip it
                continue
            if ok:
                rec = dict(qi=qi, K=K, s0=ch.s0.tolist(), t=ch.t.tolist(), thc=x[:2].tolist(), sc=x[2:].tolist(),
                           r=[rr] * 10, d1=info['d1'], d2=info['d2'], W=q['W'], u=q['u'], v=q['v'])
                outp.write(json.dumps(rec) + '\n'); outp.flush()
                print('Q%d K=%d certified (start %d, %.1fs) d1lb %.3f d2lb %.3f' % (qi, K, st, time.time() - t0, info['d1'], info['d2']))
                done = True
                break
        if not done:
            print('Q%d K=%d NOT FOUND (%d starts, %.1fs)' % (qi, K, starts, time.time() - t0))
        sys.stdout.flush()

if __name__ == '__main__':
    main()
