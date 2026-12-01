"""Compare two enumerations of disjoint three-piece placements by total connector length."""
from functools import lru_cache
import argparse
import gzip
import json
import subprocess
from itertools import product
from pathlib import Path
from round22_ak3_component_rules import graphs,signed
from round22_ak3_component_audit import prep
from round22_ak3_corridor_check import constraints,moves,feasible
from round22_ak3_disks_collect import dump
from round22_ak3_frontiers import encode
from round22_ak3_bundle import files,gzip_json

ARCHIVE=Path('certificates/round22_ak3_three_piece_trees.json.gz')

def slots(g,vertices,arms):
    result=[]
    for letters in product('xXyY',repeat=arms):
        if any(a==b.swapcase() for a,b in zip(letters,letters[1:])):continue
        result.extend((i,''.join(letters)) for i in vertices if letters[0] not in g[i])
    return result

def independent(m,e,pair,groups,mid,lens):
    base=[];verts=[];marks={}
    for h,points,terms in groups:
        off=len(base);g,v,_=prep(terms,pair,off);base+=g;verts.append(range(off,len(base)))
        for label,locations in v.items():marks.setdefault(label,[]).extend(locations)
    ss=list(signed(m,e));sets=[constraints(moves(m,e['first_receiver'],s),marks) for s in ss];ans=[0]*(1+len(ss))
    bits=lambda v,c:1<<(4*v+'xXyY'.index(c))
    components={};escapes=[]
    def region(start):
        if start in components:return components[start]
        todo=[start];seen={start};exits=set()
        for state in todo:
            for c in 'xXyY':
                missing=0
                for v in state:
                    if c not in base[v]:missing|=bits(v,c)
                if missing:exits.add(missing);continue
                z=tuple(base[v][c] for v in state)
                if z not in seen:seen.add(z);todo.append(z)
        idx=len(escapes);escapes.append(sorted(exits,key=int.bit_count))
        for s in todo:components[s]=idx
        return idx
    gates=[]
    for choiceset in sets:
        for rule in choiceset:
            tests=set()
            for es in rule:
                a,b=zip(*es);A=region(a);B=region(b)
                if A!=B:tests.update([A,B])
            gates.append(tuple(sorted(tests)))
    stops=sorted(set(gates),key=len)
    @lru_cache(200000)
    def eligible(mask):
        good={}
        def check(i):
            if i not in good:good[i]=any((mask&t)==t for t in escapes[i])
            return good[i]
        return any(all(check(t) for t in rule) for rule in stops)
    if mid<0:maps=[(t,None) for t in range(3)]
    else:maps=[((mid+j)%3,mid) for j in (1,2)]
    choices=[]
    for (left,right),length in zip(maps,lens):
        arms=slots(base,verts[left],length)
        choices.append([(v,u,w,bits(v,w[0])|(0 if right is None else bits(u,w[-1].swapcase()))) for v,w in arms for u in (verts[right] if right is not None else [len(base)])
                        if right is None or w[-1].swapcase() not in base[u]])
    for spans in product(*choices):
        if len({(u,w[-1]) for v,u,w,mask in spans})!=len(spans):continue
        mask=0
        for _,_,_,b in spans:mask|=b
        ans[0]+=1
        if not eligible(mask):continue
        g=[r.copy() for r in base]
        if mid<0:g.append({})
        for v,u,w,_ in spans:
            for i,c in enumerate(w):
                n=u if i==len(w)-1 else len(g)
                if n==len(g):g.append({})
                g[v][c]=n;g[n][c.swapcase()]=v;v=n
        yes=feasible((g,set()),sets)
        for i,z in enumerate(yes):ans[1+i]+=z
    return ans

def main(a):
    w=a.work;out=w/'three-tree-audit';out.mkdir(exist_ok=True)
    if a.pack:gzip_json(ARCHIVE,files(out));return
    if a.restore:
        for k,v in json.loads(gzip.decompress(ARCHIVE.read_bytes())).items():dump(out/(k+'.json'),v)
        return
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')]
    for total in range(2,a.max_edges+1):
        for mid in (0,1,2,-1):
            width=3 if mid<0 else 2
            for ls in product(range(1,total),repeat=width):
                if sum(ls)!=total:continue
                for name in a.names:
                    path=out/(name+'_'+str(mid)+'_'+('.'.join(map(str,ls)))+'.json')
                    if path.exists() and not a.recheck:continue
                    m,e,cs=graphs(w,name);ps=[cs[t][0] for t in ('minusAB','A','B')];pair=src[int(name.split('-')[1])-1]
                    raw=subprocess.check_output([w/'tripletrees',str(mid),*map(str,ls)],input=encode(name,m,e,ps)+'\n',text=True)
                    native=list(map(int,raw.split()[1:]));checked=independent(m,e,pair,ps,mid,ls)
                    assert checked==native
                    obj=dict(name=name,middle=mid,lengths=ls,counts=native,signs=list(signed(m,e)))
                    if path.exists():assert json.loads(path.read_bytes())==json.loads(json.dumps(obj))
                    dump(path,obj);print(name,mid,ls,native,flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('names',nargs='*');a.add_argument('--max-edges',type=int,default=3)
    a.add_argument('--pack',action='store_true');a.add_argument('--restore',action='store_true');a.add_argument('--recheck',action='store_true');main(a.parse_args())
