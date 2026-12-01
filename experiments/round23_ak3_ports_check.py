"""Enumerate viable port subsets from the exit constraints, then complete those subsets."""
from collections import defaultdict
from itertools import combinations,product,permutations
from functools import lru_cache
from pathlib import Path
import json,sys
from round22_ak3_component_rules import graphs,signed
from round22_ak3_component_audit import prep
from round22_ak3_corridor_check import moves,constraints

def compare(w,charts,name):
    m,e,families=graphs(charts,name);groups=[families[k][0] for k in ('minusAB','A','B')]
    pair=['xxyXYY','xxYxYxYXyxY'];base=[];marks=defaultdict(list);pieces=[];free=[]
    for h,points,terms in groups:
        g,loc,paths=prep(terms,pair,0);off=len(base);iso={}
        for v,word in paths.items():
            t=0
            for c in word:t=h.walk[t,c][0]
            iso[v]=t
        assert len(set(iso.values()))==len(g)==h.n
        rows=[{} for _ in g]
        for v,ds in enumerate(g):
            rows[iso[v]]={c:off+iso[t] for c,t in ds.items()}
            assert set(ds)=={c for (k,c) in h.walk if k==iso[v]}
        base.extend(rows)
        pieces.append(range(off,len(base)))
        free.append(frozenset((v,c) for v in pieces[-1] for c in 'xXyY' if c not in base[v]))
        for k,vs in loc.items():marks[k].extend(off+iso[t] for t in vs)
    raw=[sorted(constraints(moves(m,e['first_receiver'],sg),marks)) for sg in signed(m,e)]
    words=[len(base)]
    for adj in base:words.extend(adj.get(c,-1) for c in 'xXyY')
    words.append(len(raw))
    for trials in raw:
        words.append(len(trials))
        for trial in trials:
            words.append(len(trial))
            for move in trial:
                words.extend([len(move),*(v for ab in move for v in ab)])
    (w/(name+'.audit')).write_text(' '.join(map(str,words))+'\n')
    return verify(w,name,base,free,raw)

def verify(w,name,base,free,raw):
    regions={};exits=[]
    def region(start):
        if start in regions:return regions[start]
        ix=len(exits);seen={start};todo=[start];out=set()
        for pos in todo:
            for c in 'xXyY':
                need=frozenset((v,c) for v in pos if c not in base[v])
                if need:out.add(need)
                else:
                    t=tuple(base[v][c] for v in pos)
                    if t not in seen:seen.add(t);todo.append(t)
        for t in seen:regions[t]=ix
        exits.append(sorted(out,key=len));return ix
    needs=[]
    for permutations_for_sign in raw:
        alts=set()
        for r in permutations_for_sign:
            required=set()
            for edges in r:
                a,b=zip(*edges);x,y=region(a),region(b)
                if x!=y:required.update([x,y])
            alts.add(frozenset(required))
        needs.append(alts)
    stats={}
    for mid in (-1,0,1,2):
        slots=list(range(3)) if mid<0 else [(mid+1)%3,mid,(mid+2)%3,mid]
        counts=[slots.count(i) for i in range(3)]
        @lru_cache(None)
        def extend(selected):
            parts=[list(combinations(f-s,c-len(s))) for f,c in zip(free,counts) for s in [f&selected]]
            out=[]
            for x in product(*parts):
                left=[iter(sorted((f&selected)|set(y))) for f,y in zip(free,x)]
                order=tuple(next(left[k]) for k in slots);out.append(order)
                if mid>=0:out.append((order[0],order[3],order[2],order[1]))
            return out
        @lru_cache(None)
        def valid(rem):
            return all(len(f&rem)<=c for f,c in zip(free,counts))
        ideals={}
        for j,alts in enumerate(needs):
            for req in alts:
                candidates={frozenset()}
                for i in sorted(req,key=lambda i:len(exits[i])):
                    candidates={u for s in candidates for x in exits[i] for u in [s|x] if valid(u)}
                    if not candidates:break
                for s in candidates:ideals[s]=ideals.get(s,0)|(1<<j)
        found={}
        for s,f in ideals.items():
            for t in extend(s):found[t]=found.get(t,0)|f
        actual={}
        for row in (w/f'{name}.ports.{mid}').read_text().splitlines():
            a,b=row.split('|');s=a.split()
            key=tuple((int(v),c) for v,c in zip(s[::2],s[1::2]))
            assert key not in actual
            actual[key]=sum(1<<int(j) for j in b.split())
        assert found==actual,(name,mid,len(found),len(actual))
        stats[mid]=[len(found),[sum(bool(f&(1<<j)) for f in found.values()) for j in range(len(needs))]]
        print(name,mid,stats[mid],flush=True)
    return stats
if __name__=='__main__':
    w,charts=map(Path,sys.argv[1:])
    stats={n:compare(w,charts,n) for n in ('ABAB-07-02','ABAB-07-05')}
    (w/'ports-checked.json').write_text(json.dumps(stats))
