"""All initial products on the same receiver occur at every surviving occurrence of that receiver."""
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import hashlib,json,subprocess,sys
from round22_ak3_disk_atlas import DiskAtlas
from round22_ak3_disks_collect import digest
from round22_ak3_coset_moves import oriented_point
from round22_ak3_orbits import Core
from round22_ak3_marking import charts
from round22_ak3_shared import necklace,inverse
from round23_ak3_handle_queue import boundary
from round23_ak3_register import chart
from round23_ak3_six_budget import excess
def prefix(mode,s):
    return s[:(mode+'B').index('B')]
def common(st,ws,pair,f,signs):
    graph=Core(st);bins=defaultdict(Counter)
    for word,t in zip(ws,st):
        for i,u in enumerate(pair):
            for sg in (-1,1):
                if word==necklace(u if sg==1 else inverse(u)):
                    bins[i,sg][oriented_point(graph,t,u,sg)]+=1
    src=tuple(sorted(set(bins[f,1])|set(bins[f,-1])))
    todo=[src];seen={src}
    for x in todo:
        for c in 'xXyY':
            if all((v,c) in graph.walk for v in x):
                y=tuple(graph.walk[v,c][0] for v in x)
                if y not in seen:seen.add(y);todo.append(y)
    @lru_cache(None)
    def possible(s,j,budget):
        if j==len(s):return True
        coeff=1 if s[j]=='+' else -1
        for y in todo:
            rem=list(budget)
            for u,v in zip(src,y):
                for sg in (-1,1):rem[2*v+(coeff*sg<0)]-=bins[f,sg][u]
            if min(rem)>=0 and possible(s,j+1,tuple(rem)):return True
        return False
    capacity=tuple(bins[1-f,sg][v] for v in range(graph.n) for sg in (1,-1))
    return {s:possible(s,0,capacity) for s in signs}
def produce(w,item,chartno=0):
    q,labels,ds=item;raw=q.split();a,b,p=raw[:3];n,m=map(int,raw[3:]);opt=[((a,b,p),'')]+charts((a,b,p),3)
    opt.sort(key=lambda z:(n*len(z[0][0])+m*len(z[0][1])+len(z[0][2]),len(z[1]),z[1]))
    (a,b,p),op=opt[chartno];a,b,p=map(necklace,(a,b,p));test=' '.join([a,b,p,str(n),str(m)]);chart(q,test,op)
    path=w/'six-atlas'/('G-'+hashlib.sha256(q.encode()).hexdigest());(path/'nodes').mkdir(parents=True,exist_ok=True)
    lo,hi=excess(a,b,p);dels=[];ws,_=boundary(test+' 0');ws=tuple(sorted(map(necklace,ws)))
    root=dict(query=test,original=q,chart=op,labels=labels,words=ws,node=digest(ws),deletions=dels,signs=[],first=0)
    (path/'plan.json').write_text(json.dumps(root))
    for i,j in [(n-2,m),(n,m-2)]:
        if i<lo or j<hi:continue
        line=' '.join([a,b,p,str(i),str(j)]);v={}
        for eng in ('area','disk'):
            v[eng]=list(map(int,subprocess.check_output([w/eng],input=line+'\n',text=True).split()[:4]))
        assert v['area'][0]==v['disk'][0];dels.append([line,v])
    (path/'root.json').write_text(json.dumps(root))
    if any(v['area'][0] for _,v in dels):return
    atlas=DiskAtlas(w,path,'skip');atlas.folder=path/'oracle';atlas.folder.mkdir(exist_ok=True);atlas.set_pair([a,b])
    try:states=atlas.atlas(ws)
    finally:atlas.close()
    counts=Counter();tests=0
    for st in states:
        for mode,row,i,f,ss in labels:
            choices={prefix(mode,s) for s in ss};res=common(st,ws,[a,b],f,choices);tests+=len(choices)
            for s in ss:
                if res[prefix(mode,s)]:counts[f'{mode}/{row}/{f}/{s}']+=1
    (path/'verdict.json').write_text(json.dumps(dict(total=len(states),tested=tests,counts=counts,hits=[])))
    print(q,len(states),counts,flush=True)
if __name__=='__main__':
    w=Path(sys.argv[1]);produce(w,json.loads((w/'atlas-menu.json').read_bytes())[int(sys.argv[2])])
