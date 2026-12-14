#!/usr/bin/env python3
"""Round 38, track uniform: line-checkable separation certificates for the pooled cases of shapes 0, 8 and 15.

Each pooled cross-family case (W, u, v) of the shape (pool of experiments/round38_uniform_classify.py, original words) is
certified by ONE of the K-uniform q-block models of research/round-38-uniform.md, evaluated at the case's own K:
  shape 0  x^K y^-1 x^-1 y^-1 x y x^-(K-1) y^2   model S0 (q=2, d=0, O={1}, f=1, t = (1, K+1, o)), frame y = x^-1 t
  shape 8  x^K y^-1 x y^3 x^-1 y^-1 x^-K y^-2    models S8a, S8b (q=4, d=0, O={0,1}, f=0), frame y = t
  shape 15 x^K y^-1 x y^-2 x^-1 y^4 x^-K y^-2    models S15a, S15b (q=4, d=1, O={0,1}, f=0), frame y = t
The model is built in the canonical frame of the shape (signed generator permutation phi of round37_uniform_classify.SIGNED),
pulled back to the original generators (x -> rho(phi(x)), y -> rho(phi(y))), restricted to the orbit of 0 (transitive),
and written as a PERM line of experiments/round36_coord_sepcheck.py:
  PERM cls W u v n ximg yimg     (right action, words read left to right)
A case gets a line only if W acts trivially and the cycle types of u and v differ on that orbit (checked here; the coordinator
checker re-checks everything from the line alone).
Usage: python3 experiments/round38_uniform_certs.py > certificates/round38_uniform_sep.txt
Check: python3 experiments/round36_coord_sepcheck.py certificates/round38_uniform_sep.txt
"""
import os, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[:]
sys.argv = [argv[0]]
src = open(os.path.join(HERE, 'round38_uniform_models.py')).read().split("if __name__")[0]
G = {'__file__': os.path.join(HERE, 'round38_uniform_models.py'), '__name__': 'm'}
exec(src, G)
src = open(os.path.join(HERE, 'round38_uniform_classify.py')).read().replace('\nmain()\n', '\n')
C = {'__file__': os.path.join(HERE, 'round38_uniform_classify.py'), '__name__': 'r38c'}
exec(compile(src, 'round38_uniform_classify.py', 'exec'), C)
sys.argv = argv
Model = G['Model']

MODELS = {
    0: (-1, [Model(2, 0, [1], 1, [1, 2, 0], 'S0')]),
    8: (0, [Model(4, 0, [0, 1], 0, [0, 3, 6, 1, 2, 7, 4, 5], 'S8a'), Model(4, 0, [0, 1], 0, [0, 3, 4, 1, 6, 7, 2, 5], 'S8b')]),
    15: (0, [Model(4, 1, [0, 1], 0, [2, 5, 0, 1, 6, 3, 4, 7], 'S15a'), Model(4, 1, [0, 1], 0, [4, 1, 6, 5, 0, 7, 2, 3], 'S15b')]),
}


def ev(w, gens):
    n = len(gens['x'])
    r = list(range(n))
    for c in w:
        h = gens[c]
        r = [h[a] for a in r]
    return r


def inv(p):
    q = [0] * len(p)
    for i, a in enumerate(p):
        q[a] = i
    return q


def ctype(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        l, j = 0, i
        while j not in seen:
            seen.add(j)
            j = p[j]
            l += 1
        out.append(l)
    return tuple(sorted(out))


def orig_model(model, c, K, f):
    """images of the ORIGINAL x, y (right action) for the case frame f, at shape parameter K; restricted to orbit of 0"""
    s = K + model.d
    g = model.finite(s)
    if g is None:
        return None
    x, t = g['x'], g['t']
    c = c(K) if callable(c) else c               # K-dependent frames (shape 2: y = x^(1-K) t)
    xc = list(range(len(x)))
    step = x if c >= 0 else g['X']
    for _ in range(abs(c)):
        xc = [step[a] for a in xc]
    y = [t[a] for a in xc]                       # y = x^c t, right action: i^y = (i^{x^c})^t
    cg = {'x': x, 'X': inv(x), 'y': y, 'Y': inv(y)}
    xo, yo = ev(f('x'), cg), ev(f('y'), cg)      # original generators x -> phi(x), y -> phi(y)
    orb, st = {0}, [0]
    while st:
        a = st.pop()
        for h in (xo, yo, inv(xo), inv(yo)):
            if h[a] not in orb:
                orb.add(h[a])
                st.append(h[a])
    lab = {a: i for i, a in enumerate(sorted(orb))}
    xr = [lab[xo[a]] for a in sorted(orb)]
    yr = [lab[yo[a]] for a in sorted(orb)]
    return xr, yr


def main():
    fam = defaultdict(list)
    for k, d in C['cases'].items():
        sh, K, pr, fi = C['pair_template'](d)
        d['K'], d['fi'] = K, fi
        fam[sh].append(d)
    rows = sorted(fam.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    lines, summ = [], []
    for si, (c, models) in sorted(MODELS.items()):
        sh, lst = rows[si]
        f = None
        stat = Counter()
        for n_case, d in enumerate(sorted(lst, key=lambda d: (d['K'], d['W'], d['u'], d['v']))):
            f = C['SIGNED'][d['fi']]
            done = False
            for mdl in models:
                r = orig_model(mdl, c, d['K'], f)
                if r is None:
                    continue
                xr, yr = r
                gens = {'x': xr, 'X': inv(xr), 'y': yr, 'Y': inv(yr)}
                if ev(d['W'], gens) != list(range(len(xr))):
                    stat['W not killed by ' + mdl.name] += 1
                    continue
                cu, cv = ctype(ev(d['u'], gens)), ctype(ev(d['v'], gens))
                if cu == cv:
                    continue
                cls = 's%d_%s_K%d_%03d_%s' % (si, '+'.join(sorted(d['cand'])).replace('?', 'q'), d['K'], n_case, mdl.name)
                lines.append('PERM %s %s %s %s %d %s %s' % (cls, d['W'], d['u'], d['v'], len(xr),
                                                             ','.join(map(str, xr)), ','.join(map(str, yr))))
                stat['certified by ' + mdl.name] += 1
                done = True
                break
            if not done:
                stat['not certified'] += 1
            stat['K=%d' % d['K']] += 1
        summ.append('# shape %d (%s): %d cases; %s' % (si, sh, len(lst), ', '.join('%s: %d' % kv for kv in sorted(stat.items()))))
    print('# Round 38, track uniform: separations of pooled cross-family cases of shapes 0, 8, 15 by the K-uniform q-block')
    print('# models of research/round-38-uniform.md, each evaluated at the case\'s own K and pulled back to the original generators.')
    print('# Each line proves that u is conjugate neither to v nor to v^-1 in G_W = <x, y | W> (format of')
    print('# experiments/round36_coord_sepcheck.py; check: python3 experiments/round36_coord_sepcheck.py THIS_FILE).')
    print('# Generated by: python3 experiments/round38_uniform_certs.py > certificates/round38_uniform_sep.txt')
    for l in summ:
        print(l)
    for l in lines:
        print(l)


if __name__ == '__main__':
    main()
