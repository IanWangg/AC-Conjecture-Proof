"""Shard the one-interval proof of the additional AAABAA chart, checkpointing each marked diagram."""
from pathlib import Path
import json,sys
from round23_ak3_switch_bridges import configurations
from round23_ak3_switch_macro import make,prepare
def run(w,i,b,N):
    root=w/'switch-atlas'/str(i);d=root/'word-actions';d.mkdir(exist_ok=True)
    for name,gs,m in list(configurations(w,i))[b::N]:
        f=d/(name+'.json')
        if f.exists():continue
        file=root/'ports-3'/(name+'.json')
        if not file.exists():continue
        r=json.loads(file.read_bytes());pair=m['actual'].split()[:2];G,M,cut=make(gs,pair)
        test=prepare(G,M,cut,r['signs'],pair);survivors=[]
        for a,h,p,q,mask in r['open']:
            signs=[s for j,s in enumerate(r['signs']) if int(mask)>>j&1]
            yes=test(int(a),int(h),p,q,signs)
            if yes:survivors.append([a,h,p,q,yes])
        f.write_text(json.dumps(dict(sectors=len(r['open']),surviving=survivors)));print(name,len(r['open']),len(survivors),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),*map(int,sys.argv[2:]))
