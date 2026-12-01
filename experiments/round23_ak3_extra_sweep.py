"""Exhaustive language partitions for the additional AAABAA graph. Unresolved leaves stay open."""
from pathlib import Path
import json,sys,subprocess
from round23_ak3_layers import initial,children
from round23_ak3_tree_bound import parse,join
from round23_ak3_switch_positive_sign import children as other
def run(w,mid,kind,b,N,method,D=3):
    root=w/'switch-atlas/6';d=root/f'{mid}-{kind}-{method}-{b}-{N}-D{D}';d.mkdir(exist_ok=True)
    front=list(initial(root/f'base.live.{mid}'))[b::N];levels=[];end=[]
    def invoke(xs,file,cmd,frm):
        if not xs:return []
        if not file.is_file():
            with file.with_suffix('.tmp').open('w') as o:
                subprocess.run(cmd,input=frm if frm is not None else ''.join(v+'\n' for v in xs),text=True,stdout=o,check=True)
            file.with_suffix('.tmp').replace(file)
        yes=file.read_text().splitlines();assert len(xs)==len(yes) and all(parse(u)[1]==parse(v)[1] and not parse(v)[0]&~parse(u)[0] for u,v in zip(xs,yes))
        return [q for q in yes if parse(q)[0]]
    for j in range(3*D+1):
        if not front:break
        inp=d/f'{j}.in';inp.write_text(''.join(l+'\n' for l in front))
        if method=='cpp':
            geo=(root/'base.in').read_text();active=invoke(front,d/f'{j}.coarse',[w/'switch-select',inp,'3','6',kind],geo)
            if kind=='double' and mid in (-1,0):
                subset=d/f'{j}.subset';subset.write_text(''.join(v+'\n' for v in active))
                active=invoke(active,d/f'{j}.out',[w/'switch-fork',subset,'6'],geo)
        elif method=='rust':
            active=invoke(front,d/f'{j}.coarse',[w/'switch-sweep-check',root/'base.audit',kind],None)
            if kind=='double' and mid in (-1,0):active=invoke(active,d/f'{j}.out',[w/'switch-parallel-check',root/'base.audit'],None)
        else:raise ValueError(method)
        nxt=[]
        for line in active:
            mask,ar=parse(line);new=list(children(line,D)) if method=='cpp' else other(ar,D,mask)
            if new:nxt.extend(new)
            else:end.append(line)
        levels.append([len(front),len(active),len(nxt),len(end)]);front=nxt
        (d/'summary.json').write_text(json.dumps(dict(levels=levels,terminal=end,complete=not front)))
        print(j,levels[-1],flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),sys.argv[6],int(sys.argv[7]))
