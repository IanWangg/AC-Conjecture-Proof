"""First-block covers from the intrinsic dihedral images of a rank-two source."""
from functools import lru_cache
from itertools import permutations,product
from math import gcd
from pathlib import Path
from round22_ac_disproof_support.verify import START,fold,pm
from v_vertex_identification import spanning

FORMS=tuple((a,b) for a,b in product(range(4),repeat=2) if gcd(gcd(a,b),4)==1 and
            (a,b)<=((-a)%4,(-b)%4))
CONTROL=('xxyyX','y')


def exponents(w):
    return (w.count('x')-w.count('X'),w.count('y')-w.count('Y'))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def dihedral_actions(words,h):
    signs=[dot(h,exponents(w))%2 for w in words]
    assert any(signs)
    # Affine maps u -> e*u + b. Two reflections have distinct centres.
    return tuple((-1,2*i if all(signs) else 0) if odd else (1,1)
                 for i,odd in enumerate(signs))


@lru_cache(None)
def schreier(words,form,h,start,p):
    actions=dihedral_actions(words,h)
    delta=[dot(form,exponents(w)) for w in words]
    queue=[(0,start)];transversal={queue[0]:''};gens=[]
    for x,u in queue:
        path=transversal[x,u]
        for w,d,(sign,shift) in zip(words,delta,actions):
            nxt=(x+d)%4,(sign*u+shift)%p
            v=pm.reduce(path+w)
            if nxt not in transversal:
                transversal[nxt]=v;queue.append(nxt)
            else:
                v=pm.reduce(v+pm.inverse(transversal[nxt]))
                if v:gens.append(v)
    return tuple(gens)


@lru_cache(None)
def chord_cover(words,form,h,start,p):
    core=fold(words);paths,chords,arc,_=spanning(core)
    generators=[paths[v]+pm.LETTERS[c]+pm.inverse(paths[w]) for v,c,w in chords]
    actions=dihedral_actions(generators,h)
    queue=[(0,0,start)];names={queue[0]:0};out=[]
    for v,x,u in queue:
        for c,w in enumerate(core[4*v:4*v+4]):
            if w<0:out.append(-1);continue
            u1=u
            if (v,c,w) in arc:
                i,d=arc[v,c,w];sign,b=actions[i]
                u1=(sign*u+(b if d==1 else -sign*b))%p
            nxt=w,(x+(1 if c%2==0 else -1)*form[c//2])%4,u1
            if nxt not in names:names[nxt]=len(queue);queue.append(nxt)
            out.append(names[nxt])
    return tuple(out)


def join_graphs(left,right,c):
    n=len(left)//4
    rows=[list(left[i:i+4]) for i in range(0,len(left),4)]
    rows.extend([[n+w if w>=0 else -1 for w in right[i:i+4]] for i in range(0,len(right),4)])
    parent=list(range(len(rows)));queue=[]
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    def insert(i,d,j):
        if rows[i][d]<0:rows[i][d]=j
        else:queue.append((rows[i][d],j))
    a=pm.LETTERS.index(c);insert(0,a,n);insert(n,a^1,0)
    while queue:
        i,j=map(root,queue.pop())
        if i==j:continue
        parent[j]=i
        for d,v in enumerate(rows[j]):
            if v>=0:insert(i,d,v)
    order=[root(0)];names={order[0]:0};answer=[]
    for i in order:
        for j in rows[i]:
            if j<0:answer.append(-1);continue
            j=root(j)
            if j not in names:names[j]=len(order);order.append(j)
            answer.append(names[j])
    return tuple(answer)


def commutator(actions,p):
    def times(a,b):
        return a[0]*b[0],(a[0]*b[1]+a[1])%p
    def inv(a):
        return a[0],(-a[0]*a[1])%p
    u,v=actions
    z=times(times(times(u,v),inv(u)),inv(v))
    assert z[0]==1
    return z[1]


def catalog(words,c,p,independent):
    generate=chord_cover if independent else schreier
    for a,b in permutations(FORMS,2):
        if (a[0]*b[1]-a[1]*b[0])%2==0:continue
        v=a[1]%2,a[0]%2
        w=b[1]%2,b[0]%2
        h,=tuple(n for n in product(range(2),repeat=2) if dot(n,v)%2 and dot(n,w)%2)
        rows=set()
        if independent:
            core=fold(words);paths,chords,_,_=spanning(core)
            loops=[paths[t]+pm.LETTERS[d]+pm.inverse(paths[u]) for t,d,u in chords]
            delta=4 if all(dot(h,exponents(s))%2 for s in loops) else 2
        else:delta=commutator(dihedral_actions(words,h),p)
        for i,j in permutations(range(p),2):
            candidate=4*(i-j) if independent else commutator(((-1,2*i),(-1,2*j)),p)
            if candidate%p not in {delta%p,(-delta)%p}:continue
            left=generate(words,a,h,i,p);right=generate(words,b,h,j,p)
            if independent:rows.add(join_graphs(left,right,c))
            else:rows.add(fold((*left,*(c+s+pm.inverse(c) for s in right))))
        for g in sorted(rows):
            yield (*a,*b,len(g)//4,*g)


def write_library(path,letter,p,independent):
    tmp=path.with_suffix('.tmp')
    with tmp.open('w') as f:
        for tag,words,c in [('C',CONTROL,'x'),('S',tuple(START),letter)]:
            for row in catalog(words,c,p,independent):
                f.write(tag+' '+' '.join(map(str,row))+'\n')
    tmp.replace(path)
