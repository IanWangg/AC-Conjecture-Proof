"""Reduce a contact of any two of the three marked pieces to two-core charts."""
from itertools import product
from collections import defaultdict
from pathlib import Path
import argparse,json
from round22_ak3_component_rules import graphs
from round22_ak3_component_contacts import pwords,encode as contact
from round22_ak3_frontiers import encode as disjoint
from round22_ak3_atlas import signature
from round22_ak3_orbits import Core
from round22_ak3_coset_moves import oriented_point
from round22_ak3_shared import inverse,necklace,conjugate,reduce
def families(w,name):
    m,e,ls=graphs(w,name);pair=[p.split() for p in open('certificates/round18_ak3_c33_low20.tsv')][int(name.split('-')[1])-1]
    groups=[ls[t][0] for t in ('minusAB','A','B')];labels={necklace(t if c.islower() else inverse(t)):c for t,c in zip((pair[0],pair[0],pair[1],pair[1]),'xXyY')}
    for left,right,remaining,covered in [(0,1,2,'minusB'),(0,2,1,'minusA'),(1,2,0,'AB')]:
        oldset=set()
        for _,_,st in ls[covered]:oldset.add(signature([t for u,t in st],[u for u,t in st]))
        L,R=groups[left],groups[right];seen=set();original=0
        for v,p in enumerate(pwords(L[0])):
            for j,q in enumerate(pwords(R[0])):
                shift=reduce(p+inverse(q));terms=sorted(L[2]+[(u,conjugate(t,shift)) for u,t in R[2]])
                ws=[u for u,t in terms];st=[t for u,t in terms];sig=signature(st,ws)
                if sig in oldset or sig in seen:continue
                seen.add(sig);h=Core(st);sites=[]
                for u,t in terms:
                    if u not in labels:continue
                    c=labels[u];sites.append((c,oriented_point(h,t,pair[int(c.lower()=='y')],1 if c.islower() else -1)))
                yield f'{name}_touch{left}{right}_{v}_{j}',m,e,pair,[(h,sites,terms),groups[remaining]]
def main(w,name):
    root=w/('touch-'+name);root.mkdir(exist_ok=True)
    with (root/'two.in').open('w') as a,(root/'contacts.in').open('w') as b:
        for tag,m,e,pair,groups in families(w,name):
            print(contact(tag,m,e,groups,pair),file=b);print(disjoint(tag,m,e,groups),file=a)
if __name__=='__main__':
    x=argparse.ArgumentParser();x.add_argument('work',type=Path);x.add_argument('name');v=x.parse_args();main(v.work,v.name)
