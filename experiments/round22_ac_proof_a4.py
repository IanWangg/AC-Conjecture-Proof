"""Simultaneous normalized outer equation over all A4 evaluations of the free fibre."""
from itertools import combinations,product
import json
from round19_ac_proof_wirtinger_outer import setup
N=12**3
M=(1<<N)-1
ID=(0,0,M,0,0)

def packed(vals):
    return tuple(sum(1<<j for j,v in enumerate(vals) if pred(v)) for pred in
                 (lambda v:v&1,lambda v:v&2,lambda v:v//4==0,lambda v:v//4==1,lambda v:v//4==2))
def mul(g,h):
    a,b,i,j,k=g;x,y,l,m,n=h
    return (a^(x&i)^(y&j)^((x^y)&k), b^(y&i)^((x^y)&j)^(x&k),
            (i&l)|(j&n)|(k&m),(i&m)|(j&l)|(k&n),(i&n)|(j&m)|(k&l))
def inverse(g):
    a,b,i,j,k=g
    return mul((0,0,i,k,j),(a,b,M,0,0))
def comm(g,h):return mul(mul(g,h),mul(inverse(g),inverse(h)))
def evaluate(w,gens):
    z=ID
    for l in w:
        g=gens['uvw'.index(l.lower())]
        z=mul(z,g if l.islower() else inverse(g))
    return z
def pw(g,n):
    z=ID
    for _ in range(abs(n)):z=mul(z,g if n>0 else inverse(g))
    return z
def tr(g):
    assert g[2]==M
    return g[0]|g[1]<<N
def reduce(v,p):
    while v and v.bit_length() in p:v^=p[v.bit_length()]
    return v
def main():
    gs=[packed([v[i] for v in product(range(12),repeat=3)]) for i in range(3)]
    shift,a=setup()
    ss=[evaluate(w,gs) for w in shift]
    A=evaluate(a,gs)
    basis=[]; piv={}; paths=[]
    def add(g,h,path):
        v=reduce(tr(g)|(tr(h)<<(2*N)),piv)
        if v:
            piv[v.bit_length()]=v;basis.append((g,h));paths.append(path)
    for i,j in combinations(range(3),2):add(comm(gs[i],gs[j]),comm(ss[i],ss[j]),[i,j])
    for (g,h),path in zip(basis,paths):
        for i,(u,v) in enumerate(zip(gs,ss)):add(comm(g,u),comm(h,v),path+[i])
    rows={}
    V=evaluate('Uvw',gs)
    for n in (6,-6,2,-2,3,-3,1,-1):
        K=pw(gs[2],n); sk=pw(ss[2],n)
        def residual(k,v,s):return tr(mul(mul(k,pw(v,n)),inverse(mul(A,s))))
        r=residual(K,V,sk);p={}
        transforms={}; count=0
        for g,h in basis:
            for column in [residual(mul(K,g),V,mul(sk,h))^r,residual(K,mul(V,g),sk)^r]:
                z=column; mask=1<<count; count+=1
                while z and z.bit_length() in p:
                    i=z.bit_length();z^=p[i];mask^=transforms[i]
                if z:p[z.bit_length()]=z;transforms[z.bit_length()]=mask
        rem=r; solution=0
        while rem and rem.bit_length() in p:
            i=rem.bit_length();rem^=p[i];solution^=transforms[i]
        rows[n]=dict(rank=len(p),passes=not rem,remainder_weight=rem.bit_count())
        if not rem:
            for side,label in enumerate(('k_correction','V_correction')):
                rows[n][label]=[path for i,path in enumerate(paths) if solution>>(2*i+side)&1]
    print(json.dumps(dict(derived_rank=len(basis),exponents=rows),indent=2))
if __name__=='__main__':main()
