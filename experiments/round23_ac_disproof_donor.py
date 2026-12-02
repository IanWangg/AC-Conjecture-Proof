"""Determine the intrinsic free factor of a lone opposite-axis donor."""
from itertools import combinations
import json
from round23_ac_disproof_axis import MARKS, START, fold, graph_basis, graphs, pm, spanning
from v_vertex_identification import fold_identification
from elementary_verify import replay
from round06_stable_proof_strict_escape import StrictPath


def intrinsic(over,word):
    arcs=spanning(over)[2]
    v=0
    result=[]
    for ch in word:
        c=pm.LETTERS.index(ch)
        b=over[4*v+c]
        assert b>=0
        if (v,c,b) in arcs:
            i,sign=arcs[v,c,b]
            token='tsr'[i]
            token=token if sign>0 else token.upper()
            if result and result[-1]==token.swapcase():result.pop()
            else:result.append(token)
        v=b
    assert not v
    return ''.join(result)


def language_check(B,D,E):
    # Look for a freely reduced completion read in D but outside E.
    # A failed E transition enters a permanent rejecting sink.
    rose_pairs={v:[] for v in range(len(B)//4)}
    for a,b in combinations(rose_pairs,2):
        if fold_identification(B,a,b)[0]==graphs.ROSE:
            rose_pairs[a].append(b)
            rose_pairs[b].append(a)
    q=[(0,0,0,-1,False)]
    seen=set(q)
    for a,b,e,last,used in q:
        if used and a==b==0 and e!=0:return False
        nxt=[]
        if not used:
            nxt.extend((v,b,e,last,True) for v in rose_pairs[a])
        for i in range(4):
            x,y=B[4*a+i],D[4*b+i]
            if min(x,y)>=0 and i!=last^1:
                nxt.append((x,y,E[4*e+i] if e>=0 else -1,i,used))
        for state in nxt:
            if state not in seen:q.append(state);seen.add(state)
    return True


def donor_factor(a,c):
    t,s,r=MARKS[a][0]
    B=fold([t,s,r])
    D=fold([c+w+c.swapcase() for w in (t,s,r)])
    E=fold([c+w+c.swapcase() for w in (s,r)])
    paths={(0,0):''}
    q=[(0,0)]
    gens=set()
    def image(w):
        return intrinsic(B,pm.reduce(c.swapcase()+w+c))
    for v,w in q:
        for i,ch in enumerate(pm.LETTERS):
            nxt=B[4*v+i],D[4*w+i]
            if min(nxt)<0:continue
            path=paths[v,w]+ch
            if nxt not in paths:paths[nxt]=path;q.append(nxt)
            else:
                word=image(pm.reduce(path+pm.inverse(paths[nxt])))
                if word:gens.add(word)
    reps=set()
    bpaths=spanning(B)[0]
    for v,w in q:
        for h,j in q:
            if w!=j or v==h:continue
            if fold([t,s,r,bpaths[v]+pm.inverse(bpaths[h])])==graphs.ROSE:
                reps.add(image(pm.reduce(paths[v,w]+pm.inverse(paths[h,j]))))
    contained=all('t' not in word.lower() for word in gens|reps)
    assert language_check(B,D,E)==contained
    return dict(intersection_generators=sorted(gens),double_coset_representatives=sorted(reps),
                contained_in_sr=contained)


def control(a):
    t,s,r=MARKS[a][0]
    moves=[]
    def conj(i,letter):moves.append(dict(op='conjugate',i=i,g=letter))
    def left_inverse():
        moves.extend([dict(op='invert',i=0),dict(op='multiply',i=0,j=1),dict(op='invert',i=0)])
    if a=='x':
        conj(1,'x');conj(1,'x')
        left_inverse();conj(1,'X');left_inverse();conj(1,'X');left_inverse()
        target=[pm.reduce(r*3+s),START[1]]
    else:
        left_inverse()
        for _ in range(3):conj(1,'y');left_inverse()
        for _ in range(4):conj(0,'Y')
        target=[pm.reduce(pm.inverse(r)*4+s),pm.reduce('yyy'+START[1]+'YYY')]
    cert=dict(format='ordinary-ac-elementary-v1',start=list(START),target=target,moves=moves)
    checked=replay(cert)
    path=StrictPath(cert['start'])
    path.extend(moves)
    assert path.rows==target
    c='Y' if a=='x' else 'X'
    donor=target[0]
    assert fold([*MARKS[a][0],c+donor+c.swapcase()])==graphs.ROSE
    proper=fold([a,target[1],c+donor+c.swapcase()])
    assert proper!=graphs.ROSE
    return dict(ledger=cert,replay=checked,strict_endpoint=path.rows,
                actual_axis_overgroup_vertices=len(proper)//4)


if __name__=='__main__':
    data={}
    for a in 'xy':
        row={c:donor_factor(a,c) for c in ('yY' if a=='x' else 'xX')}
        assert row['Y' if a=='x' else 'X']['contained_in_sr']
        assert not row['y' if a=='x' else 'x']['contained_in_sr']
        data[a]=dict(languages=row,control=control(a))
    print(json.dumps(data,sort_keys=True,indent=2))
