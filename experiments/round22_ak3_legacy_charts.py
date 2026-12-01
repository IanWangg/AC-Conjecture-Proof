"""Run the actual Round 21 contraction class on a specified case in equivalent ambient charts."""
from itertools import permutations,product
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse,json,subprocess,time
from round22_ak3_marking import charts,apply
from round22_ak3_menu import menu
from round22_ak3_shared import necklace
from round22_ak3_disks_collect import dump
def run(w,secs,workers):
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')];folder=w/'legacy-charts';folder.mkdir(exist_ok=True)
    def single(task):
        row,j=task;name=f'ABA-{row:02}-{j:02}';f=folder/(name+'.json')
        if f.exists():return
        pair=src[row-1];e=menu('ABA',pair)[j];rim=e['boundary'][-1];options=[]
        for z,steps in [((tuple(map(necklace,[*pair,rim]))),'')]+charts([*pair,rim],5):
            for a,b in [('x','y'),('X','Y'),('y','x'),('Y','X')]:
                def act(u):return necklace(apply(u,steps).translate(str.maketrans('xXyY',a+a.swapcase()+b+b.swapcase())))
                pp=list(map(act,pair));candidate=menu('ABA',pp)[j]
                assert list(map(act,e['boundary']))==list(map(necklace,candidate['boundary']))
                longest=max(map(len,candidate['boundary']));total=sum(map(len,candidate['boundary']));p=len(candidate['boundary'][-1])
                options.append((pp,steps,a+b,p,total,longest))
        seen=set();ordered=[]
        for layer in zip(*(sorted(options,key=k) for k in (lambda v:v[3]+v[4]/8,lambda v:v[4],lambda v:v[5]+v[4]/9,lambda v:sum(map(len,v[0]))+.5*v[3]))):
            for item in layer:
                p=tuple(item[0])
                if p not in seen:seen.add(p);ordered.append(item)
        for limit in secs:
            for pp,steps,signed,*_ in ordered[:12]:
                start=time.monotonic()
                try:raw=subprocess.check_output([w/'legacycase'],input=' '.join(['ABA',str(j),*pp])+'\n',text=True,timeout=limit)
                except subprocess.TimeoutExpired:continue
                c,m,t,hit=map(int,raw.split());assert not hit
                dump(f,dict(source=pair,chart=pp,nielsen=steps,signed=signed,mode='ABA',index=j,contractions=c,cached_negative=m,terminal=t,hit=False,seconds=time.monotonic()-start))
                print(name,c,steps,signed,flush=True);return
    with ThreadPoolExecutor(workers) as pool:list(pool.map(single,[(r,i) for r in (81,82) for i in (9,19)]))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('--seconds',type=float,nargs='+',default=[2,15,120]);p.add_argument('--workers',type=int,default=1);v=p.parse_args();run(v.work,v.seconds,v.workers)
