"""Check common conjugating paths for the final basis, class by class."""
import argparse
from itertools import product
import json
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_classes import alternate
from round23_ac_disproof_signs import canonical
from round22_ac_disproof_support.verify import pm
from elementary_verify import replay
from round06_stable_proof_strict_escape import StrictPath


def controls(solver,independent):
    rng=Random(2309);rows={}
    for _ in range(100):
        u,v='x','y'
        for _ in range(rng.randrange(7)):
            choice=rng.randrange(4)
            if choice==0:u,v=v,u
            elif choice==1:v=pm.inverse(v)
            elif choice==2:u=pm.reduce(u+v)
            else:v=pm.reduce(v+u)
        stem=''.join(rng.choices('xXyY',k=5))
        u,v=(pm.reduce(stem+w+pm.inverse(stem)) for w in (u,v))
        c=rng.choice('xXyY');b=pm.reduce(pm.inverse(c)+v+c)
        start=[u,b];move={'op':'conjugate','i':1,'g':c}
        ledger={'format':'ordinary-ac-elementary-v1','start':start,'moves':[move],'target':[u,v]}
        assert replay(ledger)['endpoint']==[u,v]
        strict=StrictPath(start);strict.extend([move]);assert strict.rows==[u,v]
        rows[f'{c} {u} {b}']='+'
    negative={'x xxxYYYY xyxYXY':'excluded','y xx yyy':'excluded'}
    rows.update(negative)
    flags=['0','cover','place-pair'] if independent else ['place-pair','0']
    out=subprocess.check_output([solver,*flags],input='\n'.join(rows)+'\n',text=True).splitlines()
    assert [s.split()[1] for s in out]==list(rows.values())


def work(arg):
    directory,s,depth,independent=arg
    f=directory/(s+'.json')
    if f.is_file():return s,json.loads(f.read_text())
    word=alternate(s) if independent else s
    flags=[str(depth),'cover','placement'] if independent else ['placement',str(depth)]
    result=subprocess.check_output([directory/'solver',*flags],input=word+'\n',text=True).split()
    assert result in ([word,'excluded'],[word,'+'])
    tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(result[1]));tmp.replace(f)
    return s,result[1]


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('domain',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('depth',type=int,help='mod-4 prefix length before the binary suffix')
    p.add_argument('--independent',action='store_true')
    p.add_argument('--workers',type=int,default=2)
    o=p.parse_args();name='schreier' if o.independent else 'engine'
    root=o.work.resolve()/f'placement{o.depth}-{name}';root.mkdir(exist_ok=True,parents=True)
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{name}.cpp'),
                    '-o',root/'solver'],check=True)
    controls(root/'solver',o.independent)
    if o.domain.suffix=='.txt':
        want=set(o.domain.read_text().splitlines());n=len(next(iter(want)))
        selected={s:k for w in product('xXyY',repeat=n) if (k:=canonical(s:=''.join(w))) in want}
    else:selected={s:canonical(s) for s,v in json.loads(o.domain.read_text()).items() if v=='+'}
    reps=sorted(set(selected.values()));Random(213).shuffle(reps)
    jobs=[(root,r,o.depth,o.independent) for r in reps]
    with Pool(o.workers) as pool:data=dict(pool.imap_unordered(work,jobs))
    print(json.dumps({s:data[k] for s,k in selected.items()},sort_keys=True,separators=(',',':')))
