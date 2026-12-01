"""Independent replay of the two centered interval programs using Python languages and Rust lifts."""
from collections import defaultdict,Counter
from itertools import product
from functools import lru_cache
from pathlib import Path
import json,subprocess,sys
from round23_ak3_short_check import build,leaf_choices,on_chart,data,parse
from round23_ak3_star_check import rooted,alternatives,language,companions
from round23_ak3_deep_check import subdivisions
from round23_ak3_tree_bound import join
from round23_ak3_borders import solve
from round23_ak3_one_arm import reindex

def intersect(X,Y):
    if X is None:return Y
    if Y is None:return X
    a,s,t=X;b,u,v=Y
    # Determinize and merge equal residual languages to avoid copying many parallel paths.
    roots=(frozenset(s),frozenset(u));queue=[roots];ix={roots:0};ends=set();out=[]
    for k,(p,q) in enumerate(queue):
        row={};out.append(row)
        if p&t and q&v:ends.add(k)
        for c in 'XxYy':
            l=frozenset(j for i in p for j in a[i].get(c,()));r=frozenset(j for i in q for j in b[i].get(c,()))
            if not l or not r:continue
            z=l,r
            if z not in ix:ix[z]=len(queue);queue.append(z)
            row[c]=ix[z]
        if len(queue)>1600:return X
    # Minimize the partial deterministic machine. Exact acceptance of the known collar is retained.
    colors=[int(i in ends) for i in range(len(queue))]
    while True:
        m={};nx=[]
        for i,row in enumerate(out):
            sig=(i in ends,*(colors[row[c]] if c in row else -1 for c in 'xXyY'))
            nx.append(m.setdefault(sig,len(m)))
        if colors==nx:break
        colors=nx
    graph=[{} for _ in range(len(set(colors)))]
    for i,row in enumerate(out):graph[colors[i]]={c:{colors[j]} for c,j in row.items()}
    return graph,{colors[0]},{colors[j] for j in ends}
def cohorts(base,piece,port,rule):
    result=set()
    for step in rule:
        # For each direction and every distinguished start compute its own cohort.
        for side in (0,1):
            for row in step:
                v=row[side]
                if v not in piece or row[1-side] in piece:continue
                others=tuple(x[side] for x in step if x!=row)
                if not others or any(x in piece for x in others):continue
                for first in base[v]:
                    at=v;coords=others;c=first;record=None
                    while True:
                        if at==port:record=tuple(sorted(coords))
                        if any(c not in base[i] for i in coords):break
                        coords=tuple(next(iter(base[i][c])) for i in coords)
                        at=next(iter(base[at][c]))
                        if at==v:
                            if coords==others:result.add(record)
                            break
                        c=next(t for t in base[at] if t!=c.swapcase())
    return tuple(sorted(s for s in result if not any(set(s)<set(t) for t in result)))

def assessor(base,tr,ps,mid):
    @lru_cache(None)
    def rootsets(port,k,j):return alternatives(base,ps[0],port,tr[k][j])
    @lru_cache(None)
    def starts(port,i,k,j):return cohorts(base,ps[i],port,tr[k][j])
    def viable(model,items,ban):
        live=set()
        for i in range(0,len(items),24):
            pack=items[i:i+24];mask=on_chart(model,[[tr[k][j]] for k,j in pack],(1<<len(pack))-1,4,ban)
            live.update(row for j,row in enumerate(pack) if mask>>j&1)
        return sorted(live)
    def check(arms,flag):
        leaf=[next(i for i,p in enumerate(ps) if a in p) for a,b,l,r in arms]
        plain=build(base,arms,[None]*2,[0,1])
        candidates=viable(plain,[(k,j) for k,alts in enumerate(tr) if flag>>k&1 for j in range(len(alts))],set())
        if not candidates:return 0
        if mid:
            r=leaf.index(0);s=1-r;ra=arms[r];sa=arms[s];plans=defaultdict(list)
            for k,j in candidates:
                for S in rootsets(ra[0],k,j):plans[tuple(sorted(S))].append((k,j))
            for orig,rows in plans.items():
                roots=[(orig,False)]+([(orig,True)] if orig else [((v,),True) for v in ps[0] if v!=ra[0] and ra[2][0] in base[v]])
                for S,reset in roots:
                    fl=[None,None];fl[r]=rooted(base,ra,S,reset);bn=set() if reset else {r+1}
                    full=build(base,arms,fl,[r,s]);remote=build(base,arms,fl,[r])
                    if not full or not remote:continue
                    groups=defaultdict(list)
                    for k,j in viable(full,rows,bn):groups[starts(sa[0],leaf[s],k,j)].append((k,j))
                    for co,alts in groups.items():
                        for other in leaf_choices(base,ps[leaf[s]],sa[0]):
                            ban=bn|({s+1} if other is None else set());opt=other
                            for cs in co:opt=intersect(opt,language(remote,cs,sa[2],-100,bn,2800))
                            fl[s]=opt;model=build(base,arms,fl,[r,s])
                            if model:
                                good=viable(model,alts,ban)
                                if good:return 1<<good[0][0]
            return 0
        groups=defaultdict(list)
        for k,j in candidates:groups[tuple(starts(arm[0],i,k,j) for i,arm in zip(leaf,arms))].append((k,j))
        menus=[list(leaf_choices(base,ps[i],arm[0])) for i,arm in zip(leaf,arms)]
        for choices in product(*menus):
            ban={j+1 for j,g in enumerate(choices) if g is None};pre=build(base,arms,choices,[0,1])
            if not pre:continue
            for co,rows in groups.items():
                initial=viable(pre,rows,ban)
                if not initial:continue
                for sh in (0,1):
                    opts=list(choices);current=initial
                    for t in range(7):
                        s=(t+sh)%2;b=1-s
                        remote=build(base,arms,opts,[b])
                        if not remote:current=[];break
                        for S in co[s]:
                            word=language(remote,S,arms[s][2],b+1 if s==sh else -100,ban,2600)
                            opts[s]=intersect(opts[s],word)
                        model=build(base,arms,opts,[b,s])
                        if not model:current=[];break
                        current=viable(model,current,ban)
                        if not current:break
                    if current:return 1<<current[0][0]
        return 0
    return check
def run(w,ch,name,mid,depth):
    G,tr,ps=data(ch,name);check=assessor(G,tr,ps,mid);d=w/'pair-layers'/f'{name}.{mid}'
    pre=w/'deepen'/f'{name}.{mid}';wave=sum([json.loads(p.read_bytes())['terminal'] for p in sorted(pre.glob('[0-9]*.json'))],[])
    out=[]
    for level in range(2*depth+3):
        if not wave:break
        r=json.loads((d/f'{level}.json').read_bytes());assert wave==(d/f'{level}.in').read_text().splitlines()
        basic=subprocess.check_output([w/'tracks-check',w/(name+'.audit'),'4'],input='\n'.join(wave)+'\n',text=True).splitlines()
        prod={tuple(parse(v)[1]):parse(v)[0] for v in r['live']};nxt=[];count=0
        for row in basic:
            bits,arms=parse(row)
            if not bits:continue
            retained=prod.get(tuple(arms),0);assert not retained&~bits
            todo=bits&~retained
            if todo:
                ids=[j for j,ar in enumerate(arms) if ar[-1]!='.']
                if len(ids)==1:
                    g,t,ar,cut,_=reindex(G,tr,arms,ids[0]);assert not solve(g,t,ar,cut,todo)
                else:
                    assert len(ids)==2
                    h=check(arms,todo);assert not h,(mid,level,row,todo,h)
                count+=1
                if count%50==0:print(mid,level,'checked',count,flush=True)
            if retained:nxt.extend(subdivisions(join(retained,arms),depth))
        assert Counter(nxt)==Counter(r['next']);out.append([len(wave),count,len(nxt)]);wave=r['next'];print(mid,level,out[-1],flush=True)
    assert not wave;(d/'independent.json').write_text(json.dumps(out))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
