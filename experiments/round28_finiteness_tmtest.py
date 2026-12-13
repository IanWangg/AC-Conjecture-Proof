#!/usr/bin/env python3
"""Round 28, track finiteness: test of the conjectured Theorem A_m.

For Nielsen-reachable generating pairs (g, h) of Zbar = Z/P * Z/Q (images of bases of F(x,y), BFS over
Nielsen moves from (a, b) within total syllable length MAXLEN, at most MAXPAIRS pairs), checks
    ||g^n h^m|| >= (|n| - 2) ||g||   for m = 3, 4, 5 and 2 <= |n| <= 8, gcd(n, m) = 1,
on both orderings of each pair (||.|| = Bass-Serre translation length), and records the minimal slack.

Usage: python3 round28_finiteness_tmtest.py P Q MAXLEN MAXPAIRS
"""
import sys, math
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP
from collections import deque
P,Q,maxlen,maxpairs=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
G=FP(P,Q)
start=(((0,1),),((1,1),)); seen={start}; dq=deque([start])
viol={}; checks=0; minratio={}
while dq and len(seen)<maxpairs:
    g,h=dq.popleft(); gl,hl=list(g),list(h)
    for (x,y) in ((gl,hl),(hl,gl)):
        lx=G.tlen(x)
        for m in (3,4,5):
            ym=G.pw(y,m)
            for n in range(-8,9):
                if abs(n)<2 or math.gcd(n,m)!=1: continue
                lw=G.tlen(G.mul(G.pw(x,n),ym)); checks+=1
                if lw < (abs(n)-2)*lx:
                    viol[(m,n)]=viol.get((m,n),0)+1
                if lx>0 and abs(n)>=3:
                    r=lw/lx; key=m
                    minratio[key]=min(minratio.get(key,99),r-(abs(n)-2))
    for (ng,nh) in ((hl,gl),(G.inv(gl),hl),(gl,G.mul(hl,gl)),(gl,G.mul(gl,hl)),(gl,G.mul(hl,G.inv(gl))),(gl,G.mul(G.inv(gl),hl))):
        if len(ng)+len(nh)>maxlen: continue
        k=(tuple(ng),tuple(nh))
        if k not in seen: seen.add(k); dq.append(k)
print(P,Q,'pairs',len(seen),'checks',checks,'violations of ||g^n h^m|| >= (|n|-2)||g||:',viol,'min slack (in units of ||g||) per m:',minratio)
