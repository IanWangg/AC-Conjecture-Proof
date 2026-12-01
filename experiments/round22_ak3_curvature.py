"""Find an integer dual bound on the vertex count in a dipole-free diagram."""
import sys,time
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import shortest_path

def inv(w):return w.swapcase()[::-1]
def canon(w):return min(w[i:]+w[:i] for i in range(len(w)))
from functools import lru_cache
def check(words,K=4,near=False,forbidden=()):
    return cached(tuple(words),K,near,tuple(map(tuple,forbidden)))
@lru_cache(maxsize=900)
def cached(words,K,near,forbidden):
    banned={tuple(sorted(p)) for p in forbidden}
    counts=Counter(map(canon,words));words=sorted(counts,key=lambda w:(len(w),w))
    sy=[];mult=[];nx=[];origin=[]
    for w in words:
        n=len(w);offset=len(sy);base=canon(inv(w));back=base<w
        if back:shift=(base+base).index(inv(w))
        for i,c in enumerate(w):
            sy.append(c);mult.append(counts[w]);nx.append(offset+(i+1)%n)
            origin.append((min(base,w),(shift+n-1-i)%n if back else i,back))
    t=len(sy);edge={};nvar=t*2
    for i in range(t):
        for q in range(t):
            if (min(i,q),max(i,q)) in banned or sy[q]!=inv(sy[i]) or origin[q][:2]==origin[i][:2] and origin[q][2]!=origin[i][2]:continue
            j=nx[q];dual=(q,nx[i])
            if dual in edge:
                index,coef=edge[dual];edge[i,j]=(index,-coef)
            else:edge[i,j]=(nvar,1);nvar+=1
    rows=[];cols=[];vals=[];rhs=[];used=set()
    def row(terms,b):
        for i,a in terms:
            rows.append(len(rhs));cols.append(i);vals.append(-a)
        rhs.append(-b)
    for (i,j),(ix,sg) in edge.items():row([(i,1),(ix,sg),(t+i,1),(t+j,-1)],1/K)
    def cycle(vertices):
        v=tuple(vertices);n=len(v);s=v.index(min(v));v=v[s:]+v[:s]
        if v in used:return False
        used.add(v);terms=[(i,1) for i in v]
        for i,j in zip(v,v[1:]+v[:1]):terms.append(edge[i,j])
        row(terms,1);return True
    for i,j in edge:
        if (j,i) in edge and i<j:cycle([i,j])
    c=np.zeros(nvar);c[:t]=mult
    for rnd in range(80):
        A=coo_matrix((vals,(rows,cols)),shape=(len(rhs),nvar)).tocsr()
        r=linprog(c,A_ub=A,b_ub=rhs,bounds=(-30,30),method='highs',options={'threads':1,'time_limit':4.0})
        if not r.success:return None
        E=sum(mult)//2;b=sum(counts.values())
        if not near and r.fun>=E-b+2-1e-6:return None
        adj=np.full((t,t),np.inf)
        for (i,j),(ix,sg) in edge.items():adj[i,j]=max(1e-9,r.x[i]+sg*r.x[ix]+r.x[t+i]-r.x[t+j])
        d,pred=shortest_path(adj,directed=True,return_predecessors=True)
        added=False
        for i,j in edge:
            if d[j,i]+adj[i,j]>=1-1e-7:continue
            path=[i]
            while path[-1]!=j:path.append(int(pred[j,path[-1]]))
            added=cycle(path[::-1]) or added
        if not added:
            scale=100000
            weights=np.rint(r.x*scale).astype(int)
            weights[:t]+=2
            if not near and sum(int(m)*int(a) for m,a in zip(mult,weights))>=scale*(E-b+2):return None
            return dict(scale=scale,turn=weights[:t].tolist(),edge=weights[2*t:].tolist())
    return None
if __name__=='__main__':
    for line in sys.stdin:
        start=time.monotonic();print(check(line.split(),int(sys.argv[1])),round(time.monotonic()-start,2),flush=True)
