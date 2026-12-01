"""Enumerate all partial gluings of equal intermediate cuffs in a six-product expression."""
from functools import lru_cache
from itertools import product
from collections import Counter
def plan(mode,f,sign):
    moves=[];slots=[0,1]
    for j,c in enumerate(mode+mode[-1]):
        r=f^(c=='B');moves.append((r,slots[r],slots[1-r],1 if sign[j]=='+' else -1));slots[r]=j+2
    return moves
@lru_cache(None)
def envelope(mode,f,sign,oriented):
    moves=plan(mode,f,sign);r=moves[-1][0];initial=[0,0];initial[r]=1
    states={(*initial,0)};net=initial[:]
    for r,a,b,s in reversed(moves):
        nextset=set()
        for x,y,g in states:
            ns=[x,y];minimum=abs(net[r]) if oriented else ns[r]%2
            for used in range(ns[r],minimum-1,-2):
                v=ns[:];v[1-r]+=used;v[r]=used;nextset.add((*v,g+(ns[r]-used)//2))
        net[1-r]+=s*net[r];states=nextset
    out=set()
    for x,y,g in states:
        for n in range(x,(abs(net[0]) if oriented else x%2)-1,-2):
            for m in range(y,(abs(net[1]) if oriented else y%2)-1,-2):
                out.add((n,m,(g+(x+y-n-m)//2)*(1 if oriented else 2)))
    # Lower genus with fewer or equal cuffs is the stronger implication.
    return tuple(sorted(z for z in out if not any(t!=z and all(a<=b for a,b in zip(t,z)) for t in out)))
@lru_cache(None)
def flux(mode,f,sign,oriented):
    edges=plan(mode,f,sign);n=len(edges)+2
    weights=[0]*n;maxima=[0]*n;weights[-1]=maxima[-1]=1
    for j,(_,a,b,s) in reversed(list(enumerate(edges,2))):
        weights[a]+=weights[j];weights[b]+=s*weights[j];maxima[a]+=maxima[j];maxima[b]+=maxima[j]
    opts=[range(hi,(abs(w) if oriented else hi%2)-1,-2) for w,hi in zip(weights,maxima)]
    result={}
    for h in product(*opts[2:]):
        supply=[0]*n;supply[-1]=1
        for k,(_,a,b,_) in enumerate(edges):supply[a]+=h[k];supply[b]+=h[k]
        if any(v>u or (v-u)%2 for v,u in zip(h,supply[2:])):continue
        for i,j in product(*opts[:2]):
            if i>supply[0] or j>supply[1]:continue
            cost=1+sum(h)-i-j
            if oriented:assert cost%2==0;cost//=2
            result[i,j]=min(result.get((i,j),cost),cost)
    return tuple(sorted((i,j,g) for (i,j),g in result.items() if not any((k,l)!=(i,j) and k<=i and l<=j and b<=g for (k,l),b in result.items())))
def verified(mode,f,s,orient):
    if not orient:s='++++++'
    a=envelope(mode,f,s,orient);assert a==flux(mode,f,s,orient);return a
if __name__=='__main__':
    from pathlib import Path
    from round23_ak3_six import universe
    import sys,json
    counts=Counter();by={}
    for q,ls in universe().items():
        for m,r,k,f,ss in ls:
            for s in ss:
                for o in (False,True):
                    p=verified(m,f,s,o);counts[m,o]+=len(p)
    print(counts);print(flux.cache_info())
