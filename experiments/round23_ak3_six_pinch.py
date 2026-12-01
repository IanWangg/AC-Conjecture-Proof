"""Glue the one surviving annulus of the six ABBBBB roots to its complementary marked sphere."""
from collections import Counter,defaultdict
from itertools import product
from pathlib import Path
import json,subprocess,sys
from round22_ak3_shared import inverse,necklace,conjugate,reduce
from round22_ak3_component_contacts import pwords
from round22_ak3_orbits import Core
from round22_ak3_coset_moves import oriented_point
from round23_ak3_first_atlas import check_state
from round22_ak3_corridor_check import folded,moves,constraints
from round22_ak3_shared import conjugator

def run(w):
    base=w/'six-atlas/1';sub=w/'six-atlas/1.3.6'
    root=json.loads((base/'root.json').read_bytes());comp=json.loads((sub/'root.json').read_bytes())
    assert not any(v['area'][0] for _,v in comp['deletions']) and json.loads((sub/'verified.json').read_bytes())['states']==1
    st=json.loads((sub/'nodes'/(comp['node']+'.json')).read_bytes())['states'][0]
    a,b,p,n,m=root['query'].split();s=root['signs'][0];assert all(z[0]==s[0] and z[1:].count('+')==s[1:].count('+') for z in root['signs'])
    H=Core(st);A=Core([a]);ws=comp['words'];contact=[];tests=[]
    for j,v in enumerate(pwords(H)):
        for k,t in enumerate(pwords(A)):
            g=reduce(v+inverse(t));extra=[conjugate(z,g) for z in (a,inverse(a))]
            state=[*st,*extra];labels=[*ws,necklace(a),necklace(inverse(a))]
            hit=check_state(state,labels,[a,b],0,[s])
            if hit:contact.append([j,k,hit[s]])
            tests.append(' '.join([a,b,'0',s,str(len(state)),*state]))
    ans=list(map(int,subprocess.check_output([w/'first-atlas-check'],input='\n'.join(tests)+'\n',text=True).split()))
    assert len(ans)==len(tests) and [i for i,h in enumerate(ans) if h]==[j*A.n+k for j,k,g in contact]
    # The two annulus source marks coincide. Their positive and negative donor images must coincide.
    def masks(terms,labels,H):
        out=defaultdict(Counter)
        for t,u in zip(terms,labels):
            for k,word in enumerate([a,b]):
                for d in (-1,1):
                    if u==necklace(word if d==1 else inverse(word)):
                        out[k,d][oriented_point(H,t,word,d)]+=1
        return out
    marks=masks(st,ws,H);shared=list((marks[1,1]&marks[1,-1]).elements())
    # Independently fold, locate every source along a conjugator, then assign all six moves.
    core=folded(st);marked=defaultdict(list)
    for u,t in zip(ws,st):
        for i,z in enumerate((a,b)):
            for d in (-1,1):
                if u!=necklace(z if d==1 else inverse(z)):continue
                v=0
                for c in conjugator(z,t if d==1 else inverse(t)):v=core[v][c]
                marked[i,d].append(v)
    for d in (-1,1):marked[0,d].append(len(core))
    independent=[]
    for sg in root['signs']:
        leaves=moves('ABBBB',0,[1 if c=='+' else -1 for c in sg])
        if Counter((i,d) for i,d,_ in leaves)!=Counter({k:len(v) for k,v in marked.items()}):leaves=[(i,-d,p) for i,d,p in leaves]
        assert Counter((i,d) for i,d,_ in leaves)==Counter({k:len(v) for k,v in marked.items()})
        rs=constraints(leaves,marked);independent.append(len(rs))
    rec=dict(contact_placements=len(tests),contact_hits=contact,common_opposite_donors=shared,disjoint_assignments=independent)
    (base/'contact.json').write_text(json.dumps(rec));print(rec)
if __name__=='__main__':run(Path(sys.argv[1]))
