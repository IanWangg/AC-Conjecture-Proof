#!/usr/bin/env python3
"""Round 38, track uniform: independent check of shape 0 in the ORIGINAL generators (no tokens, no Lemma L).
For every pooled shape-0 case (W, u, v) (canonical shape frame) and its own K: x = shift on Z/2K fixing o,
t = the 3-cycle (1, K+1, o), y = x^-1 t (right action).  Checks W = 1 and that u, v have different cycle types;
also that W_K is killed for 2 <= K <= 59.
Usage: python3 experiments/round38_uniform_verify0.py
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
from collections import Counter
sys.argv = ['x']
src = open(os.path.join(HERE, 'round38_uniform_models.py')).read().split("if __name__")[0]
g = {'__file__': os.path.join(HERE, 'round38_uniform_models.py'), '__name__': 'm'}
exec(src, g)
sh, cs = g['load_cases'](0)
def perm_model(K):
    n = 2 * K; o = n
    x = [(i + 1) % n for i in range(n)] + [o]
    t = list(range(n + 1)); t[1] = K + 1; t[K + 1] = o; t[o] = 1
    xi = [0] * (n + 1)
    for i, a in enumerate(x): xi[a] = i
    y = [t[xi[i]] for i in range(n + 1)]       # right action: i^y = (i^(x^-1))^t
    return x, y
def ev(w, x, y):
    N = len(x); xi = [0]*N; yi = [0]*N
    for i in range(N): xi[x[i]] = i; yi[y[i]] = i
    d = {'x': x, 'X': xi, 'y': y, 'Y': yi}
    r = list(range(N))
    for c in w:
        h = d[c]; r = [h[a] for a in r]
    return r
def ct(p):
    seen=set(); c=[]
    for i in range(len(p)):
        if i in seen: continue
        l=0; j=i
        while j not in seen: seen.add(j); j=p[j]; l+=1
        c.append(l)
    return tuple(sorted(c))
res = Counter(); classes = Counter()
for K, W, u, v, cand in cs:
    x, y = perm_model(K)
    okW = ev(W, x, y) == list(range(2*K+1))
    cu, cv = ct(ev(u, x, y)), ct(ev(v, x, y))
    res[(K, okW, cu != cv)] += 1
    classes[(K, cu)] += 1; classes[(K, cv)] += 1
print(res)
for k, c in sorted(classes.items()): print(k, c)
# also: other K (generic family) - relator killed?
bad = [K for K in range(2, 60) if ev('x'*K + 'YXYxy' + 'X'*(K-1) + 'yy', *perm_model(K)) != list(range(2*K+1))]
print('W_K not killed for K in', bad)
