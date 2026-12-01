"""Form the AAABAA three-component first-block tuples by capacities and independent signed injections."""
from pathlib import Path
from itertools import product,permutations
from collections import Counter,defaultdict
import json,sys
from round22_ak3_orbits import Core
from round22_ak3_coset_moves import oriented_point
from round22_ak3_shared import inverse,necklace
from round23_ak3_switch_check import models
def setup(w):
    d=w/'switch-atlas/4';m=json.loads((d/'menu.json').read_bytes());s=json.loads((d/'summary.json').read_bytes())
    def terms(k):return json.loads((d/'nodes'/(s[k]['node']+'.json')).read_bytes())['states'][0]
    return m,[terms('r-3-7'),terms('b-0-1'),terms('b-0-1')]
def enc(seq):
    out=[len(seq)]
    for alternatives in seq:
        out.append(len(alternatives))
        for rule in alternatives:
            out.append(len(rule))
            for move in rule:out.extend([len(move),*(v for e in move for v in e)])
    return out
def build(w):
    d=w/'switch-atlas/6';d.mkdir(exist_ok=True);m,gs=setup(w);P=m['actual'].split()[:2];parts,marks,ix,hdr=models(gs,P)
    raw=['AAABA',3];native=[];off=0
    for ws in gs:
        G=Core(ws);raw.extend([G.n,len(G.positive),*(v for e in G.positive for v in e)])
        for t in ws:
            for i,u in enumerate(P):
                for sg in (-1,1):
                    if necklace(t)==necklace(u if sg==1 else inverse(u)):native.append((i,off+oriented_point(G,t,u,sg),sg))
        off+=G.n
    second=[(i,ix[v],1-2*k) for i,v,k in marks];assert sorted(second)==sorted(native)
    U=sorted((v,s) for i,v,s in native if i==0);assert len({v for v,s in U})==len(U)==3
    capacity=Counter((v,s) for i,v,s in native if i==1);seq=[];stats={}
    for pattern in sorted({''.join(sorted(s[:3])) for *_,ss in m['labels'] for s in ss}):
        signs=[1 if k=='+' else -1 for k in pattern]
        def moves(s):
            opts=[[v for v,t in capacity if s*k==t] for _,k in U]
            for dest in product(*opts):
                if len(set(dest))==3:yield tuple((u,v) for (u,_),v in zip(U,dest)),Counter((v,s*k) for (_,k),v in zip(U,dest))
        found=set()
        def place(chosen,budget):
            if len(chosen)==3:found.add(tuple(sorted(chosen)));return
            for op,need in moves(signs[len(chosen)]):
                if all(budget[t]>=n for t,n in need.items()):place(chosen+[op],budget-need)
        place([],capacity)
        slots=defaultdict(list);vs=defaultdict(list)
        for i,s in enumerate(signs):
            for j,(_,t) in enumerate(U):slots[t*s].append((i,j))
        for i,v,s in second:
            if i==1:vs[s].append(v)
        alt=set();sets={s:set(permutations(vs[s],len(slots[s]))) for s in (-1,1)}
        for x,y in product(sets[-1],sets[1]):
            ops=[[None]*3 for i in signs]
            for s,arr in ((-1,x),(1,y)):
                for (i,j),v in zip(slots[s],arr):ops[i][j]=(U[j][0],v)
            if all(len({b for a,b in row})==3 for row in ops):alt.add(tuple(sorted(tuple(r) for r in ops)))
        assert alt==found;seq.append(sorted(alt));stats[pattern]=len(alt)
    paths=[None]*off
    for i,g in enumerate(sum(parts,[])):paths[ix[i]]={c:ix[v] for c,v in g.items()}
    (d/'base.in').write_text(' '.join(map(str,raw+enc(seq)))+'\n')
    (d/'base.audit').write_text(' '.join(map(str,[off,*(g.get(c,-1) for g in paths for c in 'xXyY'),*enc(seq)]))+'\n')
    (d/'signs.json').write_text(json.dumps(stats));print(stats,flush=True)
if __name__=='__main__':build(Path(sys.argv[1]))
