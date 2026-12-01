"""Bound an exceptional power in a first connector by cyclic vertex-space region costs."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import json,sys
from round23_ak3_prefix import A,B,P
from round22_ak3_shared import inverse,necklace
from round22_ak3_menu import exponents
from round23_ak3_handle_queue import boundary
from round22_ak3_marking import apply

def parts(w):
    # z is a positive variable power of x. Aggregate circular syllables with affine exponents.
    def term(c):
        return (c.lower()=='y',int(c=='z')-int(c=='Z'),int(c.islower())-int(c.isupper()) if c.lower()!='z' else 0)
    groups=[]
    for c in w:
        t,e,d=term(c)
        if groups and groups[-1][0]==t:
            j,i,h=groups.pop();e+=i;d+=h
        groups.append((t,e,d))
    if len(groups)>1 and groups[0][0]==groups[-1][0]:
        j,i,h=groups.pop();t,e,d=groups[0];groups[0]=t,e+i,d+h
    assert len(groups)>1 and all(e or d for _,e,d in groups)
    return groups

def axis(c,a,b,step):
    # Exchange x,y or invert x to carry the chosen oriented letter to positive x.
    d='y' if c.lower()=='x' else 'x'
    tab=str.maketrans(c+c.swapcase()+d+d.upper(),'xXyY')
    # Changing y by a Nielsen shear fixes the variable z=x^n. Cyclic reduction may
    # merge x powers at the seam. Use only charts with every other syllable nonzero.
    def move(w):
        w=w.translate(tab);return apply(w,step)
    A0=move(a);B0=move(b);Q=move(B);R=move(P)
    raw=[A0+'z'+B0+'Z']*3+[inverse(A0+'z'+B0+'Z')]*2+[Q]*2+[inverse(Q),R]
    # Choose the rim orientation by balance.
    sx,sy=exponents(''.join(raw))
    if (sx,sy)!=(0,0):raw[-1]=inverse(R)
    assert exponents(''.join(raw))==(0,0)
    groups=[parts(s) for s in raw]
    allx=tuple((e,d) for row in groups for t,e,d in row if not t)
    ally=tuple(d for row in groups for t,e,d in row if t)
    assert sum(x for x,y in allx)==sum(y for x,y in allx)==sum(ally)==0
    return allx,ally
def reduced(xs):
    f=Counter(xs);pairs=0
    for v in list(f):
        if v<=0:continue
        p=min(f[v],f[-v]);f[v]-=p;f[-v]-=p;pairs+=p
    return pairs,tuple(sorted(f.elements()))
@lru_cache(None)
def maxgroups(xs):
    if not xs:return 0
    pair,rest=reduced(xs)
    if pair:return pair+maxgroups(rest)
    # No inverse pair remains. In a maximal partition the first block is a minimal zero sum.
    first=xs[0];f=Counter(xs[1:]);types=list(f);best=0
    def choose(i,total,items):
        nonlocal best
        if total==0:
            remain=f.copy();remain.subtract(items)
            best=max(best,1+maxgroups(tuple(sorted(remain.elements()))));return
        if i==len(types):return
        if total+sum(min(0,v)*f[v] for v in types[i:])>0 or total+sum(max(0,v)*f[v] for v in types[i:])<0:return
        v=types[i]
        for j in range(f[v]+1):
            items[v]=j;choose(i+1,total+j*v,items)
        items.pop(v)
    choose(0,first,{});return best
def evaluate(X,Y):
    # Each region has defect (#syllables - 2 chi) >= 0. A nontrivial power
    # specialization needs at least two opposite exceptional regions; one has <=9 syllables.
    X=Counter(X);types=list(X);Y=tuple(sorted(Y));F=sum(X.values())+len(Y)
    target=F//2-7
    ybest=maxgroups(Y);m=max(abs(d) for e,d in X)
    rows={};extra=max(0,max((-d//e if e else 0) for e,d in X))
    def subsets(i,e,s,used,counts):
        if i==len(types):
            if e and (-s)%e==0:
                n=-s//e
                if n>extra and n>=5:
                    f=Counter()
                    for xy,c in X.items():
                        val=xy[0]*n+xy[1]
                        if c-counts.get(xy,0):f[val]+=c-counts.get(xy,0)
                    v=1+maxgroups(tuple(sorted(f.elements())))+ybest
                    rows[n]=max(rows.get(n,0),v)
            return
        xy=types[i]
        for k in range(min(9-used,X[xy])+1):
            counts[xy]=k;subsets(i+1,e+k*xy[0],s+k*xy[1],used+k,counts)
        counts.pop(xy)
    subsets(0,0,0,0,{})
    return [n for n in range(5,extra+1)]+sorted(n for n,v in rows.items() if v>=target),extra,9*m,rows,target
def run(w):
    data={}
    for c in 'xXyY':
        for i in range(len(A)):
            a=A[i:]+A[:i]
            for j in range(len(B)):
                b=B[j:]+B[:j]
                if len(necklace(a+c+b+c.swapcase()))!=19:continue
                # The length-one disjoint product is a negative sphere for every selected rotation.
                record={};keep=None
                for q in ('','y','Y','yy','YY'):
                    try:x,y=axis(c,a,b,q)
                    except AssertionError:continue
                    good,minn,cap,score,need=evaluate(x,y)
                    record[q]=dict(possible=good,singular_through=minn,threshold=need,upper=cap)
                    keep=set(good) if keep is None else keep.intersection(good)
                assert keep is not None
                data[f'{c}/{i}/{j}']=dict(open=sorted(keep),charts=record)
        print(c,Counter(n for v in data.values() for n in v['open']),flush=True)
    (w/'powers.json').write_text(json.dumps(data))
if __name__=='__main__':run(Path(sys.argv[1]))
