#!/usr/bin/env python3
"""Round 37, track uniform: the real (non-synthetic) W2_k-family cases of Rounds 35-36 against the uniform models.
For every pooled case (experiments/round37_uniform_classify.py) whose relator is, after a sign change of x and/or y,
a rotation of W2_k^{+-1} for some k, apply the same sign change to u, v and test them in the four models of
experiments/round37_uniform_models.py (at that k).  Also report whether u, v lie in the partner families T+-, P(m,e), Q, Q'
(up to rotation and inversion), so that the separation is uniform in k (Lemma U1 / models A, B, B').
"""
import sys, os
sys.argv = [sys.argv[0]]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'round37_uniform_classify.py')).read()
exec(src.replace("if '--fam2' in sys.argv:", "if False:").split("print('# distinct cases:'")[0])
msrc = open(os.path.join(HERE, 'round37_uniform_models.py')).read().split('def main():')[0]
exec(msrc)
def partner_name(w, k, mmax=40):
    key = ckey(w)
    d = {'Tp': T(k, 1), 'Tm': T(k, -1), 'Q': Q(k), 'Qp': Qp(k)}
    for m in range(-mmax, mmax + 1):
        for e in (1, -1): d[pname(m, e)] = P(k, m, e)
    for nm, ww in d.items():
        if ckey(ww) == key: return nm
    return None
tot = 0; sep_any = 0; fam_both = 0; rows = []
for kkey, d in cases.items():
    W = d['W']
    hit = None
    for f in SIGNED[:4]:
        cw = ckey(f(W))
        for k in range(1, 40):
            if cw == ckey(W2(k)): hit = (f, k); break
        if hit: break
    if not hit: continue
    f, k = hit; tot += 1
    u, v = f(d['u']), f(d['v'])
    seps = []
    for mn, kmin in MODELS.items():
        if k < kmin: continue
        x, y = model(mn, k)
        assert ev(W2(k), x, y) == list(range(len(x)))
        if ctype(ev(u, x, y)) != ctype(ev(v, x, y)): seps.append(mn)
    nu, nv = partner_name(u, k), partner_name(v, k)
    if seps: sep_any += 1
    if nu and nv: fam_both += 1
    rows.append((k, nu or u, nv or v, ','.join(seps) or 'none', ','.join(sorted(d['cand']))))
for r in sorted(rows, key=lambda r: (r[0], str(r[1]), str(r[2]))):
    print('W2CASE k=%d u=%s v=%s models=%s cands=%s' % r)
print('# W2-family cases: %d; separated by a uniform model at their k: %d; both partners in {T+-, P(m,e), Q, Q\'}: %d' % (tot, sep_any, fam_both))
