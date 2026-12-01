"""Two explicit checks of the long middle of a bridge between two touching-core charts."""
from pathlib import Path
from collections import defaultdict
from itertools import combinations,product,permutations
from functools import lru_cache
import argparse,json,subprocess,gzip
from round22_ak3_component_audit import independent,prep
from round22_ak3_collar_input import native_input
from round22_ak3_component_rules import signed
from round22_ak3_three_contacts import families
from round22_ak3_component_contacts import encode as contact_input
from round22_ak3_frontiers import encode
from round22_ak3_corridor_check import moves
from round22_ak3_orbits import ranges,add,contains
from round22_ak3_bundle import gzip_json,files
from round22_ak3_disks_collect import dump
ARCHIVE=Path('certificates/round22_ak3_bridge_collars.json.gz')
SPECIAL=['ABAB-07-02_touch01_10_0','ABAB-07-02_touch01_32_0','ABAB-07-02_touch01_33_0','ABAB-07-05_touch01_0_4','ABAB-07-05_touch01_15_0']

def preparation(groups,pair,m,e):
    base=[];marks=defaultdict(list);edges=0
    for h,pts,terms in groups:
        off=len(base);g,marked,_=prep(terms,pair,off);wt={}
        for v,row in enumerate(g,off):
            for c,b in row.items():
                if c.islower():wt[v,c]=wt[b,c.swapcase()]=1<<edges;edges+=1
        for key,sites in marked.items():
            for v in sites:
                pos=v;t=0
                for c in pair[key[0]]:t^=wt[pos,c];pos=g[pos-off][c]
                assert v==pos;marks[key].append((v,t))
        base.extend({c:[(b,wt[v,c])] for c,b in row.items()} for v,row in enumerate(g,off))
    allrules=[]
    for sg in signed(m,e):
        rr=set();leaves=moves(m,e['first_receiver'],sg);paths={p:i for i,(_,_,p) in enumerate(leaves)}
        links=defaultdict(list)
        for p,i in paths.items():
            if p:links[p[-1]].append((paths[p[:-1]],i))
        word,events=ranges(m,e['first_receiver'],sg);parts=defaultdict(list)
        for stop,event in events.items():
            for step,start,_ in event:
                anchor=min(range(start,stop),key=lambda i:len(leaves[i][2]));parts[step].append((anchor,start,stop))
        keys=sorted(marks)
        for pick in product(*(set(permutations(marks[k])) for k in keys)):
            pool={k:iter(vals) for k,vals in zip(keys,pick)};z=[next(pool[i,d]) for i,d,p in leaves]
            loc=[v for v,t in z];acc=[0]
            for v,t in z:acc.append(acc[-1]^t)
            cond=[];valid=True
            for moveset in links.values():
                es=sorted({(loc[a],loc[b]) for a,b in moveset})
                if len(dict(es))!=len(es) or len({b for a,b in es})!=len(es):valid=False;break
                cond.extend(('move',q) for q in combinations(es,2))
            if not valid:continue
            for intervals in parts.values():
                if len(intervals)<2:continue
                entries=sorted({(loc[i],acc[a]^acc[b]) for i,a,b in intervals})
                if len(dict(entries))!=len(entries):valid=False;break
                for k in (1,2):cond.extend(('loop',q) for q in combinations(entries,k))
            if valid:rr.add(tuple(sorted(set(cond))))
        allrules.append(rr)
    return base,edges,allrules

def check_chart(base,E,rules,sector):
    g=[{c:list(v) for c,v in m.items()} for m in base]+[{}];hub=len(base)
    def edge(a,c,b,t):
        g[a].setdefault(c,[]).append((b,t));g[b].setdefault(c.swapcase(),[]).append((a,t))
    a,b,p,q=sector
    for v,w in [(a,p),(b,q)]:
        for i,c in enumerate(w):
            u=hub if i+1==len(w) else len(g)
            if u==len(g):g.append({})
            edge(v,c,u,0);v=u
    edge(hub,'x',hub,1<<E);edge(hub,'y',hub,2<<E);width=E+2;regions={};spaces=[]
    def space(seed):
        if seed in regions:return regions[seed]
        index=len(spaces);weights={seed:0};todo=[seed];basis={}
        for pos in todo:
            for c in 'xyXY':
                if not all(c in g[v] for v in pos):continue
                for opts in product(*(g[v][c] for v in pos)):
                    dest=tuple(u for u,z in opts);z=weights[pos]
                    for j,(_,a) in enumerate(opts):z^=a<<(j*width)
                    if dest in weights:add(basis,z^weights[dest])
                    else:weights[dest]=z;todo.append(dest)
        for t in todo:regions[t]=index
        spaces.append(basis);return index
    @lru_cache(None)
    def works(kind,q):
        a,b=zip(*q);i=space(a)
        if kind=='move':return i==space(b)
        return contains(spaces[i],sum(t<<(j*width) for j,t in enumerate(b)))
    return [any(all(works(k,v) for k,v in row) for row in alts) for alts in rules]

def run(w,tag,m,e,pair,groups,depth):
    args=encode(tag,m,e,groups)+'\n'
    raw=subprocess.check_output([w/'twocomp',str(depth),'all'],input=args,text=True).splitlines()
    cols=raw[-1].split();assert cols[3]=='0'
    native=[z.split()[2:] for z in raw[:-1]];assert len(native)==int(cols[2])
    unknown=[];rows,contacts=independent(m,e,pair,[s[2] for s in groups],depth,open_sectors=unknown)
    assert len(unknown)==len(native)
    assert rows=={int(z.split(',')[0]):list(map(int,z.split(',')[1:])) for z in cols[4:]}
    cr=subprocess.check_output([w/'compcontacts'],input=contact_input(tag,m,e,groups,pair)+'\n',text=True).splitlines()
    assert len(cr)==1 and contacts==list(map(int,cr[0].split()[2:])) and not any(contacts[1:])
    nr=subprocess.check_output([w/'collarhom','2'],input=native_input(tag,m,e,pair,groups,native)+'\n',text=True).split()
    assert nr[0]==tag and int(nr[1])==len(unknown)
    base,E,rules=preparation(groups,pair,m,e);passed=[0]*len(rules)
    for sector in unknown:
        yes=check_chart(base,E,rules,sector)
        for j,z in enumerate(yes):passed[j]+=z
    assert list(map(int,nr[2:]))==passed
    return dict(depth=depth,profile=rows,vertices=contacts,long_sectors=len(unknown),surviving=passed)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('--depth',type=int,default=5);ap.add_argument('--pack',action='store_true');ap.add_argument('--recheck',action='store_true')
    a=ap.parse_args();d=a.work/'collar-audit';d.mkdir(exist_ok=True)
    if a.pack:gzip_json(ARCHIVE,files(d))
    else:
        for name in ['ABAB-07-02','ABAB-07-05']:
            for tag,m,e,pair,groups in families(a.work,name):
                if tag not in SPECIAL:continue
                p=d/(tag+'.json')
                if p.exists() and not a.recheck:continue
                result=run(a.work,tag,m,e,pair,groups,a.depth)
                if p.exists():assert json.loads(json.dumps(result))==json.loads(p.read_bytes())
                dump(p,result);print(tag,result['surviving'],flush=True)
