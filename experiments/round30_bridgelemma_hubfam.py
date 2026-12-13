#!/usr/bin/env python3
"""Round 30, track bridgelemma: torus partners inside one frozen family Fam(w, [c]).

Breadth-first search over cyclic partners s (|s| <= L) reachable from c by AC moves that keep w frozen (multiply a
rotation of s^{+-1} by a rotation of w^{+-1}, cyclically reduce); every state found is classified with
experiments/round28_finiteness_bridgecheck.py (classify), and the torus partners are listed.  Used in the report
(research/round-30-bridgelemma.md, Section 3, item 3) for the hub family of U18a:
  python3 round30_bridgelemma_hubfam.py xxxxxxxxYYXyyy xxxxyxxxYYxyy 18
Usage: python3 round30_bridgelemma_hubfam.py W C L
"""
import sys
sys.path.insert(0,'/home/user/ac-conjecture-proof/experiments')
from round28_finiteness_bridgecheck import classify
from collections import deque
def inv(w): return ''.join(c.swapcase() for c in reversed(w))
def freered(w):
    out=[]
    for c in w:
        if out and out[-1]==c.swapcase(): out.pop()
        else: out.append(c)
    return ''.join(out)
def cycred(w):
    w=freered(w)
    while len(w)>=2 and w[0]==w[-1].swapcase(): w=w[1:-1]
    return w
def canon(w):
    w=cycred(w)
    c=[]
    for u in (w,inv(w)): c+=[u[i:]+u[:i] for i in range(len(u))]
    return min(c)
w,c,L=sys.argv[1],sys.argv[2],int(sys.argv[3])
W=[w[i:]+w[:i] for i in range(len(w))]; W+=[inv(u) for u in W]
start=canon(c); seen={start}; q=deque([start])
while q:
    s=q.popleft()
    for u in set([s[i:]+s[:i] for i in range(len(s))]+[inv(s)[i:]+inv(s)[:i] for i in range(len(s))]):
        for v in W:
            n=cycred(u+v)
            if 0<len(n)<=L:
                k=canon(n)
                if k not in seen: seen.add(k); q.append(k)
from collections import Counter
cnt=Counter(); tor=[]
for s in seen:
    cl=classify(s)
    if cl.startswith('T('): tor.append((len(s),s,cl))
    cnt[cl.split()[0]]+=1
print(w,c,'L',L,'states',len(seen),dict(cnt))
for t in sorted(tor)[:10]: print('  TORUS partner',t)
