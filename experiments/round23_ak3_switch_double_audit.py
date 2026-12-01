"""Independent reduced-spelling partition for a transport reaching both satellite circles."""
from pathlib import Path
import sys,json,subprocess
from round23_ak3_layers import initial
from round23_ak3_tree_bound import parse,join
from round23_ak3_switch_positive_sign import children
def run(w,mid,b,n,depth):
    d=w/'switch-atlas/3';out=d/f'joint-audit-{mid}-{b}-{n}-D{depth}';out.mkdir(exist_ok=True)
    current=[join(2,ar) for row in initial(d/f'base.live.{mid}') for m,ar in [parse(row)] if m&2][b::n];st=[];end=[]
    def check(rows,j,binary,other):
        f=out/f'{j}.{binary}'
        if not f.exists():
            data=''.join(x+'\n' for x in rows)
            res=subprocess.check_output([w/binary,d/'base.audit',*other],input=data,text=True);f.write_text(res)
        ans=f.read_text().splitlines();assert len(ans)==len(rows) and all(v.split()[1:]==x.split()[1:] for v,x in zip(ans,rows))
        return [v for v in ans if parse(v)[0]]
    for j in range(3*depth+1):
        if not current:break
        src=out/f'{j}.in';src.write_text(''.join(v+'\n' for v in current))
        pending=check(current,j,'switch-sweep-check',['double']);step=check(pending,j,'switch-parallel-check',[]);nxt=[]
        for v in step:
            mask,ar=parse(v);new=children(ar,depth,mask)
            if new:nxt.extend(new)
            else:end.append(v)
        st.append([len(current),len(pending),len(step),len(nxt),len(end)]);current=nxt
        (out/'summary.json').write_text(json.dumps(dict(levels=st,terminal=end,complete=not current)))
        print(mid,b,j,st[-1],flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),*map(int,sys.argv[2:]))
