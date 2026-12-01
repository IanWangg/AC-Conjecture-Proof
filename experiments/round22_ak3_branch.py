"""Choice of a forced boundary endpoint and complete children of its contact."""
from itertools import combinations
from round22_ak3_shared import necklace,cyclic,reduce,inverse,reorder,conjugator,conjugate
from round22_ak3_menu import exponents

def forced(words,i,p):
    w=words[i];mate=w[p].swapcase()
    if mate not in w:return True
    sums={(0,0)}
    for j,v in enumerate(words):
        if i==j:continue
        a,b=exponents(v);sums|={(x+a,y+b) for x,y in sums}
    x=y=0
    for c in (w+w)[p+1:p+len(w)]:
        if c==mate and (-x,-y) in sums:return False
        x+=(c=='x')-(c=='X');y+=(c=='y')-(c=='Y')
    return True

def children(words,i,p):
    w=words[i];a=w[p+1:]+w[:p+1]
    out={}
    for j,v in enumerate(words):
        if i==j:continue
        for q,c in enumerate(v):
            if c!=w[p].swapcase():continue
            b=v[q:]+v[:q];merged=necklace(a+b)
            remain=[s for k,s in enumerate(words) if k not in (i,j)]
            if merged:remain.append(merged)
            out.setdefault(tuple(sorted(remain)),(i,j,a,b,merged,remain))
    return out

def select(words):
    tried=set();options=[]
    for i,w in enumerate(words):
        if w in tried:continue
        tried.add(w)
        for p in range(len(w)):
            if not forced(words,i,p):continue
            cc=children(words,i,p)
            options.append(((len(cc),-len(w),sum(sum(map(len,ws)) for ws in cc)),i,p,cc))
    if options:
        _,i,p,cc=min(options,key=lambda v:v[0]);return i,p,cc
    i=min(range(len(words)),key=lambda j:len(words[j]));cc={}
    for p in range(len(words[i])):cc.update(children(words,i,p))
    return i,None,cc

def undo(words,child,info,terms):
    i,j,a,b,merged,remain=info
    terms=reorder(child,terms,remain)
    if merged:
        g=conjugator(a+b,terms.pop());a,b=conjugate(a,g),conjugate(b,g)
    else:assert not reduce(a+b)
    labels=[s for k,s in enumerate(words) if k not in (i,j)]
    return reorder(labels+[words[i],words[j]],terms+[a,b],words)
