"""Test for a common conjugate of a signed positive basis in two based cores."""
from functools import lru_cache
from itertools import product
from round23_ac_disproof_census import passes, join, LINES, transports


@lru_cache(1024)
def compatible(g,h):
    connected={(0,0)}
    todo=[(0,0)]
    for i,j in todo:
        for c in range(4):
            nxt=g[4*i+c],h[4*j+c]
            if min(nxt)>=0 and nxt not in connected:
                todo.append(nxt)
                connected.add(nxt)
    offset=len(g)//4
    both=g+tuple(v+offset if v>=0 else -1 for v in h)
    for x,y in product((0,1),(2,3)):
        start=tuple(tuple((i,j) for i,j in enumerate(both[c::4]) if j>=0) for c in (x,y))
        queue=[start]
        seen={start}
        for a,b in queue:
            left={i for i,j in a if i==j}
            right={i for i,j in b if i==j}
            if any((i in left and j+offset in right) or (i in right and j+offset in left)
                   for i,j in connected):
                return True
            if not a or not b:
                continue
            d=dict(b)
            ab=tuple((i,d[j]) for i,j in a if j in d)
            for state in ((a,ab),(ab,b)):
                if state not in seen:
                    queue.append(state)
                    seen.add(state)
    return False


@lru_cache(2048)
def exact_last(k,blocks):
    if not passes(k,blocks,len(blocks)):
        return False
    for pair,_ in transports(blocks[0]):
        if pair[0]>pair[1]:
            continue
        for lines in LINES:
            if len(blocks)==1:
                if compatible(*(join(k,(t,),(line,)) for t,line in zip(pair,lines))):
                    return True
            elif exact_last(join(k,pair,lines),blocks[1:]):
                return True
    return False
