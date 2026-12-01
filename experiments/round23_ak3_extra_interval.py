"""Absorb a fixed arm and independently check the single remaining unrestricted interval."""
from pathlib import Path
from collections import defaultdict,Counter
import json,subprocess,sys
from round23_ak3_extra_triple import setup
from round23_ak3_switch_check import models
from round23_ak3_switch_macro import prepare
from round23_ak3_tree_bound import parse
from round22_ak3_shared import inverse
def run(w):
    d=w/'switch-atlas/6';m,gs=setup(w);pair=m['actual'].split()[:2];pieces,ms,ix,_=models(gs,pair);groups=[];ofs=0
    for G in pieces:groups.append(set(ix[ofs:ofs+len(G)]));ofs+=len(G)
    graph={ix[j]:{c:ix[v] for c,v in g.items()} for j,g in enumerate(sum(pieces,[]))}
    result={};pats=list(json.loads((d/'signs.json').read_bytes()))
    demand=set()
    for mid in (1,2):
        p=d/f'{mid}-single-cpp-0-1-D2/summary.json';q=d/f'{mid}-single-rust-0-1-D2/summary.json'
        a=json.loads(p.read_bytes());b=json.loads(q.read_bytes())
        assert a['complete'] and b['complete'];demand.update(a['terminal']+b['terminal'])
    by=list(json.loads((d/'fourth.json').read_bytes()))
    for mid in (-1,0):
        receipt=d/f'fourth-{mid}.verdict'
        if receipt.exists():
            for row in receipt.read_text().splitlines():
                flag,arms=parse(row)
                if not flag or sum(t[3]!='.' for t in arms)!=1:continue
                mask=sum(1<<j for j,p in enumerate(pats) if any(flag>>i&1 and k.startswith(p) for i,k in enumerate(by)))
                demand.add(str(mask)+' '+row.split(' ',1)[1])
    for line in sorted(demand):
            flag,arms=parse(line);fixed=[t for t in arms if t[3]=='.'];other=next(t for t in arms if t[3]!='.')
            g={u:z.copy() for u,z in graph.items()}
            for v,h,word,_ in fixed:
                g.setdefault(v,{});g.setdefault(h,{})
            for v,h,word,_ in fixed:
                at=v
                for j,c in enumerate(word):
                    target=h if j+1==len(word) else len(g)
                    if target not in g:g[target]={}
                    assert c not in g[at] and c.swapcase() not in g[target]
                    g[at][c]=target;g[target][c.swapcase()]=at;at=target
            root=set(groups[0]);todo=list(root)
            for v in todo:
                for t in g[v].values():
                    if t not in root:root.add(t);todo.append(t)
            if not any(h.issubset(root) for h in groups[1:]):continue
            seq=sorted(root)+sorted(set(g)-root);index={v:i for i,v in enumerate(seq)};cut=len(root)
            base=[{c:{index[t]} for c,t in g[v].items()} for v in seq];bins=defaultdict(Counter)
            marks=[(t,index[ix[u]],s) for t,u,s in ms]
            for t,u,s in marks:bins[t,1-2*s][u]+=1
            u,v,p,q=other
            if u not in root:u,v,p,q=v,u,q,p
            assert u in root and v not in root
            src,dst=index[u],index[v];active=[s for j,s in enumerate(pats) if flag>>j&1]
            hits=prepare(base,bins,cut,pats,pair)(src,dst,p,q,active)
            raw=['graph',2]
            for off,size in ((0,cut),(cut,len(seq)-cut)):
                edges=[(i-off,c,next(iter(z))-off) for i in range(off,off+size) for c,z in base[i].items() if c in 'xy']
                raw.extend([size,len(edges),*(v for e in edges for v in e)])
            raw.extend([0,pair[1],len(marks),*(v for e in marks for v in e),len(pats),*pats])
            text=' '.join(map(str,raw))+f'\n{src} {dst} {p} {q} {flag}\n'
            ans=subprocess.check_output([w/'switch-border-check'],input=text,text=True).split()
            assert [s for j,s in enumerate(pats) if int(ans[-1])>>j&1]==hits
            result[line]=hits
    (d/'absorbed.json').write_text(json.dumps(result));print(result)
if __name__=='__main__':run(Path(sys.argv[1]))
