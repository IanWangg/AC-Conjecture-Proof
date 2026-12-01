"""Synchronize every forced traversal from a marked circle over the same pendant interval."""
from collections import Counter,defaultdict
from itertools import product
from functools import lru_cache
from pathlib import Path
import sys
from round23_ak3_directed import setup
from round22_ak3_component_rules import graphs
from round22_ak3_shared import inverse
from round23_ak3_tree_bound import parse
def fixed(base,range0,port,rule):
    members=set(range0);companions=set();crossings=0
    def walk(u,word):
        for c in word:
            if c not in base[u]:return None
            u=next(iter(base[u][c]))
        return u
    for es in rule:
        for pairs in (es,[(v,u) for u,v in es]):
            for start,end in pairs:
                if start not in members or end in members:continue
                others=[v for v,t in pairs if v!=start]
                if not others:continue
                # Circle prelude consists of full laps and one fixed partial lap.
                at=start;previous=None;turn='';pre='' if at==port else None
                while True:
                    c=next(c for c in sorted(base[at]) if c!=previous)
                    turn+=c;at=walk(at,c);previous=c.swapcase()
                    if at==port and pre is None:pre=turn
                    if at==start:break
                assert pre is not None
                if any(walk(v,turn)!=v for v in others):continue
                companions.update(walk(v,pre) for v in others);crossings+=1
    assert None not in companions and port not in companions
    return tuple(sorted(companions)),crossings

def data(ch,name):
    m,e,gs=graphs(ch,name);groups=[gs[k][0] for k in ('minusAB','A','B')]
    base,tr=setup(groups,m,e);pieces=[];n=0
    for h,_,_ in groups:pieces.append(range(n,n+h.n));n+=h.n
    return base,tr,pieces
def words(base,starts,left,right,limit=200):
    # Finite language if no productive cycles remain. For discovery, flag every reduced cycle as unbounded.
    def step(pos,c):
        if not all(c in base[v] for v in pos):return None
        return tuple(next(iter(base[v][c])) for v in pos)
    init=tuple(starts)
    for c in left:
        init=step(init,c)
        if init is None:return set()
    suffix=inverse(right);start=(init,left[-1]);todo=[start];seen={start};edges=defaultdict(list);back=defaultdict(set);good=set()
    for state in todo:
        pos,last=state;t=pos
        if last!=suffix[0].swapcase():
            for c in suffix:
                t=step(t,c)
                if t is None:break
            if t is not None:good.add(state)
        for c in 'xXyY':
            if c==last.swapcase():continue
            t=step(pos,c)
            if t is None:continue
            u=t,c;edges[state].append((c,u));back[u].add(state)
            if u not in seen:seen.add(u);todo.append(u)
    core=set(good);todo=list(core)
    for u in todo:
        for v in back[u]:
            if v not in core:core.add(v);todo.append(v)
    got=set();active=set()
    def emit(q,word):
        if q not in core:return
        if q in active or len(got)>limit:raise OverflowError()
        active.add(q)
        if q in good:got.add(left+word+suffix)
        for c,v in edges[q]:emit(v,word+c)
        active.remove(q)
    try:emit(start,'')
    except OverflowError:return None
    return got

if __name__=='__main__':
    w,ch=map(Path,sys.argv[1:3]);name='ABAB-07-05';base,ts,pieces=data(ch,name)
    for mid in (0,1,2):
        f=w/'layers'/f'{name}.{mid}'/'4.done';stats=Counter()
        for line in f.read_text().splitlines()[:5]:
            mask,arms=parse(line)
            for r in ts[0]:
                for j,(a,b,l,q) in enumerate(arms):
                    group=next((vs for vs in pieces[1:] if a in vs and (a,b)==(arms[j][0],arms[j][1]) and mid!=pieces.index(vs)),None)
                    if group is None:continue
                    S,_=fixed(base,group,a,r);finites=[];alls=set()
                    for h in range(len(S)):
                        v=words(base,S[:h]+S[h+1:],l,q);finites.append(v is not None)
                        if v:alls|=v
                    stats[j,len(S),all(finites),bool(alls)]+=1
        print(mid,stats,flush=True)
