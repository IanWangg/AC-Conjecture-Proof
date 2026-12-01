"""Independently fold both components and reconstruct all ports, short bridges and unbounded sectors."""
from collections import Counter
from pathlib import Path
import json,subprocess,sys
from round23_ak3_switch_bridges import configurations
from round22_ak3_component_audit import prep
from round22_ak3_shared import necklace
from round22_ak3_orbits import Core
def models(parts,pair):
    gs=[];marks=[];ids=[];off=0;hdr=['graph',2]
    for terms in parts:
        G,M,P=prep(list(zip(map(necklace,terms),terms)),pair,off);H=Core(terms);labels=[]
        for v in range(len(G)):
            t=0
            for c in P[v]:t=H.walk[t,c][0]
            ids.append(t+off)
            for c in 'xy':
                if c in G[v]:labels.append((v,c,G[v][c]-off))
        assert len(set(ids))==len(ids)
        for (i,s),vs in M.items():marks.extend((i,v,int(s<0)) for v in vs)
        hdr.extend([len(G),len(labels),*(k for row in labels for k in row)]);gs.append(G);off+=len(G)
    return gs,marks,ids,hdr
def check(w,i,depth,only=None):
    d=w/'switch-atlas'/str(i);folder=d/'bridge-audit';folder.mkdir(exist_ok=True)
    for label,terms,r in configurations(w,i):
        if only and only!="--recheck" and label!=only:continue
        f=folder/(label+'.json')
        if f.exists() and only!="--recheck":continue
        pr=json.loads((d/f'ports-{depth}'/(label+'.json')).read_bytes());pair=r['actual'].split()[:2];(A,B),marks,ids,hdr=models(terms,pair)
        graph=A+B;pat=pr['signs'];raw=[len(graph),len(A),*(ds.get(c,-1) for ds in graph for c in 'xXyY'),len(marks),*(v for e in marks for v in e),len(pat),*pat]
        z=subprocess.check_output([w/'switch-port-check',str(depth)],input=' '.join(map(str,raw))+'\n',text=True).splitlines()
        c,v=z.pop().split(' | ');assert pr['counts']==[list(map(int,c.split()[1:])),list(map(int,v.split()))]
        opened=[];raw=[];hit=[]
        for row in z:
            tag,a,b,*v=row.split();a,b=int(a),int(b)
            if tag=='open':opened.append([str(ids[a]),str(ids[b]),*v]);raw.append(' '.join(map(str,[a,b,*v])))
            else:assert tag=='hit';hit.append([str(ids[a]),str(ids[b]),*v])
        assert sorted(opened)==sorted(pr['open']) and sorted(hit)==sorted(pr['hit'])
        head=[*hdr,0,pair[1],len(marks),*(v for e in marks for v in e),len(pat),*pat]
        ret=subprocess.check_output([w/'switch-border-check'],input=' '.join(map(str,head))+'\n'+'\n'.join(raw)+'\n',text=True).splitlines()
        assert len(ret)==len(raw);live=[]
        for line in ret:
            a,b,p,q,n,h,l,flags=line.split()
            if int(flags):live.append([str(ids[int(a)]),str(ids[int(b)]),p,q,[s for j,s in enumerate(pat) if int(flags)>>j&1]])
        rec=dict(depth=depth,counts=pr['counts'],exact_hits=hit,macro_tests=len(ret),native_live=sorted(live))
        f.write_text(json.dumps(rec));print(label,len(ret),len(live),len(hit),flush=True)
if __name__=='__main__':check(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),*sys.argv[4:])
