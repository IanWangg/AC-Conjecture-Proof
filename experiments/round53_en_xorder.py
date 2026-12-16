#!/usr/bin/env python3
# Round 53 en §1.6: PSL(2,p)-orders of x, y over all trace-triple representations with W -> +-I (same construction as round53_en_pslsep.cpp).
# usage: python3 round53_en_xorder.py W p1,p2,... [words...]
# for a relator W: enumerate PSL(2,p) reps via trace triples (same construction as pslsep) and record the PSL-order of x, y
import sys
from collections import Counter
def mul(m,n,p): return ((m[0]*n[0]+m[1]*n[2])%p,(m[0]*n[1]+m[1]*n[3])%p,(m[2]*n[0]+m[3]*n[2])%p,(m[2]*n[1]+m[3]*n[3])%p)
def inv(m,p): return (m[3],(-m[1])%p,(-m[2])%p,m[0])
def ev(w,g,p):
    r=(1,0,0,1)
    for c in w: r=mul(r,g[c],p)
    return r
def porder(m,p):
    r=m; k=1
    while not (r[1]==0 and r[2]==0 and r[0]==r[3] and (r[0]==1 or r[0]==p-1)):
        r=mul(r,m,p); k+=1
        if k>2*p+5: return -1
    return k
W=sys.argv[1]; primes=[int(a) for a in sys.argv[2].split(',')]
words=sys.argv[3:]
for p in primes:
    sq={}
    for r in range(p): sq.setdefault(r*r%p, r)
    inv2=pow(2,p-2,p)
    ords=Counter(); vals=Counter()
    for x in range(p):
        for y in range(p):
            for z in range(p):
                A=(0,p-1,1,x); B=None
                for c in range(1,p):
                    bb=(y+c*x)%p; disc=(bb*bb-4*(1+c*c+c*z))%p
                    if disc in sq:
                        u=(bb+sq[disc])*inv2%p; b11=(y-u)%p; b12=((b11*u-1)%p)*pow(c,p-2,p)%p
                        B=(b11,b12,c,u); break
                if B is None: continue
                g={'x':A,'X':inv(A,p),'y':B,'Y':inv(B,p)}
                Wm=ev(W,g,p)
                if not (Wm in ((1,0,0,1),(p-1,0,0,p-1))): continue
                # irreducible?  tr[A,B] != 2
                cm=ev('xyXY',g,p); irr=(cm[0]+cm[3])%p!=2
                ords[(porder(A,p),porder(B,p),irr)]+=1
                vals[tuple(min((ev(w,g,p)[0]+ev(w,g,p)[3])%p,(-(ev(w,g,p)[0]+ev(w,g,p)[3]))%p) for w in words)]+=1
    print(p, 'reps', sum(ords.values()), 'orders (x,y,irreducible):', dict(ords))
    print('   |traces| of words:', dict(vals))
