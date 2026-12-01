"""Prepare both signed-assignment encodings for the three disjoint cores of AAABBB."""
from collections import Counter,defaultdict
from pathlib import Path
import json,subprocess,sys
from round22_ak3_orbits import Core
from round22_ak3_shared import inverse,necklace
from round22_ak3_coset_moves import oriented_point
from round22_ak3_corridor_check import moves,constraints
from round22_ak3_corridors import rules
from round23_ak3_switch_check import models
from round23_ak3_prefix_atlas import prefix
from round22_ak3_menu import signed_expansion
def setup(w):
    path=w/'switch-atlas/0';menu=json.loads((path/'menu.json').read_bytes());s=json.loads((path/'summary.json').read_bytes())
    def states(k):return json.loads((path/'nodes'/(s[k]['node']+'.json')).read_bytes())['states']
    A=states('r-3-6')[0];B=states('b-0-1')[0];return menu,[A,B,B]
def prepare(w):
    d=w/'switch-atlas/3';d.mkdir(exist_ok=True);m,gs=setup(w);pair=m['actual'].split()[:2]
    signs=sorted({''.join(sorted(prefix(mode,s))) for mode,row,id,f,ss in m['labels'] for s in ss});pat=[]
    for s in signs:
        pat.append(next(ss for mode,row,id,f,ssg in m['labels'] for ss in ssg if ''.join(sorted(prefix(mode,ss)))==s))
    (AA,BB,CC),marks,ix,hdr=models(gs,pair);base=AA+BB+CC;ind=defaultdict(list)
    for t,v,sg in marks:ind[t,1-2*sg].append(ix[v])
    # Relabel the independently folded machine to the production numbering only for comparing saved sectors.
    paths=[None]*len(ix)
    for j,ds in enumerate(base):paths[ix[j]]={c:ix[t] for c,t in ds.items()}
    raw=['AAABB',3];points=[];ofs=0
    for terms in gs:
        h=Core(terms);raw.extend([h.n,len(h.positive),*(v for e in h.positive for v in e)])
        for t in terms:
            for i,p in enumerate(pair):
                for sg in (1,-1):
                    if necklace(t)==necklace(p if sg==1 else inverse(p)):
                        v=oriented_point(h,t,p,sg);points.append(('xy'[i] if sg==1 else 'XY'[i],v+ofs))
        ofs+=h.n
    def encode(seq):
        out=[len(seq)]
        for ls in seq:
            out.append(len(ls))
            for r in ls:
                out.append(len(r))
                for h in r:out.extend([len(h),*(v for e in h for v in e)])
        return out
    pro=[];au=[];counts=[]
    for s in pat:
        sg=[1 if v=='+' else -1 for v in s];exp=signed_expansion('AAABB',0,sg);lab=''.join(c for c,v in points)
        flip=Counter(exp)!=Counter(lab)
        assert Counter(exp)==Counter(lab.swapcase() if flip else lab)
        native=rules(lab.swapcase() if flip else lab,[v for c,v in points],'AAABB',0,sg)
        other=constraints(moves('AAABB',0,sg),{(t,-j if flip else j):vs for (t,j),vs in ind.items()})
        compress=lambda ls:sorted({tuple(sorted(set(tuple(sorted(op)) for op in r))) for r in ls})
        N=compress(native);C=compress(other);assert N==C
        pro.append(N);au.append(C);counts.append(len(N))
    (d/'base.in').write_text(' '.join(map(str,raw+encode(pro)))+'\n')
    v=[len(paths),*(p.get(c,-1) for p in paths for c in 'xXyY')]
    (d/'base.audit').write_text(' '.join(map(str,v+encode(au)))+'\n')
    (d/'signs.json').write_text(json.dumps(dict(signs=signs,representatives=pat,rules=counts)));print(signs,pat,counts)
if __name__=='__main__':prepare(Path(sys.argv[1]))
