"""Decide by aligned inverse-pair contraction, exact vertex bounds and native search."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from multiprocessing import Pool
import subprocess
import time
from round22_ak3_menu import menu
from round22_ak3_controls import MODES
from round22_ak3_shared import necklace,inverse,reorder,spherical_factors
from round22_ak3_curvature import check as curvature
from round22_ak3_curvature_verify import check as verify

def ident(words):return hashlib.sha256(' '.join(words).encode()).hexdigest()
def write(path,value):
    tmp=path.with_suffix('.'+str(os.getpid())+'.tmp')
    tmp.write_text(json.dumps(value,separators=(',',':'))+'\n');tmp.replace(path)

def solve(words,root=False,depth=0):
    key=ident(words);path=args.dest/'nodes'/f'{key}.json'
    if path.exists():return json.loads(path.read_text())
    start=time.monotonic()
    def save(method,**fields):
        value=dict(words=words,method=method,seconds=time.monotonic()-start,**fields)
        write(path,value);return value
    def direct(seconds):
        try:
            line=' '.join(words)+'\n'
            c=subprocess.check_output([args.native],input=line,text=True,timeout=seconds).split(maxsplit=3)
            if c[0]=='1':
                factors=spherical_factors(words,json.loads(c[3]))
                return save('contract',hit=True,joins=int(c[1]),factors=factors)
            d=subprocess.check_output([args.split],input=line,text=True,timeout=seconds).split()
            assert d[0]=='0'
            return save('contract',hit=False,joins=int(c[1]),split_joins=int(d[1]),splits=int(d[2]))
        except subprocess.TimeoutExpired:return None
    if len(words)<=3:return direct(60)
    tried=direct(.25 if root else .10)
    if tried:return tried
    def direct_disk():
        if not getattr(args,'area',None) or not getattr(args,'pair',None):return
        from round22_ak3_splits_replay import factors,orient
        pair=args.pair
        labels=[[necklace(x),necklace(inverse(x))] for x in pair]
        other=[w for w in words if not any(w in group for group in labels)]
        if len(other)==1:
            rim=other[0];budget=[sum(w in group for w in words) for group in labels]
            line=' '.join([*pair,rim,*map(str,budget)])+'\n'
            checks={};trace=None
            try:
                for prog,binary in [('disk',args.area[1]),('area',args.area[0])]:
                    res=subprocess.check_output([binary],input=line,text=True,timeout=args.area_seconds).split(maxsplit=4)
                    h,j,s,v=map(int,res[:4]);checks[prog]=dict(hit=bool(h),joins=j,splits=s,visits=v)
                    if h and prog=='disk':
                        trace=json.loads(res[4]);break
                if trace:
                    terms=orient(trace[1],factors(trace,args.native),words)
                    return save('disk',hit=True,source=pair,rim=rim,budget=budget,checks=checks,
                                joins=checks['disk']['joins'],splits=checks['disk']['splits'],factors=terms)
                assert not any(ch['hit'] for ch in checks.values())
                return save('disk',hit=False,source=pair,rim=rim,budget=budget,checks=checks,
                            joins=checks['area']['joins'],splits=checks['area']['splits'])
            except subprocess.TimeoutExpired:pass
    if getattr(args,"early_disk",False):
        tried=direct_disk()
        if tried:return tried
    children=[]
    for w in sorted(set(words)):
        v=necklace(inverse(w))
        if w>=v or v not in words:continue
        rest=list(words);rest.remove(w);rest.remove(v);sub=solve(rest,depth=depth)
        if sub is None:return None
        children.append(ident(rest))
        if sub['hit']:
            factors=reorder([w,v]+rest,[w,inverse(w)]+sub['factors'],words)
            return save('dipole',hit=True,factors=factors,child=ident(rest))
    for k in (5,10):
        cert=curvature(words,k)
        if cert:
            verify(words,cert)
            return save('curvature',hit=False,children=children,dual=cert)
    if getattr(args,'caps',None):
        from round22_ak3_cap_search import search
        out=search(words,args.caps,args.arcs,args.arc_seconds,args.arc_limit,args.cap_rounds)
        if out:return save('capacities',children=children,**out)
    if getattr(args,'arcs',None):
        from round22_ak3_arc_search import search
        out=search(words,args.arcs,args.arc_seconds,args.arc_limit)
        if out:return save('arcs',children=children,**out)
    if getattr(args,'circuits',None):
        from round22_ak3_circuit_search import search
        out=search(words,args.circuits,args.maxcycles,args.circuit_budget)
        if out:return save('circuits',hit=False,children=children,**out)
    if getattr(args,'links',None):
        from round22_ak3_link_search import search
        out=search(words,args.links,args.link_seconds,args.link_limit)
        if out:return save('links',children=children,**out)
    if not getattr(args,'early_disk',False):
        tried=direct_disk()
        if tried:return tried
    if getattr(args,'masked',None):
        masked,colour=args.masked
        for cert in [False,True] if getattr(args,'near',False) else [False]:
            weights=curvature(words,7,near=True) if cert else None
            if cert and not weights:continue
            forbidden=verify(words,weights,True) if weights else []
            if forbidden is None:continue
            if cert and not forbidden:continue
            fields=[len(words),*words,len(forbidden),*(i for pair in forbidden for i in pair)]
            line=' '.join(map(str,fields))+'\n'
            try:
                outcomes=[]
                for backend in [masked,colour]:
                    val=subprocess.check_output([backend],text=True,input=line,timeout=args.mask_seconds)
                    ans,joins,splits=map(int,val.split())
                    if ans:break
                    outcomes.append((joins,splits))
                if len(outcomes)==2:
                    return save('mask',hit=False,children=children,dual=weights,forbidden=forbidden,
                                joins=outcomes[0][0],splits=outcomes[0][1],other_joins=outcomes[1][0])
            except subprocess.TimeoutExpired:pass
    tried=direct(args.seconds)
    if tried or depth==0:return tried
    from round22_ak3_branch import select,undo
    i,p,options=select(words);subs=[]
    for child,info in options.items():
        data=solve(list(child),depth=depth-1)
        if not data:return None
        subs.append(ident(child))
        if data['hit']:
            terms=undo(words,child,info,data['factors'])
            return save('branch',hit=True,factors=terms,root=i,endpoint=p,children=subs)
    return save('branch',hit=False,root=i,endpoint=p,children=subs)

def run(task):
    mode,row,index,e=task
    if getattr(args,'area',None):args.pair=src[row-1]
    dest=args.dest/'top'/f'{mode}-{row:02}-{index:02}.json'
    if dest.exists():return
    if args.skip:
        name=dest.name
        if all((d/name).exists() for d in args.skip):return
    words=sorted(map(necklace,e['boundary']))
    data=solve(words,True,args.depth)
    if data:write(dest,dict(node=ident(words),hit=data['hit']))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('native');ap.add_argument('split');ap.add_argument('dest',type=Path)
    ap.add_argument('--depth',type=int,default=0);ap.add_argument('--workers',type=int,default=1);ap.add_argument('--seconds',type=float,default=5)
    ap.add_argument('--modes',nargs='+',default=MODES);ap.add_argument('--skip',type=Path,nargs='+')
    ap.add_argument('--masked',nargs=2);ap.add_argument('--mask-seconds',type=float,default=5);ap.add_argument('--near',action='store_true')
    ap.add_argument('--circuits');ap.add_argument('--maxcycles',type=int,default=3500);ap.add_argument('--circuit-budget',type=int,default=40)
    ap.add_argument('--area',nargs=2);ap.add_argument('--area-seconds',type=float,default=2)
    ap.add_argument('--rows',type=int,nargs='+',default=list(range(1,10)))
    ap.add_argument('--links');ap.add_argument('--link-seconds',type=float,default=12);ap.add_argument('--link-limit',type=int,default=80000)
    ap.add_argument('--arcs',nargs=2);ap.add_argument('--arc-seconds',type=float,default=12);ap.add_argument('--arc-limit',type=int,default=300000)
    ap.add_argument('--early-disk',action='store_true')
    ap.add_argument('--caps');ap.add_argument('--cap-rounds',type=int,default=5)
    args=ap.parse_args()
    for d in ['nodes','top']:(args.dest/d).mkdir(parents=True,exist_ok=True)
    src=[line.split() for line in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
    tasks=[(m,r,i,e) for m in args.modes for r in args.rows for i,e in enumerate(menu(m,src[r-1]))]
    with Pool(args.workers) as pool:
        for _ in pool.imap_unordered(run,tasks):pass
