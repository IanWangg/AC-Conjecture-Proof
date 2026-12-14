#!/usr/bin/env python3
"""Round 41 twfam: GAP data (P, P2, t, T_P, c_P, d = phi^{-1}(c_P2), |Q_t|) for all 48 coincidences of
results/round41_twfam_coin48.txt; phi^{-1} by Nielsen reduction of (phi(x), phi(y)), checked by phi(phi^{-1}(x)) = x etc.
usage (from experiments/): python3 round41_twfam_alltdata.py round41_twfam_allt_data.g   (scratch output; input of
round41_twfam_allt.g)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, inv, apply, ab
from round38_twinf_partners import c0, c1, fullkey, KEY
CW = {7: c0, 5: c1}
def fmul(A, B):  # formal words over aAbB
    return red2(A + B)
def red2(w):
    out = []
    for ch in w:
        if out and out[-1] == ch.swapcase(): out.pop()
        else: out.append(ch)
    return ''.join(out)
def finv(A): return ''.join(ch.swapcase() for ch in reversed(A))
def phi_inverse(phi):
    u, v = phi; A, B = 'a', 'b'   # u = phi(A), v = phi(B) as formal words in x,y
    for _ in range(10000):
        if len(u) <= 1 and len(v) <= 1: break
        best = None
        for (nu, nv, nA, nB) in [
            (red(u + v), v, A + B, B), (red(u + inv(v)), v, A + finv(B), B),
            (red(v + u), v, B + A, B), (red(inv(v) + u), v, finv(B) + A, B),
            (u, red(v + u), A, B + A), (u, red(v + inv(u)), A, B + finv(A)),
            (u, red(u + v), A, A + B), (u, red(inv(u) + v), A, finv(A) + B)]:
            if len(nu) + len(nv) < len(u) + len(v) and (best is None or len(nu) + len(nv) < len(best[0]) + len(best[1])):
                best = (nu, nv, red2(nA), red2(nB))
        if best is None: raise Exception('Nielsen reduction stuck %s %s' % (u, v))
        u, v, A, B = best
    # now u, v in {x, X, y, Y}
    tr = {}
    for w, F in ((u, A), (v, B)):
        if w == 'x': tr['x'] = F
        elif w == 'X': tr['x'] = finv(F)
        elif w == 'y': tr['y'] = F
        elif w == 'Y': tr['y'] = finv(F)
    assert set(tr) == {'x', 'y'}
    conv = lambda F: F.replace('a', 'x').replace('A', 'X').replace('b', 'y').replace('B', 'Y')
    return (conv(tr['x']), conv(tr['y']))
rows = []
for l in open(os.path.join(REPO, 'results', 'round41_twfam_coin48.txt')):
    if l.startswith('#') or len(l.split()) < 5: continue
    f = l.split()
    P, P2, t = int(f[0]), int(f[1]), f[2]
    phi = tuple(f[3][4:].split(','))
    pinv = phi_inverse(phi)
    # check: phi(pinv(x)) = x, phi(pinv(y)) = y
    assert red(apply(phi, pinv[0])) == 'x' and red(apply(phi, pinv[1])) == 'y', (phi, pinv)
    d = cred(apply(pinv, CW[P2]))
    size = [x for x in f if x.startswith('size')][0]
    rows.append((P, P2, t, 'x' * P + 'yy', CW[P], d, size))
with open(sys.argv[1] if len(sys.argv) > 1 else 'round41_twfam_allt_data.g', 'w') as out:
    out.write('ALLT := [\n' + ',\n'.join('["%d", "%d", "%s", "%s", "%s", "%s", "%s"]' % r for r in rows) + '];\n')
print(len(rows), 'rows; max |d| =', max(len(r[5]) for r in rows))
