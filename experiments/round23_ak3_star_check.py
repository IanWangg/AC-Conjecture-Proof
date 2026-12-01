"""Independent tuple and automaton audit of exhaustively partitioned tripod collars."""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import product
from functools import lru_cache
import json,sys
from round23_ak3_short_check import build,on_chart,leaf_choices,data,parse
from round23_ak3_deep_check import subdivisions
from round23_ak3_layers import initial
from round23_ak3_tree_bound import join

def rooted(base,sector,starts,reset):
    a,b,l,r=sector
    if not starts:return None
    states=[tuple(starts)];ix={states[0]:0};graph=[]
    for q in states:
        row={};graph.append(row)
        for c in 'xXyY':
            dst=[]
            for i,v in enumerate(q):
                if c in base[v]:dst.append(next(iter(base[v][c])))
                elif reset and v==a and c==l[0] and c in base[starts[i]]:dst.append(next(iter(base[starts[i]][c])))
                else:break
            if len(dst)==len(q):
                t=tuple(dst)
                if t not in ix:ix[t]=len(states);states.append(t)
                row[c]={ix[t]}
        if len(states)>10000:return None
    return graph,{0},set(range(len(states)))

def alternatives(base,piece,port,rule):
    @lru_cache(None)
    def exits(p,q):
        # Complete the diagonal orbit of the initial tuple, then extract first-exit configurations.
        todo=[p];seen={p};zones=set()
        for s in todo:
            if s==q:return (frozenset(),)
            if port in s:zones.add(frozenset(v for v in s if v!=port))
            for c in set.intersection(*(set(base[v]) for v in s)):
                z=tuple(next(iter(base[v][c])) for v in s)
                if z not in seen:seen.add(z);todo.append(z)
        return zones
    states={frozenset()}
    for step in rule:
        for left,right in ((0,1),(1,0)):
            src=tuple(row[left] for row in step if row[left] in piece)
            dst=tuple(row[right] for row in step if row[left] in piece)
            if len(src)<2:continue
            possibilities=exits(src,dst)
            merged={t|s for t,s in product(states,possibilities)}
            states={t for t in merged if not any(s<t for s in merged)}
    return states

def companions(base,piece,port,rule):
    groups=[]
    for step in rule:
        for j in (0,1):
            for row in step:
                v,t=row[j],row[1-j]
                if v not in piece or t in piece:continue
                others=[p[j] for p in step if p!=row]
                if not others or any(u in piece for u in others):continue
                # Either direction around a marked circle gives the same partial-lap endpoints.
                for first in sorted(base[v]):
                    q=v;s=tuple(others);c=first;at=None
                    while True:
                        if q==port:at=s
                        if any(c not in base[u] for u in s):break
                        s=tuple(next(iter(base[u][c])) for u in s)
                        q=next(iter(base[q][c]))
                        if q==v:
                            if s==tuple(others):groups.append(tuple(sorted(at)))
                            break
                        c=next(k for k in base[q] if k!=c.swapcase())
    return max(groups,key=len,default=())

def language(model,co,pre,stop,forbid,limit):
    g,physical,who=model
    def advance(pos,c):
        if None in pos:return
        for step in product(*(g[v].get(c,[]) for v in pos)):
            vs,ks=zip(*step);keys={k for k in ks if k}
            if any(-k in keys or (abs(k) in forbid and ks.count(k)>1) for k in keys):continue
            exact=[physical[v] for v in vs if physical[v] is not None]
            if len(set(exact))!=len(exact):continue
            yield tuple(None if abs(k)==stop and not who[v] else v for v,k in step)
    front={tuple(co)}
    for c in pre:front={z for p in front for z in advance(p,c)}
    graph=[{} for _ in pre];pool=list(front);idx={s:i+len(pre) for i,s in enumerate(pool)}
    for i,c in enumerate(pre):graph[i][c]={i+1} if i+1<len(pre) else set(idx.values())
    for s in pool:
        d={};graph.append(d)
        for c in 'XxYy':
            for v in advance(s,c):
                if v not in idx:idx[v]=len(pool)+len(pre);pool.append(v)
                d.setdefault(c,set()).add(idx[v])
        if len(pool)>limit:return None
    return graph,{0},set(range(len(pre),len(graph)))

def checker(base,tr,ps):
    opts=lru_cache(None)(lambda port,k,j:alternatives(base,ps[0],port,tr[k][j]))
    coh=lru_cache(None)(lambda port,i,k,j:companions(base,ps[i],port,tr[k][j]))
    def probe(arms,flags):
        bypiece=[next(j for j,(a,b,l,r) in enumerate(arms) if a in p) for p in ps]
        rid=bypiece[0];ra=arms[rid];choices=defaultdict(list)
        plain=build(base,arms,[None]*3,[0,1,2])
        cheap=set()
        for k,alts in enumerate(tr):
            if not flags>>k&1:continue
            for offset in range(0,len(alts),24):
                part=alts[offset:offset+24]
                got=on_chart(plain,[[r] for r in part],(1<<len(part))-1,3)
                cheap.update((k,offset+j) for j in range(len(part)) if got>>j&1)
        for k,alts in enumerate(tr):
            if flags>>k&1:
                for j,rule in enumerate(alts):
                    if (k,j) not in cheap:continue
                    for s in opts(ra[0],k,j):choices[tuple(sorted(s))].append((k,j))
        total=0
        for orig,labels in choices.items():
            roots=[(orig,False)];roots.extend([(orig,True)] if orig else [((v,),True) for v in ps[0] if v!=ra[0] and ra[2][0] in base[v]])
            for st,reset in roots:
                fl=[None]*3;fl[rid]=rooted(base,ra,st,reset);blocked=set() if reset else {rid+1}
                if build(base,arms,fl,[rid]) is None:continue
                for i in (1,2):
                    s,l=bypiece[i],bypiece[3-i];sa,la=arms[s],arms[l]
                    if la[3]=='.' and len(la[2])<len(sa[2])+(0 if sa[3]=='.' else len(sa[3])):continue
                    groups=defaultdict(lambda:[[] for _ in tr])
                    for k,j in labels:
                        if (flags&~total)>>k&1:groups[coh(sa[0],i,k,j)][k].append(tr[k][j])
                    for lf in ([False] if la[3]=='.' else leaf_choices(base,ps[3-i],la[0])):
                        fl[l]=lf;bn=blocked|({l+1} if lf is None else set())
                        remote=build(base,arms,fl,[rid,l])
                        if not remote:continue
                        for co,rs in groups.items():
                            fl[s]=language(remote,co,sa[2],l+1,bn,2200) if co else None
                            actual=build(base,arms,fl,[rid,l,s])
                            if actual:total|=on_chart(actual,rs,flags&~total,3,bn)
                            if total==flags:return total
        return total
    return probe
def run(w,ch,name,part,parts):
    base,tr,ps=data(ch,name);check=checker(base,tr,ps);f=w/'star-layers'/name
    front=list(initial(w/(name+'.live.-1')));counts=[]
    for k in range(16):
        if not front:break
        src=(f/f'{k}.in').read_text().splitlines();assert Counter(src)==Counter(front)
        out=(f/f'{k}.out').read_text().splitlines();assert len(src)==len(out);front=[];checked=0
        for i,(line,result) in enumerate(zip(src,out)):
            a,arms=parse(line);b,barm=parse(result);assert arms==barm and not (b&~a)
            if i%parts==part and a&~b:
                if checked%50==0:print(name,part,k,'checking',i,len(src),flush=True)
                v=check(arms,a&~b);assert not v,(name,k,i,line,result,v);checked+=1
            if b:front.extend(subdivisions(result,5))
        counts.append([len(src),checked]);print(name,part,k,counts[-1],flush=True)
    assert not front;(f/f'checked-{part}-{parts}.json').write_text(json.dumps(counts))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
