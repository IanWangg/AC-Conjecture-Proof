"""Decide a bounded-genus orientable surface with prescribed free-group cuffs by cutting arcs."""
from functools import lru_cache
from itertools import combinations
from round22_ak3_shared import necklace,inverse
from round22_ak3_menu import exponents
import sys
@lru_cache(None)
def search(cuffs,genus):
    if not cuffs:return True
    xs,ys=zip(*(exponents(w) for w in cuffs))
    if sum(xs) or sum(ys):return False
    # Minimize the number of possible inverse partners at the selected letter.
    text=''.join(cuffs);_,i,j=min((text.count(c.swapcase()),i,j) for i,w in enumerate(cuffs) for j,c in enumerate(w))
    w=cuffs[i][j:]+cuffs[i][:j];others=cuffs[:i]+cuffs[i+1:];c=w[0].swapcase()
    for k,v in enumerate(others):
        for t,d in enumerate(v):
            if d==c and solve([*others[:k],*others[k+1:],w[1:]+v[t+1:]+v[:t]],genus):return True
    for t in range(1,len(w)):
        if w[t]!=c:continue
        a,b=w[1:t],w[t+1:]
        if genus and solve([*others,a,b],genus-1):return True
        for mask in range(1<<len(others)):
            A=[v for k,v in enumerate(others) if mask>>k&1]+[a]
            B=[v for k,v in enumerate(others) if not mask>>k&1]+[b]
            for h in range(genus+1):
                if solve(A,h) and solve(B,genus-h):return True
    return False
def solve(cuffs,g):
    return search(tuple(sorted(filter(None,map(necklace,cuffs)))),g)
if __name__=='__main__':
    if len(sys.argv)>1:
        print(int(solve(sys.argv[2:],int(sys.argv[1]))));sys.exit()
    from round23_ak3_prefix import A,B,P
    print(A,B,B,P,flush=True)
    for g in range(3):
        yes=solve([A,B,B,P],g)
        print(g,yes,search.cache_info(),flush=True)
        if yes:break
