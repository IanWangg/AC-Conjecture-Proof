#!/usr/bin/env python3
"""Round 38, track uniform, question 3: the partners P(m, eps) on W2_k for all m at once.

W2_k = x^k y x^-1 y^-3 x y x^-k y^2,  P(m, eps) = x^k y^eps x^-1 y^m x^-k y^eps  (t = y, tokens with z = x^k).
In a q-block model (Lemma L) with local y-permutation tau of order o, the cycle type of P(m, eps) for all large k is a
function of (m mod o, eps) only.  U1 (o = 3), A (o = 5), B and B' (o = 6) together therefore see (m mod 30, eps).

  classify   residue table: the joint class of (m mod 30, eps) in U1, A, B, B' (affine cycle types, Lemma L), the residue
             pairs no model splits, and T+, T-, Q, Q' against P.
  search     exhaustive search (experiments/round38_uniform_msearch.c, binary built in the scratch directory) for q-block
             models of W2_k over a list of geometries; every solution is re-checked symbolically (Lemma L); solutions with
             ord(tau) not dividing 30 are tested on the pairs P(m, eps) / P(m + 30 j, eps) that U1, A, B, B' cannot split.
Usage: python3 experiments/round38_uniform_w2m.py classify|search [MSEARCH_BINARY]
"""
import os, sys, subprocess, itertools
from math import gcd
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[:]
sys.argv = [argv[0]]
src = open(os.path.join(HERE, 'round38_uniform_models.py')).read().split("if __name__")[0]
G = {'__file__': os.path.join(HERE, 'round38_uniform_models.py'), '__name__': 'm'}
exec(src, G)
sys.argv = argv
Model, best_rotation, sums, sep_from, prefR, ctype = (G[k] for k in (
    'Model', 'best_rotation', 'sums', 'sep_from', 'prefR', 'ctype'))

W2 = 'ztXTTTxtZtt'


def P(m, e):
    te = 't' if e > 0 else 'T'
    return 'z' + te + 'X' + ('t' * m if m > 0 else 'T' * (-m)) + 'Z' + te


OTHERS = {'T+': 'zxtZt', 'T-': 'zxTZT', 'Q': 'ztXTXtttxTZT', "Q'": 'zTXtXTTTxtZt'}


def model_U1():
    return Model(2, 0, [0], 1, [1, 2, 0], 'U1')           # (0,0) -> (1,0) -> o -> (0,0): y = (o, 0, k) up to direction


def model_A():
    supp = [('w', 0, 0), ('w', 0, 1), ('w', 0, 2), ('f', 0), ('f', 1)]
    im = {('w', 0, 0): ('w', 0, 2), ('w', 0, 2): ('w', 0, 1), ('w', 0, 1): ('f', 0), ('f', 0): ('f', 1), ('f', 1): ('w', 0, 0)}
    return Model(1, -1, [0, 1, 2], 2, [supp.index(im[p]) for p in supp], 'A')


def model_B(prime=False):
    supp = [('w', j, o) for j in range(4) for o in (0, 1)]
    cyc = {('w', 0, 0): ('w', 1, 0), ('w', 1, 0): ('w', 0, 0), ('w', 2, 0): ('w', 3, 0), ('w', 3, 0): ('w', 2, 0),
           ('w', 0, 1): ('w', 0, 1)}
    if not prime:
        cyc.update({('w', 1, 1): ('w', 2, 1), ('w', 2, 1): ('w', 3, 1), ('w', 3, 1): ('w', 1, 1)})
    else:
        cyc.update({('w', 1, 1): ('w', 3, 1), ('w', 3, 1): ('w', 2, 1), ('w', 2, 1): ('w', 1, 1)})
    return Model(4, 0, [0, 1], 0, [supp.index(cyc[p]) for p in supp], "B'" if prime else 'B')


def order(M):
    seen, o = set(), 1
    for p in M.supp:
        if p in seen:
            continue
        l, c = 0, p
        while c not in seen:
            seen.add(c)
            c = M.tau[c]
            l += 1
        o = o * l // gcd(o, l)
    return o


def cls(M, w):
    cy, s0 = M.lemmaL_cycles(best_rotation(w, M.d))
    return tuple(sorted(cy)), s0


def fmt(cy):
    out = []
    for c, d in cy:
        out.append(('%ds%+d' % (c, d) if d else '%ds' % c) if c else '%d' % d)
    return '(' + ', '.join(out) + ')'


def classify():
    Ms = [model_U1(), model_A(), model_B(), model_B(True)]
    print('# Round 38, track uniform: python3 experiments/round38_uniform_w2m.py classify')
    print('# W2_k = %s (tokens, t = y, z = x^k); models (block length s, k = s - d):' % W2)
    for M in Ms:
        assert M.kills_all(best_rotation(W2, M.d)), M.name
        print('MODEL %-3s q=%d d=%+d O=%s f=%d ord(y)=%d; kills W2_k for all large k (Lemma L): True' %
              (M.name, M.q, M.d, M.O, M.f, order(M)))
    keys = [(r, e) for r in range(30) for e in (1, -1)]
    lab = {}
    thr = 0
    for r, e in keys:
        row = []
        for M in Ms:
            cy, s0 = cls(M, P(r, e))
            row.append(cy)
            thr = max(thr, s0 - M.d)
        lab[(r, e)] = tuple(row)
    for nm, w in OTHERS.items():
        row = []
        for M in Ms:
            cy, s0 = cls(M, w)
            row.append(cy)
            thr = max(thr, s0 - M.d)
        lab[nm] = tuple(row)
    print('# cycle type of P(m, eps) per model as a function of (m mod 30, eps), lengths c*s + delta (s = block length):')
    for (r, e) in keys:
        print('P(%2d mod 30, %s): %s' % (r, '+' if e > 0 else '-', '  '.join('%s %s' % (M.name, fmt(c)) for M, c in zip(Ms, lab[(r, e)]))))
    for nm in OTHERS:
        print('%-15s: %s' % (nm, '  '.join('%s %s' % (M.name, fmt(c)) for M, c in zip(Ms, lab[nm]))))
    groups = defaultdict(list)
    for kk, v in lab.items():
        groups[v].append(kk)
    print('# joint classes (labels equal in all four models: such pairs are NOT split by U1, A, B, B\'):')
    nun = 0
    for v, ks in sorted(groups.items(), key=lambda kv: str(kv[1])):
        names = ['P(%d,%s)' % (r, '+' if e > 0 else '-') if isinstance((r, e), tuple) and not isinstance(r, str) else str(r)
                 for (r, e) in [(k if isinstance(k, tuple) else (k, 0)) for k in ks]]
        names = [n if not n.endswith(',0)') else n for n in names]
        nun += len(ks) * (len(ks) - 1) // 2
        print('CLASS size %2d: %s' % (len(ks), ' '.join(str(k) if not isinstance(k, tuple) else 'P(%d,%s)' % (k[0], '+' if k[1] > 0 else '-') for k in ks)))
    print('# %d joint classes on 60 residue-sign pairs and T+, T-, Q, Q\'; unsplit pairs of distinct labels: %d' % (len(groups), nun))
    # when two different labels coincide at a finite k (affine functions equal at one s): threshold
    worst = 0
    for a, b in itertools.combinations(list(groups), 2):
        for M_i, M in enumerate(Ms):
            if a[M_i] != b[M_i]:
                r = sep_from(list(a[M_i]), list(b[M_i]), 1)
                worst = max(worst, (r or 0) - M.d)
                break
    print('# Lemma L bound over all these words: k >= %d; distinct labels in the first splitting model differ for all k >= %d' % (thr, worst))
    print('# Consequence: P(m, eps) and P(m\', eps\') are split by U1, A, B or B\' (for every k above these bounds) iff their joint')
    print('# classes differ; in particular P(m, eps) / P(m + 30 j, eps) is never split by these four models.')


GEOMS = []
for d in (-2, -1, 0, 1, 2):
    for O, fs in (([0, 1, 2], (2, 3, 4, 5)), ([0, 1, 2, 3], (2, 3, 4)), ([0, 1], (3, 4, 5)), ([-1, 0, 1], (3, 4, 5))):
        for f in fs:
            GEOMS.append((1, d, f, O))
for d in (-1, 0, 1):
    for O, fs in (([0], (2, 3, 4, 5, 6)), ([0, 1], (1, 2, 3, 4)), ([0, 1, 2], (0, 1, 2, 3)), ([-1, 0, 1], (0, 1, 2, 3))):
        for f in fs:
            GEOMS.append((2, d, f, O))
    for O, fs in (([0], (1, 2, 3, 4, 5)), ([0, 1], (0, 1, 2, 3)), ([0, 1, 2], (0, 1))):
        for f in fs:
            GEOMS.append((3, d, f, O))
    for O, fs in (([0], (0, 1, 2, 3, 4)), ([0, 1], (0, 1, 2))):
        for f in fs:
            GEOMS.append((4, d, f, O))
for q in (5, 6, 7, 8):
    for f in (0, 1, 2):
        if q + f <= 10:
            GEOMS.append((q, 0, f, [0]))
            if 2 * q + f <= 10:
                GEOMS.append((q, 0, f, [0, 1]))


def search(exe):
    Ms = [model_U1(), model_A(), model_B(), model_B(True)]
    base = {}
    for r in range(30):
        for e in (1, -1):
            base[(r, e)] = tuple(cls(M, P(r, e))[0] for M in Ms)
    print('# Round 38, track uniform: python3 experiments/round38_uniform_w2m.py search  (%d geometries)' % len(GEOMS))
    print('# every permutation tau of the support points is tried (msearch, relator checked at two block lengths above the')
    print('# Lemma L bound), then re-checked symbolically (Model.kills_all); ord(tau) not dividing 30 is what can split')
    print('# P(m, eps) from P(m + 30 j, eps).')
    allords = defaultdict(int)
    found = []
    for (q, d, f, O) in GEOMS:
        S = q * len(O) + f
        if S > 10:
            continue
        W = best_rotation(W2, d)
        R = prefR(W, d)
        w = max(O) - min(O) + 1
        s1 = w + 2 * R + 2
        s2 = s1 + 1
        inp = '%d %d %d %d %d\n%d %s\nREL %s\n1\nP1 %s\n' % (q, d, f, s1, s2, len(O), ' '.join(map(str, O)), W, P(1, 1))
        res = subprocess.run([exe], input=inp, capture_output=True, text=True)
        sols = [list(map(int, l.split()[1:])) for l in res.stdout.splitlines() if l.startswith('SOL')]
        good = []
        for tau in sols:
            M = Model(q, d, O, f, tau, 'g')
            if not M.kills_all(W):
                continue
            o = order(M)
            allords[o] += 1
            good.append((o, tau))
        ords = sorted(set(o for o, t in good))
        print('GEOM q=%d d=%+d f=%d O=%s S=%d: %d solutions (%d pass Lemma L), orders of y: %s' %
              (q, d, f, O, S, len(sols), len(good), ords))
        for o, tau in good:
            if 30 % o == 0:
                continue
            M = Model(q, d, O, f, tau, 'g')
            L = o * 30 // gcd(o, 30)
            # which (m mod L, eps) pairs with equal residue mod 30 does M split?
            split = 0
            tot = 0
            for e in (1, -1):
                for r in range(30):
                    c = set()
                    for j in range(L // 30):
                        c.add(cls(M, P(r + 30 * j, e))[0])
                    tot += 1
                    split += (len(c) > 1)
            found.append((o, q, d, f, O, tau, split, tot))
            print('  NEW ord(y)=%d tau=%s: splits P(m,eps)/P(m+30j,eps) for %d of %d residues (m mod 30, eps)' %
                  (o, tau, split, tot))
    print('# orders of y over all solutions: %s' % dict(sorted(allords.items())))
    print('# solutions with ord(y) not dividing 30: %d' % len(found))


if __name__ == '__main__':
    cmd = argv[1] if len(argv) > 1 else 'classify'
    if cmd == 'classify':
        classify()
    else:
        exe = argv[2] if len(argv) > 2 else '/tmp/claude-0/s/481689775154/scratchpad/uniform38/msearch38'
        search(exe)
