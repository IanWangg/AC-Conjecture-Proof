#!/usr/bin/env python3
"""Round 33, track collins: conjugacy of exponent-+-1 elements in fibred one-relator groups <x,y | W>.

(1) Magnus-Moldavanskii fibration.  For W with primitive abelianisation (a,b), chi = (b,-a)/gcd kills W.  A basis change
    x' (chi=1), y' (chi=0) is found by the Euclidean algorithm; W' = W(x(x',y'), y(x',y')) is rewritten over
    a_i = x'^i y' x'^-i.  If the extreme indices m, M each occur exactly once (exponent +-1) in the cyclic rewritten
    relator R, then H = <a_m..a_M | R> is free on a_m..a_{M-1} and on a_{m+1}..a_M, so G = F_r x|_phi <x'>,
    r = M-m, phi(a_i) = a_{i+1}  (Magnus-Karrass-Solitar / Lyndon-Schupp IV.5; flag `ok`).
(2) For u, t with chi = +-1: u = h_u x'^{+-1}; h x' ~ h' x'  <=>  h' = k h phi(k)^-1 for some k in F (twisted conjugacy).
(3) level2(): the twisted-conjugacy equation in F/gamma_3(F) via the Magnus embedding mod degree 3 (exact linear algebra).
(4) Cyclic-cover test: rho: F -> Q (Q a small permutation group) with rho o phi^p = rho (period of the shift register
    s_{n+r} = f(s_n..s_{n+r-1}) given by R) gives a homomorphism G -> Q wr C_p <= S_{pn}; the cycle type of the image of
    h x' is p times that of the cycle product rho(h) rho(phi h) ... rho(phi^{p-1} h).  Different cycle types refute
    u ~ t^{+-1}.  build_perms() writes the explicit permutations X, Y (Round 31 'SEP' format, letters applied left to
    right), which round31_bridge2_check.py verifies independently (W(X,Y)=1, cycle types of u, t differ).
Usage:
  round33_collins_fbc.py struct W
  round33_collins_fbc.py level2 FILE            (lines "W u t ...")
  round33_collins_fbc.py cc FILE TRIALS NMAX    (lines "W u t ..."; prints CCSEP / CCNOSEP / NOTFIB)
  round33_collins_fbc.py cert FILE              (CCSEP lines -> SEP lines with explicit permutations)
"""
import sys, random
"""Free-by-cyclic structure of G=<x,y|W> (W with unique max/min chi-height) and level-2 twisted conjugacy test."""
from fractions import Fraction
from math import gcd
INV = {'x':'X','X':'x','y':'Y','Y':'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
def red(w):
    out=[]
    for c in w:
        if out and out[-1]==INV[c]: out.pop()
        else: out.append(c)
    return ''.join(out)
def cred(w):
    w=red(w)
    while len(w)>=2 and w[0]==INV[w[-1]]: w=w[1:-1]
    return w
def ab(w): return (w.count('x')-w.count('X'), w.count('y')-w.count('Y'))
def sub(m,w): return red(''.join(m[c] for c in w))
def mk(xim,yim): return {'x':xim,'X':inv(xim),'y':yim,'Y':inv(yim)}

def chi_of(W):
    a,b=ab(W); p,q=b,-a; g=gcd(abs(p),abs(q)); return (p//g,q//g)

def basis_change(chi):
    """Return substitution S (x,y -> words in x',y' written as x,y) with chi'(x')=1, chi'(y')=0,
    and the forward map F (x',y' -> words in x,y)."""
    # basis e1,e2 as words in original x,y ; expressions of x,y in terms of E1,E2 (written with letters x,y)
    e=[ 'x','y' ]; c=[chi[0],chi[1]]
    ex={'x':'x','y':'y'}  # original x,y as words in current basis symbols (x=E1,y=E2)
    def substE(m):  # apply substitution on basis symbols to expressions
        for k in ex: ex[k]=sub(m,ex[k])
    while not ((abs(c[0])==1 and c[1]==0) or (c[0]==0 and abs(c[1])==1)):
        if c[0]==0 or c[1]==0:
            raise Exception('bad')
        if abs(c[0])>=abs(c[1]):
            s = 1 if (c[0]>0)==(c[1]>0) else -1
            # e1 <- e1 * e2^{-s} : c1 <- c1 - s c2
            e[0]=red(e[0]+(inv(e[1]) if s==1 else e[1])); c[0]-=s*c[1]
            # old E1 = E1new * E2^{s}
            substE(mk('x'+('y' if s==1 else 'Y'),'y'))
        else:
            s = 1 if (c[0]>0)==(c[1]>0) else -1
            e[1]=red(e[1]+(inv(e[0]) if s==1 else e[0])); c[1]-=s*c[0]
            substE(mk('x','y'+('x' if s==1 else 'X')))
    # now one of c is +-1, other 0; arrange x' with chi=+1
    if c[0]==0:
        e=[e[1],e[0]]; c=[c[1],c[0]]; substE(mk('y','x'))
    if c[0]==-1:
        e[0]=inv(e[0]); c[0]=1; substE(mk('X','y'))
    S=mk(ex['x'],ex['y']); Fw=mk(e[0],e[1])
    return S,Fw

def rewrite(w):
    """w word in x',y' (letters x,y). returns (list of (height,exp) for y-letters merged, final height)"""
    h=0; out=[]
    for ch in w:
        if ch=='x': h+=1
        elif ch=='X': h-=1
        else:
            e=1 if ch=='y' else -1
            if out and out[-1][0]==h:
                out[-1]=(h,out[-1][1]+e)
                if out[-1][1]==0: out.pop()
            else: out.append((h,e))
    return out,h

def freered(L):
    out=[]
    for (i,e) in L:
        if out and out[-1][0]==i:
            ne=out[-1][1]+e
            out.pop()
            if ne!=0: out.append((i,ne))
        else: out.append((i,e))
    return out
def finv(L): return [(i,-e) for (i,e) in reversed(L)]

class FBC:
    def __init__(self,W):
        self.W=W
        self.chi=chi_of(W)
        self.S,self.F=basis_change(self.chi)
        W2=cred(sub(self.S,W))
        R,h=rewrite(W2); assert h==0
        # cyclic merge
        while len(R)>1 and R[0][0]==R[-1][0]:
            i=R[0][0]; e=R[0][1]+R[-1][1]; R=R[1:-1]
            if e: R=[(i,e)]+R
        self.W2=W2; self.R=R
        idx=[i for i,e in R]; self.m=min(idx); self.M=max(idx)
        cm=[(k,e) for k,(i,e) in enumerate(R) if i==self.m]; cM=[(k,e) for k,(i,e) in enumerate(R) if i==self.M]
        self.ok = len(cm)==1 and abs(cm[0][1])==1 and len(cM)==1 and abs(cM[0][1])==1
        self.asc_up = len(cM)==1 and abs(cM[0][1])==1
        self.asc_dn = len(cm)==1 and abs(cm[0][1])==1
        self.rank=self.M-self.m
        self.memo={}
    def solve_top(self,j):
        # a_{M+j} in terms of a_{m+j}..a_{M+j-1}: R shifted by j: ... a_{M+j}^e ...
        R=[(i+j,e) for i,e in self.R]
        k=[t for t,(i,e) in enumerate(R) if i==self.M+j][0]; e=R[k][1]
        before=R[:k]; after=R[k+1:]
        # before * a^e * after = 1 -> a^e = before^-1 after^-1
        sol=finv(before)+finv(after)
        if e==-1: sol=finv(sol)
        return sol
    def solve_bot(self,j):
        R=[(i+j,e) for i,e in self.R]
        k=[t for t,(i,e) in enumerate(R) if i==self.m+j][0]; e=R[k][1]
        before=R[:k]; after=R[k+1:]
        sol=finv(before)+finv(after)
        if e==-1: sol=finv(sol)
        return sol
    def gen(self,i):
        """a_i as reduced list over basis a_m..a_{M-1}"""
        if self.m<=i<self.M: return [(i,1)]
        if i in self.memo: return self.memo[i]
        if i>=self.M:
            sol=self.solve_top(i-self.M)
        else:
            sol=self.solve_bot(i-self.m)
        res=[]
        for (k,e) in sol:
            g=self.gen(k)
            if e<0: g=finv(g); e=-e
            for _ in range(e): res=freered(res+g)
        self.memo[i]=res
        return res
    def elt(self,w):
        """element w of G (word in x,y) -> (h as list over basis, n) with w = h x'^n"""
        w2=red(sub(self.S,w))
        L,n=rewrite(w2)
        res=[]
        for (k,e) in L:
            g=self.gen(k)
            if e<0: g=finv(g); e=-e
            for _ in range(e): res=freered(res+g)
        return res,n
    def phi(self,L):
        res=[]
        for (k,e) in L:
            g=self.gen(k+1)
            if e<0: g=finv(g); e=-e
            for _ in range(e): res=freered(res+g)
        return res

"""Level-2 (F/gamma_3) twisted conjugacy obstruction for exponent +-1 elements of free-by-cyclic one-relator groups."""
from fractions import Fraction

def magnus2(L,base,r):
    v=[0]*r; m=[[0]*r for _ in range(r)]
    for (i,e) in L:
        k=i-base
        # (v,m)*(e e_k, C(e,2) E_kk) = (v+e e_k, m + C + v (e e_k)^T)
        for a in range(r):
            if v[a]: m[a][k]+=v[a]*e
        m[k][k]+=e*(e-1)//2
        v[k]+=e
    return v,m

def solve_rational(Amat,b):
    """Gaussian elimination over Q. returns (status, x) status 'unique','none','multi'"""
    n=len(Amat); N=len(Amat[0])
    M=[[Fraction(x) for x in row]+[Fraction(bb)] for row,bb in zip(Amat,b)]
    piv=[]; r=0
    for c in range(N):
        p=None
        for i in range(r,n):
            if M[i][c]!=0: p=i;break
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        pv=M[r][c]
        M[r]=[x/pv for x in M[r]]
        for i in range(n):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*bq for a,bq in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==n: break
    for i in range(r,n):
        if M[i][N]!=0: return 'none',None
    if r<N: return 'multi',(M,piv)
    x=[Fraction(0)]*N
    for i,c in enumerate(piv): x[c]=M[i][N]
    return 'unique',x

def level2(G,hu,ht,phi_is_inverse=False):
    """test whether ht in [hu]_phi in F/gamma_3, F free on a_m..a_{M-1}; phi(a_i)=a_{i+1}"""
    base=G.m; r=G.rank
    # images of basis under phi
    imgs=[G.phi([(base+i,1)]) for i in range(r)]
    Phi=[[0]*r for _ in range(r)]; Ms=[]
    for i,L in enumerate(imgs):
        v,m=magnus2(L,base,r)
        for a in range(r): Phi[a][i]=v[a]
        Ms.append(m)
    vh,mh=magnus2(hu,base,r); vh2,mh2=magnus2(ht,base,r)
    # (I-Phi) kappa = vh2 - vh
    IA=[[ (1 if a==b else 0)-Phi[a][b] for b in range(r)] for a in range(r)]
    st,kap=solve_rational(IA,[vh2[a]-vh[a] for a in range(r)])
    if st!='unique': return ('L1-'+st,None)
    if any(k.denominator!=1 for k in kap): return ('L1-OBSTRUCTION',kap)
    kap=[int(k) for k in kap]
    Pk=[sum(Phi[a][b]*kap[b] for b in range(r)) for a in range(r)]
    RHS=[[mh2[a][b]-mh[a][b]+sum(kap[i]*Ms[i][a][b] for i in range(r))+vh2[a]*Pk[b]-kap[a]*vh[b] for b in range(r)] for a in range(r)]
    K0=[[ (kap[a]*kap[b] if a<b else (kap[a]*(kap[a]-1)//2 if a==b else 0)) for b in range(r)] for a in range(r)]
    def L(K):
        PKP=[[sum(Phi[a][i]*K[i][j]*Phi[b][j] for i in range(r) for j in range(r) if K[i][j]) for b in range(r)] for a in range(r)]
        return [[K[a][b]-PKP[a][b] for b in range(r)] for a in range(r)]
    LK0=L(K0)
    D=[[RHS[a][b]-LK0[a][b] for b in range(r)] for a in range(r)]
    # check antisymmetry
    for a in range(r):
        for b in range(r):
            if D[a][b]+D[b][a]!=0: return ('ASYM-FAIL',None)
    pairs=[(a,b) for a in range(r) for b in range(a+1,r)]
    cols=[]
    for (a,b) in pairs:
        E=[[0]*r for _ in range(r)]; E[a][b]=1; E[b][a]=-1
        LE=L(E); cols.append([LE[p][q] for (p,q) in pairs])
    Amat=[[cols[j][i] for j in range(len(pairs))] for i in range(len(pairs))]
    st,x=solve_rational(Amat,[D[p][q] for (p,q) in pairs])
    if st=='unique':
        bad=[ (pairs[i],x[i]) for i in range(len(x)) if x[i].denominator!=1]
        if bad: return ('L2-OBSTRUCTION',bad)
        return ('L2-pass',kap)
    return ('L2-'+st,None)

"""Cyclic-cover (wreath) test: homomorphisms rho: F -> Q (F = fibre, free) with rho o phi^p = rho,
giving G -> Q wr C_p; compare Q-classes (cycle types) of cycle products of u and t."""

def perm_mul(p,q):  # left action: (p*q)(i) = p(q(i))
    return tuple(p[i] for i in q)
def perm_inv(p):
    r=[0]*len(p)
    for i,j in enumerate(p): r[j]=i
    return tuple(r)
def cycle_type(p):
    n=len(p); seen=[False]*n; ct=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=True; j=p[j]; l+=1
            ct.append(l)
    return tuple(sorted(ct))

class Grp:
    def __init__(self,gens):
        # closure
        n=len(gens[0]); e=tuple(range(n))
        els=[e]; idx={e:0}; frontier=[e]
        while frontier:
            nf=[]
            for a in frontier:
                for g in gens:
                    b=perm_mul(g,a)
                    if b not in idx: idx[b]=len(els); els.append(b); nf.append(b)
            frontier=nf
        self.els=els; self.idx=idx; N=len(els)
        self.mul=[[idx[perm_mul(a,b)] for b in els] for a in els]
        self.inv=[idx[perm_inv(a)] for a in els]
        self.ct=[cycle_type(a) for a in els]
        self.N=N

_GDEF = {
    'S3': [(1,0,2),(1,2,0)],
    'A4': [(1,2,0,3),(1,0,3,2)],
    'S4': [(1,0,2,3),(1,2,3,0)],
    'A5': [(1,2,0,3,4),(0,1,3,4,2)],
    'S5': [(1,0,2,3,4),(1,2,3,4,0)],
    # PSL(2,7) on the projective line over F_7 (x->x+1, x->-1/x; point 7 = infinity), order 168
    'L27': [(1, 2, 3, 4, 5, 6, 0, 7),(7, 6, 3, 2, 5, 4, 1, 0)],
    'S7': [(1,0,2,3,4,5,6),(1,2,3,4,5,6,0)],
}
_GCACHE = {}

class _Groups(dict):
    """lazy, cached: a group is built (closure + multiplication table) only when it is looked up"""
    def __getitem__(self, k):
        if k not in _GCACHE:
            _GCACHE[k] = Grp(_GDEF[k])
        return _GCACHE[k]
    def __iter__(self): return iter(_GDEF)
    def __contains__(self, k): return k in _GDEF
    def keys(self): return _GDEF.keys()

def groups():
    return _Groups()

def raw_elt(G,w):
    """element w (word in x,y) -> (list of (height,exp) raw over a_i, n)"""
    w2=red(sub(G.S,w))
    L,n=rewrite(w2)
    return L,n

class CC:
    def __init__(self,G):
        self.G=G; self.r=G.rank; self.m=G.m; self.M=G.M
        # recurrence: a_{M+j} = word in a_{m+j}..a_{M+j-1} from R shifted (solve_top(0) gives indices relative)
        self.top=G.solve_top(0)  # list (index,exp) indices in [m, M-1]
    def sequence(self,Q,init,nmax):
        """s_n for n=m.. ; init = list of r element-indices for a_m..a_{M-1}; returns (seq,period) or (seq,None)"""
        r=self.r; m=self.m; s=list(init); mul=Q.mul; inv=Q.inv
        top=[(i-m,e) for i,e in self.top]  # relative offsets 0..r-1
        start=tuple(init)
        n=0
        while True:
            # compute s[n+r] from s[n..n+r-1]
            v=0
            for (o,e) in top:
                g=s[n+o]
                if e<0: g=inv[g]; e=-e
                for _ in range(e): v=mul[v][g]
            s.append(v); n+=1
            if tuple(s[n:n+r])==start: return s,n
            if n>=nmax: return s,None
    def cycprod(self,Q,s,p,L,shift):
        """prod_{j=0}^{p-1} rho_j(h), h = prod a_{i}^{e} (raw, heights i+shift >= m), rho_j(a_i)=s[i+j-m]"""
        mul=Q.mul; inv=Q.inv; m=self.m
        v=0
        for j in range(p):
            for (i,e) in L:
                k=(i+shift+j-m)%p
                g=s[k]
                if e<0: g=inv[g]; e=-e
                for _ in range(e): v=mul[v][g]
        return v

def prep(G,u,t):
    Lu,nu=raw_elt(G,u); Lt,nt=raw_elt(G,t)
    # exponent +1 normalisation: element = h x^n ; if n=-1, use inverse: (h x^-1)^-1 = x h^-1 ~ h^-1 x
    if nu==-1: Lu=finv(Lu)
    if nt==-1: Lt=finv(Lt)
    eps=1 if nu==nt else -1
    return Lu,Lt,eps

def run(W,u,t,Qs,trials,nmax,seed=1,verbose=False):
    G=FBC(W)
    if not G.ok: return None
    cc=CC(G)
    Lu,Lt,eps=prep(G,u,t)
    rnd=random.Random(seed)
    for qn in Qs:
        Q=Qs[qn]
        for tr in range(trials):
            init=[rnd.randrange(Q.N) for _ in range(G.rank)]
            s,p=cc.sequence(Q,init,nmax)
            if p is None: continue
            s=s[:p]
            pu=cc.cycprod(Q,s,p,Lu,0); pt=cc.cycprod(Q,s,p,Lt,0)
            if verbose: print(qn,'p',p,Q.ct[pu],Q.ct[pt])
            if Q.ct[pu]!=Q.ct[pt]:
                return (qn,init,p,Q.ct[pu],Q.ct[pt],eps)
    return False
"""Turn a CCSEP line into an explicit permutation certificate (SEP W u t n X.. Y..) in the Round 31 format
(x -> X, y -> Y acting as 'apply letters left to right', i.e. inverse of the left-action images)."""


def build(W,qn,init,p):
    G=FBC(W); assert G.ok
    cc=CC(G); Q=groups()[qn]
    s,pp=cc.sequence(Q,init,p+1)
    assert pp==p, (pp,p)
    s=s[:p]
    n=len(Q.els[0]); N=p*n
    Xp=[0]*N; Yp=[0]*N
    for j in range(p):
        sig=Q.els[s[(-j-G.m)%p]]
        for w in range(n):
            Xp[j*n+w]=((j+1)%p)*n+w
            Yp[j*n+w]=j*n+sig[w]
    def inv_(P):
        r=[0]*len(P)
        for i,v in enumerate(P): r[v]=i
        return r
    PX={'x':Xp,'X':inv_(Xp),'y':Yp,'Y':inv_(Yp)}
    def lev(word):  # left action image of a word in x',y'
        res=list(range(N))
        for c in reversed(word):
            P=PX[c]; res=[P[i] for i in res]
        return res
    X=lev(G.S['x']); Y=lev(G.S['y'])
    # output inverses for the right-action checker
    return inv_(X),inv_(Y)


def write_ccdata(qfile, out, groupnames=('S3','A4','S4','A5','S5','L27')):
    """input file for round33_collins_ccsearch.cpp"""
    Qs=groups(); o=open(out,'w')
    o.write('%d\n'%len(groupnames))
    for gn in groupnames:
        Q=Qs[gn]; cts=sorted(set(Q.ct)); cid={c:i for i,c in enumerate(cts)}
        o.write('%s %d %d\n'%(gn,Q.N,len(Q.els[0])))
        for a in range(Q.N): o.write(' '.join(map(str,Q.mul[a]))+'\n')
        o.write(' '.join(map(str,Q.inv))+'\n')
        o.write(' '.join(str(cid[c]) for c in Q.ct)+'\n')
        for a in range(Q.N): o.write(' '.join(map(str,Q.els[a]))+'\n')
    qs=[]
    for line in open(qfile):
        f=line.split()
        if not f or f[0].startswith('#'): continue
        W,u,t=f[:3]; G=FBC(W)
        if not G.ok: continue
        Lu,Lt,eps=prep(G,u,t); m=G.m
        top=[(i-m,e) for i,e in G.solve_top(0)]
        qs.append((W,u,t,G.rank,m,top,[(i-m,e) for i,e in Lu],[(i-m,e) for i,e in Lt]))
    o.write('%d\n'%len(qs))
    for (W,u,t,r,m,top,Lu,Lt) in qs:
        o.write('%s %s %s %d %d\n'%(W,u,t,r,m))
        for L in (top,Lu,Lt): o.write('%d '%len(L)+' '.join('%d %d'%(i,e) for i,e in L)+'\n')
    o.close()

def compact_cert(W,u,t,qn,init,p):
    """CCCERT line for round33_collins_cccheck.py"""
    G=FBC(W); Q=groups()[qn]
    top=[(i-G.m,e) for i,e in G.solve_top(0)]
    return 'CCCERT %s %s %s Sx=%s Sy=%s m=%d top=%s Q=%d init=%s p=%d'%(W,u,t,G.S['x'],G.S['y'],G.m,
        ','.join('%d:%d'%(i,e) for i,e in top),len(Q.els[0]),';'.join(','.join(map(str,Q.els[k])) for k in init),p)

def write_gapdata(qfile, out):
    """GAP input for round33_collins_gq.g: [W,u,t,r,R,Lu,Lt] with indices relative to m"""
    o=open(out,'w'); o.write('DATA:=[\n'); first=True
    for line in open(qfile):
        f=line.split()
        if not f or f[0].startswith('#'): continue
        W,u,t=f[:3]; G=FBC(W)
        if not G.ok: continue
        Lu,Lt,eps=prep(G,u,t); m=G.m
        gl=lambda L: '['+','.join('[%d,%d]'%(i-m,e) for i,e in L)+']'
        o.write(('' if first else ',\n')+'["%s","%s","%s",%d,%s,%s,%s]'%(W,u,t,G.rank,gl(G.R),gl(Lu),gl(Lt))); first=False
    o.write('];\n'); o.close()

def build_from_gap(W, n, imgs):
    """explicit SEP perms from a GAP homomorphism rho: G_p -> Q (imgs[j] = 0-based image list of rho(a_{m+j})
    in GAP's right action).  Left-action homomorphism = inverse permutations."""
    G=FBC(W); p=len(imgs); N=p*n; m=G.m
    seq=[]
    for im in imgs:
        r=[0]*n
        for i,v in enumerate(im): r[v]=i
        seq.append(r)
    Xp=[0]*N; Yp=[0]*N
    for j in range(p):
        sig=seq[(-j-m)%p]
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

def _cc_line(W,u,t,trials,nmax,seed):
    Qs=groups(); order=['S4','A5','S3','A4','S5','L27']
    res=run(W,u,t,{k:Qs[k] for k in order},trials,nmax,seed=seed)
    if res is None: return 'NOTFIB %s %s %s'%(W,u,t)
    if res is False: return 'CCNOSEP %s %s %s'%(W,u,t)
    return 'CCSEP %s %s %s %s init=%s p=%d ct_u=%s ct_t=%s eps=%d'%(W,u,t,res[0],','.join(map(str,res[1])),res[2],
            str(res[3]).replace(' ',''),str(res[4]).replace(' ',''),res[5])

if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='struct':
        G=FBC(sys.argv[2])
        print('chi',G.chi,'S(x)',G.S['x'],'S(y)',G.S['y'],"W'",G.W2,'R',G.R,'m',G.m,'M',G.M,'fibred',G.ok,'rank',G.rank)
    elif mode=='level2':
        for line in open(sys.argv[2]):
            f=line.split()
            if not f or f[0].startswith('#'): continue
            W,u,t=f[:3]; G=FBC(W)
            if not G.ok: print('NOTFIB',W,u,t); continue
            hu,nu=G.elt(u); ht,nt=G.elt(t)
            gu=hu if nu==1 else finv(hu); gt=ht if nt==1 else finv(ht)
            st=level2(G,gu,gt)[0]
            print(st,W,u,t,'rank',G.rank,'eps',1 if nu==nt else -1,flush=True)
    elif mode=='cc':
        trials=int(sys.argv[3]); nmax=int(sys.argv[4])
        for k,line in enumerate(open(sys.argv[2])):
            f=line.split()
            if not f or f[0].startswith('#'): continue
            print(_cc_line(f[0],f[1],f[2],trials,nmax,k*7+1),flush=True)
    elif mode=='ccdata':
        write_ccdata(sys.argv[2], sys.argv[3])
    elif mode=='compact':
        for line in open(sys.argv[2]):
            f=line.split()
            if not f or f[0]!='CCSEP': continue
            init=[int(v) for v in f[5].split('=')[1].split(',')]
            print(compact_cert(f[1],f[2],f[3],f[4],init,int(f[6].split('=')[1])))
    elif mode=='gapdata':
        write_gapdata(sys.argv[2], sys.argv[3])
    elif mode=='gapcert':
        for line in open(sys.argv[2]):
            f=line.split()
            if not f or f[0]!='GQSEP': continue
            kv=dict(z.split('=',1) for z in f[4:])
            n=int(kv['n']); imgs=[list(map(int,z.split(','))) for z in kv['imgs'].strip(';').split(';')]
            X,Y=build_from_gap(f[1],n,imgs)
            print('SEP',f[1],f[2],f[3],len(X),' '.join(map(str,X)),' '.join(map(str,Y)))
    elif mode=='cert':
        for line in open(sys.argv[2]):
            f=line.split()
            if not f or f[0]!='CCSEP': continue
            W,u,t,qn=f[1],f[2],f[3],f[4]
            init=[int(v) for v in f[5].split('=')[1].split(',')]
            p=int(f[6].split('=')[1])
            X,Y=build(W,qn,init,p)
            print('SEP',W,u,t,len(X),' '.join(map(str,X)),' '.join(map(str,Y)))
