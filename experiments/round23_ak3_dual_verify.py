"""Verify integer duals and the acyclic dependency graph, checking each permitted dipole deletion."""
from pathlib import Path
import json,subprocess,sys
from functools import lru_cache
from round23_ak3_register import inherited,chart
from round23_ak3_six_budget import gather,excess
from round23_ak3_handle_queue import boundary
from round22_ak3_curvature_verify import check
from round22_ak3_shared import necklace
def run(w):
    bounds={}
    for source in (inherited(),gather(w)):
        for (a,b,p),rows in source.items():
            for i,j,h,f in rows:bounds[f]=((a,b,p),i,j,h)
    checking=set()
    @lru_cache(None)
    def verify(f):
        if not f.startswith('duals/'):return
        assert f not in checking;checking.add(f)
        v=json.loads((w/f).read_bytes());q=v['query'];a,b,p,n,m=q.split();n,m=map(int,(n,m))
        chart(q,v['test'],v['chart']);ws,_=boundary(v['test']+' 0');ws=sorted(map(necklace,ws))
        cert=v['proof'];total,_=check(ws,cert)
        fields=[len(ws),*ws,cert['scale'],*cert['turn'],*cert['edge']]
        cpp=int(subprocess.check_output([w/'dual'],input=' '.join(map(str,fields))+'\n',text=True));assert cpp==total
        la,lb=excess(a,b,p);children=[(s,t) for s,t in ((n-2,m),(n,m-2)) if s>=la and t>=lb]
        assert len(children)==len(v['children'])
        for (s,t),ref in zip(children,v['children']):
            z,i,j,h=bounds[ref];assert z==(a,b,p) and not h and i>=s and j>=t and (i-s)%2==(j-t)%2==0
            verify(ref)
        checking.remove(f)
    for f in bounds:verify(f)
    print(sum(f.startswith('duals/') for f in bounds),'reduced-diagram certificates and all deletion dependencies checked')
if __name__=='__main__':run(Path(sys.argv[1]))
