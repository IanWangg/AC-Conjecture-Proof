"""Source tuples at a pendant core restrict the whole outgoing bridge, before the first donor can leave."""
from pathlib import Path
import itertools,json,subprocess,sys
from collections import Counter,defaultdict
from round22_ak3_orbits import Core
from round22_ak3_component_contacts import pwords
from round22_ak3_coset_moves import oriented_point
from round22_ak3_shared import necklace,inverse,conjugate,reduce
from round23_ak3_prefix_atlas import common,prefix
def marked(terms,pair,f=0):
    h=Core(terms);out=set()
    for u in terms:
        for sg in (-1,1):
            t=pair[f] if sg==1 else inverse(pair[f])
            if necklace(u)==necklace(t):out.add(oriented_point(h,u,pair[f],sg))
    return h,tuple(sorted(out))
def starts(H,src):
    seen={src};todo=[src];ports=defaultdict(set)
    for vs in todo:
        for c in 'xXyY':
            miss=[v for v in vs if (v,c) not in H.walk]
            if not miss:
                z=tuple(H.walk[v,c][0] for v in vs)
                if z not in seen:todo.append(z);seen.add(z)
            elif len(miss)==1:ports[miss[0],c].add(tuple(v for v in vs if v!=miss[0]))
    return ports
def nexts(base,port,c0,initial,current,c):
    out=[]
    for s,v in zip(initial,current):
        if (v,c) in base.walk:q=base.walk[v,c][0]
        elif v==port and c==c0 and (s,c) in base.walk:q=base.walk[s,c][0]
        else:return
        out.append(q)
    return tuple(out)
def bridges(H,port,c,opts,D):
    masks=[(v,v) for v in sorted(opts)];todo=[('',masks)];rows=[]
    for word,A in todo:
        for k in (c if not word else 'xXyY'):
            if word and k==word[-1].swapcase():continue
            new=[(S,v) for S,st in A if (v:=nexts(H,port,c,S,st,k)) is not None]
            if new:
                rows.append(word+k)
                if len(word)+1<D:todo.append((word+k,new))
    return rows
def configurations(w,i):
    if i in (2,5):
        root=w/'switch-atlas';menu=json.loads((root/('0' if i==2 else '4')/'menu.json').read_bytes())
        for k,v in json.loads((root/str(i)/'extra.json').read_bytes())['groups'].items():yield k,v,menu
        return
    d=w/'switch-atlas'/str(i);menu=json.loads((d/'menu.json').read_bytes());sumr=json.loads((d/'summary.json').read_bytes());a,b,p,n,m=menu['actual'].split()
    states={k:json.loads((d/'nodes'/(v['node']+'.json')).read_bytes())['states'] for k,v in sumr.items()}
    for r,vs in states.items():
        if not r.startswith('r-'):continue
        _,x,y=r.split('-');I,J=(int(n)-int(x))//2,(int(m)-int(y))//2
        if not I+J:continue
        for idx,U in enumerate(vs):
            for j,V in enumerate(states[f'b-{I}-{J}']):
                yield f'{r}-{idx}-{j}',(U,V),menu
def analyze(w,i,D):
    log={};d=w/'switch-atlas'/str(i);d.mkdir(exist_ok=True,parents=True)
    for label,(U,V),m in configurations(w,i):
        pair=m['actual'].split()[:2];H,src=marked(U,pair);K=Core(V);ports=starts(H,src)
        rootpaths=list(pwords(H));leafpaths=list(pwords(K));counts=Counter();long=[];contact=[];finite=[]
        signs=sorted({''.join(sorted(prefix(mode,s))) for mode,row,k,f,ss in m['labels'] for s in ss})
        def eval_at(j,h,word):
            shift=reduce(rootpaths[j]+word+inverse(leafpaths[h]));st=U+[conjugate(z,shift) for z in V];ws=list(map(necklace,st))
            yes=common(st,ws,pair,0,signs)
            return [s for s in signs if yes[s]]
        for j in range(H.n):
            for h in range(K.n):
                hits=eval_at(j,h,'');counts['contact']+=1
                if hits:contact.append([j,h,hits])
        for (j,c),opts in ports.items():
            for s in bridges(H,j,c,opts,D):
                counts['prefix']+=1
                if len(s)==D:long.append([j,s]);continue
                for h in range(K.n):
                    if (h,s[-1].swapcase()) in K.walk:continue
                    hits=eval_at(j,h,s);counts['literal']+=1
                    if hits:finite.append([j,h,s,hits])
        log[label]=dict(src=src,root=H.n,satellite=K.n,recipients=signs,counts=counts,contact=contact,finite=finite,long=long,depth=D)
        print(i,label,counts,'live contact/literal/long',len(contact),len(finite),len(long),flush=True)
        tmp=d/'bridges.tmp';tmp.write_text(json.dumps(log,separators=(',',':')));tmp.replace(d/'bridges.json')
if __name__=='__main__':analyze(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
