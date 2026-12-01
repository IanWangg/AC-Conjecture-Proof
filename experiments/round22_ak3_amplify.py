"""Glue copies along opposite occurrences of an actual shared intermediate row."""
import argparse,hashlib,json,os
from pathlib import Path
from itertools import product
from multiprocessing import Pool
from types import SimpleNamespace
from round22_ak3_menu import menu,census,signed_expansion
from round22_ak3_shared import necklace,inverse,receivers
import round22_ak3_hybrid as hybrid

def shadows(src,mode,first,signs,p,n):
    rec=receivers(mode,first)
    for marked in range(len(signs)-1):
        rows=['x','y']
        for k,(i,s) in enumerate(zip(rec,signs)):
            donor=rows[1-i];rows[i]+=donor if s==1 else donor[::-1].swapcase()
            if k==marked:definition=rows[i];rows[i]='z'
        final=rows[rec[-1]]
        plus,minus=final.count('z'),final.count('Z')
        if not min(plus,minus):continue
        terms=''.join(c for c in final if c.lower()!='z')*n
        terms+=definition*(n*plus-n+1)+definition[::-1].swapcase()*(n*minus-n+1)
        alphabet=dict(x=src[0],X=inverse(src[0]),y=src[1],Y=inverse(src[1]))
        words=sorted(map(necklace,[alphabet[c] for c in terms]+[p]*n))
        yield marked,words

def worker(task):
    dest,words=task
    if dest.exists():return
    value=hybrid.solve(words,True,options.depth)
    if value:hybrid.write(dest,dict(node=hybrid.ident(words),hit=value['hit']))

def manifest(src,folder,n):
    tasks={}
    for path in sorted(folder.glob('*.json')):
        v=json.loads(path.read_text())
        if not v['hit']:continue
        mode,row,case=path.stem.split('-');pair=src[int(row)-1];e=menu(mode,pair)[int(case)];f=e['first_receiver']
        for signs in product((-1,1),repeat=len(mode)+1):
            if census(signed_expansion(mode,f,signs))!=tuple(e['multiplicities']):continue
            for marked,words in shadows(pair,mode,f,signs,e['boundary'][-1],n):
                tasks.setdefault(hybrid.ident(words),dict(words=words,uses=[]))['uses'].append([path.stem,signs,marked])
    return tasks

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('src',type=Path);ap.add_argument('work',type=Path);ap.add_argument('output',type=Path)
    ap.add_argument('copies',type=int);ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--depth',type=int,default=0);ap.add_argument('--seconds',type=float,default=1)
    options=ap.parse_args();options.output.mkdir(parents=True,exist_ok=True)
    hybrid.args=SimpleNamespace(dest=options.work/'hybrid',native=str(options.work/'contract2'),
                                split=str(options.work/'split2'),seconds=options.seconds)
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    tasks=manifest(src,options.src,options.copies)
    with Pool(options.workers) as pool:
        for _ in pool.imap_unordered(worker,[(options.output/(k+'.json'),v['words']) for k,v in tasks.items()]):pass
