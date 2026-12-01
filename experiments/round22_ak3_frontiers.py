"""Prepare simultaneous conjugator constraints for every disjoint multi-component chart."""
from pathlib import Path
from itertools import product
import argparse,subprocess
from round22_ak3_component_rules import graphs,marked,signed
from round22_ak3_corridors import rules
def encode(name,m,e,group):
    labels,vals=marked(group);row=[name,len(group)]
    for h,points,terms in group:row.extend([h.n,len(h.positive),*(v for edge in h.positive for v in edge)])
    signs=list(signed(m,e));row.append(len(signs))
    for s in signs:
        rr=rules(labels,vals,m,e['first_receiver'],s);row.append(len(rr))
        for r in rr:
            row.append(len(r))
            for c in r:row.extend([len(c),*(v for p in c for v in p)])
    return ' '.join(map(str,row))
def lines(w,name):
    m,e,ls=graphs(w,name)
    for part in [('minusAB','A','B'),('minusAB','AB'),('minusA','A'),('minusB','B')]:
        if any(k not in ls for k in part):continue
        for i,g in enumerate(product(*(ls[k] for k in part))):yield encode(name+'_'+'-'.join(part)+'_'+str(i),m,e,g)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('name');v=a.parse_args()
    for line in lines(v.work,v.name):print(line)
