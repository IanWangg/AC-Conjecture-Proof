"""Census the necessary integral primitive-pair incidence at an intermediate subgroup."""
import argparse
from itertools import product
import json
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_classes import alternate
from round23_ac_disproof_signs import canonical


def batch(job):
    directory,classes,count,independent=job
    words={alternate(c) if independent else c:c for c in classes}
    values={}
    active=[]
    for w,c in words.items():
        path=directory/(c+'.json')
        if path.is_file():values[c]=json.loads(path.read_text())
        else:active.append(w)
    for depth in range(count+1):
        if not active:break
        flags=[str(depth),'cover','prefinal'] if independent else ['prefinal',str(depth)]
        reply=subprocess.check_output([directory/'solver',*flags],input='\n'.join(active)+'\n',text=True)
        pending=[]
        lines=[s.split() for s in reply.splitlines()]
        assert [s[0] for s in lines]==active
        for w,v in lines:
            if v=='+' and depth<count:
                pending.append(w);continue
            assert v in ('+','excluded')
            c=words[w];values[c]='+' if v=='+' else depth
            path=directory/(c+'.json');tmp=path.with_suffix('.tmp')
            tmp.write_text(json.dumps(values[c]));tmp.replace(path)
        active=pending
    return values


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('n',type=int)
    p.add_argument('four',type=int)
    p.add_argument('work',type=Path)
    p.add_argument('--independent',action='store_true')
    p.add_argument('--workers',type=int,default=3)
    p.add_argument('--chunk',type=int,default=6)
    opts=p.parse_args()
    name='schreier' if opts.independent else 'engine'
    root=opts.work.resolve()/f'primitive{opts.n}-{opts.four}-{name}';root.mkdir(parents=True,exist_ok=True)
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{name}.cpp'),
                    '-o',root/'solver'],check=True)
    words=map(''.join,product('xXyY',repeat=opts.n))
    domain={s:canonical(s) for s in words}
    reps=sorted(set(domain.values()))
    jobs=[(root,reps[i:i+opts.chunk],opts.four,opts.independent) for i in range(0,len(reps),opts.chunk)]
    Random(23).shuffle(jobs)
    with Pool(opts.workers) as pool:
        cases={c:v for row in pool.imap_unordered(batch,jobs) for c,v in row.items()}
    print(json.dumps({s:cases[c] for s,c in domain.items()},sort_keys=True,separators=(',',':')))
