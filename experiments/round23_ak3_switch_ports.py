"""Prepare independent constant-receiver sign multisets for two separated marked components."""
from pathlib import Path
import subprocess,sys,json
from round23_ak3_switch_bridges import configurations
from round23_ak3_prefix_atlas import prefix
from round22_ak3_orbits import Core
from round22_ak3_shared import necklace,inverse
from round22_ak3_coset_moves import oriented_point
def line(tag,groups,pair,signs):
    offset=0;edges=[];marks=[];split=0
    for st in groups:
        h=Core(st);edges.extend((a+offset,c,b+offset) for a,c,b in h.positive)
        for v in st:
            for j,w in enumerate(pair):
                for s in (1,-1):
                    if necklace(w if s==1 else inverse(w))==necklace(v):marks.append((j,offset+oriented_point(h,v,w,s),int(s<0)))
        offset+=h.n
        if not split:split=offset
    return ' '.join(map(str,[tag,offset,split,len(edges),*(x for e in edges for x in e),len(marks),*(x for m in marks for x in m),len(signs),*signs]))
def run(w,i,dep):
    d=w/'switch-atlas'/str(i);dest=d/f'ports-{dep}';dest.mkdir(exist_ok=True)
    for name,gs,m in configurations(w,i):
        target=dest/(name+'.json')
        if target.exists():continue
        signs=sorted({''.join(sorted(prefix(mode,s))) for mode,row,k,f,ss in m['labels'] for s in ss})
        inp=line(name,gs,m['actual'].split()[:2],signs)
        z=subprocess.check_output([w/'switch-ports',str(dep)],input=inp+'\n',text=True).splitlines();counts=z.pop().split(' |')
        v=dict(depth=dep,signs=signs,counts=[list(map(int,counts[0].split()[2:])),list(map(int,counts[1].split()))],open=[],hit=[])
        for r in z:
            typ,tag,*p=r.split();assert tag==name;v[typ].append(p)
        target.write_text(json.dumps(v,separators=(',',':')));print(name,v['counts'][0],len(v['open']),len(v['hit']),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
