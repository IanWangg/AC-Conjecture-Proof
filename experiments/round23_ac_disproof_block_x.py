"""Further restriction for the one-off-axis block at residues (1,3) mod four."""
from itertools import combinations
import json
from round23_ac_disproof_axis import MARKS, axis_core, fold, graph_basis, graphs, pm
from round23_ac_disproof_block import conjugate
from round23_ac_disproof_donor import intrinsic
from round23_ac_disproof_rare import completion, rose_pairs
from round23_ac_disproof_rare_verify import accepts
from u_verify_voltage_phase import fold_word_arcs
from v_vertex_identification import fold_identification


def languages():
    t,S,r=MARKS['x'][0]
    z='y'
    R=conjugate(r,'Y')
    B=fold([t,S,r])
    C=fold([t,*[conjugate(w,z) for w in graph_basis(axis_core(t,3))]])
    D=fold([conjugate(w,'Y') for w in (t,S,r)])
    def image(w):return intrinsic(B,conjugate(w,z))
    paths={(0,0):''}
    todo=[(0,0)]
    gens=set()
    for v,w in todo:
        for c,ch in enumerate(pm.LETTERS):
            nxt=C[4*v+c],D[4*w+c]
            if min(nxt)<0:continue
            u=paths[v,w]+ch
            if nxt not in paths:paths[nxt]=u;todo.append(nxt)
            else:
                a=image(pm.reduce(u+pm.inverse(paths[nxt])))
                if a:gens.add(a)
    pairs=set(rose_pairs(C))
    reps=set()
    for (v,w),(u,h) in combinations(todo,2):
        if w==h and (min(u,v),max(u,v)) in pairs:
            a=image(pm.reduce(paths[v,w]+pm.inverse(paths[u,h])))
            reps.update((a,a[::-1].swapcase()))
    abstract=str.maketrans('sSrR','xXyY')
    assert all('t' not in w.lower() for w in gens|reps)
    assert fold([v.translate(abstract) for v in gens])==fold(['x','yxY','yyyy'])
    assert reps=={c*n for c in 'rR' for n in [1,2,3]}

    # Independent language containment: the only S-loops in the target coset
    # graph have R-residue 0, 1 or 3. In the required residue the endpoint is R^-1.
    E=tuple(fold_word_arcs([R*4,*[conjugate(S,R*i) for i in (0,1,3)]]))
    goal=0
    for ch in pm.inverse(R):goal=E[4*goal+pm.LETTERS.index(ch)];assert goal>=0
    swaps={v:[] for v in range(len(C)//4)}
    for i,j in combinations(swaps,2):
        if fold_identification(C,i,j)[0]==graphs.ROSE:swaps[i].append(j);swaps[j].append(i)
    first=(0,0,0,0,-1,False)
    states=[first];seen={first};positive=False
    for v,w,e,h,last,used in states:
        if used and v==w==0 and h==3:
            positive=True
            assert e==goal
        nxt=[]
        if not used:nxt.extend((u,w,e,h,last,True) for u in swaps[v])
        for c in range(4):
            u,b=C[4*v+c],D[4*w+c]
            if min(u,b)>=0 and c!=(last^1):
                nxt.append((u,b,E[4*e+c] if e>=0 else -1,(h+(c==2)-(c==3))%4,c,used))
        for n in nxt:
            if n not in seen:seen.add(n);states.append(n)
    assert positive
    return dict(intersection_generators=sorted(gens),representatives=sorted(reps),
                coset_target_vertices=len(E)//4,accepted_endpoint=goal,
                coset_language_states=len(seen))


def cases(independent):
    t,S,r=MARKS['x'][0];z='y';R=conjugate(r,'Y');W=pm.reduce(R*3+S)
    gs=[S,conjugate(S,R),R*4]
    reps=[]
    for i in range(8):
        letters=[s for j,s in enumerate(gs) if i>>j&1]
        reps.append(pm.inverse(''.join(letters)) if independent else ''.join(letters))
    J=[pm.reduce(d+s+pm.inverse(reps[i^(1<<j)])) for i,d in enumerate(reps) for j,s in enumerate(gs)]
    f=(lambda ws:tuple(fold_word_arcs(ws))) if independent else fold
    E=f([conjugate(w,z) for w in graph_basis(axis_core(t,6))])
    out={}
    for i,d in enumerate(reps):
        U0=[t,conjugate(W,z+d),*[conjugate(w,z) for w in J]]
        b=conjugate(R,z+d)
        for n in (0,1):
            C=f([t,conjugate(W,reps[i^n]),*J])
            for m in (0,1):
                g=z+S*m
                U=f([conjugate(w,g) for w in U0])
                middle=conjugate(b,g)
                ok=accepts(C,U,middle,E) if independent else completion(C,U,middle,E) is not None
                out[f'{i},{n},{m}']=bool(ok)
    return out


if __name__=='__main__':
    data=languages()
    C,U,E=fold(['x','yy']),fold(['x']),fold(['y','xyX'])
    assert accepts(C,U,'xyX',E) and completion(C,U,'xyX',E) is not None
    r=cases(False)
    assert r==cases(True) and not any(r.values())
    print(json.dumps(dict(donor_language=data,completion_cases=r),indent=2,sort_keys=True))
