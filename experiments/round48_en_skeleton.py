#!/usr/bin/env python3
"""Round 48, track en (research/round-48-en.md §3): skeletons of the classes of Cl^K(n, 0) and their dependence on n.
A class word W (canonical frozen word from --dumpclasses) is a cyclic sequence of runs.  An x-run (letter x or X) of length >= T is
*long*; the *skeleton* of W is the cyclic run sequence with every long x-run replaced by a token (sign only), taken up to rotation
and inversion (canonical form = least token sequence).  The *profile* of W is the tuple of long-run lengths read in the canonical
skeleton (least tuple over the skeleton's symmetries).  For every skeleton s the script records P_s(n) = set of profiles at n and
checks, for consecutive n:
  (a) |P_s(n)| is affine in n (constant or growing by a fixed g per unit n) on the given range of n;
  (b) there are vectors e, e' in {0,1}^m (m = number of long runs) with P_s(n+1) = (P_s(n) + e) U (P_s(n) + e')  ("two-sided
      ascent": every profile at n+1 comes from one at n by lengthening the long runs marked in e or in e').
usage: python3 round48_en_skeleton.py T n1:clsfile1 n2:clsfile2 ...   (consecutive n)"""
import sys, itertools
from collections import defaultdict, Counter
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def runs(w):
    if len(set(w)) == 1: return [(w[0], len(w))]
    k = 0
    while w[k] == w[k - 1]: k += 1
    v = w[k:] + w[:k]; out = []
    for c in v:
        if out and out[-1][0] == c: out[-1][1] += 1
        else: out.append([c, 1])
    return [(c, e) for c, e in out]
def skel(w, T):
    rs = runs(w)
    toks = [((c, 0) if (c in 'xX' and e >= T) else (c, e)) for c, e in rs]   # long run: (letter, 0)
    lens = [e for c, e in rs]
    m = len(toks); best = None
    for inv in (False, True):
        if inv:
            t2 = [(INV[c], e) for c, e in reversed(toks)]; l2 = list(reversed(lens))
        else:
            t2, l2 = toks, lens
        for i in range(m):
            t = t2[i:] + t2[:i]; l = l2[i:] + l2[:i]
            key = tuple(t)
            prof = tuple(l[j] for j in range(m) if t[j][1] == 0)
            cand = (key, prof)
            if best is None or cand < best: best = cand
    return best
T = int(sys.argv[1])
args = [(int(a.split(':')[0]), a.split(':')[1]) for a in sys.argv[2:]]
P = defaultdict(lambda: defaultdict(set))
ns = sorted(n for n, f in args)
for n, f in args:
    for l in open(f):
        if not l.strip(): continue
        k, prof = skel(l.split()[0], T)
        P[k][n].add(prof)
print(f"T = {T}; n = {ns[0]}..{ns[-1]}; skeletons: {len(P)}")
tot = Counter(); ones = Counter(); stable = 0; kinds = Counter(); unstable = [];
aff = 0; nonaff = []; two = 0; nottwo = []; growth = Counter(); first = Counter()
for k, d in P.items():
    cnt = [len(d.get(n, ())) for n in ns]
    diffs = [cnt[i + 1] - cnt[i] for i in range(len(cnt) - 1)]
    # affine from the first n where the skeleton occurs
    i0 = next(i for i, c in enumerate(cnt) if c)
    first[ns[i0]] += 1
    dd = diffs[i0:]
    if len(set(dd[1:])) <= 1: aff += 1; growth[dd[-1] if dd else 0] += 1
    else: nonaff.append((k, cnt))
    m = sum(1 for c, e in k if e == 0)
    ok = True; pairs = None
    for i in range(i0, len(ns) - 1):
        A, B = d.get(ns[i], set()), d.get(ns[i + 1], set())
        vecs = list(itertools.product((0, 1), repeat=m)) if m <= 8 else []
        good = [v for v in vecs if all(tuple(a + b for a, b in zip(p, v)) in B for p in A)]
        fnd = set()
        for v, v2 in itertools.combinations_with_replacement(good, 2):
            img = {tuple(a + b for a, b in zip(p, v)) for p in A} | {tuple(a + b for a, b in zip(p, v2)) for p in A}
            if img == B: fnd.add((v, v2))
        if not fnd: ok = False; break
        pairs = fnd if pairs is None else (pairs & fnd)
    if ok: two += 1
    else: nottwo.append((k, cnt))
    if ok:
        if pairs:
            stable += 1; kinds[('same' if any(v == v2 for v, v2 in pairs) else 'two', m)] += 1
            v, v2 = min(pairs); ones[(sum(v), sum(v2))] += 1
        else: unstable.append((k, cnt))
print(f"skeletons by first n: {sorted(first.items())}")
print(f"class count affine in n after the first occurrence (from the second step on): {aff} of {len(P)}; growth per unit n: {sorted(growth.items())}")
for k, cnt in nonaff[:10]:
    print("  not affine:", ''.join((c.upper() + '*' if c in 'xX' and e == 0 else c * e) if True else '' for c, e in k)[:120], cnt)
print(f"two-sided ascent P(n+1) = (P(n)+e) U (P(n)+e') for every consecutive pair after the first occurrence: {two} of {len(P)}")
for k, cnt in nottwo[:10]:
    print("  no two-sided ascent:", ''.join((('L' if c == 'x' else 'M') if e == 0 else c * e) for c, e in k)[:120], cnt)
# totals per n by growth class
for g in sorted(growth):
    pass
print(f"skeletons with one pair (e, e') valid at every step: {stable}; kinds (e = e' or not, number of long runs): {sorted(kinds.items())}; with no common pair: {len(unstable)}")
print(f"number of entries 1 in (e, e'): {sorted(ones.items())}")
for k, cnt in unstable[:5]: print("  no common pair:", k[:12], cnt)
print("classes per n:", [sum(len(P[k].get(n, ())) for k in P) for n in ns])

# ---------------------------------------------------------------------------------------------------------------------------
# Prediction mode (research/round-48-en.md §3.1): with PREDICT=N:clsfile in the environment, extrapolate every skeleton's profile
# set from the last given n to N with the ascent pairs (e, e') of the last two steps (used alternately, by parity, which also
# covers the symmetric skeletons whose canonical profile flips every step), rebuild the class words and compare with the class
# dump of Cl^K(N, 0).
import os
if os.environ.get('PREDICT'):
    N, fN = os.environ['PREDICT'].split(':'); N = int(N)
    actual = set(l.split()[0] for l in open(fN) if l.strip())
    def canon(w):
        ORD = str.maketrans('xXyY', '0123'); UN = str.maketrans('0123', 'xXyY')
        inv = ''.join(INV[c] for c in reversed(w)); a = w.translate(ORD); b = inv.translate(ORD); n = len(w)
        return min(min(a[i:] + a[:i] for i in range(n)), min(b[i:] + b[:i] for i in range(n))).translate(UN)
    def build(k, prof):
        it = iter(prof); return ''.join(c * (next(it) if e == 0 else e) for c, e in k)
    pred = set(); nolast = 0
    nl, nl1, nl2 = ns[-1], ns[-2], ns[-3]
    for k, d in P.items():
        m = sum(1 for c, e in k if e == 0)
        def pairs_at(a, b):
            A, B = d.get(a, set()), d.get(b, set()); out = []
            for v, v2 in itertools.combinations_with_replacement(list(itertools.product((0, 1), repeat=m)), 2):
                if {tuple(x + y for x, y in zip(p, v)) for p in A} | {tuple(x + y for x, y in zip(p, v2)) for p in A} == B: out.append((v, v2))
            return out
        if not d.get(nl): nolast += 1; continue
        pa, pb = pairs_at(nl2, nl1), pairs_at(nl1, nl)   # steps of parity (nl2 -> nl1) and (nl1 -> nl)
        if not pa or not pb: nolast += 1; continue
        cur = set(d[nl])
        for t in range(nl, N):
            v, v2 = (pa[0] if (t - nl) % 2 == 0 else pb[0])
            cur = {tuple(x + y for x, y in zip(p, v)) for p in cur} | {tuple(x + y for x, y in zip(p, v2)) for p in cur}
        for p in cur: pred.add(canon(build(k, p)))
    print(f"prediction n = {nl} -> {N}: predicted {len(pred)} classes, actual {len(actual)}, predicted and actual {len(pred & actual)}, "
          f"predicted only {len(pred - actual)} {sorted(pred - actual, key=len)[:2]}, actual only {len(actual - pred)} {sorted(actual - pred, key=len)[:2]}; skeletons without pairs {nolast}")
