"""Check the three-component port sets and all induced one-letter sign decisions."""
import json,sys
from pathlib import Path
from round23_ak3_switch_triples import setup
from round23_ak3_switch_check import models
from round23_ak3_ports_check import verify
from round23_ak3_sectors_verify import reproduce
def run(w,index=3):
    if index==6:
        from round23_ak3_extra_triple import setup as source
    else:source=setup
    d=w/'switch-atlas'/str(index);menu,gs=source(w);groups,marks,ix,hdr=models(gs,menu['actual'].split()[:2])
    it=iter(map(int,(d/'base.audit').read_text().split()));n=next(it);g=[]
    for j in range(n):g.append({c:v for c in 'xXyY' if (v:=next(it))>=0})
    allg=sum(groups,[]);assert all(g[ix[i]]=={c:ix[v] for c,v in z.items()} for i,z in enumerate(allg))
    raw=[[[tuple((next(it),next(it)) for _ in range(next(it))) for _ in range(next(it))] for _ in range(next(it))] for _ in range(next(it))]
    assert not list(it)
    off=0;free=[]
    for G in groups:
        free.append(frozenset((ix[j],c) for j in range(off,off+len(G)) for c in 'xXyY' if c not in allg[j]));off+=len(G)
    st=verify(d,'base',g,free,raw);secs={k:reproduce(d,'base',k,(1<<len(raw))-1,w/'sectors-check') for k in st}
    (d/'checked.json').write_text(json.dumps(dict(ports=st,sectors=secs)))
if __name__=='__main__':run(Path(sys.argv[1]),*map(int,sys.argv[2:]))
