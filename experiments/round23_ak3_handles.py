"""Pair inverse occurrences of a shared intermediate row and turn the pair into a handle."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations
from round23_ak3_six import universe
from round21_ak3_four_products_verify import receivers

@lru_cache(None)
def compressed(mode,first,signs):
    tree=[0,1]
    for j,(r,s) in enumerate(zip(receivers(mode,first),signs)):
        tree[r]=(j,tree[r],tree[1-r],s)
    leaves=[];by=defaultdict(list)
    def visit(t,d):
        if isinstance(t,int):leaves.append((t,d));return
        j,a,b,sg=t;start=len(leaves)
        # The oriented multiset suffices. Preserve intervals of ancestry.
        visit(a,d);visit(b,d*sg)
        by[j,d].append(frozenset(range(start,len(leaves))))
    visit(tree[r],1)
    pairs=set()
    for j in range(len(signs)):
        for a in by[j,1]:
            for b in by[j,-1]:
                assert a.isdisjoint(b);pairs.add(a|b)
    out=set();level={frozenset()}
    for genus in (1,2,3):
        level={u|v for u in level for v in pairs if u.isdisjoint(v)}
        for removed in level:
            counts=Counter(t for k,t in enumerate(leaves) if k not in removed)
            out.add((genus,)+tuple(counts[i,d] for i in (0,1) for d in (1,-1)))
    return sorted(out)
def profiles():
    groups={}
    for q,labels in universe().items():
        a,b,p,_,_=q.split()
        for m,r,i,f,sgs in labels:
            for sg in sgs:
                for g,x,X,y,Y in compressed(m,f,tuple(1 if t=='+' else -1 for t in sg)):
                    # q has already identified simultaneous inversion of every boundary.
                    # Total face budgets plus the signed rim recover the oriented excess.
                    key=' '.join(map(str,(a,b,p,x+X,y+Y,g)))
                    groups.setdefault(key,[]).append([m,r,f,sg])
    return groups
if __name__=='__main__':
    z=profiles();print(len(z),Counter((int(q.split()[-1]),sum(map(int,q.split()[3:5]))) for q in z))
