"""Produce and replay the successful mixed-voltage branches in a receipt."""
from itertools import product
from math import gcd
from multiprocessing import Pool
from pathlib import Path
import argparse
import json
import subprocess
from round22_ac_disproof_support.verify import graph_basis,fold,pm,START,loop_stage
from round23_ac_disproof_signs import canonical


def subgroup_words(K,m,a,b):
    basis=graph_basis(K)
    weights=[(a*(w.count('x')-w.count('X'))+b*(w.count('y')-w.count('Y')))%m for w in basis]
    reps={0:''};order=[0]
    for t in order:
        for w,h in zip(basis,weights):
            j=(t+h)%m
            if j not in reps:
                reps[j]=pm.reduce(reps[t]+w);order.append(j)
    return [pm.reduce(r+w+pm.inverse(reps[(t+h)%m]))
            for t,r in reps.items() for w,h in zip(basis,weights)]


def replay(source,s,depth,path,limit=None):
    k=fold(source)
    assert len(path)<=len(s)
    for i,(c,record) in enumerate(zip(s,path)):
        m,a,b,d,e,vertices=record
        assert m==(4 if i<depth else 2) and gcd(a*e-b*d,m)==1
        if i+1==len(s):assert loop_stage(k)==2
        if limit is not None and max(vertices,len(k)//4)>limit:return
        words=subgroup_words(k,m,a,b)
        words.extend(c+w+c.swapcase() for w in subgroup_words(k,m,d,e))
        k=fold(words)
        assert len(k)//4==vertices
    assert k==(0,0,0,0)


def verify(directory,s,depth,trace):
    request=s+' '+str(len(trace))+' '+' '.join(str(x) for step in trace for x in step)+'\n'
    result=subprocess.check_output([directory/'verify',str(depth),'cover','trace'],input=request,text=True)
    assert result.split()==[s,'verified']
    replay(START,s,depth,trace,limit=2000)


def one(args):
    directory,rep,depth=args
    path=directory/(rep+'.branch')
    if path.exists():trace=json.loads(path.read_text())
    else:
        raw=subprocess.check_output([directory/'trace','witness',str(depth)],input=rep+'\n',text=True).split()
        assert raw[:2]==[rep,'+']
        trace=[list(map(int,s.split(','))) for s in raw[2:]]
        path.write_text(json.dumps(trace))
    verify(directory,rep,depth,trace)
    return rep,trace


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('receipt',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('depth',type=int)
    p.add_argument('--workers',type=int,default=4)
    p.add_argument('--audit-only',action='store_true')
    opts=p.parse_args()
    if opts.receipt.suffix=='.txt':
        r={s:'+' for s in opts.receipt.read_text().splitlines()}
    else:r=json.loads(opts.receipt.read_text())
    folder=opts.work.resolve()/f'fixed4-{opts.depth}-primary'
    folder.mkdir(parents=True,exist_ok=True)
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name('round23_ac_disproof_schreier.cpp'),
                    '-o',folder/'verify'],check=True)
    if opts.audit_only:
        for s,t in r.items():verify(folder,s,opts.depth,t)
        print(len(r),'explicit branches replayed')
    else:
        folder=opts.work.resolve()/f'fixed4-{opts.depth}-primary'
        folder.mkdir(parents=True,exist_ok=True)
        subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name('round23_ac_disproof_engine.cpp'),
                        '-o',folder/'trace'],check=True)
        words=sorted({canonical(s) for s,d in r.items() if d=='+'})
        with Pool(opts.workers,maxtasksperchild=4) as pool:
            data=dict(pool.imap_unordered(one,[(folder,s,opts.depth) for s in words]))
        print(json.dumps(data,sort_keys=True,separators=(',',':')))
