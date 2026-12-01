"""Use invertible ambient Nielsen changes of coordinates to certify difficult equations."""
from collections import deque
from pathlib import Path
from types import SimpleNamespace
import argparse,json,subprocess,time
from multiprocessing import Pool
from round22_ak3_shared import reduce,necklace,reorder,inverse,spherical_factors,conjugator
from round22_ak3_menu import menu
from round22_ak3_controls import MODES

# Generator substitutions are right Nielsen moves. Their signed inverses undo them.
MOVES=('x','X','y','Y')
def move(w,op):
    u=op.lower();v='y' if u=='x' else 'x';v=v if op.islower() else v.upper()
    a=u+v;return reduce(''.join(a if c==u else inverse(a) if c==u.upper() else c for c in w))
def apply(w,steps):
    for op in steps:w=move(w,op)
    return w
def charts(ws,depth=3):
    start=tuple(map(necklace,ws));seen={tuple(sorted(start))};q=deque([(start,'')]);out=[]
    while q:
        p,path=q.popleft()
        if len(path)>=depth:continue
        for op in MOVES:
            z=tuple(necklace(move(w,op)) for w in p);key=tuple(sorted(z))
            if key in seen:continue
            seen.add(key);item=(z,path+op);q.append(item);out.append(item)
    # Euclidean markings, also when the primitive slope is far from a coordinate.
    best=start;path=''
    while len(best[-1])>1:
        choices=[(tuple(necklace(move(w,op)) for w in best),path+op) for op in MOVES]
        z,s=min(choices,key=lambda r:(len(r[0][-1]),sum(map(len,r[0]))))
        if len(z[-1])>=len(best[-1]):break
        best,path=z,s;key=tuple(sorted(z))
        if key not in seen:seen.add(key);out.append((z,s))
    return out

def job(t):
    from round22_ak3_hybrid import ident,write
    import round22_ak3_hybrid as hy
    from round22_ak3_splits_replay import get
    name,ws=t;top=hy.args.dest/'top'/(name+'.json')
    if top.exists() or all((options.work/d/top.name).exists() for d in ('split-results','contract-results')):return
    original=sorted(map(necklace,ws));key=ident(original);node=hy.args.dest/'nodes'/(key+'.json')
    if node.exists():
        v=json.loads(node.read_bytes());write(top,dict(node=key,hit=v['hit']));return
    optionset=charts(ws,options.radius)
    orders=[sorted(optionset,key=f) for f in [lambda x:(len(x[0][-1]),sum(map(len,x[0]))),
        lambda x:(sum(map(len,x[0])),len(x[1])),lambda x:(min(map(len,x[0][:-1])),sum(map(len,x[0])))]]
    picked=set();start=time.monotonic()
    for round in zip(*orders):
        for z,steps in round:
            if steps in picked:continue
            if len(picked)>=options.attempts:return
            picked.add(steps);mapped=sorted(z)
            child=hy.solve(mapped,True,0)
            if not child:
                try:ev=get(mapped,options.work/'split2',options.work/'contract2',options.seconds)
                except subprocess.TimeoutExpired:continue
                if not ev:continue
                child=dict(method='split',words=mapped,hit=True,**ev)
                write(hy.args.dest/'nodes'/(ident(mapped)+'.json'),child)
            v=dict(method='marking',hit=child['hit'],words=original,steps=steps,child=ident(mapped),seconds=time.monotonic()-start)
            if child['hit']:
                invsteps=steps[::-1].swapcase()
                labels=[necklace(apply(w,invsteps)) for w in mapped];terms=[apply(w,invsteps) for w in child['factors']]
                v['factors']=reorder(labels,terms,original)
                assert not reduce(''.join(v['factors']))
                for u,a in zip(v['words'],v['factors']):conjugator(u,a)
            write(node,v);write(top,dict(node=key,hit=v['hit']));return

if __name__=='__main__':
    import round22_ak3_hybrid as hy
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--radius',type=int,default=3);ap.add_argument('--attempts',type=int,default=6)
    ap.add_argument('--seconds',type=float,default=1);ap.add_argument('--modes',nargs='+',default=MODES)
    ap.add_argument('--rows',type=int,nargs='+',default=list(range(1,10)))
    ap.add_argument('--enhanced',action='store_true')
    options=ap.parse_args();w=options.work;hy.args=SimpleNamespace(dest=w/'hybrid',native=str(w/'contract2'),split=str(w/'split2'),seconds=options.seconds)
    if options.enhanced:
        hy.args.arcs=[str(w/'arcs'),str(w/'surgery')];hy.args.arc_limit=220000;hy.args.arc_seconds=8
        hy.args.circuits=str(w/'circuitcheck');hy.args.circuit_budget=20;hy.args.maxcycles=3500
        hy.args.links=str(w/'liftcheck');hy.args.link_limit=30000;hy.args.link_seconds=5
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    tasks=[(f'{m}-{r:02}-{i:02}',e['boundary']) for m in options.modes for r in options.rows for i,e in enumerate(menu(m,src[r-1]))]
    with Pool(options.workers) as pool:
        for _ in pool.imap_unordered(job,tasks):pass
