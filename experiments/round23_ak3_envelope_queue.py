"""Prioritize unresolved ordinary signs at intermediate-cuff budgets, checkpointing each decision."""
from collections import defaultdict
from pathlib import Path
import gzip,json,sys
from round23_ak3_envelope import verified
from round23_ak3_parity import by_budget
from round23_ak3_pants_queue import existing,lookup
def tasks(w,ori):
    paths=json.loads(gzip.decompress((w/'six-register.json.gz').read_bytes()))
    known=existing(w) if ori else by_budget(w);out=defaultdict(set)
    for label,v in paths.items():
        if v['ordinary']!='open':continue
        m,r,f,s=label.split('/');a,b,p,*_=v['query'].split()
        for n,k,g in verified(m,int(f),s,ori):
            if lookup(known[a,b,p],n,k,g):continue
            q=' '.join(map(str,(a,b,p,n,k,g)))
            out[q].add((m,int(r),int(f),s))
    return out
if __name__=='__main__':
    w=Path(sys.argv[1]);kind=sys.argv[2]
    if kind=='count':
        for ori in (True,False):
            z=tasks(w,ori);print(ori,len(z),sum(map(len,z.values())))
    elif kind=='unoriented':
        import round23_ak3_parity as engine
        engine.table=lambda:tasks(w,False);engine.run(w,int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]))
    else:
        import round23_ak3_pants_queue as engine
        engine.table=lambda:tasks(w,True);engine.run(w,kind,int(sys.argv[3]),float(sys.argv[4]),*map(int,sys.argv[5:]))
