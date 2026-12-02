"""Classify specified occupied-product-gap masks on a nine-letter survivor domain."""
import argparse
from itertools import combinations
import json
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_census import SOURCE,blocks_of,controls,passes


def scan(job):
    folder,words,masks,depth,independent,native=job
    outcomes={};pending=[]
    for s in words:
        target=folder/(s+'.json')
        if target.exists():outcomes[s]=json.loads(target.read_text())
        else:pending.append(s)
    if not pending:return outcomes
    if independent or native:
        inp=''.join(f'{s} {m} 2\n' for s in pending for m in masks)
        result=subprocess.check_output(([folder/'solver',str(depth),'cover'] if independent else [folder/'solver','gap-blocks',str(depth)]),input=inp,text=True).splitlines()
        it=iter(result)
    for s in pending:
        row=[]
        for mask in masks:
            if independent or native:
                word,bits,q,v=next(it).split();assert (word,bits,q)==(s,mask,'2')
            else:
                blocks=tuple(blocks_of(s,mask))
                v=next((str(d) for d in range(min(depth,len(blocks))+1) if not passes(SOURCE,blocks,d)),'+')
            row.append(v)
        outcomes[s]=''.join(row)
        target=folder/(s+'.json');tmp=target.with_suffix('.tmp');tmp.write_text(json.dumps(outcomes[s]));tmp.replace(target)
    if independent or native:assert next(it,None) is None
    return outcomes


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('receipt',type=Path);p.add_argument('work',type=Path)
    p.add_argument('gaps',type=int);p.add_argument('--depth',type=int,default=8)
    p.add_argument('--workers',type=int,default=2);p.add_argument('--independent',action='store_true')
    p.add_argument('--native',action='store_true')
    o=p.parse_args();assert not(o.native and o.independent)
    name='words' if o.independent else ('native' if o.native else 'graphs')
    root=o.work.resolve()/f'nine-gaps{o.gaps}-d{o.depth}-{name}';root.mkdir(exist_ok=True,parents=True)
    if o.independent or o.native:
        subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name('round23_ac_disproof_schreier.cpp' if o.independent else 'round23_ac_disproof_engine.cpp'),
                        '-o',root/'solver'],check=True)
    else:controls()
    if o.receipt.suffix=='.txt':words=sorted(o.receipt.read_text().splitlines())
    else:
        r=json.loads(o.receipt.read_text());words=sorted(w for w,v in r.items() if v=='+')
    assert words and all(len(w)==9 for w in words)
    masks=sorted(''.join('1' if j in keep or j==7 else '0' for j in range(8)) for keep in combinations(range(7),o.gaps-1))
    jobs=[(root,words[i:i+8],masks,o.depth,o.independent,o.native) for i in range(0,len(words),8)]
    Random(239).shuffle(jobs)
    with Pool(o.workers) as pool:ans={w:v for row in pool.imap_unordered(scan,jobs) for w,v in row.items()}
    print(json.dumps({'gap_masks':masks,'first_excluding_depth':ans},separators=(',',':'),sort_keys=True))
