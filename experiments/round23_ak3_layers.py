"""Checkpoint breadth-first disjoint-connector sectors with arbitrary unknown middles."""
import argparse
from pathlib import Path
import subprocess
from functools import partial
from concurrent.futures import ThreadPoolExecutor
from round22_ak3_shared import inverse

def initial(path):
    for line in path.read_text().splitlines():
        t=line.split();mask,flags=map(int,t[-2:]);arms=[]
        for j,(a,c,b,d) in enumerate(zip(t[:-2:4],t[1:-2:4],t[2:-2:4],t[3:-2:4])):
            arms.extend([a,b,c,'.' if mask>>j&1 else d])
        yield ' '.join([str(flags),*arms])

def children(line,depth):
    z=line.split();arms=[z[i:i+4] for i in range(1,len(z),4)]
    ids=[(len(p),i) for i,(_,_,p,q) in enumerate(arms) if q!='.' and len(p)<depth]
    if not ids:return
    _,i=min(ids)
    a,b,l,r=arms[i]
    for h in ('','x','X','y','Y'):
        full=l+h+inverse(r)
        if any(c==d.swapcase() for c,d in zip(full,full[1:])):continue
        arms[i]=[a,b,full,'.']
        yield ' '.join([z[0],*sum(arms,[])])
    for c in 'xXyY':
        if c==l[-1].swapcase():continue
        for d in 'xXyY':
            if d==r[-1].swapcase():continue
            arms[i]=[a,b,l+c,r+d]
            yield ' '.join([z[0],*sum(arms,[])])

def solve(args,task):
    name,mid=task;w=args.work
    layer=w/'layers'/f'{name}.{mid}';layer.mkdir(parents=True,exist_ok=True)
    first=layer/'0.in'
    if not first.exists():first.write_text(''.join(s+'\n' for s in initial(w/f'{name}.live.{mid}')))
    for i in range(3*args.depth):
        src=layer/f'{i}.in';out=layer/f'{i}.out'
        if not src.exists() or not src.stat().st_size:break
        if not out.exists():
            tmp=out.with_suffix('.partial')
            with (w/f'{name}.in').open() as cin,tmp.open('w') as f:
                subprocess.run([w/'traffic',src,str(args.cap)],stdin=cin,stdout=f,check=True)
            tmp.replace(out)
        todo=layer/f'{i+1}.in';done=layer/f'{i}.done'
        if not todo.exists() or not done.exists():
            with todo.with_suffix('.next').open('w') as f,done.open('w') as d:
                for line in out.open():
                    if line.startswith('0 '):continue
                    nxt=list(children(line,args.depth))
                    if not nxt:d.write(line)
                    for row in nxt:f.write(row+'\n')
            todo.with_suffix('.next').replace(todo)
        print(name,mid,i,src.stat().st_size,todo.stat().st_size,done.stat().st_size,flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--depth',type=int,default=2);ap.add_argument('--cap',type=int,default=3)
    ap.add_argument('--names',nargs='+',default=['ABAB-07-05','ABAB-07-02'])
    ap.add_argument('--middle',nargs='+',type=int,default=[-1,1,2,0]);a=ap.parse_args()
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(partial(solve,a),[(n,m) for n in a.names for m in a.middle]))
