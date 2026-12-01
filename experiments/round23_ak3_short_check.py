"""Independent language-products for compulsory reads along pendant circles."""
from collections import defaultdict
from itertools import product
from functools import lru_cache
from pathlib import Path
import json,subprocess,sys
from round23_ak3_companions import fixed,data
from round23_ak3_tree_bound import parse
from round23_ak3_traffic import chart,on_chart

def leaf_choices(base,piece,port):
    yield None # no simultaneous overlap on this arm
    circle=all(len(base[v])==2 for v in piece)
    for u in piece:
        if u==port:continue
        if circle:
            for out in base[u]:
                g=[{} for _ in base];v=u;c=out
                while True:
                    t=next(iter(base[v][c]));g[v][c]={t}
                    if t==u:break
                    v=t;c=next(x for x in base[t] if x!=c.swapcase())
                g[port].setdefault(out,set()).update(g[u][out]);yield g,{u},set(piece)
        else:
            g=[{c:set(vs) for c,vs in base[v].items()} if v in piece else {} for v in range(len(base))]
            for c,ts in g[u].items():g[port].setdefault(c,set()).update(ts)
            yield g,{u},set(piece)
def reverse(language):
    g,starts,ends=language;back=[{} for ds in g]
    for v,ds in enumerate(g):
        for c,ts in ds.items():
            for t in ts:back[t].setdefault(c.swapcase(),set()).add(v)
    return back,ends,starts
def build(base,arms,filters,include):
    graph=[{c:[(t,0) for t in ds] for c,ds in row.items()} for row in base]
    known=list(range(len(base)));owner=[0]*len(base)
    if max(max(a,b) for a,b,l,r in arms)==len(base):graph.append({});known.append(len(base));owner.append(0)
    for j in include:
        a,b,l,r=arms[j];flt=filters[j];shell,physical,who=chart(base+[{}] if len(base) in (a,b) else base,[(a,b,l,r)])
        if not flt:flt=([{c:{0} for c in 'xXyY'}],{0},{0})
        for d,at,end,lang in [(1,a,b,flt),(-1,b,a,reverse(flt))]:
            machine,roots,finals=lang;starts={(at,v) for v in roots};queue=list(starts);seen=set(queue)
            edges=defaultdict(set);pre=defaultdict(set);dest=set()
            for s in queue:
                v,t=s
                if v==end:
                    if t in finals:dest.add(s)
                    continue
                for c,arcs in shell[v].items():
                    if c not in machine[t]:continue
                    for (h,k),u in product(arcs,machine[t][c]):
                        if k!=d:continue
                        z=h,u;edges[s].add((c,z));pre[z].add(s)
                        if z not in seen:queue.append(z);seen.add(z)
            if not dest:return None
            keep=set(dest);todo=list(dest)
            for z in todo:
                for s in pre[z]:
                    if s not in keep:keep.add(s);todo.append(s)
            ix={}
            for x in todo:
                h,t=x
                if h==at or h==end:ix[x]=h
                else:
                    ix[x]=len(graph);graph.append({});owner.append(d*(j+1))
                    known.append(None if physical[h] is None else (j,physical[h]))
            for s in todo:
                for c,z in edges[s]:
                    if z in keep:
                        arcs=graph[ix[s]].setdefault(c,[]);edge=(ix[z],d*(j+1))
                        if edge not in arcs:arcs.append(edge)
    return graph,known,owner
def mandatory(remote,starts,n,forbid,stop,limit):
    G,loc,owner=remote;S=tuple(starts);queue=[S];ids={S:0};machine=[]
    for pos in queue:
        row={};machine.append(row)
        if -1 in pos:continue
        for c in G[pos[0]]:
            for step in product(*(G[v].get(c,()) for v in pos)):
                dest,keys=zip(*step);used=set(keys)
                if any(-k in used for k in used if k) or any(keys.count(k)>1 for k in used if abs(k) in forbid):continue
                real=[loc[v] for v in dest if loc[v] is not None]
                if len(real)!=len(set(real)):continue
                ds=tuple(-1 if stop and k and v<n else v for v,k in step)
                if ds not in ids:
                    if len(ids)>=limit:return None
                    ids[ds]=len(queue);queue.append(ds)
                row.setdefault(c,set()).add(ids[ds])
    return machine,{0},set(range(len(machine)))
def test(base,tr,pieces,arms,flags,limit,kind):
    degree={i:sum(v in p for a,b,l,r in arms for v in (a,b)) for i,p in enumerate(pieces)}
    ends=[]
    for a,b,l,r in arms:
        d,v,p=next((d,v,p) for d,v in enumerate((a,b)) for i,p in enumerate(pieces) if v in p and degree[i]==1)
        ends.append((d,v,p))
    active=flags;union=0
    for small in range(2):
        big=1-small;d,port,piece=ends[small];db,large,lp=ends[big]
        if not all(len(base[x])==2 for x in piece):
            if kind=='short':union|=flags
            continue
        groups=defaultdict(lambda:[[] for _ in tr])
        for k,alts in enumerate(tr):
            if not active>>k&1:continue
            for rule in alts:
                # Compare each operation separately. All coordinates in the selected tuple read one word.
                # Use companions of a single directed move. Their common continuation
                # completes every ongoing crossing in the actual graph.
                from round23_ak3_star_check import companions
                starts=companions(base,piece,port,rule)
                groups[starts][k].append(rule)
        live=0
        for other in leaf_choices(base,lp,large):
            fl=[None,None];fl[big]=reverse(other) if other and db else other
            bn={big+1} if other is None else set()
            remote=build(base,arms,fl,[big])
            if remote is None:continue
            for s,alts in groups.items():
                fs=active&~live
                if not fs:break
                short=mandatory(remote,s,len(base),bn,kind=='short',limit) if s else None
                fl[small]=reverse(short) if short and d else short
                choices=[(fl[small],set())] if short else [(reverse(x) if x and d else x,{small+1} if x is None else set()) for x in leaf_choices(base,piece,port)]
                for opt,sn in choices:
                    fl[small]=opt;g=build(base,arms,fl,[big,small])
                    if g:live|=on_chart(g,alts,fs,3,bn|sn)
                    fs=active&~live
                    if not fs:break
            if live==active:break
        if kind=='short':union|=live
        else:active&=live
    return union if kind=='short' else active
def main(w,ch,name,mid):
    base,tr,pieces=data(ch,name);matches=[]
    for f in sorted((w/'layers'/f'{name}.{mid}').glob('*.done')):
        for line in f.read_text().splitlines():
            mask,arms=parse(line)
            if any(r=='.' for a,b,l,r in arms):continue
            val=test(base,tr,pieces,arms,mask,800,'short')
            matches.append((line,val));print(val,line,flush=True)
    dest=w/f'short-audit-{name}-{mid}.json';dest.write_text(json.dumps(matches))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]))
