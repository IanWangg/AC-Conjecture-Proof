"""Exclude contacts whose merged sphere is negative, then bound the remaining vertex links."""
import argparse,hashlib,json,subprocess,time
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path
from types import SimpleNamespace
from round22_ak3_hybrid import ident,write
import round22_ak3_hybrid as hy
from round22_ak3_shared import necklace,reduce,inverse,reorder,spherical_factors
from round22_ak3_branch import undo
from round22_ak3_controls import MODES
from round22_ak3_menu import menu
from round22_ak3_curvature import check as curvature
from round22_ak3_curvature_verify import check as validate

def groups(ws):
    classes=sorted(set(ws),key=lambda w:(len(w),w));turns=[(w,p) for w in classes for p in range(len(w))]
    idx={t:i for i,t in enumerate(turns)};out={}
    for i,u in enumerate(classes):
        a0=ws.index(u)
        for v in classes[i+1:]:
            b0=ws.index(v)
            others=[s for k,s in enumerate(ws) if k not in (a0,b0)]
            for p,c in enumerate(u):
                for q,d in enumerate(v):
                    if c!=d.swapcase():continue
                    a=u[p+1:]+u[:p+1];b=v[q:]+v[:q];merged=necklace(a+b)
                    if not merged:continue
                    remain=others+[merged];w=tuple(sorted(remain))
                    g=out.setdefault(w,[[],(a0,b0,a,b,merged,remain)])
                    g[0].append([idx[u,p],idx[v,q]])
    return out

def solve(ws,depth):
    h=ident(ws);folder=hy.args.dest/'nodes';path=folder/(h+'.json')
    if path.exists():return json.loads(path.read_text())
    start=time.monotonic();dipoles=[]
    def save(method,**extra):
        v=dict(words=ws,method=method,seconds=time.monotonic()-start,**extra)
        write(path,v);return v
    # A reducedness assertion has to be made separately for every source equation.
    for u in sorted(set(ws)):
        v=necklace(inverse(u))
        if u>=v or v not in ws:continue
        rest=list(ws);rest.remove(u);rest.remove(v)
        sub=solve(rest,depth) if depth and len(rest)>5 else hy.solve(rest,False,1)
        if not sub:return None
        dipoles.append(ident(rest))
        if sub['hit']:return save('dipole',hit=True,child=ident(rest),factors=reorder([u,v]+rest,[u,inverse(u)]+sub['factors'],ws))
    base=hy.solve(ws,True,0)
    if base:return base
    allgroups=groups(ws);known=[];barred=[];childs=[];pending=[]
    def cap():
        for k in (4,8):
            cert=curvature(ws,k,forbidden=barred)
            if cert:
                validate(ws,cert,forbidden=barred)
                return save('learned',hit=False,children=dipoles+childs,dipoles=dipoles,cuts=known,dual=cert)
        if getattr(options,'arcs',False):
            from round22_ak3_arc_search import search
            out=search(ws,[options.work/'arcs',options.work/'surgery'],options.arc_seconds,options.arc_limit,barred)
            if out:
                return save('learned_arcs',children=dipoles+childs,dipoles=dipoles,cuts=known,**out)
        return None
    def consume(record,w,info,sites):
        cw=ident(w)
        if record['hit']:
            terms=undo(ws,w,info,record['factors'])
            return save('learned_join',hit=True,child=cw,factors=terms)
        childs.append(cw);known.append([cw,sites]);barred.extend(sites)
    for w,(sites,info) in allgroups.items():
        cp=folder/(ident(w)+'.json')
        if cp.exists():
            v=consume(json.loads(cp.read_text()),w,info,sites)
            if v:return v
        else:pending.append((w,sites,info))
    if known:
        v=cap()
        if v:return v
    pending.sort(key=lambda t:(sum(map(len,t[0])),-len(t[1])))
    for n,(w,sites,info) in enumerate(pending):
        if n>=options.children:break
        child=hy.solve(list(w),False,0)
        if not child and depth:child=solve(list(w),depth-1)
        if not child:continue
        v=consume(child,w,info,sites)
        if v:return v
        if len(known)%6==0:
            v=cap()
            if v:return v
    if known:
        v=cap()
        if v:return v
        line=' '.join(map(str,[len(ws),*ws,len(barred),*(i for p in barred for i in p)]))+'\n'
        try:
            costs=[]
            for binary in (options.work/'mask',options.work/'colour'):
                h,j,s=map(int,subprocess.check_output([binary],input=line,text=True,timeout=options.seconds).split())
                if h:return None
                costs.append((j,s))
            return save('learned_mask',hit=False,children=dipoles+childs,dipoles=dipoles,cuts=known,
                        joins=costs[0][0],splits=costs[0][1],other_joins=costs[1][0])
        except subprocess.TimeoutExpired:pass
    return None
def job(task):
    name,words=task;top=hy.args.dest/'top'/(name+'.json')
    if top.exists() or all((options.work/d/top.name).exists() for d in ('split-results','contract-results')):return
    v=solve(words,options.depth)
    if v:write(top,dict(node=ident(words),hit=v['hit']))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--depth',type=int,default=0);ap.add_argument('--children',type=int,default=36)
    ap.add_argument('--seconds',type=float,default=4);ap.add_argument('--modes',nargs='+',default=MODES)
    ap.add_argument('--rows',type=int,nargs='+',default=list(range(1,10)))
    ap.add_argument('--arcs',action='store_true');ap.add_argument('--arc-seconds',type=float,default=3);ap.add_argument('--arc-limit',type=int,default=100000)
    options=ap.parse_args();w=options.work;hy.args=SimpleNamespace(dest=w/'hybrid',native=str(w/'contract2'),split=str(w/'split2'),seconds=.15)
    if options.arcs:
        hy.args.arcs=[str(w/'arcs'),str(w/'surgery')];hy.args.arc_seconds=2;hy.args.arc_limit=60000
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    tasks=[(f'{m}-{r:02}-{i:02}',sorted(map(necklace,e['boundary']))) for m in options.modes for r in options.rows for i,e in enumerate(menu(m,src[r-1]))]
    with Pool(options.workers) as pool:
        for _ in pool.imap_unordered(job,tasks):pass
