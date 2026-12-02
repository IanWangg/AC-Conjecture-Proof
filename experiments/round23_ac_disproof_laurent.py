"""Exact mod-two homology planes for a homogeneous prefix and arbitrary opposite-axis suffix."""
import argparse
from collections import Counter,deque
from functools import lru_cache
from itertools import permutations,product
import json
from pathlib import Path
from round22_ac_disproof_support.verify import START,fold,pm
from v_vertex_identification import spanning

ROSE=(0,0,0,0)


def signed(t,i):
    return t*i if i>=0 else t.upper()*-i


def canonical_plane(u,v):
    assert u and v and u!=v
    return tuple(sorted((u,v,u^v)))


def reach_planes(schedule,audit):
    neg=sum(c.isupper() for c in schedule)
    first=1<<(2*neg)
    if not audit:
        planes={canonical_plane(first,2*first)}
        for c in schedule:
            shift=(lambda v:v>>2) if c.isupper() else (lambda v:v<<2)
            planes={canonical_plane(u,shift(v)) for p in planes for u,v in permutations(p,2)}
        return planes
    # Use pairs of sets of (height, original row) and generate the whole Nielsen orbit.
    state={(frozenset([(0,0)]),frozenset([(0,1)]))}
    for c in schedule:
        queue=list(state)
        for u,v in queue:
            for k in ((v,u),(u^v,v)):
                if k not in state:state.add(k);queue.append(k)
        sign=1 if c.islower() else -1
        state={(u,frozenset((i+sign,j) for i,j in v)) for u,v in state}
    code=lambda w:sum(1<<(2*(h+neg)+i) for h,i in w)
    return {canonical_plane(code(u),code(v)) for u,v in state}


def representative(v,plane):
    return min(v,*(v^x for x in plane))


def augmented(core,z):
    # Express the entire graph through its chords and adjoin the terminal axis.
    paths,chords,_,_=spanning(core)
    words=[paths[i]+pm.LETTERS[c]+pm.inverse(paths[j]) for i,c,j in chords]
    return fold([*words,z])


def direct(words,plane,z):
    k=fold(words);_,chords,arcs,coordinates=spanning(k)
    assert len(chords)==len(words)
    # Invert the change between the original height-indexed basis and tree chords.
    pivots={}
    for j,w in enumerate(words):
        value=sum((n%2)<<i for i,n in enumerate(coordinates(w)))
        weight=1<<j
        while value:
            i=value.bit_length()-1
            if i not in pivots:pivots[i]=value,weight;break
            a,b=pivots[i];value^=a;weight^=b
        assert value
    def charge(i):
        v=1<<i;img=0
        while v:
            h=v.bit_length()-1;a,b=pivots[h];v^=a;img^=b
        return img
    voltage=[charge(i) for i in range(len(chords))]
    queue=[(0,0)];ids={queue[0]:0};edges=[]
    for vertex,sheet in queue:
        for c,d in enumerate(k[4*vertex:4*vertex+4]):
            if d<0:edges.append(-1);continue
            edge=arcs.get((vertex,c,d))
            h=representative(sheet^voltage[edge[0]],plane) if edge else sheet
            nxt=d,h
            if nxt not in ids:ids[nxt]=len(queue);queue.append(nxt)
            edges.append(ids[nxt])
    # Imposing a single loop only needs identifications with existing neighbours.
    a=pm.LETTERS.index(z);rows=[edges[i:i+4] for i in range(0,len(edges),4)]
    pending=[];parents=list(range(len(rows)))
    def base(i):
        while i!=parents[i]:parents[i]=parents[parents[i]];i=parents[i]
        return i
    for c in (a,a^1):
        if rows[0][c]>=0:pending.append((0,rows[0][c]))
        rows[0][c]=0
    while pending:
        i,j=map(base,pending.pop())
        if i==j:continue
        parents[j]=i
        for c,h in enumerate(rows[j]):
            if h<0:continue
            if rows[i][c]<0:rows[i][c]=h
            else:pending.append((rows[i][c],h))
    b=base(0);d=rows[b][a^2]
    return d>=0 and base(d)==b


def from_schreier(words,plane,z):
    # Cosets enumerated from the listed group generators, without the core's tree coordinates.
    reps={0:''};queue=[0];out=[z]
    for h in queue:
        path=reps[h]
        for i,w in enumerate(words):
            v=representative(h^(1<<i),plane)
            s=pm.reduce(path+w)
            if v not in reps:reps[v]=s;queue.append(v)
            else:
                k=pm.reduce(s+pm.inverse(reps[v]))
                if k:out.append(k)
    return fold(out)==ROSE


def check_signed(t,letters,independent,full):
    neg=letters.count(t.upper());pos=len(letters)-neg
    words=[signed(t,i)+w+signed(t,-i) for i in range(-neg,pos+1) for w in START]
    z='y' if t=='x' else 'x'
    planes=sorted(reach_planes(letters,independent));scores=[]
    for p in planes:
        ok=(from_schreier if independent else direct)(words,p,z)
        if ok:scores.append(list(p))
        if ok and not full:break
    return {'reachable_planes':len(planes),'first_passing_plane':scores[0] if scores else None,
            **({'passing_planes':len(scores)} if full else {})}


def control(method):
    # The rank-three source <x,y^3,yxy^-1> has an index-two plane cover
    # containing x. The same construction confined to <x^2,y> stays proper after adjoining y.
    assert method(['x','yyy','yxY'],(1,2,3),'y')
    assert not method(['xx','yyy','yxxY'],(1,2,3),'y')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('n',type=int)
    p.add_argument('--selected',help='only the named signed homogeneous word')
    p.add_argument('--independent',action='store_true')
    p.add_argument('--all-planes',action='store_true')
    o=p.parse_args();assert o.n>=1
    control(from_schreier if o.independent else direct)
    if o.selected:
        assert len(o.selected)==o.n and len({c.lower() for c in o.selected})==1
        inputs=[o.selected]
    else:inputs=[t.upper()*k+t*(o.n-k) for t in 'xy' for k in range(o.n+1)]
    ans={}
    for w in inputs:
        t=w[0].lower()
        # Permuting the signs in a run only introduces compensating common shifts.
        letters=w[::-1] if o.independent else w
        ans[w]=check_signed(t,letters,o.independent,o.all_planes)
    print(json.dumps(ans,sort_keys=True,indent=2))
