"""Ambient slope covers of higher cyclic order. Folding follows Round 22."""
from functools import lru_cache
from itertools import product
from math import gcd

from round23_ac_disproof_census import ALPHABET as LETTERS, passes, join, graphs, transports

@lru_cache(1024)
def voltage_join(k, transports, lines, sheets):
    edges=[]
    size=1
    for word,line in zip(transports,lines):
        root=size
        size+=sheets*len(k)//4
        for i,b in enumerate(k):
            a,c=divmod(i,4)
            if b<0 or c%2:
                continue
            voltage=line[c//2]
            for h in range(sheets):
                edges.append((root+sheets*a+h,c,root+sheets*b+((h+voltage)%sheets)))
        at=0
        for c in word:
            edges.append((at,LETTERS.index(c),size))
            at=size
            size+=1
        edges.append((at,-1,root))
    parent=list(range(size))
    trans=[{} for _ in parent]
    merges=[]
    def root(a):
        while a!=parent[a]:
            parent[a]=parent[parent[a]]
            a=parent[a]
        return a
    def bind(a,c,b):
        if c in trans[a]:
            merges.append((trans[a][c],b))
        else:
            trans[a][c]=b
    for a,c,b in edges:
        if c<0:
            merges.append((a,b))
        else:
            bind(a,c,b)
            bind(b,c^1,a)
    while merges:
        a,b=map(root,merges.pop())
        if a!=b:
            parent[b]=a
            for c,v in trans[b].items():
                bind(a,c,v)
    queue=[root(0)]
    name={queue[0]:0}
    out=[]
    for a in queue:
        for c in range(4):
            if c not in trans[a]:
                out.append(-1)
                continue
            b=root(trans[a][c])
            if b not in name:
                name[b]=len(queue)
                queue.append(b)
            out.append(name[b])
    return tuple(out)


@lru_cache(None)
def covectors(m):
    units=[i for i in range(m) if gcd(i,m)==1]
    return sorted({min(((u*a)%m,(u*b)%m) for u in units)
                   for a,b in product(range(m),repeat=2) if gcd(gcd(a,b),m)==1})


def mod2line(v):
    return (v[1]%2) + 2*(v[0]%2)


@lru_cache(2048)
def refined(k,blocks,moduli):
    if not passes(k,blocks,len(blocks)):
        return False
    if not any(m!=2 for m in moduli):
        return True
    m=moduli[0]
    for pair,_ in transports(blocks[0]):
        if pair[0]>pair[1]:
            continue
        for a,b in product(covectors(m),repeat=2):
            if gcd(a[0]*b[1]-a[1]*b[0],m)!=1:
                continue
            if m%2==0:
                coarse=join(k,pair,(mod2line(a),mod2line(b)))
                if not (passes(coarse,blocks[1:],len(blocks)-1) if len(blocks)>1 else coarse==graphs.ROSE):
                    continue
            core=voltage_join(k,pair,(a,b),m)
            if len(blocks)==1:
                if core==graphs.ROSE:
                    return True
            elif refined(core,blocks[1:],moduli[1:]):
                return True
    return False
