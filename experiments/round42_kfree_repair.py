#!/usr/bin/env python3
"""Gluing repair for a grid certificate: where neither neighbour's Krawczyk image on the shared edge lies in the
other box, enlarge the receiving box radius and re-certify it.  Usage: repair.py IN.json OUT.json"""
import sys, json, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_cert3 as C3
from round42_kfree_chart import Chart

D = json.load(open(sys.argv[1]))
q = {'W': D['W'], 'u': D['u'], 'v': D['v']}
ch = Chart(D['s0'], D['t'])
e1, e2, nb = D['e1'], D['e2'], D['nb']
Bx = {(b['i'], b['j']): b for b in D['boxes']}
def kimg(b):
    ok, info = C3.kfree_box(q, ch, np.array(b['thc']), b['h'], np.array(b['xic']), np.array(b['V']), np.array(b['r']))
    return ok, info['Km'], info['Kr']
KI = {k: kimg(b) for k, b in Bx.items()}
print('initial images done', all(v[0] for v in KI.values())); sys.stdout.flush()
def need(a, b, ed):
    A, Bb = Bx[a], Bx[b]
    tha, xa, Va = np.array(A['thc']), np.array(A['xic']), np.array(A['V'])
    thb, xb, Vb = np.array(Bb['thc']), np.array(Bb['xic']), np.array(Bb['V'])
    Km, Kr = KI[a][1], KI[a][2]
    nd = np.zeros(10)
    for th in ed:
        th = np.array(th)
        Dv = (xa - xb) + Va @ (th - tha) - Vb @ (th - thb)
        nd = np.maximum(nd, np.abs(Dv + Km) + Kr + 1e-12 * (1 + np.abs(xa) + np.abs(xb)))
    return nd
edges_ = []
for i in range(nb):
    for j in range(nb):
        if i + 1 < nb:
            edges_.append(((i, j), (i + 1, j), [(e1[i + 1], e2[j]), (e1[i + 1], e2[j + 1])]))
        if j + 1 < nb:
            edges_.append(((i, j), (i, j + 1), [(e1[i], e2[j + 1]), (e1[i + 1], e2[j + 1])]))
for rnd in range(6):
    changed = 0
    for (a, b, ed) in edges_:
        n_ab = need(a, b, ed); n_ba = need(b, a, ed)
        if np.all(n_ab < np.array(Bx[b]['r'])) or np.all(n_ba < np.array(Bx[a]['r'])):
            continue
        ga = float((n_ba / np.array(Bx[a]['r'])).max()); gb = float((n_ab / np.array(Bx[b]['r'])).max())
        tgt, nd = (b, n_ab) if gb <= ga else (a, n_ba)
        Bx[tgt]['r'] = np.maximum(np.array(Bx[tgt]['r']), 1.3 * nd).tolist()
        KI[tgt] = kimg(Bx[tgt])
        if not KI[tgt][0]:
            print('repair failed at', tgt); Bx[tgt]['ok'] = False
        changed += 1
    print('gluing repair round', rnd, 'changed', changed); sys.stdout.flush()
    if changed == 0:
        break
D['boxes'] = list(Bx.values())
json.dump(D, open(sys.argv[2], 'w'))
