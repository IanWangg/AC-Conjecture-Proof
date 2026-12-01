"""Checkpoint bounded-prefix tests; equal-sign multisets in the unrestricted final block coincide."""
import argparse,json,subprocess,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from round22_ak3_menu import menu,census,signed_expansion,inverse
from round21_ak3_four_products_verify import receivers

def queries(src,folder):
    jobs={}
    for p in folder.glob('*.json'):
        record=json.loads(p.read_text())
        if not record.get('hit'):continue
        mode,row,index=p.stem.split('-');pair=src[int(row)-1]
        e=menu(mode,pair)[int(index)];f=e['first_receiver'];r=receivers(mode,f)
        cut=len(r)-1
        while cut>0 and r[cut-1]==r[-1]:cut-=1
        for signs in product((-1,1),repeat=len(mode)+1):
            if census(signed_expansion(mode,f,signs))!=tuple(e['multiplicities']):continue
            ordered=signs[:cut]+tuple(sorted(signs[cut:]))
            text=''.join('+' if s==1 else '-' for s in ordered)
            key=f'{mode}-{row}-{f}-{text}'
            jobs[key]=' '.join([*pair,inverse(e['boundary'][-1]),mode,str(f),text])
    return jobs

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('src',type=Path);ap.add_argument('out',type=Path);ap.add_argument('binary')
    ap.add_argument('cap',type=int);ap.add_argument('backend',choices=['split','contract'])
    ap.add_argument('--seconds',type=float);ap.add_argument('--workers',type=int,default=1)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    def run(task):
        key,line=task;p=a.out/(key+'.json')
        if p.exists():return
        start=time.monotonic()
        try:
            v=json.loads(subprocess.check_output([a.binary,str(a.cap),a.backend],input=line+'\n',text=True,timeout=a.seconds))
        except subprocess.TimeoutExpired:return
        v.update(query=line,cap=a.cap,backend=a.backend,seconds=time.monotonic()-start)
        tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(v));tmp.replace(p)
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(run,sorted(queries(src,a.src).items())))
if __name__=='__main__':main()
