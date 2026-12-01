"""Fold a join of labelled covers directly, without Schreier words."""
from functools import lru_cache
from itertools import product

LETTERS='xXyY'
ROSE=(0,0,0,0)


def join(k, transports, lines):
    edges=[]
    size=1
    for word,line in zip(transports,lines):
        root=size
        sheets=2 if line else 1
        size+=sheets*len(k)//4
        for i,b in enumerate(k):
            a,c=divmod(i,4)
            if b<0 or c%2:
                continue
            toggle=int(line!=0 and line!=1+c//2)
            for h in range(sheets):
                edges.append((root+sheets*a+h,c,root+sheets*b+(h^toggle)))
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
def joint(k):
    # Partial maps stored by their defined arcs only.
    for x,y in product((0,1),(2,3)):
        start=tuple(tuple((a,b) for a,b in enumerate(k[c::4]) if b>=0) for c in (x,y))
        queue=[start]
        seen={start}
        for l,r in queue:
            if all(any(a==b for a,b in m) for m in (l,r)):
                return True
            if not l or not r:
                continue
            d=dict(l)
            rl=tuple((a,d[b]) for a,b in r if b in d)
            for state in ((rl,r),(l,rl)):
                if state not in seen:
                    seen.add(state)
                    queue.append(state)
    return False



@lru_cache(None)
def parities(k):
    slopes=set()
    for x,y in product((0,1),(2,3)):
        maps=[tuple((a,b) for a,b in enumerate(k[c::4]) if b>=0) for c in (x,y)]
        start=((maps[0],1),(maps[1],2))
        queue=[start]
        seen={start}
        for left,right in queue:
            for m,s in (left,right):
                if any(a==b for a,b in m):
                    slopes.add(s)
            if len(slopes)>1:
                return True
            if not left[0] or not right[0]:
                continue
            d=dict(left[0])
            rl=tuple((a,d[b]) for a,b in right[0] if b in d),left[1]^right[1]
            for state in ((rl,right),(left,rl)):
                if state not in seen:
                    seen.add(state)
                    queue.append(state)
    return False
