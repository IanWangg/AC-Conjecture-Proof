"""A double crossing imposes X Y = Y Z on the entry gap, overlap and exit gap."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations,product
from collections import defaultdict
import sys
from round23_ak3_macro import macro,DSU,possible_prefix
from round23_ak3_directed import setup
from round22_ak3_three_contacts import families

def action(base,minimum):
    identity=tuple((v,v) for v in range(len(base)));todo=[identity];seen={identity}
    for f in todo:
        for c in 'xXyY':
            nxt=tuple((v,next(iter(base[u][c]))) for v,u in f if c in base[u])
            if len(nxt)>=minimum and nxt not in seen:seen.add(nxt);todo.append(nxt)
    return [(f,dict(f),{b:a for a,b in f}) for f in todo]

def border_menus(actions,targets,a,b,left,right):
    # U,V may be empty. Every nonempty true gap has X=UV, Z=VU.
    out=defaultdict(set);minimum=min(map(len,targets))
    for fu,U,IU in actions:
        for fv,V,IV in actions:
            if a not in IV or IV[a] not in IU or b not in V or V[b] not in U:continue
            origin=IU[IV[a]];dest=U[V[b]]
            if origin not in left or dest not in right:continue
            X=tuple((s,V[t]) for s,t in fu if t in V)
            if len(X)<minimum:continue
            p=X;seen=set();T=dict(X)
            while len(p)>=minimum and p not in seen:
                seen.add(p);f=tuple((s,U[t]) for s,t in p if t in U)
                if f in targets:out[f].add((origin,dest))
                p=tuple((s,T[t]) for s,t in p if t in T)
    return out

def solve(base,ts,sector,split,flags=30):
    a,b,p,q=sector;n=len(base);_,live=macro(base,ts,sector,flags,split)
    targets={f for flags,f in live}
    if not targets:return []
    left=possible_prefix(base,a,p,range(split));right=possible_prefix(base,b,q,range(split,n))
    acts=action(base,min(map(len,targets)))
    overlap=border_menus(acts,targets,a,b,left,right)
    at=lambda i,j:i*n+j
    core=DSU(n*n)
    for i in range(n):
        for j in range(n):
            if i==j:continue
            for c in base[i].keys()&base[j].keys():core.join(at(i,j),at(next(iter(base[i][c])),next(iter(base[j][c]))))
    out=[]
    for flags,f in live:
        d=DSU(n*n);d.parent=core.parent[:]
        for u,v in f:
            if a!=u and b!=v:d.join(at(a,u),at(b,v));d.join(at(u,a),at(v,b))
        for u,v in overlap[f]:
            d.join(at(a,u),at(v,b));d.join(at(u,a),at(b,v))
        def good(r):
            return all(d.equal(at(i,k),at(j,l)) for xs in r for (i,j),(k,l) in combinations(xs,2))
        yes=sum(1<<k for k,rs in enumerate(ts) if flags>>k&1 and any(good(r) for r in rs))
        if yes:out.append((yes,f,sorted(overlap[f])))
    return out
if __name__=='__main__':
    w,charts=map(Path,sys.argv[1:3]);name='ABAB-07-02'
    for tag,m,e,pair,gs in families(charts,name):
        if tag not in (name+'_touch01_10_0',name+'_touch01_32_0'):continue
        g,tr=setup(gs,m,e)
        for line in (w/'traffic.log').read_text().splitlines():
            z=line.split()
            if z[0]!=tag or not int(z[1]):continue
            a,b,p,q=z[2:];live=solve(g,tr,(int(a),int(b),p,q),gs[0][0].n)
            print(tag,a,b,p,q,len(live),live[:1],flush=True)
