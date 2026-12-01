"""Audit all four-letter schedules with labelled voltage covers and batch folds."""
from collections import defaultdict,deque
from functools import lru_cache
from itertools import combinations,product
import json
import sys
from primitive_map_pairs import follow,inverse,reduce,LETTERS
from round05_ac_disproof_third_phase_audit import graph_basis

def collapse(arcs,size,identify=()):
    # The batch fold uses unbounded vertex indices; the covers can exceed 255 vertices.
    parent=list(range(size))
    def root(a):
        while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
        return a
    def merge(a,b):
        u,v=root(a),root(b)
        if u==v:return False
        parent[max(u,v)]=min(u,v);return True
    for a,b in identify:merge(a,b)
    while True:
        outgoing={};changed=False
        for a,k,b in arcs:
            at=root(a),k
            if at in outgoing:changed|=merge(outgoing[at],b)
            else:outgoing[at]=b
        if not changed:break
    edges={(root(a),k):root(b) for a,k,b in arcs}
    queue=[root(0)];names={queue[0]:0};g=[]
    for u in queue:
        for k in range(4):
            v=edges.get((u,k),-1)
            if v<0:g.append(-1);continue
            if v not in names:names[v]=len(queue);queue.append(v)
            g.append(names[v])
    return tuple(g)

def fold(words):
    arcs=[];n=1
    for word in words:
        w=reduce(word);a=0
        for i,c in enumerate(w):
            b=0 if i+1==len(w) else n
            if b:n+=1
            k=LETTERS.index(c);arcs.extend(((a,k,b),(b,k^1,a)));a=b
    return collapse(arcs,n)

@lru_cache(4096)
def arcs_of(g):return [(i//4,i%4,v) for i,v in enumerate(g) if v>=0]

old=('xxxYYYY','xyxYXY')
rose=fold(('x','y'))
H=fold(old)
def span(values):
    out={0}
    for v in values:out.update([u^v for u in out])
    return tuple(sorted(out))

@lru_cache(None)
def splits(S):
    n=max(S).bit_length()
    sub={tuple(u for u in S if not ((u&m).bit_count()&1)) for m in range(1<<n)}
    return [(V,d) for V in sub for d in S if span((*V,d))==S]
@lru_cache(None)
def voltage(g):
    paths={0:''};todo=[0];edges={}
    for u in todo:
        for k in (2,0,3,1):
            v=g[4*u+k]
            if v<0:continue
            key=(u,k) if k%2==0 else (v,k^1)
            if v not in paths:
                paths[v]=paths[u]+LETTERS[k];todo.append(v);edges[key]=0
    bit=1
    for u in todo:
        for k in (2,0):
            if g[4*u+k]>=0 and (u,k) not in edges:edges[u,k]=bit;bit*=2
    return tuple(0 if v<0 else edges[(i//4,i%4) if i%2==0 else (v,(i%4)^1)] for i,v in enumerate(g))
def parity(g,w):
    v=q=0;volts=voltage(g)
    for c in reduce(w):
        i=v*4+LETTERS.index(c);q^=volts[i];v=g[i];assert v>=0
    assert v==0
    return q
def change(bits,columns):
    result=0
    for i,c in enumerate(columns):
        if bits>>i&1:result^=c
    return result
@lru_cache(None)
def cover(g,T):
    # Lift the actual folded edges. Quotient cosets are represented by least integer.
    volts=voltage(g);norm={x:min(x^v for v in T) for x in range(1<<max(volts).bit_length())}
    names={(0,0):0};queue=[(0,0)];arcs=[]
    for u,s in queue:
        for k in range(4):
            i=4*u+k;v=g[i]
            if v<0:arcs.append(-1);continue
            q=v,norm[s^volts[i]]
            if q not in names:names[q]=len(queue);queue.append(q)
            arcs.append(names[q])
    return tuple(arcs)
@lru_cache(None)
def transported(g,c):
    return tuple(reduce(c+w+inverse(c)) for w in graph_basis(g))
@lru_cache(None)
def join(g,c):
    return fold((*graph_basis(g),*transported(g,c)))
@lru_cache(None)
def test(g,c):
    if g==rose:return True
    d=fold(transported(g,c))
    # Reading a prefix and inverse suffix from their bases must reach the
    # same donor vertex. Store paths so every positive yields a literal word.
    pa={(0,0):''};queue=[(0,0)];cells=defaultdict(list)
    for a,b in queue:
        cells[b].append(a)
        for k in range(4):
            u,v=g[4*a+k],d[4*b+k]
            if min(u,v)>=0 and (u,v) not in pa:
                pa[u,v]=pa[a,b]+LETTERS[k];queue.append((u,v))
    tried=set()
    for v,cell in cells.items():
        for a,b in combinations(cell,2):
            pair=tuple(sorted((a,b)))
            if pair in tried:continue
            q=collapse(arcs_of(g),len(g)//4,[(a,b)])
            if q==rose:
                word=reduce(pa[a,v]+inverse(pa[b,v]))
                assert follow(d,0,word)==0 and fold((*graph_basis(g),word))==rose
                return True
            # A common labelled path in the pair graph induces the same fold.
            orbit=[pair];tried.add(pair)
            for u,t in orbit:
                for k in range(4):
                    l,r=g[4*u+k],g[4*t+k]
                    if min(l,r)<0:continue
                    key=tuple(sorted((l,r)))
                    if key not in tried:tried.add(key);orbit.append(key)
    return False

def main():
    expected=json.load(open(sys.argv[1]))
    base=span((1,2));first=set();second=set()
    old_cols=[parity(H,w) for w in old]
    for a,b in product(LETTERS,repeat=2):
        envelope=join(join(H,a),b)
        cols=[parity(envelope,c+w+inverse(c)) for c in ('',a,b,b+a) for w in old]
        for t,d in splits(base):
            K=cover(H,span(change(v,old_cols) for v in t))
            D=cover(H,span([change(d,old_cols)]))
            h=fold((*graph_basis(K),*transported(D,a)))
            s=span((*t,d<<2))
            for c in LETTERS:
                g=join(join(h,b),c)
                last=[z for z in LETTERS if test(g,z)]
                first.update(a+b+c+z for z in last)
                needed={z for z in last if a+b+c+z not in second}
                if not needed:continue
                for stationary,receiver in splits(s):
                    target=span([change(v,cols) for v in stationary]+[change(receiver<<4,cols)])
                    after=join(cover(envelope,target),c)
                    accepted={z for z in needed if test(after,z)}
                    second.update(a+b+c+z for z in accepted);needed-=accepted
                    if not needed:break
    assert sorted(first)==expected['first'] and sorted(second)==expected['second']
    print(json.dumps(dict(checked=256,first=len(first),second=len(second),positive_three=test(join(join(H,'x'),'x'),'Y'))))
if __name__=='__main__':main()
