"""Bound the attainable donor images on a single interval, with one shared whole-word action."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import permutations,combinations,product
from pathlib import Path
import json,sys
from round23_ak3_switch_bridges import configurations
from round23_ak3_prefix_atlas import prefix
from round23_ak3_macro import signatures,possible_prefix,DSU
from round23_ak3_borders import action,border_menus
from round22_ak3_orbits import Core
from round22_ak3_coset_moves import oriented_point
from round22_ak3_shared import necklace,inverse
def make(groups,pair):
    base=[];bins=defaultdict(Counter);cut=Core(groups[0]).n
    for terms in groups:
        H=Core(terms);n=len(base)
        base.extend([{c:{v+n} for (a,c),(v,_) in H.walk.items() if a==j} for j in range(H.n)])
        for t in terms:
            for i,p in enumerate(pair):
                for s in (1,-1):
                    if necklace(t)==necklace(p if s==1 else inverse(p)):bins[i,s][oriented_point(H,t,p,s)+n]+=1
    return base,bins,cut
def prepare(base,bins,cut,signs,pair):
    source=tuple(sorted(set(bins[0,1])|set(bins[0,-1])));targets=sorted(set(bins[1,1])|set(bins[1,-1]))
    assert all(v<cut for v in source)
    circle=all(len(ds)==2 for ds in base[cut:]);sat=[t for t in targets if t>=cut]
    if circle:assert len(sat)==1
    capacity=tuple(bins[1,s][v] for v in targets for s in (1,-1))
    ways=[]
    for Y in permutations(targets,len(source)):
        ls={}
        for s in (1,-1):
            use=[0]*len(capacity)
            for x,y in zip(source,Y):
                for t in (-1,1):use[2*targets.index(y)+(s*t<0)]+=bins[0,t][x]
            if all(a<=b for a,b in zip(use,capacity)):ls['+' if s==1 else '-']=tuple((i,q) for i,q in enumerate(use) if q)
        if ls:ways.append((Y,ls))
    def reach(i,w):
        for c in w:i=next(iter(base[i][c]))
        return i
    def consumes(rows,signs):
        @lru_cache(None)
        def good(s,cap):
            if not s:return True
            for use in rows[s[0]]:
                if all(cap[i]>=k for i,k in use):
                    z=list(cap)
                    for i,k in use:z[i]-=k
                    if good(s[1:],tuple(z)):return True
            return False
        return [s for s in signs if good(s,capacity)]
    N=len(base);index=lambda u,v:u*N+v
    basic=DSU(N*N)
    for u,v in permutations(range(N),2):
        for c in base[u].keys()&base[v].keys():basic.join(index(u,v),index(next(iter(base[u][c])),next(iter(base[v][c]))))
    roots=[basic.id(k) for k in range(N*N)];num={v:i for i,v in enumerate(sorted(set(roots)))};I=lambda u,v:num[roots[index(u,v)]]
    @lru_cache(None)
    def acts(n):return action(base,n)
    def test(a,b,p,q,active):
        # Every possible whole bridge has one partial action in the disjoint cores.
        trans=signatures(base,p,q);L=possible_prefix(base,a,p,range(cut));R=possible_prefix(base,b,q,range(cut,N))
        req={}
        if circle:
            phase=next(pair[1][:j] for j in range(len(pair[1])) if reach(sat[0],pair[1][:j])==b)
            req={Y:frozenset(reach(v,phase) for v in Y if v<cut) for Y,_ in ways if any(v>=cut for v in Y)}
            used=sum(bins[0,sg].total() for sg in (-1,1))*min(map(len,active))
            available=sum(n for sg in (-1,1) for v,n in bins[1,sg].items() if v<cut)
            if used>available:
                trans={f for f in trans if any(s.issubset({y for x,y in f}) for s in req.values())}
        else:req={}
        if not trans:return []
        def allowed(F,over,active):
            image={v for u,v in F};d=DSU(len(num))
            for u,v in F:
                if a!=u and b!=v:d.join(I(a,u),I(b,v));d.join(I(u,a),I(v,b))
            for u,v in over:d.join(I(a,u),I(v,b));d.join(I(u,a),I(b,v))
            pairs=[(j,k,d.id(I(source[j],source[k]))) for j,k in combinations(range(len(source)),2)]
            allowed=defaultdict(list)
            for Y,ss in ways:
                if Y in req and not req[Y].issubset(image):continue
                if all(d.id(I(Y[j],Y[k]))==v for j,k,v in pairs):
                    for s,use in ss.items():allowed[s].append(use)
            return consumes(allowed,active)
        broad=list(product(L,R));feasible={F:mask for F in trans if (mask:=allowed(F,broad,active))}
        if not feasible:return []
        over=border_menus(acts(min(map(len,feasible))),set(feasible),a,b,L,R)
        yes=set()
        for F,mask in feasible.items():
            yes.update(allowed(F,over[F],set(mask)-yes))
            if set(active)<=yes:break
        return sorted(yes)
    return test
def run(w,i,D):
    d=w/'switch-atlas'/str(i);out={}
    for tag,groups,m in configurations(w,i):
        f=d/f'ports-{D}'/(tag+'.json')
        if not f.exists():continue
        r=json.loads(f.read_bytes());pair=m['actual'].split()[:2];g,marks,cut=make(groups,pair);test=prepare(g,marks,cut,r['signs'],pair)
        live=[]
        for a,b,p,q,v in r['open']:
            signs=[s for j,s in enumerate(r['signs']) if int(v)>>j&1];yes=test(int(a),int(b),p,q,signs)
            if yes:live.append([a,b,p,q,yes])
        out[tag]=dict(sectors=len(r['open']),surviving=live);print(i,tag,len(r['open']),len(live),flush=True)
        tmp=d/'macro.tmp';tmp.write_text(json.dumps(out));tmp.replace(d/'macro.json')
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
