"""First passing short-generator bound at changes of conjugating axis."""
import argparse
import json
from itertools import product
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_classes import alternate
from round23_ac_disproof_signs import canonical


def first_bound(job):
    directory,rep,depth,ceiling,mode,slopes,split,linked=job
    path=directory/(rep+'.json')
    if path.exists():return rep,json.loads(path.read_text())
    word=rep if mode=='primary' else alternate(rep)
    def passes(bound):
        cmd='linked-switch' if linked else 'split-switch' if split else ('switch-slope' if slopes else 'switch')
        flags=[cmd,str(depth),str(bound)] if mode=='primary' else [str(depth),'cover',cmd,str(bound)]
        row=subprocess.check_output([directory/'solver',*flags],text=True,input=word+'\n').split()
        assert row in ([word,'+'],[word,'excluded'])
        return row[1]=='+'
    if passes(ceiling):
        lo,hi=6,ceiling
        while hi-lo>1:
            mid=(lo+hi)//2
            if passes(mid):hi=mid
            else:lo=mid
        value=hi
    else:value=f'>{ceiling}'
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value))
    tmp.replace(path)
    return rep,value


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('receipt',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('depth',type=int)
    p.add_argument('ceiling',type=int)
    p.add_argument('--mode',choices=('primary','independent'),default='primary')
    p.add_argument('--linked',action='store_true',help='compare consecutive exact switch groups')
    p.add_argument('--split-pairs',action='store_true',help='enumerate actual short pairs at sparse axis changes')
    p.add_argument('--short-slopes',action='store_true')
    p.add_argument('--workers',type=int,default=3)
    opts=p.parse_args()
    assert opts.ceiling>=7
    kind='linked-switch-v2' if opts.linked else 'split-switch' if opts.split_pairs else ('switch-slope' if opts.short_slopes else 'switch')
    directory=opts.work.resolve()/f'{kind}{opts.depth}-L{opts.ceiling}-{opts.mode}'
    directory.mkdir(parents=True,exist_ok=True)
    code='engine' if opts.mode=='primary' else 'schreier'
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{code}.cpp'),
                    '-o',directory/'solver'],check=True)
    if opts.receipt.suffix=='.txt':
        words=set(opts.receipt.read_text().splitlines())
        n=len(next(iter(words)))
        classes={s:c for t in product('xXyY',repeat=n) if (c:=canonical(s:=''.join(t))) in words}
    else:
        data=json.loads(opts.receipt.read_text())
        classes={s:canonical(s) for s,v in data.items() if v=='+' or ((opts.split_pairs or opts.linked) and isinstance(v,int) and v<=opts.ceiling)}
    jobs=[(directory,s,opts.depth,opts.ceiling,opts.mode,opts.short_slopes,opts.split_pairs,opts.linked) for s in sorted(set(classes.values()))]
    Random(23).shuffle(jobs)
    with Pool(opts.workers) as pool:
        scores=dict(pool.imap_unordered(first_bound,jobs))
    print(json.dumps({s:scores[c] for s,c in classes.items()},sort_keys=True,separators=(',',':')))
