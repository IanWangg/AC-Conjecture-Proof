"""Check simultaneous conjugator lifts on the strict five-product controls."""
from pathlib import Path
from types import SimpleNamespace
import argparse,json
from round22_ak3_corridor_check import folded,feasible,constraints,moves
from round22_ak3_coset_moves import oriented_point,possibilities
from round22_ak3_orbits import Core
from round22_ak3_shared import inverse,conjugate,conjugator,reduce
def controls():
    result={}
    for path in sorted(Path('certificates').glob('round22_ak3_*controls.json')):
        data={}
        for m,item in json.loads(path.read_bytes()).items():
            pair=item['certificate']['start'];ops=item['operations'];seq=[s for _,s,g in ops];rows=[[u] for u in pair]
            for i,s,g in ops:
                extra=rows[1-i] if s>0 else [inverse(a) for a in rows[1-i][::-1]]
                rows[i]=rows[i]+[conjugate(a,g) for a in extra]
            factors=rows[i]+[inverse(reduce(''.join(rows[i])))];h=Core(factors);graph=folded(factors);labels='';values=[];marks={}
            L=moves(m,0,seq);walk=dict(h.walk);vertices=h.n
            for (k,sg,_),t in zip(L,factors):
                labels+='xy'[k] if sg>0 else 'XY'[k]
                word=pair[k];at=0;sw=t if sg>0 else inverse(t)
                # A based source can have a conjugating stem outside the core.
                # Complete only the needed paths in its attached Schreier trees.
                for c in conjugator(word,sw):
                    if c not in graph[at]:
                        n=len(graph);graph.append({c.swapcase():at});graph[at][c]=n
                    at=graph[at][c]
                marks.setdefault((k,sg),[]).append(at)
                b=0
                for c in conjugator(word,sw):
                    if (b,c) not in walk:
                        walk[b,c]=(vertices,0);walk[vertices,c.swapcase()]=(b,0);vertices+=1
                    b=walk[b,c][0]
                values.append(b)
            assert possibilities(labels,values,m,0,seq,SimpleNamespace(walk=walk))['compatible']
            assert feasible((graph,set()),[constraints(L,marks)])==[True]
            data[m]=dict(vertices=h.n,matched_donor_maps=True)
        result[path.stem]=data
    return result
if __name__=='__main__':
    p=Path('results/round22_ak3_move_controls.json');s=controls()
    if p.exists():
        old=json.loads(p.read_bytes());assert all(s[k]==v for k,v in old.items())
    p.write_text(json.dumps(s,separators=(',',':'))+'\n')
    print(sum(map(len,s.values())),'controls')
