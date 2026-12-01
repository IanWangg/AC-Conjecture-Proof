"""Additional necessary quadratic equations from consistent copies of each conjugator."""
from functools import lru_cache
from itertools import product
from round22_ak3_shared import necklace,inverse,reduce,receivers,signed_expansion,census
from round22_ak3_menu import menu
import json
from pathlib import Path

def inverse(w):return w.swapcase()[::-1]
def reduce(w):
    stack=[]
    for c in w:
        if stack and c==stack[-1].swapcase():stack.pop()
        else:stack.append(c)
    return ''.join(stack)
def necklace(w):
    w=reduce(w)
    while len(w)>1 and w[0]==w[-1].swapcase():w=w[1:-1]
    return min((w[i:]+w[:i] for i in range(len(w))),default='')

def variables(source,indices,signs,p,swaps=0):
    rows=[[s] for s in source]
    def invert(tokens):return [inverse(t) if isinstance(t,str) else -t for t in reversed(tokens)]
    for var,(i,s) in enumerate(zip(indices,signs),1):
        donor=rows[1-i]
        left,right=rows[i],donor if s==1 else invert(donor)
        if swaps & (1<<(var-1)):left,right=right,left
        rows[i]=left+[var]+right+[-var]
    g=len(signs)+1
    tokens=rows[i]+[g,p,-g]
    start=next(i for i,t in enumerate(tokens) if isinstance(t,int))
    tokens=tokens[start:]+tokens[:start]
    sides=[];gaps=[]
    for t in tokens:
        if isinstance(t,int):sides.append(t);gaps.append('')
        else:gaps[-1]=reduce(gaps[-1]+t)
    return sides,gaps

def planar_pairings(labels):
    @lru_cache(None)
    def interval(a,b):
        if a==b:return [()]
        return [((a,k),)+u+v for k in range(a+1,b,2) if labels[k]==-labels[a]
                for u in interval(a+1,k) for v in interval(k+1,b)]
    return interval(0,len(labels))

def boundaries(gaps,pairs):
    n=len(gaps);mate=[None]*n
    for a,b in pairs:mate[a]=b;mate[b]=a
    seen=set();words=[];cycles=0
    for s in range(n):
        if s in seen:continue
        cycles+=1;t=s;w=''
        while t not in seen:
            seen.add(t);w+=gaps[t];t=mate[(t+1)%n]
        v=necklace(w)
        if v:words.append(v)
    return (len(pairs)+1-cycles)//2,tuple(sorted(words))

def relations(source,mode,first,signs,p):
    labels,gaps=variables(source,receivers(mode,first),signs,p)
    out={}
    for pairs in planar_pairings(labels):
        genus,words=boundaries(gaps,pairs)
        assert genus==0
        out.setdefault(words,pairs)
    return out

if __name__=='__main__':
    src=Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()
    for m,row,idx in [('AABA',7,7)]:
        pair=src[row-1].split();e=menu(m,pair)[idx];word=signed_expansion(m,e['first_receiver'],e['signs'])
        for signs in product([-1,1],repeat=len(m)+1):
            if census(signed_expansion(m,e['first_receiver'],signs))!=census(word):continue
            r=relations(pair,m,e['first_receiver'],signs,e['boundary'][-1]);print(signs,len(r),[len(z) for z in r])

def all_relations(source,mode,first,signs,p,swaps=0):
    from itertools import permutations
    labels,gaps=variables(source,receivers(mode,first),signs,p,swaps)
    choices=[]
    for k in sorted(set(map(abs,labels))):
        pos=[i for i,v in enumerate(labels) if v==k]
        neg=[i for i,v in enumerate(labels) if v==-k]
        choices.append([tuple(zip(pos,order)) for order in permutations(neg)])
    out={}
    for item in product(*choices):
        pairing=tuple(pair for part in item for pair in part)
        g,w=boundaries(gaps,pairing)
        out.setdefault((g,w),pairing)
    return out
