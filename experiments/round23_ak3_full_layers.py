"""Refine the full four-transport AAABAA language on the complement-centered shape, in resumable shards."""
from pathlib import Path
import json,sys,subprocess
from round23_ak3_layers import initial,children
from round23_ak3_tree_bound import parse
from round23_ak3_switch_positive_sign import children as independent
def run(w,b,N,D):
    root=w/'switch-atlas/6';d=root/f'full-{b}-{N}-D{D}';d.mkdir(exist_ok=True)
    frontier=list(initial(root/'fourth.live.0'))[b::N];levels=[];remaining=[]
    for j in range(2*D+1):
        if not frontier:break
        f=d/f'{j}.in';f.write_text(''.join(v+'\n' for v in frontier))
        for eng in ('traffic','tracks-check'):
            out=d/f'{j}.{eng}'
            if out.exists():continue
            cmd=[w/eng,f,'3'] if eng=='traffic' else [w/eng,root/'fourth.audit','3']
            src=root/'fourth.in' if eng=='traffic' else f
            with src.open() as fi,out.with_suffix('.tmp').open('w') as fo:subprocess.run(cmd,stdin=fi,stdout=fo,check=True)
            out.with_suffix('.tmp').replace(out)
        native=(d/f'{j}.traffic').read_text().splitlines();second=(d/f'{j}.tracks-check').read_text().splitlines()
        assert native==second and len(second)==len(frontier);nxt=[];alive=0
        for row,src in zip(native,frontier):
            flag,ar=parse(row);m,t=parse(src);assert t==ar and not flag&~m
            if not flag:continue
            alive+=1;ch=list(children(row,D));assert sorted(ch)==sorted(independent(ar,D,flag))
            if ch:nxt.extend(ch)
            else:remaining.append(row)
        levels.append([len(frontier),alive,len(nxt),len(remaining)])
        (d/'summary.json').write_text(json.dumps(dict(levels=levels,terminal=remaining,complete=not nxt)))
        print(j,levels[-1],flush=True);frontier=nxt
if __name__=='__main__':run(Path(sys.argv[1]),*map(int,sys.argv[2:]))
