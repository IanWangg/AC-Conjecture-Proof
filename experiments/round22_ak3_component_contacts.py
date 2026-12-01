"""Create vertex-contact charts for arbitrary nonpinching components."""
from itertools import product
import argparse,json
from pathlib import Path
from round22_ak3_component_rules import graphs,signed
from round22_ak3_shared import inverse,necklace
def pwords(h):
    paths=['']*h.n;seen={0};todo=[0]
    for v in todo:
        for c in 'xXyY':
            q=h.walk.get((v,c))
            if q is not None and q[0] not in seen:
                dest=q[0];paths[dest]=paths[v]+c;todo.append(dest);seen.add(dest)
    return paths
def encode(name,m,e,group,pair):
    labels={necklace(u if c.islower() else inverse(u)):c for c,u in zip('xXyY',[pair[0],pair[0],pair[1],pair[1]])}
    sg=[''.join('+' if v>0 else '-' for v in s) for s in signed(m,e)];row=[name,m,e['first_receiver'],len(sg),*sg]
    for h,points,terms in group:
        paths=pwords(h);row.extend([len(paths),*(p or '.' for p in paths),len(terms),''.join(labels.get(q,'p') for q,t in terms),*(t for q,t in terms)])
    return ' '.join(map(str,row))
def lines(w,name):
    m,e,ls=graphs(w,name);pair=[p.split() for p in open('certificates/round18_ak3_c33_low20.tsv')][int(name.split('-')[1])-1]
    for part in [('minusAB','AB'),('minusA','A'),('minusB','B')]:
        if any(k not in ls for k in part):continue
        for i,g in enumerate(product(*(ls[k] for k in part))):yield encode(name+'_'+'-'.join(part)+'_'+str(i),m,e,g,pair)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('name');v=a.parse_args()
    for line in lines(v.work,v.name):print(line)
