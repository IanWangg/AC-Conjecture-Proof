"""Trace positive fixed-prefix suffixes, then commit to further genuine cyclic products."""
from pathlib import Path
import argparse
import gzip
import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from round22_ak3_prefix_disks import first_products, read_case
from round22_ak3_disks_collect import dump
from round22_ak3_bundle import gzip_json
from round22_ak3_menu import menu
from round22_ak3_refine import prefix,factors
from round22_ak3_area_replay import recover
from round22_ak3_shared import receivers, inspect, lift, inverse, replay

ARCHIVE=Path('certificates/round22_ak3_prefix_follow.json.gz')

def one(w,obj,source,name,signs,radius):
    m,r,i=name.split('-');e=menu(m,source)[int(i)];slot=e['first_receiver'];P=e['boundary'][-1]
    slots=receivers(m,slot);sig=[1 if c=='+' else -1 for c in signs];initial=obj['query'].split()[:2]
    visited={};stats={};solutions=[]
    def walk(rows,n,path):
        rest=slots[n:];ss=sig[n:];word=factors(rest,ss);table={'x':rows[0],'X':inverse(rows[0]),'y':rows[1],'Y':inverse(rows[1])}
        eq=[table[c] for c in word]+[P];mode=''.join('A' if t==rest[0] else 'B' for t in rest[:-1])
        line=' '.join([*rows,P,str(word.lower().count('x')),str(word.lower().count('y'))])
        if line not in visited:
            outs=[subprocess.check_output([w/b],text=True,input=line+'\n').split(maxsplit=4) for b in ('area','disk')]
            yes=outs[0][0]=='1';assert outs[1][0]==outs[0][0]
            visited[line]=yes
        else:yes=visited[line]
        count=stats.setdefault(n,[0,0]);count[0]+=1;count[1]+=yes
        if not yes:return
        trace=subprocess.check_output([w/'area'],text=True,input=line+'\n',env=dict(os.environ,AK_AREA_PROOF='1')).split(maxsplit=4)
        terms=recover(rows,json.loads(trace[4]),w/'contract2',eq)
        assert mode and len(set(rest[-2:]))==1
        v=lift(rows,mode,rest[0],ss,inspect(rows,mode,rest[0],ss,terms[:-1]))
        if v:
            ledger=v['certificate'];extra=[]
            for n0,(before,new) in enumerate(path):extra+=prefix(before,slots[n0],sig[n0],new,w/'contract2')
            ledger=dict(ledger,start=source,moves=extra+ledger['moves'])
            from round22_ak3_control_ledgers import check
            routes=json.loads(gzip.decompress(Path('certificates/round20_ak3_c33_minima_routes.json.gz').read_bytes()))
            entry=next(v['certificate'] for v in routes if v['certificate']['target']==ledger['start'])
            full=dict(ledger,start=entry['start'],moves=entry['moves']+ledger['moves'])
            solutions.append(dict(certificate=ledger,replay=check(ledger),full_path=full,full_replay=check(full)));return
        assert len(set(rest))>1
        t=rest[0];donor=rows[1-t] if ss[0]>0 else inverse(rows[1-t])
        for depth,new,_ in first_products(rows[t],donor,radius):
            child=rows.copy();child[t]=new;walk(child,n+1,path+[(rows,new)])
            if solutions:return
    walk(initial,1,[(source,initial[slot])])
    return dict(query=obj['query'],name=name,signs=signs,radius=radius,counts=stats,solutions=solutions)
def main(a):
    root=a.work/'prefix-follow';root.mkdir(exist_ok=True)
    if a.restore:
        for k,v in json.loads(gzip.decompress(ARCHIVE.read_bytes())).items():dump(root/(k+'.json'),v)
        return
    if a.pack:
        gzip_json(ARCHIVE,{p.stem:read_case(p) for p in sorted(root.glob('*.json'))});return
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')];jobs=[]
    for p in sorted((a.work/'first-products').glob('*.json')):
        v=read_case(p)
        if v['area'][0]:
            for name,ss,d in v['labels']:jobs.append((p.stem,v,name,ss))
    def run(t):
        h,v,n,sg=t;path=root/(h+'_'+n+'_'+sg+'.json')
        old=read_case(path) if path.exists() else None
        if old and old['radius']>=a.radius and not a.recheck:return
        radius=max(a.radius,old['radius'] if old else 0)
        res=one(a.work,v,src[int(n.split('-')[1])-1],n,sg,radius)
        if old and old['radius']==radius:assert old==json.loads(json.dumps(res))
        dump(path,res);print(n,sg,res['counts'],len(res['solutions']),flush=True)
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(run,jobs))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('--workers',type=int,default=1);p.add_argument('--radius',type=int,default=1);p.add_argument('--restore',action='store_true');p.add_argument('--pack',action='store_true');p.add_argument('--recheck',action='store_true');main(p.parse_args())
