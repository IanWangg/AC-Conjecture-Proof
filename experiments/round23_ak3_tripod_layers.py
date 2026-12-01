"""Checkpoint disjoint batches of the adaptive tripod partition, preserving the frontier per batch."""
from pathlib import Path
from itertools import product
import argparse,json,subprocess
from round23_ak3_layers import initial
from round23_ak3_tree_bound import parse,join
from round23_ak3_restart_input import prepare
from round22_ak3_shared import inverse
def split(row,depth,strategy):
    mask,ar=parse(row);prior=[]
    for j,(_,_,p,q) in enumerate(ar):
        if q=='.' or len(p)>=depth:continue
        # The cubic branching cost is smallest when the root first-exit projections have
        # already selected a short root word. Retain a slower schedule on free root middles.
        rank=(len(p)*(2 if j==0 and strategy=='sat' else 1),j)
        prior.append((rank,j))
    if not prior:return []
    _,j=min(prior);a,b,p,q=ar[j];out=[]
    for x in ('','x','X','y','Y'):
        w=p+x+inverse(q)
        if all(c!=d.swapcase() for c,d in zip(w,w[1:])):
            copy=ar[:];copy[j]=a,b,w,'.';out.append(join(mask,copy))
    for c,d in product('xXyY',repeat=2):
        if p[-1]!=c.swapcase() and q[-1]!=d.swapcase():
            copy=ar[:];copy[j]=a,b,p+c,q+d;out.append(join(mask,copy))
    return out
def run(w,ch,name,shard,nshards,depth,solver,strategy):
    f=w/'tripod-layers'/f'{name}-{solver}-{strategy}-{shard}-{nshards}';f.mkdir(parents=True,exist_ok=True)
    front=list(initial(w/f'{name}.live.-1'))[shard::nshards];raw=(w/(name+'.in')).read_text()
    for level in range(3*depth+1):
        if not front:break
        src=f/f'{level}.in';out=f/f'{level}.out';rules=f/f'{level}.rules';src.write_text(''.join(s+'\n' for s in front))
        if not out.exists():
            prepare(w,ch,name,[src],rules)
            tmp=out.with_suffix('.partial')
            with tmp.open('w') as stream:subprocess.run([w/solver,src,'4','1800','6',rules],input=raw,text=True,stdout=stream,check=True)
            tmp.replace(out)
        dest=out.read_text().splitlines();assert len(dest)==len(front)
        front=[];end=[];v=0
        for s in dest:
            if s.startswith('0 '):continue
            v+=1;nxt=split(s,depth,strategy)
            if nxt:front.extend(nxt)
            else:end.append(s)
        (f/f'{level}.done').write_text(''.join(s+'\n' for s in end))
        print(level,len(dest),v,len(front),len(end),flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('charts',type=Path);a.add_argument('name');a.add_argument('shard',type=int);a.add_argument('nshards',type=int)
    a.add_argument('--depth',type=int,default=12);a.add_argument('--solver',default='splitroot');a.add_argument('--strategy',default='sat',choices=['sat','balanced']);z=a.parse_args()
    run(z.work,z.charts,z.name,z.shard,z.nshards,z.depth,z.solver,z.strategy)
