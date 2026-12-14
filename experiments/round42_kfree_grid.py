#!/usr/bin/env python3
"""Certify a rectangle of the SU(3) K-free surface by a grid of parametric Krawczyk boxes (numerical part:
centres by continuation; rigorous part: cert3.kfree_box).  Writes a JSON certificate for pmcheck.py.
Usage: round42_kfree_grid.py Q.json qi SEEDS.json L nb OUT.json
(SEEDS.json: certificates/round42_kfree_seeds.json; afterwards run round42_kfree_repair.py)"""
import sys, json, time, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_s3num as S, round42_kfree_cert3 as C3, round42_kfree_drive as D

def certify_box(q, ch, thc, h, xic, V, dev):
    r = np.full(10, max(10 * dev, 1e-10))
    info = None
    for it in range(10):
        ok, info = C3.kfree_box(q, ch, thc, h, xic, V, r)
        if ok:
            return True, r, info
        if info['d1'] <= 0 or info['d2'] <= 0 or info['trW'] <= 2.5:
            return False, r, info
        if info['normB'] > 0.8:
            r = r * 0.6
            continue
        r = np.maximum(1.5 * (np.abs(info['Km']) + info['Kr']), r)
    return False, r, info

def edges(a, L, nb):
    return [a - L + 2 * L * k / nb for k in range(nb + 1)]

def main():
    qs = json.load(open(sys.argv[1])); qi = int(sys.argv[2]); idx = sys.argv[3]
    L = float(sys.argv[4]); nb = int(sys.argv[5]); outp = sys.argv[6]
    q = qs[qi]
    sd = json.load(open(sys.argv[3]))[str(qi)]
    th0, ph0 = np.array(sd['th0']), np.array(sd['ph0']); Y = np.array(sd['Yre']) + 1j * np.array(sd['Yim'])
    ch = D.make_chart(Y); nch = D.NumChart(ch)
    xi0 = D.solve_at(q, nch, th0, np.concatenate([ph0, np.zeros(8)]))
    # continuation from th0 to the first box centre
    tgt = np.array([th0[0] - L + L / nb, th0[1] - L + L / nb])
    x = xi0
    for k in range(1, 41):
        tk = th0 + (tgt - th0) * k / 40
        f, Jx, Jt = S.jac(q, nch, th0 + (tgt - th0) * (k - 1) / 40, x)
        V0 = -np.linalg.solve(Jx, Jt)
        x = D.solve_at(q, nch, tk, x + V0 @ ((tgt - th0) / 40))
        if x is None:
            print('continuation failed'); return
    first = x
    e1 = edges(float(th0[0]), L, nb); e2 = edges(float(th0[1]), L, nb)
    t0 = time.time()
    centers = {}
    prev = first
    for i in range(nb):
        js = range(nb) if i % 2 == 0 else range(nb - 1, -1, -1)
        for j in js:
            thc = np.array([(e1[i] + e1[i + 1]) / 2, (e2[j] + e2[j + 1]) / 2])
            hb = max(e1[i + 1] - thc[0], thc[0] - e1[i], e2[j + 1] - thc[1], thc[1] - e2[j]) * (1 + 1e-9)
            g = prev
            for nb_ in ((i, j - 1), (i, j + 1), (i - 1, j)):
                if nb_ in centers:
                    g = centers[nb_][0]; break
            gt = None
            for nb_ in ((i, j - 1), (i, j + 1), (i - 1, j)):
                if nb_ in centers:
                    gx, gV, gth = centers[nb_][0], centers[nb_][1], centers[nb_][2]
                    g = gx + gV @ (thc - gth); break
            xic = D.solve_at(q, nch, thc, g)
            if xic is None:
                print('newton failed at', i, j); return
            f, Jx, Jt = S.jac(q, nch, thc, xic)
            V = -np.linalg.solve(Jx, Jt)
            dev = 0
            for e in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                x2 = D.solve_at(q, nch, thc + hb * np.array(e), xic + V @ (hb * np.array(e)))
                dev = max(dev, np.abs(x2 - xic - V @ (hb * np.array(e))).max())
            centers[(i, j)] = (xic, V, thc, hb, dev)
            prev = xic
    print('centers done %.1fs' % (time.time() - t0)); sys.stdout.flush()
    boxes = []; nfail = 0
    for (i, j), (xic, V, thc, hb, dev) in sorted(centers.items()):
        ok, r, info = certify_box(q, ch, thc, hb, xic, V, dev)
        if not ok:
            nfail += 1
            print('FAIL box', i, j, 'contr %.3f normB %.3f d1 %.3f d2 %.3f' % (info['contr'], info['normB'], info['d1'], info['d2']))
        boxes.append(dict(i=i, j=j, thc=thc.tolist(), h=hb, xic=xic.tolist(), V=V.tolist(), r=r.tolist(), ok=ok,
                          d1=info['d1'], d2=info['d2']))
    print('boxes done %.1fs, failures %d' % (time.time() - t0, nfail)); sys.stdout.flush()
    json.dump(dict(qi=qi, W=q['W'], u=q['u'], v=q['v'], s0=ch.s0.tolist(), t=ch.t.tolist(), e1=e1, e2=e2, nb=nb,
                   boxes=boxes), open(outp, 'w'))

main()
