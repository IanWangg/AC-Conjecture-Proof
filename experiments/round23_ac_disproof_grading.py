"""Recover the signed homogeneous conjugation count from the final based subgroup."""
from collections import Counter
import json
from round23_ac_disproof_axis import MARKS,fold,graph_basis,pm,spanning
from round22_ac_disproof_support.verify import START
from elementary_verify import replay
from round06_stable_proof_strict_escape import StrictPath


def sparse(x):
    return {i:a for i,a in sorted(x.items()) if a}


def mul(a,b):
    out=Counter()
    for i,x in a.items():
        for j,y in b.items():out[i+j]+=x*y
    return sparse(out)


def diff(a,b):
    res=Counter(a);res.subtract(b);return sparse(res)


def exterior(a,b):
    return [diff(mul(a[i],b[j]),mul(a[j],b[i])) for i,j in ((0,1),(0,2),(1,2))]


def projected_chain(graph,arcs,heights,w):
    chain=[Counter() for _ in heights];h=0;v=0
    for s in w:
        c=pm.LETTERS.index(s);u=graph[4*v+c];assert u>=0
        if (v,c,u) in arcs:
            j,sign=arcs[v,c,u]
            if sign<0:h-=heights[j]
            chain[j][h]+=sign
            if sign>0:h+=heights[j]
        v=u
    assert v==0 and h==0
    return list(map(sparse,chain))


def recover(t,rows):
    graph=fold([t,*START]);arcs=spanning(graph)[2];heights=MARKS[t][1]
    def wedge(pair):
        return exterior(*(projected_chain(graph,arcs,heights,w) for w in pair))
    original=wedge(START);terminal=wedge(graph_basis(fold(rows)))
    i=next(i for i,v in enumerate(original) if v)
    if not terminal[i]:return None
    shift=min(terminal[i])-min(original[i])
    for sign in (-1,1):
        if all({h+shift:sign*n for h,n in before.items()}==after
               for before,after in zip(original,terminal)):
            return shift
    return None


def control(t,a,b):
    word=lambda n:t if n>0 else t.upper()
    moves=[{'op':'conjugate','i':i,'g':word(n)} for i,n in enumerate((a,b)) for _ in range(abs(n))]
    moves.extend([{'op':'multiply','i':0,'j':1},{'op':'invert','i':1},{'op':'multiply','i':1,'j':0}])
    path=StrictPath(list(START));path.extend(moves)
    ledger={'format':'ordinary-ac-elementary-v1','start':list(START),'moves':moves,'target':path.rows}
    checked=replay(ledger);assert checked['endpoint']==path.rows
    assert recover(t,path.rows)==a+b
    return {'ledger':ledger,'replay':checked,'signed_degree':a+b}


def main():
    out={}
    for t in 'xy':
        u,v=START
        fake=pm.reduce(v+v+t+pm.inverse(v)+t.upper())
        assert recover(t,(u,fake)) is None
        # Track the same test pair in the explicit shifted (p,b) basis.
        assert diff({0:2},{1:1})=={0:2,1:-1}
        out[t]={'samples':[control(t,a,b) for a,b in ((0,0),(2,5),(-3,4),(-4,-2),(3,-3))],
                'nonunit_example':[u,fake],'determinant_coefficients':{'0':2,'1':-1}}
    print(json.dumps(out,sort_keys=True,indent=2))


if __name__=='__main__':main()
