"""Simultaneous donor transports on disjoint marked component graphs."""
from collections import defaultdict,Counter
from itertools import product
from pathlib import Path
import argparse,json
from round22_ak3_menu import menu,census,signed_expansion
from round22_ak3_shared import inverse,necklace
from round22_ak3_orbits import Core
from round22_ak3_coset_moves import oriented_point
from round22_ak3_corridors import rules
def graphs(w,name):
    src=[p.split() for p in open('certificates/round18_ak3_c33_low20.tsv')];m,r,j=name.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(j)]
    lab={necklace(u if s==1 else inverse(u)):(k,s) for u,k in zip(pair,'xy') for s in [-1,1]}
    parts=json.loads((w/'components-five'/(name+'.json')).read_bytes());out={}
    for tag,data in parts.items():
        if tag=='root':continue
        vals=[]
        for st in json.loads((w/'pinch-five/nodes'/(data['node']+'.json')).read_bytes())['states']:
            h=Core(st);pts=[];basic=[]
            for u,t in zip(data['words'],st):
                basic.append((u,t))
                if u not in lab:continue
                k,s=lab[u];v=oriented_point(h,t,pair['xy'.index(k)],s);pts.append((k if s==1 else k.upper(),v))
            vals.append((h,pts,basic))
        out[tag]=vals
    return m,e,out
def marked(groups):
    n=0;labels='';values=[]
    for h,points,terms in groups:
        for c,v in points:labels+=c;values.append(n+v)
        n+=h.n
    return labels,values
def signed(m,e):
    for s in product((-1,1),repeat=len(m)+1):
        if census(signed_expansion(m,e['first_receiver'],s))==tuple(e['multiplicities']):yield s
def main(w,name):
    m,e,ls=graphs(w,name)
    for part in [('minusAB','A','B'),('minusAB','AB'),('minusA','A'),('minusB','B')]:
        if any(k not in ls for k in part):continue
        count=Counter();total=0
        for group in product(*(ls[k] for k in part)):
            labels,vals=marked(group);total+=1
            for s in signed(m,e):
                r=rules(labels,vals,m,e['first_receiver'],s)
                if r:count[str(s)]+=1
        print(name,part,total,count,flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('names',nargs='+');v=a.parse_args()
    for n in v.names:main(v.work,n)
