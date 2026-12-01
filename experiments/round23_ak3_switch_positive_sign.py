"""Independent spelling partition for the all-positive first block in the three-piece diagram."""
from itertools import product
from pathlib import Path
import json,subprocess,sys
from round23_ak3_layers import initial
from round23_ak3_tree_bound import parse,join
from round22_ak3_shared import inverse
def children(arms,D,bit=1):
    opts=[(len(p),i) for i,(a,b,p,q) in enumerate(arms) if q!='.' and len(p)<D]
    if not opts:return []
    _,j=min(opts);a,b,p,q=arms[j]
    full=[(a,b,p+s+inverse(q),'.') for s in ('','x','X','y','Y') if all(c!=d.swapcase() for c,d in zip(p+s+inverse(q),(p+s+inverse(q))[1:]))]
    long=[(a,b,p+c,q+d) for c,d in product('xyXY',repeat=2) if c!=p[-1].swapcase() and d!=q[-1].swapcase()]
    return [join(bit,arms[:j]+[z]+arms[j+1:]) for z in full+long]
def run(w,mid,bucket,total,native=False,case=None):
    d=w/'switch-atlas/3';dest=d/f'{"native-positive" if native else "positive"}-{mid}-{bucket}-{total}';
    if case:dest=d/f'audit-{mid}-{case}-{bucket}-{total}'
    dest.mkdir(exist_ok=True);bit=2 if case else 1
    first=[join(bit,ar) for l in initial(d/f'base.live.{mid}') for mask,ar in [parse(l)] if mask&bit]
    src=first[bucket::total];st=[];end=[]
    for j in range(20):
        if not src:break
        inp=dest/f'{j}.in';out=dest/f'{j}.out'
        if inp.exists():assert inp.read_text().splitlines()==src
        else:inp.write_text(''.join(l+'\n' for l in src))
        if not out.exists():
            with inp.open() as fi,out.with_suffix('.tmp').open('w') as fo:
                if native:
                    with (d/'base.in').open() as geo:subprocess.run([w/'switch-period',inp,'3','6'],stdin=geo,stdout=fo,check=True)
                else:subprocess.run([w/'switch-sweep-check',d/'base.audit',*([case] if case else [])],stdin=fi,stdout=fo,check=True)
            out.with_suffix('.tmp').replace(out)
        z=out.read_text().splitlines();assert len(z)==len(src);front=[];hits=0
        for a,b in zip(src,z):
            f,ar=parse(b);assert parse(a)==(bit,ar) and f in (0,bit)
            if not f:continue
            hits+=1
            if native:
                from round23_ak3_layers import children as independent
                nxt=list(independent(b,6))
            else:nxt=children(ar,7 if case else 6,bit)
            if nxt:front.extend(nxt)
            else:end.append(b)
        st.append([len(src),hits,len(front),len(end)]);src=front
        (dest/'summary.json').write_text(json.dumps(dict(levels=st,terminal=end,complete=not src)));print(mid,bucket,j,st[-1],flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),*map(int,sys.argv[2:5]),native='native' in sys.argv,case=next((k for k in ('single','double') if k in sys.argv),None))
