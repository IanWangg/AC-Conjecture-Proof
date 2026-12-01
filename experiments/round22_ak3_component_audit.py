"""Rebuild both arbitrary-core bridge and vertex-contact calculations for separating surfaces."""
from pathlib import Path
from collections import defaultdict
from itertools import product
from multiprocessing import Pool
import json,argparse,subprocess
from round22_ak3_component_rules import graphs,signed
from round22_ak3_frontiers import encode as port_line
from round22_ak3_component_contacts import encode as contact_line
from round22_ak3_corridor_check import folded,moves,constraints,feasible
from round22_ak3_shared import conjugator,conjugate,necklace,inverse,reduce
from round22_ak3_orbits import orbit
from round22_ak3_subgroups import terms_for
from round22_ak3_disks_collect import dump
def prep(terms,pair,bias):
    row=[t for word,t in terms];g=folded(row);labs={necklace(t if d==1 else inverse(t)):(i,d) for i,t in enumerate(pair) for d in (-1,1)}
    marks=defaultdict(list)
    for u,t in terms:
        if u not in labs:continue
        i,d=labs[u];at=0
        for c in conjugator(pair[i],t if d==1 else inverse(t)):at=g[at][c]
        marks[i,d].append(at+bias)
    paths={0:''};todo=[0]
    for i in todo:
        for c,v in g[i].items():
            if v not in paths:paths[v]=paths[i]+c;todo.append(v)
    return [{c:v+bias for c,v in d.items()} for d in g],marks,paths
def independent(m,e,pair,terms,depth,vertices=True,open_sectors=None):
    A,ma,pa=prep(terms[0],pair,0);B,mb,pb=prep(terms[1],pair,len(A));base=A+B
    signs=list(signed(m,e));marks={q:ma[q]+mb[q] for q in ma.keys()|mb.keys()}
    rules=[constraints(moves(m,e['first_receiver'],s),marks) for s in signs]
    tally={};contacts=[0]*(1+len(signs))
    def record(i,ans):
        table=tally.setdefault(i,[0]*(1+len(ans)));table[0]+=1
        for j,y in enumerate(ans):table[1+j]+=y
        return any(ans)
    def attach(g,v,path):
        for c in path:
            j=len(g);assert c not in g[v];g[v][c]=j;g.append({c.swapcase():v});v=j
        return v
    def finite(a,b,s):
        if any(u==v.swapcase() for u,v in zip(s,s[1:])):return
        g=[r.copy() for r in base];last=attach(g,a,s[:-1]);c=s[-1];assert c not in g[last] and c.swapcase() not in g[b]
        g[last][c]=b;g[b][c.swapcase()]=last
        return record(depth+len(s),feasible((g,set()),rules))
    def sectors(a,b,p,q):
        g=[r.copy() for r in base];ends={attach(g,a,p),attach(g,b,q)}
        if not record(len(p),feasible((g,ends),rules)):return
        for middle in ('','x','X','y','Y'):assert not finite(a,b,p+middle+inverse(q))
        if len(p)==depth:
            assert open_sectors is not None
            open_sectors.append((a,b,p,q));return
        for x in 'xyXY':
            if x==p[-1].swapcase():continue
            for y in 'xyXY':
                if y!=q[-1].swapcase():sectors(a,b,p+x,q+y)
    for a in range(len(A)):
        for b in range(len(A),len(base)):
            for x in 'xyXY':
                if x in base[a]:continue
                if x.swapcase() not in base[b]:assert not finite(a,b,x)
                for y in 'xyXY':
                    if y not in base[b]:sectors(a,b,x,y)
            if vertices:
                t=reduce(pa[a]+inverse(pb[b-len(A)]));both=terms[0]+[(u,conjugate(v,t)) for u,v in terms[1]]
                order=sorted(both);raw=terms_for(e,[u for u,v in order],[v for u,v in order])
                ans=orbit(m,e,raw)['histories'];contacts[0]+=1
                for i,x in enumerate(ans):contacts[i+1]+=x['compatible']
    return tally,contacts
def work(task):
    name,part,idx=task;w=ARGS.work;m,e,ls=groups[name]
    p=w/'component-audit'/f'{name}_{"-".join(part)}_{idx}.json'
    if p.exists() and not ARGS.recheck:return
    group=list(product(*(ls[k] for k in part)))[idx];tag=p.stem;pair=src[int(name.split('-')[1])-1]
    depth=ARGS.depth
    raw=subprocess.check_output([w/'twocomp',str(depth)],input=port_line(tag,m,e,group)+'\n',text=True).splitlines()
    if len(raw)!=1 or raw[0].split()[2:4]!=['0','0']:print('unresolved',tag,flush=True);return
    native={int(z.split(',')[0]):list(map(int,z.split(',')[1:])) for z in raw[0].split()[4:]}
    contact=subprocess.check_output([w/'compcontacts'],input=contact_line(tag,m,e,group,pair)+'\n',text=True).splitlines()
    if len(contact)!=1:print('vertex candidate',tag,flush=True);return
    count=list(map(int,contact[0].split()[2:]))
    q,c=independent(m,e,pair,[z[2] for z in group],depth)
    assert q==native and c==count and not any(c[1:]),tag
    result=dict(depth=depth,tests=q,contacts=c)
    if p.exists():assert json.loads(p.read_bytes())==json.loads(json.dumps(result))
    dump(p,result);print('excluded',tag,flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('names',nargs='+');a.add_argument('--recheck',action='store_true',help='rerun completed sectors and compare with saved receipts');a.add_argument('--depth',type=int,default=16);a.add_argument('--workers',type=int,default=1);ARGS=a.parse_args()
    src=[p.split() for p in open('certificates/round18_ak3_c33_low20.tsv')];groups={n:graphs(ARGS.work,n) for n in ARGS.names}
    (ARGS.work/'component-audit').mkdir(exist_ok=True);tasks=[]
    for n,(m,e,ls) in groups.items():
        for part in [('minusAB','AB'),('minusA','A'),('minusB','B')]:
            for i,_ in enumerate(product(*(ls[k] for k in part))):tasks.append((n,part,i))
    with Pool(ARGS.workers) as pool:
        for _ in pool.imap_unordered(work,tasks):pass
