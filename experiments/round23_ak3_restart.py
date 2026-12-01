"""Read a pendant interval from every other coordinate present at a compulsory first exit."""
from itertools import product
from functools import lru_cache
from collections import defaultdict,Counter
from pathlib import Path
import sys
from round23_ak3_companions import data
from round23_ak3_tree_bound import parse
def ideals(sets):
    out=[]
    for z in sorted(set(map(frozenset,sets)),key=lambda z:(len(z),sorted(z))):
        if not any(x<=z for x in out):out.append(z)
    return out
def setup(base,piece):
    @lru_cache(None)
    def orbit(pos):
        queue=[pos];seen={pos}
        for q in queue:
            for c in base[q[0]]:
                if not all(c in base[v] for v in q):continue
                nxt=tuple(next(iter(base[v][c])) for v in q)
                if nxt not in seen:queue.append(nxt);seen.add(nxt)
        return seen
    @lru_cache(None)
    def options(rule,port,pre):
        out=[frozenset()]
        for mv in rule:
            for es in (mv,tuple((v,u) for u,v in mv)):
                starts=tuple(a for a,b in es if a in piece);ends=tuple(b for a,b in es if a in piece)
                if len(starts)<2:continue
                region=orbit(starts)
                if ends in region:continue
                opts=[]
                for q in region:
                    if port not in q:continue
                    other=frozenset(set(q)-{port});good=True
                    for u in other:
                        v=u
                        for c in pre:
                            if c not in base[v]:
                                if v==port and c==pre[0] and c in base[u]:v=next(iter(base[u][c]))
                                else:good=False;break
                            else:v=next(iter(base[v][c]))
                        if not good:break
                    if good:opts.append(other)
                out=ideals(s|t for s in out for t in opts)
                if not out:return []
        return out
    return options
if __name__=='__main__':
    w,ch=map(Path,sys.argv[1:3]);g,tr,pieces=data(ch,'ABAB-07-05');options=setup(g,pieces[0])
    for line in (w/'star-sample.in').read_text().splitlines()[:4]:
        _,arms=parse(line);a,b,l,r=arms[0];vs=[options(t,a,l) for t in tr[0]]
        print(l,Counter(len(x) for x in vs),Counter(len(s) for xs in vs for s in xs),flush=True)
