#!/usr/bin/env python3
"""Round 30, track bridgelemma: breadth-first search inside one frozen family Fam(w, [r]).

States are cyclic words s (up to rotation and inversion) with |s| <= L; a move multiplies a rotation of s
(or of s^-1) by a rotation of w^{+-1} and cyclically reduces (an AC move that keeps w frozen).  Prints whether
the cyclic word t is reached from r, and the number of states seen.  A positive answer certifies
t ~ r^{+-1} in G_w = <x,y|w> (a family-length-1 bridge, Lemma D of the report); a negative answer is
inconclusive (bounded search).

Usage: python3 round30_bridgelemma_frozenbfs.py W R T L1,L2,...
Example (open E120 candidate, report Section 4.4):
  python3 round30_bridgelemma_frozenbfs.py XXXXyyyxxxYYYY XXXXYxxxY XYYYYXyyy 16,20,24,28
"""
import sys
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
    if not w: return ''
    c=[]
    for u in (w,inv(w)): c+=[u[i:]+u[:i] for i in range(len(u))]
    return min(c)
def bfs(w,r,t,L):
    W=[w[i:]+w[:i] for i in range(len(w))]; W+= [inv(u) for u in W]
    start=canon(r); target=canon(t); seen={start}; q=deque([start])
    while q:
        s=q.popleft()
        if s==target: return True,len(seen)
        rots=set([s[i:]+s[:i] for i in range(len(s))]+[inv(s)[i:]+inv(s)[:i] for i in range(len(s))])
        for u in rots:
            for v in W:
                n=cycred(u+v)
                if 0<len(n)<=L:
                    c=canon(n)
                    if c not in seen:
                        seen.add(c); q.append(c)
    return False,len(seen)
w,r,t=sys.argv[1:4]
for L in map(int,sys.argv[4].split(',')):
    print(w,r,t,'L',L,bfs(w,r,t,L),flush=True)
