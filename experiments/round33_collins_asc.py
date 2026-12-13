#!/usr/bin/env python3
"""Round 33, track collins: cyclic-cover test (Lemma 3.1) for the ascending relator XXXXYYXXXYxxyyxxY (V20b).
G = ascending HNN extension of F_r: only a_m occurs once in R, so the shift register s_k = rho(a_{m+k}) can only be run
downwards (a_m solved from R); it is eventually periodic, and the periodic part satisfies every shifted relation (checked
below), so Lemma 3.1 applies to it.  Output: explicit permutations in the Round 31 SEP format (letters act left to right),
checked independently by round31_bridge2_check.py sep and round33_collins_sepcheck.g.
Usage: round33_collins_asc.py FILE TRIALS NMAX   (lines "W u t ..."; only non-fibred W are processed)
The search is randomised; the certificate in certificates/round33_collins_sep_explicit.txt (degree 98) was found with
Q = S_7 (degree 7), the one of degree 1180 with Q = A_5."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round33_collins_fbc import *
def run_asc(W,u,t,trials,nmax,seed=1):
    G=FBC(W); assert G.asc_dn and not G.asc_up
    m,M,r=G.m,G.M,G.rank
    bot=G.solve_bot(0)   # a_m in terms of a_{m+1}..a_M
    bot=[(i-m,e) for i,e in bot]  # offsets 1..r
    Lu,nu=raw_elt(G,u); Lt,nt=raw_elt(G,t)
    if nu==-1: Lu=finv(Lu)
    if nt==-1: Lt=finv(Lt)
    Qs=groups(); rnd=random.Random(seed)
    for qn in ['S3','A4','S4','A5','S5','L27','S7']:
        Q=Qs[qn]
        for tr in range(trials):
            # state: values at offsets k+1..k+r (k decreasing); store seq dict offset->value
            vals={i: rnd.randrange(Q.N) for i in range(1,r+1)}
            seen={}; k=0
            while True:
                st=tuple(vals[k+i] for i in range(1,r+1))
                if st in seen: break
                seen[st]=k
                v=0
                for (o,e) in bot:
                    g=vals[k+o]
                    if e<0: g=Q.inv[g]; e=-e
                    for _ in range(e): v=Q.mul[v][g]
                vals[k]=v; k-=1
                if -k>nmax: break
            if -k>nmax: continue
            k0=seen[st]; p=k0-k   # state at k equals state at k0 (k0>k)
            # periodic sequence: index i in [k+1, k0] ... values valid for indices >= k+1; period p
            # build s[i mod p] for all i using indices in [k+1, k+p]
            seq={}
            for i in range(k+1,k+p+1): seq[i%p]=vals[i]
            # verify relation at all shifts mod p (sanity)
            def val(i): return seq[i%p]
            ok=True
            for j in range(p):
                v=0
                for (i,e) in G.R:
                    g=val(i-m+j)
                    if e<0: g=Q.inv[g]; e=-e
                    for _ in range(e): v=Q.mul[v][g]
                if v!=0: ok=False;break
            if not ok: continue
            def cyc(L):
                v=0
                for j in range(p):
                    for (i,e) in L:
                        g=val(i-m+j)
                        if e<0: g=Q.inv[g]; e=-e
                        for _ in range(e): v=Q.mul[v][g]
                return v
            pu,pt=cyc(Lu),cyc(Lt)
            if Q.ct[pu]!=Q.ct[pt]:
                return qn,p,[seq[i] for i in range(p)],Q.ct[pu],Q.ct[pt]
    return None
def build_seq(W,qn,seqlist):
    """explicit SEP line (Round 31 format) from a periodic sequence seq[i mod p] = rho(a_{m+i})"""
    G=FBC(W); Q=groups()[qn]; p=len(seqlist); n=len(Q.els[0]); N=p*n; m=G.m
    Xp=[0]*N; Yp=[0]*N
    for j in range(p):
        sig=Q.els[seqlist[(-j-m)%p]]
        for w in range(n):
            Xp[j*n+w]=((j+1)%p)*n+w; Yp[j*n+w]=j*n+sig[w]
    def inv_(P):
        rr=[0]*len(P)
        for i,v in enumerate(P): rr[v]=i
        return rr
    PX={'x':Xp,'X':inv_(Xp),'y':Yp,'Y':inv_(Yp)}
    def lev(word):
        res=list(range(N))
        for c in reversed(word):
            P=PX[c]; res=[P[i] for i in res]
        return res
    X=lev(G.S['x']); Y=lev(G.S['y'])
    return inv_(X),inv_(Y)
if __name__=='__main__':
    for line in open(sys.argv[1]):
        f=line.split()
        W,u,t=f[:3]
        G=FBC(W)
        if G.ok: continue
        res=run_asc(W,u,t,int(sys.argv[2]),int(sys.argv[3]))
        if res is None: print('ASCNOSEP',W,u,t,flush=True); continue
        qn,p,seq,cu,ct=res
        X,Y=build_seq(W,qn,seq)
        print('SEP',W,u,t,len(X),' '.join(map(str,X)),' '.join(map(str,Y)),flush=True)
        print('# ASCSEP',W,u,t,qn,'p=%d'%p,cu,ct,file=sys.stderr,flush=True)
