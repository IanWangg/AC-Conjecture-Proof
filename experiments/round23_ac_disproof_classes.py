"""Class census with independent representatives for the word-based audit."""
import argparse
from collections import defaultdict
from itertools import groupby,product
import json
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_signs import canonical


def alternate(s):
    parts=[]
    for a,group in groupby(s,key=str.lower):
        run=''.join(group)
        parts.append((a,len(run),run.count(a)))
    return ''.join(a.upper()*(n-k)+a*k if j+1<len(parts) else a.upper()*n
                   for j,(a,n,k) in enumerate(parts))


def work(job):
    root,prefix,words,mode,depth=job
    path=root/(prefix+'.json')
    if path.exists():return json.loads(path.read_text())
    command=[root/'solver']
    if mode=='engine':
        command+=['selected',str(depth)]
        inputs=words
    else:
        command+=[str(depth)]
        if mode=='cover':command+=['cover']
        inputs=[f'{s} {"1"*(len(s)-1)} 2' for s in words]
    data=subprocess.check_output(command,input='\n'.join(inputs)+'\n',text=True)
    rows={}
    for line in data.splitlines():
        s,*_,d=line.split()
        rows[canonical(s)]=d if d=='+' else int(d)
    assert len(rows)==len(words)
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(rows,sort_keys=True))
    tmp.replace(path)
    return rows


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('length',type=int)
    p.add_argument('work',type=Path)
    p.add_argument('--depth',type=int)
    p.add_argument('--workers',type=int,default=10)
    p.add_argument('--prefix',type=int,default=6)
    p.add_argument('--mode',choices=['engine','schreier','cover'],default='engine')
    args=p.parse_args()
    n=args.length
    d=n if args.depth is None else args.depth
    root=args.work.resolve()/f'classes{n}d{d}p{args.prefix}-{args.mode}'
    root.mkdir(parents=True,exist_ok=True)
    code='engine' if args.mode=='engine' else 'schreier'
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{code}.cpp'),
                    '-o',root/'solver'],check=True)
    words=[''.join(t) for t in product('xXyY',repeat=n)]
    classes={s:canonical(s) for s in words}
    by_prefix=defaultdict(list)
    for rep in sorted(set(classes.values())):
        s=rep if args.mode=='engine' else alternate(rep)
        assert canonical(s)==rep
        by_prefix[s[:args.prefix]].append(s)
    jobs=[(root,p,ws,args.mode,d) for p,ws in by_prefix.items()]
    Random(23).shuffle(jobs)
    with Pool(args.workers) as pool:
        records={s:v for chunk in pool.imap_unordered(work,jobs) for s,v in chunk.items()}
    print(json.dumps({s:records[k] for s,k in classes.items()},sort_keys=True,separators=(',',':')))
