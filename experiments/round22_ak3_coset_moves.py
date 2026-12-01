"""Simultaneous donor conjugators induce partial bijections of the peripheral starting vertices."""
from pathlib import Path
from round22_ak3_pinch_data import chart_path
from itertools import product
from collections import Counter,defaultdict
import argparse,json,subprocess
from round22_ak3_shared import necklace,inverse,tree
from round22_ak3_orbits import Core
from round18_ak3_two_products_replay import strip
from round22_ak3_menu import census,signed_expansion,menu
def oriented_point(core,term,source,sg):
    if sg<0:term=inverse(term)
    pre,u=strip(term)
    shifts=[j for j in range(len(u)) if u[j:]+u[:j]==source]
    assert len(shifts)==1,(source,u) # input slopes are primitive, hence no proper powers
    at=0
    for c in pre+u[:shifts[0]]:at=core.walk[at,c][0]
    return at
def sites(m,f,s):
    loc=[];edges=set()
    def walk(node,sg,path):
        if len(node)==1:
            c='xy'[node[0]];loc.append((c if sg==1 else c.upper(),path));return
        step,l,r,t=node;donor=path+(step,);edges.add((step,path,donor))
        if sg>0:walk(l,1,path);walk(r,t,donor)
        else:walk(r,-t,donor);walk(l,-1,path)
    walk(tree(m,f,s),1,())
    labels=''.join(c for c,p in loc);assert labels==signed_expansion(m,f,s)
    ids={p:i for i,(_,p) in enumerate(loc)};assert len(ids)==len(loc)
    by=defaultdict(list)
    for k,p,q in edges:by[k].append((ids[p],ids[q]))
    return labels,by
def possibilities(labels,values,m,f,s,graph=None):
    word,edges=sites(m,f,s);pool=defaultdict(Counter)
    for c,v in zip(labels,values):pool[c][v]+=1
    arr=[-1]*len(word);tried=0;partials=0
    reach_cache={}
    def test(full):
        for k,pairs in edges.items():
            maps={};rev={}
            for a,b in pairs:
                v,u=arr[a],arr[b]
                if v<0 or u<0:continue
                if maps.get(v,u)!=u or rev.get(u,v)!=v:return False
                maps[v]=u;rev[u]=v
            if full and graph is not None and len(maps)>1:
                key=tuple(sorted(maps.items()))
                if key not in reach_cache:
                    start=tuple(a for a,b in key);goal=tuple(b for a,b in key)
                    todo=[start];seen={start}
                    for state in todo:
                        if state==goal:break
                        for code in 'xyXY':
                            step=[graph.walk.get((v,code)) for v in state]
                            if any(q is None for q in step):continue
                            z=tuple(q[0] for q in step)
                            if z not in seen:seen.add(z);todo.append(z)
                    reach_cache[key]=goal in seen
                if not reach_cache[key]:return False
        return True
    def rec(i):
        nonlocal tried,partials
        if i==len(word):tried+=1;return test(True)
        group=pool[word[i]]
        for v in group:
            if not group[v]:continue
            arr[i]=v;group[v]-=1;partials+=1
            if test(False) and rec(i+1):return True
            group[v]+=1;arr[i]=-1
        return False
    ans=rec(0);return dict(compatible=ans,full_assignments=tried,partials=partials,example=arr if ans else None)
def pinched(w,folder="pinch-higher",names=None):
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')];out={}
    paths=[chart_path(w,folder,n) for n in names] if names else sorted((w/folder/'top').glob('*.json'))
    for path in paths:
        if names and path.stem not in names:continue
        m,r,i=path.stem.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(i)];root=json.loads(path.read_bytes());z=root['pinches'][0]
        state=json.loads((w/folder/'nodes'/(z['node']+'.json')).read_bytes())['states'][0];h=Core(state)
        d=z['removed'].index(1);bins=defaultdict(list)
        targets={necklace(u if sg>0 else inverse(u)):(j,sg) for j,u in enumerate(pair) for sg in (-1,1)}
        for u,t in zip(z['words'],state):
            if u not in targets:continue
            j,sg=targets[u];bins[u].append(oriented_point(h,t,pair[j],sg))
        for u in (pair[d],inverse(pair[d])):bins[necklace(u)].append(h.n)
        vals=[bins[necklace(t)].pop() for t in e['boundary'][:-1]]
        labels=signed_expansion(m,e['first_receiver'],e['signs']);ans={}
        for s in product((-1,1),repeat=len(m)+1):
            if census(signed_expansion(m,e['first_receiver'],s))==census(labels):
                ans[''.join('+' if v>0 else '-' for v in s)]=possibilities(labels,vals,m,e['first_receiver'],s)
        out[path.stem]=dict(labels=labels,points=vals,disjoint=ans)
    return out
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);v=ap.parse_args()
    print(json.dumps(pinched(v.work)))
