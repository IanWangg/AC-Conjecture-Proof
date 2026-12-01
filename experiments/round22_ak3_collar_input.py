"""Encode anchored loop demands in spanning-tree coordinates for the native checker."""
from collections import defaultdict
from itertools import product,permutations
from round22_ak3_component_rules import signed
def expansion(m,f,s):
    rows=[(None,'x'),(None,'y')]
    for j,t in enumerate(s):
        i=f if m[min(j,len(m)-1)]=='A' else 1-f
        rows[i]=(j,rows[i],rows[1-i],t)
    leaves=[];copies=defaultdict(list)
    def walk(n,d,path):
        if n[0] is None:
            leaves.append((n[1] if d==1 else n[1].upper(),path));return
        j,a,b,t=n;l=len(leaves)
        if d==1:walk(a,1,path);walk(b,t,path+(j,))
        else:walk(b,-t,path+(j,));walk(a,-1,path)
        copies[j].append((path,l,len(leaves)))
    walk(rows[i],1,());index={p:k for k,(c,p) in enumerate(leaves)}
    edges=defaultdict(list)
    for p,k in index.items():
        if p:edges[p[-1]].append((index[p[:-1]],k))
    return [c for c,p in leaves],edges,[[[index[p],l,r] for p,l,r in vs] for vs in copies.values() if len(vs)>1]

def native_input(tag,m,e,pair,groups,opens):
    edges=[];width=0;off=0;bins=defaultdict(list)
    for h,pts,terms in groups:
        seen={0};todo=[0];tree=set()
        for v in todo:
            for c in 'xyXY':
                if (v,c) in h.walk:
                    n=h.walk[v,c][0]
                    if n not in seen:seen.add(n);todo.append(n);tree.add((v,c));tree.add((n,c.swapcase()))
        wt={}
        for a,c,b in h.positive:
            t=0
            if (a,c) not in tree:t=1<<width;width+=1
            wt[a,c]=wt[b,c.swapcase()]=t;edges.append([a+off,c,b+off,t])
        for c,v in pts:
            t=0;u=v
            for d in pair[int(c.lower()=='y')]:
                t^=wt[u,d];u=h.walk[u,d][0]
            bins[c].append((v+off,t))
        off+=h.n
    row=[tag,off,len(edges),*(t for qs in edges for t in qs),width]
    ss=list(signed(m,e));row.append(len(ss));keys=sorted(bins)
    for sg in ss:
        word,paths,loops=expansion(m,e['first_receiver'],sg);trials=set()
        for pick in product(*(set(permutations(bins[c])) for c in keys)):
            pool={c:iter(r) for c,r in zip(keys,pick)};items=[next(pool[c]) for c in word];loc=[t[0] for t in items]
            acc=[0]
            for _,v in items:acc.append(acc[-1]^v)
            maps=[]
            for es in paths.values():
                mm=tuple(sorted({(loc[a],loc[b]) for a,b in es}))
                if len(mm)!=len({a for a,b in mm}) or len(mm)!=len({b for a,b in mm}):break
                if len(mm)>1:maps.append(mm)
            else:
                tests=tuple(tuple(sorted(set((loc[j],acc[a]^acc[b]) for j,a,b in batch))) for batch in loops)
                if any(len(dict(q))!=len(q) for q in tests):continue
                trials.add((tuple(maps),tests))
        row.append(len(trials))
        for mv,lp in sorted(trials):
            for qs in (mv,lp):
                row.append(len(qs))
                for q in qs:row.extend([len(q),*(v for t in q for v in t)])
    row.extend([len(opens),*(v for s in opens for v in s)])
    return ' '.join(map(str,row))
