"""A signed cyclic subword discrepancy certificate for a flat product budget."""
from collections import Counter
from functools import lru_cache
from elementary_verify import inverse
def vec(w):return w.count('x')-w.count('X'),w.count('y')-w.count('Y')
@lru_cache(30000)
def current(w,k):
    n=len(w);p=w*((n+k-2)//n+1);out=Counter()
    for i in range(n):
        s=p[i:i+k];v=inverse(s)
        if s<v:out[s]+=1
        else:out[v]-=1
    return out
def check(q):
    a,b,t,n,m=q
    x,y=vec(a);u,v=vec(b);i,j=vec(t)
    det=x*v-y*u;assert abs(det)==1
    h=(i*v-j*u)*det;l=(j*x-i*y)*det
    for k in (2,3,4,5,6,8,10,12,16):
        bound=6*(k-1)*(n+m-1)
        if len(t)+abs(h)*len(a)+abs(l)*len(b)<=bound:continue
        d=current(t,k).copy()
        for coeff,w in [(h,a),(l,b)]:
            for s,num in current(w,k).items():d[s]-=coeff*num
        diff=sum(map(abs,d.values()))
        if diff<=bound:continue
        # Independently count literal cyclic windows in the entire oriented
        # boundary, with no signed representative lookup.
        # Include the cancelling opposite pairs as dictated by the exact budget.
        cuffs=[inverse(t)]
        for word,total,signed in [(a,n,h),(b,m,l)]:
            assert (total+signed)%2==0 and abs(signed)<=total
            cuffs.extend([word]*((total+signed)//2)+[inverse(word)]*((total-signed)//2))
        raw=Counter(''.join(w[(z+j)%len(w)] for j in range(k)) for w in cuffs for z in range(len(w)))
        allwords=set(raw)|{s[::-1].swapcase() for s in raw}
        assert sum(abs(raw[s]-raw[s[::-1].swapcase()]) for s in allwords)==2*diff
        return k,diff,bound
    return None
