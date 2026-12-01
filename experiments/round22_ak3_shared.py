"""Lift a concrete ordered sphere factorization when all repeated row classes agree."""
import json
from itertools import product
from io import BytesIO
from round21_ak3_four_products_verify import receivers,signed_expansion,census
from round19_ak3_three_products_replay import (StrictPath,inverse,reduce,conjugate,conjugator,
    cyclic,primitive_cyclic_word,replay,normalize_pair,primitive_to_basis,spherical_factors)
from free_waypoint_search import conj_ops

def necklace(w):
    w=cyclic(w)
    return min((w[i:]+w[:i] for i in range(len(w))),default='')

def tree(mode,first,signs):
    rows=[(0,), (1,)]
    for step,(i,s) in enumerate(zip(receivers(mode,first),signs)):
        rows[i]=(step,rows[i],rows[1-i],s)
    return rows[i]

def inspect(source,mode,first,signs,factors):
    data=[[] for _ in signs]
    terms=iter(factors)
    def read(node,direction):
        if len(node)==1:
            w=next(terms)
            assert necklace(w)==necklace(source[node[0]] if direction==1 else inverse(source[node[0]]))
            return w
        n,l,r,s=node
        if direction==1:
            a,b=read(l,1),read(r,s)
        else:
            b,a=inverse(read(r,-s)),inverse(read(l,-1))
        combined=reduce(a+b)
        data[n].append((necklace(combined),a,b))
        return combined if direction==1 else inverse(combined)
    out=read(tree(mode,first,signs),1)
    assert next(terms,None) is None and primitive_cyclic_word(cyclic(out))
    return data

def lift(source,mode,first,signs,data):
    if any(len({v[0] for v in layer})>1 for layer in data):return None
    path=StrictPath(source,BytesIO())
    for i,s,layer in zip(receivers(mode,first),signs,data):
        _,a,b=layer[0]
        path.extend(conj_ops(i,conjugator(path.rows[i],a)))
        donor=path.rows[1-i]
        path.factor(i,1-i,s,conjugator(donor if s==1 else inverse(donor),b))
        assert path.rows[i]==reduce(a+b)
    primitive_at=path.total
    assert primitive_cyclic_word(cyclic(path.rows[i]))
    pair=(cyclic(path.rows[i]),cyclic(path.rows[1-i]))
    path.extend(normalize_pair(tuple(path.rows),pair))
    path.extend(primitive_to_basis(pair))
    proof=dict(format='ordinary-ac-elementary-v1',start=list(source),target=path.rows,
               moves=[json.loads(v) for v in path.sink.getvalue().splitlines()[1:]])
    return dict(primitive_at=primitive_at,certificate=proof,replay=replay(proof))

def reorder(labels,terms,target):
    labels=list(labels);terms=list(terms)
    for i,c in enumerate(target):
        j=labels.index(c,i)
        while j>i:
            a,b=terms[j-1:j+1]
            left=conjugate(b,a);right=conjugate(a,inverse(b))
            terms[j-1:j+1]=(left,a) if len(left)+len(a)<len(right)+len(b) else (b,right)
            labels[j-1:j+1]=reversed(labels[j-1:j+1]);j-=1
    return terms

def audit(source,mode,entry,witness):
    first=entry['first_receiver']
    old=signed_expansion(mode,first,entry['signs'])
    if isinstance(witness,list):
        factors=witness
        assert len(factors)==len(entry['boundary']) and not reduce(''.join(factors))
        for a,b in zip(entry['boundary'],factors):conjugator(a,b)
    else:factors=spherical_factors(entry['boundary'],witness)
    checks=[]
    for signs in product((-1,1),repeat=len(mode)+1):
        word=signed_expansion(mode,first,signs)
        if census(word)!=census(old):continue
        ordered=reorder(old,factors[:-1],word)
        assert reduce(''.join(ordered)+factors[-1])==''
        layers=inspect(source,mode,first,signs,ordered)
        result=lift(source,mode,first,signs,layers)
        checks.append(dict(signs=signs,distinct_classes=[len({v[0] for v in vs}) for vs in layers],
                           initial_classes=sorted({v[0] for v in layers[0]}),lift=result))
    return checks
