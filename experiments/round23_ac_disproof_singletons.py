"""Run the compiled singleton-block census with restartable prefix shards."""
import argparse
import json
from itertools import product
from multiprocessing import Pool
from pathlib import Path
import subprocess


def run(job):
    binary,n,prefix,directory,schreier,depth,cover=job
    path=directory/(prefix+'.json')
    if path.exists():
        return json.loads(path.read_text())
    if schreier:
        words=[prefix+''.join(p) for p in product('xXyY',repeat=n-len(prefix))]
        request=''.join(f'{s} {"1"*(n-1)} 2\n' for s in words)
        raw=subprocess.check_output([binary,str(depth)]+(["cover"] if cover else []),input=request,text=True)
        lines=[' '.join([line.split()[0],line.split()[-1]]) for line in raw.splitlines()]
    else:
        lines=subprocess.check_output([binary,str(n),prefix,str(depth)],text=True).splitlines()
    rows={}
    for line in lines:
        s,d=line.split()
        rows[s]=d if d=='+' else int(d)
    assert len(rows)==4**(n-len(prefix))
    temp=path.with_suffix('.tmp')
    temp.write_text(json.dumps(rows,sort_keys=True))
    temp.replace(path)
    return rows


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('length',type=int)
    parser.add_argument('work',type=Path)
    parser.add_argument('--workers',type=int,default=24)
    parser.add_argument('--prefix',type=int,default=4)
    parser.add_argument('--schreier',action='store_true',help='independent word-bouquet engine')
    parser.add_argument('--depth',type=int)
    parser.add_argument('--cover', action='store_true',help='independent global-fold cover audit')
    args=parser.parse_args()
    depth=args.length if args.depth is None else args.depth
    if args.cover: args.schreier=True
    engine='schreier' if args.schreier else 'engine'
    directory=args.work.resolve()/f'{engine}{args.length}p{args.prefix}'
    if args.cover: directory=directory.with_name(directory.name+'cover')
    if depth!=args.length: directory=directory.with_name(directory.name+f'd{depth}')
    directory.mkdir(parents=True,exist_ok=True)
    binary=directory/'engine'
    subprocess.run(['g++','-std=c++17','-O3',Path(__file__).with_name(f'round23_ac_disproof_{engine}.cpp'),'-o',binary],check=True)
    jobs=[(binary,args.length,''.join(p),directory,args.schreier,depth,args.cover) for p in product('xXyY',repeat=args.prefix)]
    from random import Random
    Random(23).shuffle(jobs)
    with Pool(args.workers) as pool:
        rows={s:d for chunk in pool.imap_unordered(run,jobs) for s,d in chunk.items()}
    print(json.dumps(rows,sort_keys=True,separators=(',',':')))
