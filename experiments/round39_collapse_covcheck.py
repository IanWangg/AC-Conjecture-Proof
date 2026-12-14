#!/usr/bin/env python3
"""Round 39, track collapse: independent check of certificates/round39_collapse_sl2cov.txt (pure Python, exact mod p).
Each COV line is re-evaluated at K = r + n and K = r + 2n with explicit matrix powers x^K = A^K: det A = det B = 1,
W_K(A, B) = I and tr u_K != tr v_K.  Usage: python3 experiments/round39_collapse_covcheck.py certificates/round39_collapse_sl2cov.txt"""
# independent check of the COV lines: recompute W, u, v at K = r and K = r + n with exact matrix powers
import sys
def mul(a,b,p): return [(a[0]*b[0]+a[1]*b[2])%p,(a[0]*b[1]+a[1]*b[3])%p,(a[2]*b[0]+a[3]*b[2])%p,(a[2]*b[1]+a[3]*b[3])%p]
def inv(a,p): return [a[3]%p,(-a[1])%p,(-a[2])%p,a[0]%p]
def pw(a,k,p):
    r=[1,0,0,1]
    if k<0: a=inv(a,p); k=-k
    for _ in range(k): r=mul(r,a,p)
    return r
def ev(w,A,B,K,p):
    r=[1,0,0,1]
    for c in w:
        m={'x':A,'X':inv(A,p),'z':pw(A,K,p),'Z':pw(A,-K,p),'t':B,'T':inv(B,p)}[c]
        r=mul(r,m,p)
    return r
ok=bad=0
for l in open(sys.argv[1]):
    if not l.startswith('COV'): continue
    t=l.split(); p=int(t[1]); n=int(t[3]); r=int(t[4])
    B=list(map(int,t[5][2:].split(','))); A=list(map(int,t[6][2:].split(',')))
    W,u,v=t[8],t[9],t[10]
    good=(A[0]*A[3]-A[1]*A[2])%p==1 and (B[0]*B[3]-B[1]*B[2])%p==1
    for K in (r+n, r+2*n):
        if ev(W,A,B,K,p)!=[1,0,0,1]: good=False
        U=ev(u,A,B,K,p); V=ev(v,A,B,K,p)
        if (U[0]+U[3])%p==(V[0]+V[3])%p: good=False
    ok+=good; bad+=not good
print('COV lines OK', ok, 'BAD', bad)
