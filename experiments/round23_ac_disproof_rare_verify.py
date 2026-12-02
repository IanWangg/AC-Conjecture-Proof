"""Independent empty-product check for the two homogeneous-axis families."""
from collections import deque
from itertools import combinations
import json
from pathlib import Path
from primitive_map_pairs import LETTERS,inverse,reduce
from u_verify_voltage_phase import fold_word_arcs
from v_vertex_identification import fold_identification


def accepts(C,U,middle,allowed=None):
    # Is the identity in U middle U times the language of all C-completers?
    # Last factor is inverse-closed. Work directly with unreduced labels.
    n=len(U)//4
    size=2*n
    arcs=[]
    eps=[]
    def copy(graph,base):
        for i,w in enumerate(graph):
            if w>=0:arcs.append((base+i//4,i%4,base+w))
    copy(U,0);copy(U,n)
    v=0
    for j,c in enumerate(middle):
        target=n if j+1==len(middle) else size
        if target==size:size+=1
        arcs.append((v,LETTERS.index(c),target));v=target
    if allowed is not None:
        # The whole unreduced U-middle-U path starts and ends at the cover base.
        # Both factors and middle lie in the underlying covered subgroup.
        edges=[[] for _ in range(size)]
        for x,c,y in arcs:edges[x].append((c,y))
        pairs=[(0,0)]
        names={pairs[0]:0}
        product_arcs=[]
        for i,(x,h) in enumerate(pairs):
            for c,y in edges[x]:
                g=allowed[4*h+c]
                if g<0:continue
                pair=y,g
                if pair not in names:
                    names[pair]=len(pairs)
                    pairs.append(pair)
                product_arcs.append((i,c,names[pair]))
        if (n,0) not in names:return False
        n=names[n,0]
        arcs=product_arcs
        size=len(pairs)
    m=len(C)//4
    first=size;last=size+m
    copy(C,first);copy(C,last);size+=2*m
    eps.append((n,first))
    for a,b in combinations(range(m),2):
        if fold_identification(C,a,b)[0]==(0,0,0,0):
            eps.extend(((first+a,last+b),(first+b,last+a)))
    incoming=[[[] for _ in range(4)] for _ in range(size)]
    outgoing=[[[] for _ in range(4)] for _ in range(size)]
    for a,c,b in arcs:
        incoming[b][c].append(a);outgoing[a][c].append(b)
    front=[set() for _ in range(size)]
    back=[set() for _ in range(size)]
    pending=deque()
    def add(a,b):
        if b not in front[a]:
            front[a].add(b);back[b].add(a);pending.append((a,b))
    for v in range(size):add(v,v)
    for a,b in eps:add(a,b)
    while pending:
        a,b=pending.popleft()
        if a==0 and b==last:return True
        for c in range(4):
            for u in incoming[a][c]:
                for v in outgoing[b][c^1]:add(u,v)
        for u in tuple(back[a]):add(u,b)
        for v in tuple(front[b]):add(a,v)
    return False


def verify():
    fold=lambda words:tuple(fold_word_arcs(words))
    assert accepts(fold(['x','yy']),fold(['x']),'xyX')
    path=Path(__file__).resolve().parents[1]/'results/round23_ac_disproof_rare.json'
    receipt=json.loads(path.read_text())
    for axis,z,power,h in [('x','y',-4,3),('y','x',3,-4)]:
        S=(z.upper() if power<0 else z)*abs(power)
        A,B=S,axis+S+axis.upper()
        # Alternative transversal of the same four cosets, using inverse generators.
        reps=['',inverse(A),inverse(B),inverse(B)+inverse(A)]
        kernel=[reduce(q+g+inverse(reps[i^k]))
                for i,q in enumerate(reps) for k,g in [(1,A),(2,B)]]
        R=axis+z+axis.upper()
        W=reduce((R*h if h>0 else inverse(R)*(-h))+S)
        for i,d in enumerate(reps):
            def conj(t,w):return reduce(t+w+inverse(t))
            pre=conj(d,W)
            U=fold([axis,conj(z,pre),*[conj(z,j) for j in kernel]])
            word=conj(z+d,R)
            for offset in (0,1):
                moved=conj(reps[i^offset],W)
                C=fold([axis,moved,*kernel])
                item=receipt[axis][f'{i},{offset}']
                assert len(C)//4==item['enlarged_final_vertices'] and len(U)//4==item['stationary_factor_vertices']
                assert not accepts(C,U,word) and item['completing_word'] is None
    print('All sixteen four-coset exclusions and the positive control agree.')


if __name__=='__main__':verify()
