#!/usr/bin/env python3
"""Spot checks of a grid certificate at given K: locate theta in the certified rectangle with K theta = phi(theta)
mod 2 pi (numerically, from the grid boxes), solve the K-specific system phi = K theta by Newton, and certify the
point by a point Krawczyk box (cert3.point_box).  Output lines are in the pointsolve.py format, for ivcheck.py.
Usage: spot.py CERT.json K1,K2,... out.jsonl"""
import sys, json, itertools, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_s3num as S, round42_kfree_cert3 as C3, round42_kfree_drive as D
from round42_kfree_chart import Chart

def mats_K(th, K, Y):
    a = np.exp(1j * np.array([th[0], th[1], -th[0] - th[1]]))
    c = np.exp(1j * K * np.array([th[0], th[1], -th[0] - th[1]]))
    return {'x': np.diag(a), 'X': np.diag(a.conj()), 'z': np.diag(c), 'Z': np.diag(c.conj()), 't': Y, 'T': Y.conj().T}

def word(w, M):
    R = np.eye(3, dtype=complex)
    for c in w:
        R = R @ M[c]
    return R

def Fk(q, nch, K, th, s):
    return np.concatenate([S.Pvec(word(q['W'], mats_K(th, K, nch.Y(s)))), nch.t @ s])

def newtonK(q, nch, K, x, it=40):
    for _ in range(it):
        f = Fk(q, nch, K, x[:2], x[2:])
        if np.abs(f).max() < 1e-14:
            break
        J = np.zeros((10, 10))
        for j in range(10):
            hj = 1e-7 / (K if j < 2 else 1)
            e = x.copy(); e[j] += hj
            J[:, j] = (Fk(q, nch, K, e[:2], e[2:]) - f) / hj
        x = x - np.linalg.solve(J, f)
    return x, np.abs(f).max()

def main():
    Dc = json.load(open(sys.argv[1])); Ks = [int(k) for k in sys.argv[2].split(',')]; out = open(sys.argv[3], 'a')
    q = {'W': Dc['W'], 'u': Dc['u'], 'v': Dc['v']}
    ch = Chart(Dc['s0'], Dc['t']); nch = D.NumChart(ch)
    for K in Ks:
        done = False
        for b in Dc['boxes']:
            thc, h, xic, V = np.array(b['thc']), b['h'], np.array(b['xic']), np.array(b['V'])
            A = K * np.eye(2) - V[:2]; rhs0 = xic[:2] - V[:2] @ thc
            lo = (K * (thc - h) - xic[:2] - np.abs(V[:2]) @ [h, h]) / (2 * np.pi)
            hi = (K * (thc + h) - xic[:2] + np.abs(V[:2]) @ [h, h]) / (2 * np.pi)
            for m in itertools.product(range(int(np.floor(lo[0])), int(np.ceil(hi[0])) + 1),
                                       range(int(np.floor(lo[1])), int(np.ceil(hi[1])) + 1)):
                th = np.linalg.solve(A, 2 * np.pi * np.array(m) + rhs0)
                if np.any(np.abs(th - thc) > h):
                    continue
                s = xic[2:] + V[2:] @ (th - thc)
                x, res = newtonK(q, nch, K, np.concatenate([th, s]))
                if res > 1e-11 + 1e-13 * K:
                    continue
                # re-centre the chart at the solution (Y0 = Y, s = 0), as pointsolve.py does
                ch2 = D.make_chart(nch.Y(x[2:])); nch2 = D.NumChart(ch2)
                x, res = newtonK(q, nch2, K, np.concatenate([x[:2], np.zeros(8)]))
                if res > 1e-11 + 1e-13 * K:
                    continue
                for rr in (1e-10, 1e-8, 1e-12):
                    r = np.full(10, rr); r[:2] = rr / max(K, 1)
                    ok, info = C3.point_box(q, ch2, K, x[:2], x[2:], r)
                    if ok:
                        break
                if ok:
                    rec = dict(qi=Dc['qi'], K=K, s0=ch2.s0.tolist(), t=ch2.t.tolist(), thc=x[:2].tolist(), sc=x[2:].tolist(),
                               r=r.tolist(), d1=info['d1'], d2=info['d2'], W=q['W'], u=q['u'], v=q['v'])
                    out.write(json.dumps(rec) + '\n'); out.flush()
                    print('Q%d K=%d certified in box (%d,%d) m=%s d1lb %.3f d2lb %.3f' % (Dc['qi'], K, b['i'], b['j'], m, info['d1'], info['d2']))
                    done = True
                    break
            if done:
                break
        if not done:
            print('Q%d K=%d NOT FOUND' % (Dc['qi'], K))
        sys.stdout.flush()

main()
