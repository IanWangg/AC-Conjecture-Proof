"""Dihedral fibre of the two-row free basis after killing the homogeneous axis."""
from functools import lru_cache
from itertools import permutations,product
from round23_ac_disproof_axis import MARKS,fold,pm,spanning
from round23_ac_disproof_dihedral_root import FORMS,CONTROL,catalog,commutator,dihedral_actions,dot,exponents,join_graphs
from round23_ac_disproof_suffix import starting_core


def signed(c,i):
    return c*i if i>=0 else pm.inverse(c)*-i


def actions(t,h,alternative):
    (base,S,R),height=MARKS[t]
    if not alternative:
        horizontal=[signed(t,-height[1])+S,signed(t,-height[2])+R]
        return ((1,0),*dihedral_actions(horizontal,h))
    # Express the height-zero ambient slope in the S,R exponent coordinates.
    k=-4 if t=='x' else 3
    a,b=h if t=='x' else h[::-1]
    bits=((-a*(k+1)+b*k)%2,(-a+b)%2)
    assert any(bits)
    # A different affine relabelling, with inverse rotation and shifted centres.
    return ((1,0),*tuple((-1,2*(i+2) if all(bits) else 2) if bit else (1,-1)
                           for i,bit in enumerate(bits)))


@lru_cache(None)
def schreier_phase(t,q,form,h,i,p):
    words,heights=MARKS[t];maps=actions(t,h,False)
    delta=[dot(form,exponents(w)) for w in words]
    queue=[(0,0,i)];reps={queue[0]:''};loops=[]
    for ht,v,sheet in queue:
        path=reps[ht,v,sheet]
        for w,l,d,(e,g) in zip(words,heights,delta,maps):
            dest=((ht+l)%q,(v+d)%4,(e*sheet+g)%p)
            word=pm.reduce(path+w)
            if dest not in reps:reps[dest]=word;queue.append(dest)
            else:
                word=pm.reduce(word+pm.inverse(reps[dest]))
                if word:loops.append(word)
    return fold(loops)


@lru_cache(None)
def direct_phase(t,q,form,h,i,p):
    words,heights=MARKS[t];B=fold(words);arcs=spanning(B)[2]
    maps=actions(t,h,True)
    queue=[(0,0,0,i)];names={queue[0]:0};edges=[]
    for v,ht,s,b in queue:
        for c,w in enumerate(B[4*v:4*v+4]):
            if w<0:edges.append(-1);continue
            shift=0;u=b
            if (v,c,w) in arcs:
                j,sign=arcs[v,c,w]
                shift=heights[j]*sign;e,a=maps[j]
                u=(e*b+(a if sign>0 else -e*a))%p
            next_=(w,(ht+shift)%q,(s+(1 if c%2==0 else -1)*form[c//2])%4,u)
            if next_ not in names:names[next_]=len(queue);queue.append(next_)
            edges.append(names[next_])
    return tuple(edges)


def write_phase_library(path,c,p,independent,height):
    t='x' if c.lower()=='y' else 'y'
    core=starting_core(t,height,independent)
    make=direct_phase if independent else schreier_phase
    tmp=path.with_suffix('.tmp')
    with tmp.open('w') as f:
        def line(tag,row):f.write(tag+' '+' '.join(map(str,row))+'\n')
        line('B',(0,0,0,0,len(core)//4,*core))
        for row in catalog(CONTROL,'x',p,independent):line('C',row)
        for a,b in permutations(FORMS,2):
            if (a[0]*b[1]-a[1]*b[0])%2==0:continue
            va=(a[1]%2,a[0]%2);vb=(b[1]%2,b[0]%2)
            h,=tuple(n for n in product(range(2),repeat=2) if dot(n,va)%2 and dot(n,vb)%2)
            u,v=actions(t,h,independent)[1:]
            if independent:
                # A reflection-rotation commutator translates by twice
                # the rotation. Two reflections give twice their offset difference.
                d=2*(u[1]-v[1]) if u[0]==v[0] else 2*(u[1] if u[0]==1 else v[1])
            else:d=commutator((u,v),p)
            graphs=set()
            for i,j in permutations(range(p),2):
                if (4*(i-j))%p not in (d%p,(-d)%p):continue
                left=make(t,height,a,h,i,p);right=make(t,height,b,h,j,p)
                graphs.add(join_graphs(left,right,c))
            for g in sorted(graphs):line('S',(*a,*b,len(g)//4,*g))
    tmp.replace(path)
