#!/usr/bin/env python3
"""Round 48, track en (research/round-48-en.md §3): do the nodes and the spawn edges of Cl^K(n, 0) follow the skeleton ascent?
Every node (W, s) of the closure (N lines of the engine's --sig file) is mapped to its type = (skeleton of W, D-coset of its frame,
node kind) and its profile = profile of W (the second word s is not used: which member of Fam(W, [s]) the engine stores depends on
the seed order) (experiments/round48_en_skeleton.py, threshold T); a spawn edge (parent -> child) to the pair
of node types with the concatenated profile.  For every type the script checks, for consecutive n, the two-sided ascent
P(n+1) = (P(n) + e) U (P(n) + e') with e, e' in {0,1}^m, as for the classes.  Counts are of distinct (type, profile) items.
usage: python3 round48_en_edges.py T n1:sigfile1 n2:sigfile2 ...   (consecutive n)"""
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
    rs = runs(w); toks = [((c, 0) if (c in 'xX' and e >= T) else (c, e)) for c, e in rs]; lens = [e for c, e in rs]
    m = len(toks); best = None
    for inv in (False, True):
        t2, l2 = ([(INV[c], e) for c, e in reversed(toks)], list(reversed(lens))) if inv else (toks, lens)
        for i in range(m):
            t = t2[i:] + t2[:i]; l = l2[i:] + l2[:i]
            cand = (tuple(t), tuple(l[j] for j in range(m) if t[j][1] == 0))
            if best is None or cand < best: best = cand
    return best
def check(P, ns, label):
    two = 0; bad = []; growth = Counter()
    for k, d in P.items():
        cnt = [len(d.get(n, ())) for n in ns]; i0 = next(i for i, c in enumerate(cnt) if c)
        m = len(next(iter(d[ns[i0]])))
        ok = True
        for i in range(i0, len(ns) - 1):
            A, B = d.get(ns[i], set()), d.get(ns[i + 1], set())
            if m > 12: ok = False; break
            vecs = list(itertools.product((0, 1), repeat=m))
            good = [v for v in vecs if all(tuple(a + b for a, b in zip(p, v)) in B for p in A)]
            found = False
            for v, v2 in itertools.combinations_with_replacement(good, 2):
                if {tuple(a + b for a, b in zip(p, v)) for p in A} | {tuple(a + b for a, b in zip(p, v2)) for p in A} == B: found = True; break
            if not found: ok = False; break
        if ok: two += 1
        else: bad.append((k, cnt))
        growth[cnt[-1] - cnt[i0]] += 1
    print(f"{label}: types {len(P)}; two-sided ascent at every step: {two}; failing: {len(bad)}; items per n: {[sum(len(P[k].get(n, ())) for k in P) for n in ns]}")
    for k, cnt in bad[:6]: print("   failing type, counts per n:", cnt)
T = int(sys.argv[1]); args = [(int(a.split(':')[0]), a.split(':')[1]) for a in sys.argv[2:]]; ns = sorted(n for n, f in args)
NP = defaultdict(lambda: defaultdict(set)); EP = defaultdict(lambda: defaultdict(set)); raw = {}
for n, f in args:
    nodes = {}; par = {}
    for line in open(f, errors='replace'):
        p = line.split()
        if not p or p[0] != 'N': continue
        idx = int(p[1]); W = p[6]; cos = p[p.index('coset') + 1] if 'coset' in p else '-'
        kW, pW = skel(W, T)
        nodes[idx] = ((kW, cos, p[3]), pW)   # node type: skeleton of the frozen word W, D-coset of the frame, node kind
        if 'parent' in p: par[idx] = int(p[p.index('parent') + 1])
    raw[n] = (len(nodes), sum(1 for i in par if par[i] >= 0))
    for i, (k, pr) in nodes.items(): NP[k][n].add(pr)
    for i, q in par.items():
        if q in nodes:
            EP[(nodes[q][0], nodes[i][0])][n].add(nodes[q][1] + nodes[i][1])
print(f"T = {T}; n = {ns}; nodes / edges per n (raw): {[raw[n] for n in ns]}")
check(NP, ns, "node types (skeleton of W, coset, kind)")
check(EP, ns, "spawn edges (parent type, child type)")
