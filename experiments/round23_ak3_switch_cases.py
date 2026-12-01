"""Separate assignments with a double satellite image from those with three single exits."""
from pathlib import Path
import json,subprocess,sys
from round23_ak3_layers import children,initial
from round23_ak3_tree_bound import parse,join
def run(w,mid,kind,bucket,total,dep=7,strength=None):
    if strength is None:strength=6 if kind=='double' else 2
    assert kind=='single' or strength==6
    d=w/'switch-atlas/3';dest=d/(f'cases-{mid}-{kind}-{bucket}-{total}' + (f'-D{dep}' if dep!=7 else '') + (f'-S{strength}' if strength!=2 else ''));dest.mkdir(exist_ok=True)
    src=[join(2,ar) for l in initial(d/f'base.live.{mid}') for m,ar in [parse(l)] if m&2][bucket::total]
    st=[];end=[]
    def job(binary,src_file,target,opts):
        if target.is_file():return
        with (d/'base.in').open() as fi,target.with_suffix('.partial').open('w') as fo:
            subprocess.run([w/binary,src_file,*opts],stdin=fi,stdout=fo,check=True)
        target.with_suffix('.partial').replace(target)
    for j in range(3*dep+1):
        if not src:break
        inp=dest/f'{j}.in'
        if inp.exists():assert inp.read_text().splitlines()==src
        else:inp.write_text(''.join(v+'\n' for v in src))
        coarse=dest/f'{j}.coarse';job('switch-select',inp,coarse,['3','6',kind]);rows=coarse.read_text().splitlines();assert len(rows)==len(src)
        active=[v for v in rows if not v.startswith('0 ')]
        if kind=='double' and active:
            inp=dest/f'{j}.subset';inp.write_text(''.join(v+'\n' for v in active));out=dest/f'{j}.anchor'
            job('switch-fork',inp,out,[str(strength)]);z=out.read_text().splitlines();assert len(z)==len(active) and all(s.split()[1:]==t.split()[1:] for s,t in zip(active,z));active=[v for v in z if not v.startswith('0 ')]
        label=len(src);src=[]
        for v in active:
            nxt=list(children(v,dep))
            if not nxt:end.append(v)
            else:src.extend(nxt)
        st.append([label,len(active),len(src),len(end)]);(dest/'summary.json').write_text(json.dumps(dict(levels=st,terminal=end,complete=not src)))
        print(mid,kind,bucket,j,st[-1],flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3],*map(int,sys.argv[4:]))
