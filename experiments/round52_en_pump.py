#!/usr/bin/env python3
"""Round 52 en §3.3: does every stored closure skeleton pump?  For the closures Cl(n, c) and Cl(n+1, c) (signature files),
the pumping map on frozen class words (C lines, field 2) is
  pump_n(W) = W with every maximal cyclic x-run and X-run of length >= n - 4 lengthened by one letter,
except for the two torus classes: x^5 y^2 (Aut.W_E, fixed) and x^(2n-1) y^2 (Aut.R_n) -> x^(2n+1) y^2.
The test compares canonical cyclic words (rotation and inversion, canon of round50_en_torusfam.py):
  image = {canon pump_n(W)},  target = {canon W' : W' class word of Cl(n+1, c)};  reports |image|, |target|,
  |image - target| (pumped words that are not classes at n+1), |target - image| (classes at n+1 not obtained by pumping),
  and whether pump_n is injective.  Also the node / end-state counts of both signatures.
A second, weaker test (--subsets T) allows every maximal x/X-run of length >= T to be lengthened by 0 or 1 (all subsets),
builds the bipartite relation W -> W' (W' a class at n+1 among the variants of W) and reports the classes at n+1 reached by
no variant (new), the classes at n with no variant among the classes at n+1 (dead), and the size of a maximum matching
(Hopcroft-Karp style augmenting paths): a perfect matching = a bijective pumping of the class set.
--words: the two files are plain word lists (one cyclic word per line, '#' lines skipped), e.g. Round 47's exact f0 slices
(f0slice ... all_n{n}_C{2n+22}.txt); node / end-state counts are then 0.
--subsets 0 instead uses the pumping relation of Round 51 Lemma 1.9 without c-literal flags: the variants of W are all words
obtained by lengthening ONE x-run and ONE X-run by one letter each (every choice; a superset of Pump(W)).
usage: round52_en_pump.py [--words] [--subsets T] n SIG_n SIG_n+1 [n SIG SIG ...]"""
import sys, os, re
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, 'round50_en_torusfam.py')).read().split('def main():')[0])   # canon
def runs_cyclic(w):
    """maximal cyclic runs of equal letters: list of (letter, length) starting at a run boundary (w not a single run)"""
    k = 0
    while k < len(w) and w[k] == w[-1]: k += 1      # rotate so that w starts at a run boundary
    if k == len(w): return [(w[0], len(w))]
    v = w[k:] + w[:k]; out = []
    for m in re.finditer(r'x+|X+|y+|Y+', v): out.append((m.group()[0], len(m.group())))
    return out
def pump(w, n):
    r = runs_cyclic(w)
    letters = sorted(set(w))
    if len(r) == 2 and {c.lower() for c, _ in r} == {'x', 'y'}:          # torus word x^a y^b (up to signs, letters swapped)
        a = [l for c, l in r if l != 2]
        if a and a[0] == 5: return w
        if a and a[0] == 2 * n - 1: return ''.join(c * (l + 2 if l == 2 * n - 1 else l) for c, l in r)
    return ''.join(c * (l + 1 if c in 'xX' and l >= n - 4 else l) for c, l in r)
WORDS = False
def sig_info(fn):
    if WORDS: return {l.strip() for l in open(fn) if l.strip() and not l.startswith('#')}, 0, 0
    cls = set(); nodes = ends = 0
    for l in open(fn):
        if l.startswith('C '): cls.add(l.split()[2])
        elif l.startswith('N '): nodes += 1
        elif l.startswith('E '): ends += 1
    return cls, nodes, ends
from itertools import product
def variants(w, n, T):
    r = runs_cyclic(w); out = set()
    if len(r) == 2 and {c.lower() for c, _ in r} == {'x', 'y'}: return {pump(w, n)}
    if T == 0:
        ix = [i for i, (c, l) in enumerate(r) if c == 'x']; iX = [i for i, (c, l) in enumerate(r) if c == 'X']
        for i in ix:
            for k in iX:
                out.add(''.join(c * (l + (1 if j in (i, k) else 0)) for j, (c, l) in enumerate(r)))
        return out
    idx = [i for i, (c, l) in enumerate(r) if c in 'xX' and l >= T]
    for e in product((0, 1), repeat=len(idx)):
        rr = list(r)
        for i, b in zip(idx, e): rr[i] = (rr[i][0], rr[i][1] + b)
        out.add(''.join(c * l for c, l in rr))
    return out
def max_matching(adj, nl):
    match_r = {}; 
    def aug(u, seen):
        for v in adj[u]:
            if v in seen: continue
            seen.add(v)
            if v not in match_r or aug(match_r[v], seen): match_r[v] = u; return True
        return False
    sys.setrecursionlimit(100000); m = 0
    for u in range(nl):
        if aug(u, set()): m += 1
    return m
a = sys.argv[1:]; T = None
if a and a[0] == '--words': WORDS = True; a = a[1:]
if a and a[0] == '--subsets': T = int(a[1]); a = a[2:]
for i in range(0, len(a), 3):
    if T is not None:
        n = int(a[i]); c1, n1, e1 = sig_info(a[i + 1]); c2, n2, e2 = sig_info(a[i + 2])
        L1 = sorted(c1); tgt = {canon(w) for w in c2}
        adj = [sorted({canon(v) for v in variants(w, n, T)} & tgt) for w in L1]
        reached = set(v for l in adj for v in l); dead = sum(1 for l in adj if not l)
        m = max_matching(adj, len(L1))
        print(f'n={n} -> {n + 1} (variants: ' + (f'runs >= {T} lengthened by 0/1' if T else 'one x-run and one X-run lengthened by 1') + f'): classes {len(c1)} -> {len(c2)}; classes at n+1 reached {len(reached)}, '
              f'new (reached by no variant) {len(tgt) - len(reached)}; classes at n with no variant among the classes at n+1 {dead}; '
              f'maximum matching {m} (perfect: {m == len(c1) == len(c2)})')
        for w in sorted(tgt - reached)[:3]: print('   new class at n+1:', w)
        for w, l in zip(L1, adj):
            if not l: print('   dead class at n:', w); break
        continue
    n = int(a[i]); c1, n1, e1 = sig_info(a[i + 1]); c2, n2, e2 = sig_info(a[i + 2])
    img = Counter(canon(pump(w, n)) for w in c1); tgt = {canon(w) for w in c2}
    extra = [w for w in img if w not in tgt]; miss = [w for w in tgt if w not in img]
    print(f'n={n} -> {n + 1}: {os.path.basename(a[i + 1])} classes {len(c1)} nodes {n1} end states {e1} | {os.path.basename(a[i + 2])} '
          f'classes {len(c2)} nodes {n2} end states {e2} | pumped images {len(img)} (injective: {len(img) == len(c1)}), '
          f'not classes at n+1: {len(extra)}, classes at n+1 not pumped images: {len(miss)}')
    for w in extra[:5]: print('   pumped, not a class:', w)
    for w in miss[:5]: print('   class, not pumped:', w)
