"""Bound the transport suffix after an initial homogeneous run of arbitrary length."""
import argparse
from itertools import product
import json
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_axis import MARKS,axis_core
from round23_ac_disproof_classes import alternate
from round23_ac_disproof_signs import canonical
from u_verify_voltage_phase import fold_word_arcs


def starting_core(t,q,independent):
    if not independent:return axis_core(t,q)
    words,heights=MARKS[t]
    def signed(i):
        return t*i if i>=0 else t.upper()*(-i)
    def rep(h):
        return (h+q//2)%q-q//2
    loops=[signed(rep(i))+w+signed(-rep(i+d)) for i in range(q) for w,d in zip(words,heights)]
    return tuple(fold_word_arcs(loops))


def scan(job):
    directory,t,reps,four,independent=job
    scores={};pending=[]
    for word in reps:
        f=directory/(t+'-'+word+'.json')
        if f.is_file():scores[word]=json.loads(f.read_text())
        else:pending.append(alternate(word) if independent else word)
    if pending:
        file=directory/(t+'.core')
        flags=[str(four),'cover','startcore',file] if independent else ['startcore',str(four),file]
        ans=subprocess.check_output([directory/'solver',*flags],input='\n'.join(pending)+'\n',text=True)
        rows=[line.split() for line in ans.splitlines()];assert [k for k,_ in rows]==pending
        for word,level in rows:
            s=canonical(word);scores[s]=level;f=directory/(t+'-'+s+'.json')
            tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(level));tmp.replace(f)
    return t,scores


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('length',type=int)
    p.add_argument('height',type=int)
    p.add_argument('four',type=int)
    p.add_argument('work',type=Path)
    p.add_argument('--independent',action='store_true')
    p.add_argument('--workers',type=int,default=2)
    p.add_argument('--chunk',type=int,default=4)
    o=p.parse_args();assert o.length>0 and o.height>0
    name='schreier' if o.independent else 'engine'
    directory=o.work.resolve()/f'suffix{o.length}-h{o.height}-m{o.four}-{name}';directory.mkdir(parents=True,exist_ok=True)
    subprocess.run(['g++','-std=c++17','-O3',Path(__file__).with_name(f'round23_ac_disproof_{name}.cpp'),
                    '-o',directory/'solver'],check=True)
    domains={};jobs=[]
    for t,z in [('x','y'),('y','x')]:
        core=starting_core(t,o.height,o.independent);n=len(core)//4
        (directory/(t+'.core')).write_text(' '.join(map(str,(n,*core)))+'\n')
        words=[first+''.join(tail) for first in (z,z.upper()) for tail in product('xXyY',repeat=o.length-1)]
        domains[t]={s:canonical(s) for s in words}
        reps=sorted(set(domains[t].values()))
        jobs.extend((directory,t,reps[i:i+o.chunk],o.four,o.independent) for i in range(0,len(reps),o.chunk))
    Random(23).shuffle(jobs);results={'x':{},'y':{}}
    with Pool(o.workers) as pool:
        for t,scores in pool.imap_unordered(scan,jobs):results[t].update(scores)
    out={t:{s:results[t][c] for s,c in data.items()} for t,data in domains.items()}
    print(json.dumps(out,sort_keys=True,separators=(',',':')))
