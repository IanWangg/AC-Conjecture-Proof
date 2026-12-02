"""Limit multiplication moves before the first conjugation, with unrestricted later Nielsen intervals."""
import argparse
from functools import lru_cache
from itertools import product
import json
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round22_ac_disproof_support.verify import START,fold,pm
from u_verify_voltage_phase import fold_word_arcs
from round23_ac_disproof_classes import alternate
from round23_ac_disproof_signs import canonical


def normalized(a,b):
    return tuple(sorted(min(w,pm.inverse(w)) for w in (a,b)))


def free_variants(a,b):
    return {(u,v) for p,q in [(a,b),(b,a)]
            for u in (p,pm.inverse(p)) for v in (q,pm.inverse(q))}


def interval(initial,cap,independent):
    levels=[set() for _ in range(cap+1)]
    for pair,cost in initial.items():levels[cost].add(pair)
    seen={}
    for cost,part in enumerate(levels):
        for a,b in sorted(part):
            if (a,b) in seen:continue
            seen[a,b]=cost
            if cost==cap:continue
            if independent:
                levels[cost+1].update(free_variants(pm.reduce(a+b),b))
            else:
                for left,right in ((a,b),(b,a)):
                    for donor in (right,pm.inverse(right)):
                        for w in (left+donor,donor+left):
                            levels[cost+1].add(normalized(pm.reduce(w),right))
    return seen


@lru_cache(None)
def roots(prefix,ceiling,independent):
    frontier={p:0 for p in (free_variants(*START) if independent else {normalized(*START)})}
    for letter in prefix:
        next_pairs={}
        for (a,b),cost in interval(frontier,ceiling,independent).items():
            for still,moving in ((a,b),(b,a)):
                moved=pm.reduce(letter+moving+pm.inverse(letter))
                variants=free_variants(still,moved) if independent else {normalized(still,moved)}
                for pair in variants:
                    if cost<next_pairs.get(pair,ceiling+1):next_pairs[pair]=cost
        frontier=next_pairs
    levels=[[] for _ in range(ceiling+1)];known=set()
    for pair,cost in sorted(frontier.items(),key=lambda item:(item[1],item[0])):
        k=tuple(fold_word_arcs(pair)) if independent else fold(pair)
        if k not in known:known.add(k);levels[cost].append(pair)
    return levels


def check(job):
    root,rep,high,cap,independent,central,length=job
    path=root/(rep+'.json')
    if path.is_file():return rep,json.loads(path.read_text())
    s=alternate(rep) if independent else rep
    args=[str(high),'cover','rooted'] if independent else ['rooted',str(high)]
    if central:args.append(str(central))
    value=f'>{cap}'
    lower=root.with_name(root.name.replace(f'initial{cap}-high',f'initial{cap-1}-high'))/(rep+'.json')
    floor=0
    if cap>0 and lower.is_file():
        previous=json.loads(lower.read_text())
        if isinstance(previous,int):
            tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(previous));tmp.replace(path)
            return rep,previous
        assert previous==f'>{cap-1}'
        floor=cap
    suffix=s[length:]
    for cost,level in enumerate(roots(s[:length],cap,independent)):
        if cost<floor:continue
        passed=False
        for start in range(0,len(level),4):
            chunk=level[start:start+4]
            request=''.join(f'{suffix} {a} {b}\n' for a,b in chunk)
            rows=subprocess.check_output([root/'solver',*args],input=request,text=True).splitlines()
            assert len(rows)==len(chunk)
            if any(row.split()==[suffix,'+'] for row in rows):
                value=cost;passed=True;break
            assert all(row.split()==[suffix,'excluded'] for row in rows)
        if passed:break
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(value));tmp.replace(path)
    return rep,value


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('receipt',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('high',type=int)
    p.add_argument('initial_products',type=int)
    p.add_argument('--literal-prefix',type=int,default=1,help='number of actual conjugations in the initial product budget')
    p.add_argument('--passing-budget',type=int,help='select integer-valued passes in an earlier product-budget receipt')
    p.add_argument('--central-prefix',type=int,default=0)
    p.add_argument('--workers',type=int,default=3)
    p.add_argument('--independent',action='store_true')
    o=p.parse_args()
    name='schreier' if o.independent else 'engine'
    prefix=f'central{o.central_prefix}-' if o.central_prefix else ''
    if o.literal_prefix!=1:prefix+=f'prefix{o.literal_prefix}-'
    folder=o.work.resolve()/f'{prefix}initial{o.initial_products}-high{o.high}-{name}'
    folder.mkdir(exist_ok=True,parents=True)
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{name}.cpp'),
                    '-o',folder/'solver'],check=True)
    if o.receipt.suffix=='.txt':
        chosen=set(o.receipt.read_text().splitlines());n=len(next(iter(chosen)))
        classes={s:c for t in product('xXyY',repeat=n) if (c:=canonical(s:=''.join(t))) in chosen}
    else:
        data=json.loads(o.receipt.read_text())
        def eligible(v):
            return v=='+' if o.passing_budget is None else isinstance(v,int) and v<=o.passing_budget
        classes={s:canonical(s) for s,v in data.items() if eligible(v)}
    jobs=[(folder,r,o.high,o.initial_products,o.independent,o.central_prefix,o.literal_prefix) for r in sorted(set(classes.values()))]
    Random(23).shuffle(jobs)
    with Pool(o.workers) as pool:results=dict(pool.imap_unordered(check,jobs))
    print(json.dumps({s:results[c] for s,c in classes.items()},sort_keys=True,separators=(',',':')))
