"""Nonempty-seam atlas for the six-product family with a single switch; test the common first donor."""
from pathlib import Path
from collections import defaultdict,Counter
from functools import lru_cache
import hashlib,json,os,subprocess,sys
from round22_ak3_disk_atlas import DiskAtlas
from round22_ak3_atlas import signature
from round22_ak3_orbits import Core
from round22_ak3_coset_moves import oriented_point
from round22_ak3_shared import necklace,inverse
from round23_ak3_fixed_six import groups
from round23_ak3_handle_queue import boundary
from round22_ak3_disks_collect import digest
from round23_ak3_six_budget import excess

def menu(w):
    items=defaultdict(set)
    for (row,f,s,u,v,p),sigs in groups(w).items():
        a,b=(u,v) if f==0 else (v,u);n,m=((5,6),(6,5))[f];q=' '.join(map(str,(a,b,p,n,m)))
        items[row,f,p,q].update(sigs)
    return [(key,sorted(s)) for key,s in sorted(items.items(),key=lambda x:(x[0][0]!=7,x[0][0],len(x[0][2])))]
def check_state(st,ws,pair,f,sigs):
    h=Core(st);sets=defaultdict(Counter)
    for v,w in zip(ws,st):
        for i,s in ((i,s) for i in (0,1) for s in (1,-1)):
            if necklace(pair[i] if s==1 else inverse(pair[i]))==v:
                t=oriented_point(h,w,pair[i],s);sets[i,s][t]+=1
    source=tuple(sorted(set(sets[f,1])|set(sets[f,-1])))
    todo=[source];paths={source:''}
    for pts in todo:
        for c in 'xXyY':
            if not all((u,c) in h.walk for u in pts):continue
            z=tuple(h.walk[u,c][0] for u in pts)
            if z not in paths:paths[z]=paths[pts]+c;todo.append(z)
    matches={}
    for sig in sigs:
        s=1 if sig[0]=='+' else -1
        for orientation in (-1,1):
            if sum(sets[f,orientation].values())!=sig[1:].count('+'):continue
            if sum(sets[f,-orientation].values())!=sig[1:].count('-'):continue
            for pts in todo:
                rem={z:sets[1-f,z].copy() for z in (-1,1)}
                for u,v in zip(source,pts):
                    for z in (-1,1):rem[z*s][v]-=sets[f,z][u]
                if any(t<0 for v in rem.values() for t in v.values()):continue
                if sum(rem[orientation].values())==1 and not sum(rem[-orientation].values()):
                    matches.setdefault(sig,paths[pts]);break
    return matches
def run(w,index):
    (row,f,p,q),sigs=menu(w)[int(index.split('.')[0])]
    if '.' in index:
        q=' '.join([*q.split()[:3],*index.split('.')[1:]])
    a,b,p,n,m=q.split();pair=[a,b];ws,_=boundary(q+' 0');ws=tuple(sorted(map(necklace,ws)))
    dest=w/'six-atlas'/index;(dest/'nodes').mkdir(parents=True,exist_ok=True)
    full=' '.join(map(str,(a,b,p,n,m)));lo,hi=excess(a,b,p);deletions=[]
    for i,j in [(int(n)-2,int(m)),(int(n),int(m)-2)]:
        if i<lo or j<hi:continue
        line=' '.join(map(str,(a,b,p,i,j)));d={}
        for eng in ('area','disk'):d[eng]=list(map(int,subprocess.check_output([w/eng],input=line+'\n',text=True).split()[:4]))
        assert d['area'][0]==d['disk'][0];deletions.append([line,d])
    (dest/'root.json').write_text(json.dumps(dict(query=q,row=row,first=f,signs=sigs,words=ws,deletions=deletions,node=digest(ws))))
    solver=DiskAtlas(w,dest,'skip');solver.folder=dest/'oracle';solver.folder.mkdir(exist_ok=True);solver.set_pair(pair)
    try:states=solver.atlas(ws)
    finally:solver.close()
    hits=[];counts=Counter()
    for j,st in enumerate(states):
        matches={} if "." in index else check_state(st,ws,pair,f,sigs)
        if matches:hits.append([j,matches]);counts.update(matches.keys())
    rec=dict(query=q,total=len(states),hits=hits,counts=dict(counts))
    (dest/'verdict.json').write_text(json.dumps(rec));print(index,row,len(states),dict(counts),[u[1]['area'][0] for u in deletions],flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2])
