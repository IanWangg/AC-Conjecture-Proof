"""Cyclic character covers enclosing unrestricted homogeneous initial runs."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
from round22_ac_disproof_support.verify import fold, START, pm, graph_basis
from v_vertex_identification import spanning
from round23_ac_disproof_census import graphs, passes

# Spanning-tree generators in the repository's marked order, and integral heights.
MARKS={'x':(('x','YYYY','yxyXY'),(1,-3,1)),
       'y':(('y','xxx','xyxYX'),(1,4,1))}


@lru_cache(None)
def axis_core(axis,modulus):
    over=fold([*START,axis])
    basis,heights=MARKS[axis]
    assert tuple(graph_basis(over))==basis
    _,_,arcs,coordinates=spanning(over)
    def height(w):
        return sum(a*b for a,b in zip(heights,coordinates(w)))
    assert [height(w) for w in (*START,axis)]==[0,0,1]
    queue=[(0,0)]
    ids={queue[0]:0}
    result=[]
    for v,z in queue:
        for c,t in enumerate(over[4*v:4*v+4]):
            if t<0:
                result.append(-1)
                continue
            delta=0
            if (v,c,t) in arcs:
                i,sign=arcs[v,c,t]
                delta=heights[i]*sign
            nxt=t,(z+delta)%modulus
            if nxt not in ids:
                ids[nxt]=len(queue)
                queue.append(nxt)
            result.append(ids[nxt])
    # Independent word-level transversal, using the integral heights above.
    words=[axis*i+w+axis.upper()*((i+h)%modulus)
           for i in range(modulus) for w,h in zip(basis,heights)]
    assert tuple(result)==fold(words)
    return tuple(result)


def primitive(k):
    for x,y in product((0,1),(2,3)):
        initial=tuple(tuple((i,j) for i,j in enumerate(k[c::4]) if j>=0) for c in (x,y))
        todo=[initial]
        seen={initial}
        for a,b in todo:
            if any(i==j for m in (a,b) for i,j in m):
                return True
            if not a or not b:
                continue
            d=dict(a)
            ba=tuple((i,d[j]) for i,j in b if j in d)
            for state in ((ba,b),(a,ba)):
                if state not in seen:
                    todo.append(state)
                    seen.add(state)
    return False


def fiber_completion(core,donor):
    # A gapless completing word is the difference of two paths in the based fiber product.
    from itertools import combinations
    paths=spanning(core)[0]
    bs=graph_basis(core)
    assert len(bs)>=2
    q=[(0,0)]
    seen=set(q)
    for v,w in q:
        for i in range(4):
            nxt=core[4*v+i],donor[4*w+i]
            if min(nxt)>=0 and nxt not in seen:seen.add(nxt);q.append(nxt)
    for (v,w),(a,b) in combinations(q,2):
        if v!=a and w==b:
            rep=pm.reduce(paths[v]+pm.inverse(paths[a]))
            if fold([*bs,rep])==graphs.ROSE:return True
    return False


def run():
    from round11_three_conjugations import completing_conjugate
    from round19_ac_disproof_four_conjugations import primitive_test
    assert primitive(graphs.ROSE) and primitive_test(graphs.ROSE)[0]
    assert fiber_completion(fold(('xx','y')),graphs.ROSE)
    out={}
    for a,q in [('x',3),('y',2)]:
        k=axis_core(a,q)
        over=fold([*START,a])
        primary=primitive_test(k)
        assert not primary[0] and not primitive(k)
        row={'basis':MARKS[a][0],'heights':MARKS[a][1],'modulus':q,
             'cover_vertices':len(k)//4,'primitive':False,'other_letters':{}}
        for c in ('yY' if a=='x' else 'xX'):
            result=completing_conjugate(over,c,k)
            conjugate=fold([c+w+pm.inverse(c) for w in graph_basis(k)])
            assert fiber_completion(over,conjugate)==(result['completing_word'] is not None)
            row['other_letters'][c]=result
        z='y' if a=='x' else 'x'
        period=4 if a=='x' else 3
        row['power_residues']={}
        for n in range(1,period):
            c=z*n
            result=completing_conjugate(over,c,k)
            D=fold([c+w+pm.inverse(c) for w in graph_basis(k)])
            assert fiber_completion(over,D)==(result['completing_word'] is not None)==(n==period-1)
            row['power_residues'][n]=result
        out[a]=row
    return out


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
