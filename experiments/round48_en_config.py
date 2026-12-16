#!/usr/bin/env python3
"""Round 48, track en (research/round-48-en.md §3): configurations of the classes of Cl^K(n, 0).
Every class word W of Cl^K(n, 0) (its canonical frozen word, from the engine's --dumpclasses file) is written as a cyclic sequence
of runs x^e / y^e.  A run is *long* if |e| >= n/2; then e = a*n + c with a = round(|e|/n) >= 1, and the *configuration* of W is the
cyclic run sequence with every long run replaced by the symbol (letter, sign, a, c).  The ascent A_n replaces a long run a*n + c by
a*(n+1) + c.  For consecutive n the script checks: (i) A_n maps the classes of Cl^K(n,0) injectively into Cl^K(n+1,0) (as literal
canonical words), (ii) the classes of Cl^K(n+1,0) outside the image, grouped by configuration, and (iii) the configurations that
occur, with the number of classes per configuration as a function of n.
usage: python3 round48_en_config.py n1:clsfile1 n2:clsfile2 ...   (consecutive n)"""
import sys, re
from collections import Counter, defaultdict
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
ORD = str.maketrans('xXyY', '0123'); UNORD = str.maketrans('0123', 'xXyY')
def canon(w):  # least rotation of w or of its inverse in the engine's letter order x < X < y < Y
    n = len(w); inv = ''.join(INV[c] for c in reversed(w)); a = w.translate(ORD); b = inv.translate(ORD)
    return min(min(a[i:] + a[:i] for i in range(n)), min(b[i:] + b[:i] for i in range(n))).translate(UNORD)
def runs(w):
    # cyclic runs, starting at a run boundary
    n = len(w)
    if len(set(w)) == 1: return [(w[0], n)]
    k = 0
    while w[k] == w[k - 1]: k += 1
    v = w[k:] + w[:k]; out = []
    for c in v:
        if out and out[-1][0] == c: out[-1][1] += 1
        else: out.append([c, 1])
    return [(c, e) for c, e in out]
def config(w, n):
    sym = []
    for c, e in runs(w):
        if e >= n / 2: a = round(e / n); a = max(a, 1); sym.append((c, a, e - a * n))
        else: sym.append((c, 0, e))
    return tuple(sym)
def ascend(w, n, d=1):
    out = []
    for c, e in runs(w):
        if e >= n / 2: a = max(round(e / n), 1); e = e + a * d
        out.append(c * e)
    return canon(''.join(out))
def cfgkey(w, n):  # rotation/inversion-invariant configuration key: the canonical word of the configuration at a symbolic large n
    N = 1000
    out = []
    for c, a, r in config(w, n):
        out.append(c * (a * N + r) if a else c * r)
    return canon(''.join(out))
args = [(int(a.split(':')[0]), a.split(':')[1]) for a in sys.argv[1:]]
S = {n: set(l.split()[0] for l in open(f) if l.strip()) for n, f in args}
ns = sorted(S)
for n in ns: print(f"n={n}: {len(S[n])} classes")
for n in ns:
    if n + 1 not in S: continue
    img = {}
    for w in S[n]: img.setdefault(ascend(w, n), []).append(w)
    coll = sum(1 for v in img.values() if len(v) > 1)
    inside = [u for u in img if u in S[n + 1]]
    outside = [img[u][0] for u in img if u not in S[n + 1]]
    new = S[n + 1] - set(img)
    print(f"A_{n}: {len(S[n])} classes -> {len(img)} words ({coll} collisions); in Cl^K({n+1}): {len(inside)}; not in it: {len(outside)}"
          f"{' e.g. ' + str(sorted(outside, key=len)[:3]) if outside else ''}; classes of Cl^K({n+1}) not in the image: {len(new)}")
    # new classes by WL - 2n and an example
    c = Counter(len(w) - 2 * (n + 1) for w in new)
    print(f"   new classes by WL-2n: {sorted(c.items())}; examples {sorted(new, key=len)[:2]}")
# configurations: count classes per configuration key for each n
cnt = defaultdict(dict)
for n in ns:
    for w in S[n]: cnt[cfgkey(w, n)][n] = cnt[cfgkey(w, n)].get(n, 0) + 1
grow = Counter()
for k, d in cnt.items():
    vals = tuple(d.get(n, 0) for n in ns); grow[vals[-1] - vals[0] if len(ns) > 1 else 0] += 1
print(f"configurations: {len(cnt)}; by growth (last n - first n count): {sorted(grow.items())[:12]}")
nonaff = 0
for k, d in cnt.items():
    vals = [d.get(n, 0) for n in ns]
    diffs = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    if len(set(diffs)) > 1: nonaff += 1
print(f"configurations whose class count is not affine in n over {ns}: {nonaff}")
# Ascent by one or two runs: for w in Cl^K(n,0), candidates at n+1 are w with one x-run, or two x-runs, lengthened by one letter
# (y-runs are bounded by 6 in every class).  Reports the classes with a one-run ascent, with only a two-run ascent, with none,
# and the classes of Cl^K(n+1,0) that are reached by no ascent (the new members of the k-families).
def lengthen(w, idx):
    rs = runs(w); out = []
    for i, (c, e) in enumerate(rs): out.append(c * (e + (1 if i in idx else 0)))
    return canon(''.join(out))
for n in ns:
    if n + 1 not in S: continue
    one = two = none = 0; reached = set(); nonex = []
    for w in S[n]:
        rs = runs(w); xi = [i for i, (c, e) in enumerate(rs) if c in 'xX']
        c1 = {lengthen(w, {i}) for i in xi} & S[n + 1]
        if c1: one += 1; reached |= c1; continue
        c2 = {lengthen(w, {i, j}) for i in xi for j in xi if i < j} & S[n + 1]
        if c2: two += 1; reached |= c2; continue
        none += 1; nonex.append(w)
    unr = S[n + 1] - reached
    print(f"ascent {n}->{n+1}: one-run {one}, two-run only {two}, none {none} {sorted(nonex, key=len)[:4]}; classes of Cl^K({n+1}) reached {len(reached)}, not reached {len(unr)} {sorted(unr, key=len)[:3]}")
# Canonical descent: shrink the two longest x-runs of u in Cl^K(n+1,0) by one letter (ties: first runs in the canonical word);
# check that the result is a class of Cl^K(n,0) and report the fibre sizes over Cl^K(n,0).
def shrink2(u):
    rs = runs(u); xi = sorted([i for i, (c, e) in enumerate(rs) if c in 'xX'], key=lambda i: (-rs[i][1], i))[:2]
    if len(xi) < 2: return None
    out = []
    for i, (c, e) in enumerate(rs): out.append(c * (e - (1 if i in xi else 0)))
    return canon(''.join(out))
for n in ns:
    if n + 1 not in S: continue
    fib = Counter(); bad = []
    for u in S[n + 1]:
        d = shrink2(u)
        if d in S[n]: fib[d] += 1
        else: bad.append(u)
    sizes = Counter(fib.values()); unhit = len(S[n] - set(fib))
    print(f"descent {n+1}->{n} (two longest x-runs): images in Cl^K({n}) {sum(fib.values())}, not {len(bad)} {sorted(bad, key=len)[:3]}; fibre sizes {sorted(sizes.items())}; classes of Cl^K({n}) not hit {unhit}")
