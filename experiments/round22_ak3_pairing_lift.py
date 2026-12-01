"""Recover literal factors by cutting cross-cuff bands of a planar pairing."""
from round22_ak3_shared import reduce,conjugate,conjugator,reorder
from round22_ak3_lifted import planar
def factors(words,mate):
    letters=''.join(words);assert len(mate)==len(letters) and all(mate[j]==i and letters[i]==letters[j].swapcase() for i,j in enumerate(mate))
    assert planar(words,mate)
    start=[];offset=0
    for w in words:start.append(list(range(offset,offset+len(w))));offset+=len(w)
    def read(s):return ''.join(letters[i] for i in s)
    def cut(cuffs):
        which={p:j for j,s in enumerate(cuffs) for p in s}
        edge=next(((p,q) for p,q in enumerate(mate) if p in which and q in which and which[p]!=which[q]),None)
        if not edge:
            assert all(not reduce(read(s)) for s in cuffs)
            return ['']*len(cuffs)
        p,q=edge;i,j=which[p],which[q];u,v=cuffs[i],cuffs[j];a,b=u.index(p),v.index(q)
        left=u[a+1:]+u[:a];right=v[b+1:]+v[:b]
        order=[k for k in range(len(cuffs)) if k not in (i,j)]
        terms=cut([cuffs[k] for k in order]+[left+right])
        x,y=read(left+[p]),read([q]+right);g=conjugator(x+y,terms.pop())
        return reorder(order+[i,j],terms+[conjugate(x,g),conjugate(y,g)],list(range(len(cuffs))))
    out=cut(start)
    assert not reduce(''.join(out))
    for w,a in zip(words,out):conjugator(w,a)
    return out
