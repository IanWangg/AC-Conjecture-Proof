#!/usr/bin/env python3
"""Round 35, track family: PSL(2, l) quotients of the undecided two-syllable census classes
(x^a y x^-b y, x y^c x y^-d) of results/round34_e562_census.txt (report research/round-35-family.md section 4).

For G = <x,y | x^a y x^-b y, x y^c x y^-d>, z1 = x^p (p = a+b) and z2 = y^q (q = c+d) are central, and a non-abelian
image in PSL(2, l) factors through H = <x,y | x^p, y^q, (x^-b y)^2, (y^-d x)^2> (projectively).  With trace
coordinates x = tr X, y = tr Y, z = tr XY and X^-b Y projectively an involution etc. the conditions are
   U_{p-1}(x) = 0,  U_{q-1}(y) = 0,  U_b(x) y = U_{b-1}(x) z,  U_d(y) x = U_{d-1}(y) z,
(U = Chebyshev polynomials of the second kind; tr(X^-b Y) = U_b(x) y - U_{b-1}(x) z), plus irreducibility
x^2+y^2+z^2-xyz-4 != 0.  Every hit is re-verified directly on the original relators (+-I) and non-commutation.

Usage:
  python3 -B experiments/round35_family_psl2.py scan LO HI CLASS [CLASS ...]   # primes LO..HI (numpy), first hit per class
  python3 -B experiments/round35_family_psl2.py norms CLASS [CLASS ...]         # Galois norms of the eliminant E(x,y)
  python3 -B experiments/round35_family_psl2.py census N                         # every two-syllable class labelled 'undecided' in
      # results/round34_e562_census.txt (a superset of R34's final list of 44; their status is in results/round35_family_census.txt), primes <= N
CLASS is written r1,r2 (e.g. xxxxyXXXy,xyyyyyyyxYYYY).  The norms mode: E = U_b(x) U_{d-1}(y) y - U_d(y) U_{b-1}(x) x over
x = 2cos(pi j/p), y = 2cos(pi l/q); a prime l admits a hit only if it divides the norm of some Galois orbit (or l | 2pq
degenerate cases), and norm +-1 for every orbit means no irreducible PSL(2, F) representation in any characteristic
(for orbits with U_{b-1}(x) != 0, U_{d-1}(y) != 0; the degenerate cases are checked separately in the report).
"""
import sys, re, math
import numpy as np

# ---- matrices mod l and trace-coordinate realisation
def inv(w): return ''.join(c.swapcase() for c in reversed(w))
def mul(A,B,l):
    return ((A[0]*B[0]+A[1]*B[2])%l, (A[0]*B[1]+A[1]*B[3])%l, (A[2]*B[0]+A[3]*B[2])%l, (A[2]*B[1]+A[3]*B[3])%l)
def minv(A,l): return (A[3]%l, (-A[1])%l, (-A[2])%l, A[0]%l)
def evalw(w,X,Y,l):
    M=(1,0,0,1); d={'x':X,'y':Y,'X':minv(X,l),'Y':minv(Y,l)}
    for ch in w: M=mul(M,d[ch],l)
    return M
def is_pm_one(M,l): return (M[1]%l==0 and M[2]%l==0 and (M[0]-M[3])%l==0 and (M[0]*M[0])%l==1)
def commute_proj(X,Y,l):
    C=mul(mul(X,Y,l),mul(minv(X,l),minv(Y,l),l),l)
    return is_pm_one(C,l)
def sqrt_mod(n,l):
    n%=l
    if n==0: return 0
    if pow(n,(l-1)//2,l)!=1: return None
    for r in range(l):
        if r*r%l==n: return r
def mats_from_traces(x,y,z,l):
    X=(x%l, l-1, 1, 0)   # [[x,-1],[1,0]]
    for a in range(l):
        # Y=[[a,b],[c,d]], d=y-a, z = x*a + b - c  (tr(XY) = x a + (-1) c + b*1 ... compute properly below)
        d=(y-a)%l
        # XY = [[x a - c, x b - d],[a, b]] -> tr = x a - c + b
        # b = z - x a + c ; det: a d - b c = 1 -> a d - (z - x a + c) c = 1 -> c^2 + (z - x a) c + (1 - a d) = 0
        B=(z - x*a)%l; C=(1 - a*d)%l
        disc=(B*B-4*C)%l
        r=sqrt_mod(disc,l)
        if r is None: continue
        c=((-B+r)*pow(2,l-2,l))%l
        b=(z - x*a + c)%l
        Y=(a,b,c,d)
        assert (a*d-b*c)%l==1
        return X,Y
    return None
def search(r1,r2,primes,maxhits=1):
    hits=[]
    for l in primes:
        for x in range(l):
            for y in range(l):
                for z in range(l):
                    # irreducibility: tr[X,Y] = x^2+y^2+z^2-xyz-2 != 2
                    if (x*x+y*y+z*z-x*y*z-4)%l==0: continue
                    m=mats_from_traces(x,y,z,l)
                    if m is None: continue
                    X,Y=m
                    if is_pm_one(evalw(r1,X,Y,l),l) and is_pm_one(evalw(r2,X,Y,l),l) and not commute_proj(X,Y,l):
                        hits.append((l,X,Y))
                        if len(hits)>=maxhits: return hits
    return hits

# ---- two-syllable classes
def parse_class(s):
    r1,r2=s.split(',')
    m1=re.fullmatch(r'(x+)y(X+)y',r1); m2=re.fullmatch(r'xy(y*)x(Y+)',r2)
    if not m1 or not m2: return None
    a=len(m1.group(1)); b=len(m1.group(2)); c=1+len(m2.group(1)); d=len(m2.group(2))
    return a,b,c,d
def Umod(n,t,l):
    # Chebyshev U_n(t) mod l, U_-1 = 0, U_0 = 1
    if n==-1: return 0
    u0,u1=0,1
    for _ in range(n): u0,u1=u1,(t*u1-u0)%l
    return u1
def primes_upto(N):
    s=[True]*(N+1); s[0]=s[1]=False
    for i in range(2,int(N**.5)+1):
        if s[i]:
            for j in range(i*i,N+1,i): s[j]=False
    return [i for i in range(N+1) if s[i]]
def search_two(a,b,c,d,r1,r2,primes,maxhits=1):
    p=a+b; q=c+d; hits=[]
    for l in primes:
        if l<5: continue
        xs=[x for x in range(l) if Umod(p-1,x,l)==0]
        ys=[y for y in range(l) if Umod(q-1,y,l)==0]
        for x in xs:
            Ub=Umod(b,x,l); Ub1=Umod(b-1,x,l)
            for y in ys:
                Ud=Umod(d,y,l); Ud1=Umod(d-1,y,l)
                cands=[]
                if Ub1%l!=0:
                    z=(Ub*y*pow(Ub1,l-2,l))%l; cands=[z]
                elif Ub*y%l==0:
                    cands=list(range(l))
                for z in cands:
                    if (Ud*x - Ud1*z)%l!=0: continue
                    if (x*x+y*y+z*z-x*y*z-4)%l==0: continue
                    m=mats_from_traces(x,y,z,l)
                    if m is None: continue
                    X,Y=m
                    if is_pm_one(evalw(r1,X,Y,l),l) and is_pm_one(evalw(r2,X,Y,l),l) and not commute_proj(X,Y,l):
                        hits.append((l,X,Y,x,y,z))
                        if len(hits)>=maxhits: return hits
    return hits

# ---- fast numpy scan
def Uvec(n, t, l):
    if n == -1: return np.zeros_like(t)
    u0 = np.zeros_like(t); u1 = np.ones_like(t)
    for _ in range(n):
        u0, u1 = u1, (t * u1 - u0) % l
    return u1
def scan(cls, P):
    a,b,c,d = parse_class(cls); r1,r2 = cls.split(',')
    p=a+b; q=c+d
    for l in P:
        if l < 7: continue
        t = np.arange(l, dtype=np.int64)
        xs = t[Uvec(p-1,t,l)==0]; ys = t[Uvec(q-1,t,l)==0]
        if len(xs)==0 or len(ys)==0: continue
        for x in xs.tolist():
            Ub = int(Uvec(b, np.array([x]), l)[0]); Ub1 = int(Uvec(b-1, np.array([x]), l)[0])
            if Ub1 == 0: continue
            for y in ys.tolist():
                Ud = int(Uvec(d, np.array([y]), l)[0]); Ud1 = int(Uvec(d-1, np.array([y]), l)[0])
                z = (Ub*y*pow(Ub1, l-2, l)) % l
                if (Ud*x - Ud1*z) % l: continue
                if (x*x+y*y+z*z-x*y*z-4) % l == 0: continue
                m = mats_from_traces(x,y,z,l)
                if m is None: continue
                X,Y = m
                if is_pm_one(evalw(r1,X,Y,l),l) and is_pm_one(evalw(r2,X,Y,l),l) and not commute_proj(X,Y,l):
                    return (l,X,Y,(x,y,z))
    return None

# ---- Galois norms of the eliminant
mp=None
def Ump(n,t):
    import mpmath as mp
    if n==-1: return mp.mpf(0)
    u0,u1=mp.mpf(0),mp.mpf(1)
    for _ in range(n): u0,u1=u1,t*u1-u0
    return u1
def norms(cls):
    import mpmath as mp
    from sympy import factorint
    mp.mp.dps=120
    a,b,c,d=parse_class(cls); p=a+b; q=c+d
    N=2*p*q//math.gcd(2*p,2*q)*1  # lcm(2p,2q)
    N=(2*p)*(2*q)//math.gcd(2*p,2*q)
    units=[u for u in range(1,N) if math.gcd(u,N)==1]
    seen=set(); out=[]
    for j in range(1,p):
        for l in range(1,q):
            key=(min(j%(2*p),(-j)%(2*p)), min(l%(2*q),(-l)%(2*q)))
            if key in seen: continue
            orb=set()
            for u in units:
                jj=(u*j)%(2*p); ll=(u*l)%(2*q)
                orb.add((min(jj,2*p-jj), min(ll,2*q-ll)))
            seen|=orb
            prod=mp.mpf(1); degen=False
            for (jj,ll) in orb:
                x=2*mp.cos(mp.pi*jj/p); y=2*mp.cos(mp.pi*ll/q)
                E=Ump(b,x)*Ump(d-1,y)*y-Ump(d,y)*Ump(b-1,x)*x
                prod*=E
            n=int(mp.nint(prod))
            err=abs(prod-n)
            out.append(((j,l),len(orb),n,err))
    print(cls,'(a,b,c,d)=',(a,b,c,d),'p,q=',p,q)
    for (jl,size,n,err) in out:
        f=factorint(abs(n)) if n!=0 else {0:1}
        print('   orbit of (j,l)=%s size %d norm %d err %.1e factors %s'%(jl,size,n,float(err),f))
    sys.stdout.flush()

def census_classes(path='results/round34_e562_census.txt'):
    out=[]
    for line in open(path):
        if ': undecided' not in line or 'canon' not in line: continue
        m=re.search(r'minlen (\d+) order +(\d+) .* canon (\S+) ', line)
        if m: out.append((int(m.group(1)), m.group(2), m.group(3)))
    return out

if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='scan':
        lo=int(sys.argv[2]); hi=int(sys.argv[3])
        P=[x for x in primes_upto(hi) if x>=lo]
        for cls in sys.argv[4:]:
            r=scan(cls,P)
            print(('HIT ' if r else 'NOHIT ')+cls, r if r else '(primes %d..%d)'%(lo,hi)); sys.stdout.flush()
    elif mode=='norms':
        import mpmath as mp
        from sympy import factorint
        mp.mp.dps=120
        for cls in sys.argv[2:]: norms(cls)
    elif mode=='census':
        N=int(sys.argv[2]); P=primes_upto(N)
        for (L,order,cls) in census_classes():
            pc=parse_class(cls)
            if pc is None:
                print('NONTWO len',L,'order',order,cls); continue
            a,b,c,d=pc; r1,r2=cls.split(',')
            h=search_two(a,b,c,d,r1,r2,P)
            if h:
                l,X,Y,x,y,z=h[0]
                print('HIT len',L,'order',order,cls,'(a,b,c,d)=',pc,'l=',l,'X=',X,'Y=',Y,'traces',(x,y,z))
            else:
                print('NOHIT len',L,'order',order,cls,'(a,b,c,d)=',pc,'(primes <= %d)'%N)
            sys.stdout.flush()
