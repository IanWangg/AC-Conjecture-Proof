"""Primitive appearance and completion by an arbitrarily long terminal homogeneous run."""
import argparse
import json
import os
from itertools import product
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_classes import alternate
from round23_ac_disproof_signs import canonical


def batch(job):
    folder,cases,endpoint,max4,independent,central,sectors=job
    known={}
    pending={}
    for rep in cases:
        target=folder/(rep+'.json')
        if target.is_file():known[rep]=json.loads(target.read_text())
        else:pending[alternate(rep) if independent else rep]=rep
    for depth in (range(central+1) if central else range(max4+1)):
        if not pending:break
        four=max4 if central else depth
        cmd=[str(four),'cover',endpoint] if independent else [endpoint,str(four)]
        if central:cmd.append(str(depth))
        if sectors and central and depth:
            lines=[]
            for word,rep in pending.items():
                result='excluded'
                for j in range(6):
                    sector=folder/f'{rep}.q{depth}.s{j}'
                    if sector.exists():part=sector.read_text()
                    else:
                        fields=subprocess.check_output([folder/'solver',*cmd],input=word+'\n',text=True,
                                                       env=dict(os.environ,AC_R23_SECTOR=str(j))).split()
                        assert fields in ([word,'+'],[word,'excluded']);part=fields[1]
                        temp=sector.with_suffix('.part');temp.write_text(part);temp.replace(sector)
                    if part=='+':result='+';break
                lines.append(word+' '+result)
        else:
            lines=subprocess.check_output([folder/'solver',*cmd],input='\n'.join(pending)+'\n',text=True).splitlines()
        assert [s.split()[0] for s in lines]==list(pending)
        for line in lines:
            w,value=line.split();assert value in ('+','excluded')
            if value=='+' and depth<(central or max4):continue
            rep=pending.pop(w);known[rep]=depth if value=='excluded' else '+'
            target=folder/(rep+'.json');tmp=target.with_suffix('.tmp')
            tmp.write_text(json.dumps(known[rep]));tmp.replace(target)
    return known


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('endpoint',choices=['one-primitive','axis-tail'])
    p.add_argument('n',type=int,help='number of transports before the test')
    p.add_argument('mod4',type=int)
    p.add_argument('work',type=Path)
    p.add_argument('--sectors',action='store_true')
    p.add_argument('--chunk',type=int,default=4)
    p.add_argument('--central',type=int,default=0,help='with fixed mod-4 prefix, report first excluding order-32 prefix length')
    p.add_argument('--passing',type=Path,help='restrict to positive words in a previous endpoint census')
    p.add_argument('--independent',action='store_true')
    p.add_argument('--homogeneous',action='store_true',help='only prefixes on a single axis distinct from the final axis')
    p.add_argument('--workers',type=int,default=2)
    o=p.parse_args();native='schreier' if o.independent else 'engine'
    assert 0<=o.central<=o.mod4<=o.n
    name=(f'central{o.central}-' if o.central else '')+('hom-' if o.homogeneous else '')+o.endpoint
    folder=o.work.resolve()/f'{name}{o.n}-{o.mod4}-{native}';folder.mkdir(parents=True,exist_ok=True)
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{native}.cpp'),
                    '-o',folder/'solver'],check=True)
    if o.homogeneous:
        assert o.endpoint=='axis-tail'
        words=(''.join(c)+z for t,z in [('x','y'),('y','x')] for c in product(t+t.upper(),repeat=o.n))
    else:
        words=(''.join(c)+tag for c in product('xXyY',repeat=o.n)
               for tag in ('xy' if o.endpoint=='axis-tail' else ['']))
    classes={w:canonical(w) for w in words}
    if o.passing:
        earlier=json.loads(o.passing.read_text());classes={w:c for w,c in classes.items() if earlier.get(w)=='+'}
    reps=sorted(set(classes.values()));jobs=[(folder,reps[i:i+o.chunk],o.endpoint,o.mod4,o.independent,o.central,o.sectors)
                                             for i in range(0,len(reps),o.chunk)]
    Random(231).shuffle(jobs)
    with Pool(o.workers) as pool:out={w:r for d in pool.imap_unordered(batch,jobs) for w,r in d.items()}
    print(json.dumps({s:out[c] for s,c in classes.items()},sort_keys=True,separators=(',',':')))
