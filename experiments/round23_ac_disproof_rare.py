"""Four double-coset tests after a lone inverse conjugation."""
from itertools import combinations
import json
from round23_ac_disproof_axis import MARKS,fold,spanning,graphs,graph_basis,pm


def rose_pairs(core):
    paths=spanning(core)[0]
    generators=graph_basis(core)
    assert len(generators)>=2
    return [(a,b) for a,b in combinations(paths,2)
            if fold([*generators,paths[a]+pm.inverse(paths[b])])==graphs.ROSE]


def completion(C,U,b,allowed=None):
    if allowed is None:allowed=graphs.ROSE
    if C==graphs.ROSE:return b
    switches=rose_pairs(C)
    n=len(U)//4
    # NFA for U b U, followed by epsilon saturation for free reduction.
    edges=[[] for _ in range(n*2)]
    for offset in (0,n):
        for v in range(n):
            for i,d in enumerate(U[4*v:4*v+4]):
                if d>=0:edges[offset+v].append((i,offset+d))
    at=0
    for i,ch in enumerate(b):
        end=n if i==len(b)-1 else len(edges)
        if end==len(edges):edges.append([])
        edges[at].append((pm.LETTERS.index(ch),end))
        at=end
    eps=[{v} for v in range(len(edges))]
    while True:
        changed=False
        for i in range(len(edges)):
            extra=set()
            for j in eps[i]:extra.update(eps[j])
            for c,j in edges[i]:
                for h in eps[j]:
                    for d,k in edges[h]:
                        if d==(c^1):extra.add(k)
            old=len(eps[i])
            eps[i].update(extra)
            changed|=old!=len(eps[i])
        if not changed:break
    start=(0,0,0,-1,0)
    q=[start]
    paths={start:''}
    for used,i,j,last,h in q:
        w=paths[used,i,j,last,h]
        if used and i==0 and n in eps[j] and h==0:
            assert fold([*graph_basis(C),w])==graphs.ROSE
            return w
        moves=[]
        if not used:
            for a,d in switches:
                if a==i:moves.append(((1,d,j,last,h),''))
                if d==i:moves.append(((1,a,j,last,h),''))
        for s in eps[j]:
            for c,k in edges[s]:
                d=C[4*i+c]
                e=allowed[4*h+c]
                if min(d,e)>=0 and c!=(last^1):moves.append(((used,d,k,c,e),pm.LETTERS[c]))
        for target,ch in moves:
            if target not in paths:
                paths[target]=w+ch
                q.append(target)
    return None


def data(axis):
    z='y' if axis=='x' else 'x'
    t,S,r=MARKS[axis][0]
    R=pm.reduce(z.upper()+r+z)
    W=pm.reduce((R*3 if axis=='x' else pm.inverse(R)*4)+S)
    generators=(S,t+S+t.upper())
    queue=[0]
    reps={0:''}
    kernel=[]
    for i in queue:
        for bit,g in zip((1,2),generators):
            j=i^bit
            path=pm.reduce(reps[i]+g)
            if j not in reps:
                reps[j]=path
                queue.append(j)
            else:kernel.append(pm.reduce(path+pm.inverse(reps[j])))
    rows={}
    for i,d in sorted(reps.items()):
        pre=pm.reduce(d+W+pm.inverse(d))
        U=fold([t,z+pre+z.upper(),*[z+j+z.upper() for j in kernel]])
        b=pm.reduce(z+d+R+pm.inverse(d)+z.upper())
        for offset in (0,1):
            e=reps[i^offset]
            moved=pm.reduce(e+W+pm.inverse(e))
            C=fold([t,moved,*kernel])
            result=completion(C,U,b)
            assert result is None
            rows[f'{i},{offset}']=dict(representative=d,moved_representative=e,
                         stationary_double_coset_word=b,enlarged_final_vertices=len(C)//4,
                         stationary_factor_vertices=len(U)//4,rose_pairs=len(rose_pairs(C)),
                         completing_word=result)
    return rows


def controls():
    C=fold(('x','yy'))
    U=fold(('x',))
    assert completion(C,U,'y') is not None
    # Reductions across the left and right factors of the double coset are allowed.
    assert completion(C,U,'xyX') is not None


if __name__=='__main__':
    controls()
    print(json.dumps({a:data(a) for a in 'xy'},indent=2,sort_keys=True))
