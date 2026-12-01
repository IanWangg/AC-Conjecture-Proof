"""Erase z and allow all independent conjugations in PSL(2,5). Each row keeps its conjugacy class."""
import sys
from functools import lru_cache
from itertools import product

def compose(a,b):
    return tuple(a[i] for i in b)

def projective(a,b,c,d):
    values=[]
    for t in range(6):
        x,y=(1,0) if t==5 else (t,1)
        den=(c*x+d*y)%5
        values.append((a*x+b*y)*pow(den,-1,5)%5 if den else 5)
    return tuple(values)

class Classes:
    def __init__(self):
        x,y=projective(1,1,0,1),projective(1,0,-1,1)
        one=tuple(range(6));members=[one];seen={one}
        for u in members:
            for v in (x,y):
                w=compose(u,v)
                if w not in seen:members.append(w);seen.add(w)
        assert len(members)==60
        inv={u:tuple(u.index(j) for j in one) for u in members}
        name={};orbits=[]
        for u in members:
            if u in name:continue
            orbit={compose(compose(v,u),inv[v]) for v in members};i=len(orbits)
            orbits.append(orbit);name.update(dict.fromkeys(orbit,i))
        self.inv=[name[inv[next(iter(c))]] for c in orbits]
        self.table=[[{name[compose(u,v)] for v in h for u in (next(iter(g)),)} for h in orbits] for g in orbits]
        def evaluate(w):
            t=one
            for c in w:
                val=x if c.lower()=='x' else y;t=compose(t,inv[val] if c.isupper() else val)
            return t
        self.start=(name[evaluate('xxxYYYY')],name[evaluate('xyxYXY')],name[one])
        self.target=(name[x],name[y],name[one])
        assert self.start[1]==name[one]
    @lru_cache(16384)
    def half(self,start,steps):
        if not steps:return frozenset((start,))
        i,j,sg=steps[-1]
        next_states=set()
        for s in self.half(start,steps[:-1]):
            out=[self.inv[s[i]]] if j==3 else self.table[s[i]][s[j] if sg==1 else self.inv[s[j]]]
            next_states.update((*s[:i],v,*s[i+1:]) for v in out)
        return frozenset(next_states)
    def fits(self,steps,perm):
        target=list(self.target)
        for i,j in enumerate(perm):target[j]=self.target[i]
        k=len(steps)//2
        back=tuple((i,j,-sg if j!=3 else sg) for i,j,sg in reversed(steps[k:]))
        return not self.half(self.start,steps[:k]).isdisjoint(self.half(tuple(target),back))

if __name__=='__main__':
    group=Classes()
    for line in sys.stdin:
        tok=line.split()
        prog=tuple((int(s[0]),int(s[1]),1 if s[2]=='p' else -1) for s in tok[:-1])
        if group.fits(prog,tuple(map(int,tok[-1]))):print(line,end='')
