"""Two synchronized tracks on one connector. A lone crossing reads its full label in a core."""
from collections import defaultdict
from itertools import combinations,product
from functools import lru_cache
from pathlib import Path
import sys
from round23_ak3_directed import setup
from round22_ak3_three_contacts import families
from round22_ak3_shared import inverse

def signatures(base,p,q):
    # A connector reading p h q^{-1} acts as a partial injection on the disjoint cores.
    base=[{c:next(iter(ts)) for c,ts in row.items()} for row in base]
    def step(m,c):
        return tuple((a,base[b][c]) for a,b in m if c in base[b])
    start=tuple((i,i) for i in range(len(base)))
    for c in p:start=step(start,c)
    seed=(start,p[-1]);todo=[seed];seen={seed};out=set();suf=inverse(q)
    for t,last in todo:
        if last!=suf[0].swapcase():
            f=t
            for c in suf:f=step(f,c)
            out.add(f)
        for c in 'xXyY':
            if c==last.swapcase():continue
            z=(step(t,c),c)
            if z not in seen:seen.add(z);todo.append(z)
    return out

class DSU:
    def __init__(self,n):self.parent=list(range(n))
    def id(self,a):
        tab=self.parent
        while tab[a]!=a:tab[a]=tab[tab[a]];a=tab[a]
        return a
    def join(self,a,b):
        x=self.id(a);y=self.id(b);self.parent[x]=y
    def equal(self,a,b):return self.id(a)==self.id(b)

def possible_prefix(base,root,p,side):
    out=set()
    for u in side:
        if u==root:continue
        pos=u
        for c in p:
            if c not in base[pos]:break
            pos=next(iter(base[pos][c]))
            if pos==root:out.add(u)
        else:out.add(u)
    return out

def macro(base,rules,sector,flags,split):
    a,b,p,q=sector;n=len(base);I=lambda a,b:a*n+b
    base_dsu=DSU(n*n)
    for i in range(n):
        for j in range(n):
            if i==j:continue
            for c in base[i].keys()&base[j].keys():
                base_dsu.join(I(i,j),I(next(iter(base[i][c])),next(iter(base[j][c]))))
    # Two crossings in one episode start in the same component and finish in the other.
    left=possible_prefix(base,a,p,range(split));right=possible_prefix(base,b,q,range(split,n))
    for u,v in product(left,right):
        base_dsu.join(I(a,u),I(v,b));base_dsu.join(I(u,a),I(b,v))
    roots=[base_dsu.id(i) for i in range(n*n)]
    root_ids={v:i for i,v in enumerate(sorted(set(roots)))}
    at=lambda x,y:root_ids[roots[I(x,y)]]
    alts=[]
    for ss in rules:
        distinct=set()
        for t in ss:
            checks=set()
            for pairs in t:
                for (v,w),(x,y) in combinations(pairs,2):
                    A,B=at(v,x),at(w,y)
                    if A!=B:checks.add(tuple(sorted((A,B))))
            distinct.add(tuple(sorted(checks)))
        alts.append(sorted(distinct,key=len))
    maps=signatures(base,p,q);live=[]
    for m in maps:
        comp=DSU(len(root_ids))
        for u,v in m:
            if a!=u and b!=v:
                comp.join(at(a,u),at(b,v));comp.join(at(u,a),at(v,b))
        yes=sum(1<<j for j,rs in enumerate(alts) if flags>>j&1 and any(all(comp.equal(i,k) for i,k in r) for r in rs))
        if yes:live.append((yes,m))
    return len(maps),live

if __name__=='__main__':
    w,charts=map(Path,sys.argv[1:3]);name='ABAB-07-02'
    for tag,m,e,pair,gs in families(charts,name):
        if tag not in (name+'_touch01_10_0',name+'_touch01_32_0'):continue
        g,tr=setup(gs,m,e)
        for line in (w/'traffic.log').read_text().splitlines():
            z=line.split()
            if z[0]!=tag or not int(z[1]):continue
            a,b,p,q=z[2:];num,live=macro(g,tr,(int(a),int(b),p,q),30,gs[0][0].n)
            print(tag,a,b,p,q,num,len(live),live[:2],flush=True)
