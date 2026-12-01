"""Check integer turn weights by all-pairs shortest paths on allowed corners."""
from collections import Counter

def canonical(w):
    return min(w[i:]+w[:i] for i in range(len(w)))
def inverse(w):
    return w[::-1].swapcase()
def check(words,proof,restrict=False,forbidden=()):
    banned={tuple(sorted(p)) for p in forbidden}
    multiplicity=Counter(canonical(w) for w in words)
    words=sorted(multiplicity,key=lambda w:(len(w),w))
    turns=[(w,i) for w in words for i in range(len(w))]
    lab=[w[i] for w,i in turns]
    succ=[turns.index((w,(i+1)%len(w))) for w,i in turns]
    edge_id={}
    n=len(turns);theta=proof['turn'];beta=proof['edge'];scale=proof['scale']
    assert scale>0 and len(theta)==n
    inf=10**25
    dist=[[inf]*n for _ in turns]
    # A turn i immediately precedes its outgoing letter. Traversing its glued
    # edge to a mate at q takes the vertex link to the turn following q.
    for i,(u,a) in enumerate(turns):
        for q,(v,b) in enumerate(turns):
            if lab[i]!=lab[q].swapcase() or (min(i,q),max(i,q)) in banned:continue
            # Only aligned inverses are forbidden. Production primitive slopes
            # and source words are never proper powers. Match the chosen
            # alignment for periodic control inputs too.
            if canonical(inverse(u))==v:
                base=min(u,v);other=max(u,v)
                offset=(base+base).index(inverse(other))
                pi=a if u==base else (offset+len(u)-1-a)%len(u)
                pq=b if v==base else (offset+len(v)-1-b)%len(v)
                if pi==pq:continue
            e=(i,succ[q]);dual=(q,succ[i])
            if dual in edge_id:
                k,sg=edge_id[dual];edge_id[e]=(k,-sg)
            else:
                k=sum(1 for _,sign in edge_id.values() if sign==1)
                edge_id[e]=(k,1)
            k,sg=edge_id[e];dist[e[0]][e[1]]=theta[i]+sg*beta[k]
    assert len(beta)==len(edge_id)//2
    original=[r.copy() for r in dist]
    # Nonempty paths only. Arbitrary negative weights are safe here.
    for k in range(n):
        for i in range(n):
            d=dist[i][k]
            if d==inf:continue
            for j,v in enumerate(dist[k]):
                if v!=inf and d+v<dist[i][j]:dist[i][j]=d+v
    assert min(dist[i][i] for i in range(n))>=scale
    total=sum(multiplicity[w]*theta[i] for i,(w,_) in enumerate(turns))
    N=sum(len(w)*v for w,v in multiplicity.items());b=sum(multiplicity.values())
    if restrict:
        slack=total-scale*(N//2-b+2)
        if slack<0:return None
        bounds={}
        for (i,j),(idx,sg) in edge_id.items():
            q=succ.index(j)
            pair=tuple(sorted((i,q)))
            upper=min(multiplicity[turns[i][0]],multiplicity[turns[q][0]])
            if dist[j][i]==inf:upper=0
            else:
                excess=original[i][j]+dist[j][i]-scale
                if excess>0:upper=min(upper,slack//excess)
            bounds[pair]=min(bounds.get(pair,upper),upper)
        lower={k:0 for k in bounds}
        incident=[[p for p in bounds if i in p] for i in range(n)]
        changed=True
        while changed:
            changed=False
            for i,edges in enumerate(incident):
                m=multiplicity[turns[i][0]]
                hi=sum(bounds[e] for e in edges);lo=sum(lower[e] for e in edges)
                if hi<m or lo>m:return None
                for e in edges:
                    a=max(lower[e],m-hi+bounds[e]);b=min(bounds[e],m-lo+lower[e])
                    if a>b:return None
                    if (a,b)!=(lower[e],bounds[e]):changed=True;lower[e]=a;bounds[e]=b
        return [list(p) for p,v in bounds.items() if not v]
    assert total<scale*(N//2-b+2)
    return total,scale*(N//2-b+2)
