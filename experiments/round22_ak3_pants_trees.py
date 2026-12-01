"""Project all oriented trees of operation pants, up to a specified number of leaves."""
from itertools import product
from functools import lru_cache
from round22_ak3_shared import necklace,inverse,receivers
from round22_ak3_menu import menu,census,signed_expansion
from pathlib import Path
import argparse,json

def opposite(a):return tuple(a[i^1] for i in range(6))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def subtracts(a,b):return all(x<=y for x,y in zip(a,b)) and all(b[i]-a[i]==b[i+1]-a[i+1] for i in [0,2,4])

@lru_cache(maxsize=2048)
def projections(mode,first,signs,limit):
    # Positive wire integers represent the orientation used in the continuation.
    slots=[1,2];pants=[]
    for j,(s,i) in enumerate(zip(signs,receivers(mode,first)),3):
        pants.append((slots[i],s*slots[1-i],-j));slots[i]=j
    last=len(pants)+2;terminal={1:0,2:2,last:4}
    rules={v:[] for j in range(1,last+1) for v in (j,-j)}
    for a,b,c in pants:
        for v,x,y in [(a,b,c),(b,c,a),(c,a,b)]:
            rules[-v].append((x,y));rules[v].append((-x,-y))
    data={v:{} for v in rules}
    for j,i in terminal.items():
        for v,k in [(j,i),(-j,i+1)]:
            a=[0]*6;a[k]=1;data[v][tuple(a)]=v
    for size in range(2,limit):
        for v,options in rules.items():
            if abs(v) in terminal:continue
            candidates={}
            for x,y in options:
                for a,ta in data[x].items():
                    for b,tb in data[y].items():
                        if sum(a)+sum(b)!=size:continue
                        c=plus(a,b)
                        if any(subtracts(old,c) for old in data[v]):continue
                        candidates.setdefault(c,(v,ta,tb))
            data[v].update(candidates)
    out={}
    for face in pants:
        for a,b,c in product(*(data[v] for v in face)):
            if sum(a)+sum(b)+sum(c)>limit:continue
            v=plus(plus(a,b),c)
            # Equal +/- terminal P powers are vacuous. Orient so net P is negative.
            if v[4]==v[5]:continue
            if v[4]>v[5]:v=opposite(v)
            if v not in out:out[v]=[data[j][x] for j,x in zip(face,[a,b,c])]
    return {v:t for v,t in out.items() if not any(u!=v and subtracts(u,v) for u in out)}

def catalogue(src,hits,cap):
    out={}
    for key,rec in hits.items():
        if not rec['hit']:continue
        mode,row,index=key.split('-');source=src[int(row)-1];e=menu(mode,source)[int(index)]
        alphabet=[source[0],inverse(source[0]),source[1],inverse(source[1]),inverse(e['boundary'][-1]),e['boundary'][-1]]
        original=sorted(map(necklace,e['boundary']))
        for signs in product((-1,1),repeat=len(mode)+1):
            f=e['first_receiver']
            if census(signed_expansion(mode,f,signs))!=tuple(e['multiplicities']):continue
            for v,t in projections(mode,f,signs,cap).items():
                words=tuple(sorted(necklace(w) for m,w in zip(v,alphabet) for _ in range(m)))
                if list(words)==original:continue
                out.setdefault(words,[]).append([key,signs,v,t])
    return out
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path);ap.add_argument('cap',type=int);a=ap.parse_args()
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    hits={p.stem:json.loads(p.read_text()) for p in a.folder.glob('*.json')}
    out=catalogue(src,hits,a.cap)
    print(json.dumps([dict(words=ws,uses=uses) for ws,uses in out.items()]))
