"""Guided bidirectional strict search restricted to published ledger vertices."""
from pathlib import Path
import json
from stallings_search import apply
from elementary_verify import replay
from collections import deque
def run(file):
    p=json.loads(Path(file).read_text())
    start=tuple(p['start'])
    target=tuple(p['target'])
    v=start
    vertices={v}
    for m in p['moves']:
        v=apply(v,m)
        vertices.add(v)
    assert v==target
    moves=[{'op':'invert','i':i} for i in range(2)]
    moves += [{'op':'conjugate','i':i,'g':g} for g in 'xyXY' for i in range(2)]
    moves += [{'op':'multiply','i':i,'j':1-i} for i in range(2)]
    front={start:[]}
    back={target:[]}
    f,b=[start],[target]
    while f and b:
        reverse=len(b)<len(f)
        layer=b if reverse else f
        seen=back if reverse else front
        following=[]
        for v in layer:
            for m in moves:
                inv=m
                if reverse and m['op']=='conjugate': inv=dict(m,g=m['g'].swapcase())
                if reverse and m['op']=='multiply':
                    i=m['i']
                    w=list(v)
                    from elementary_verify import reduce,inverse
                    w[i]=reduce(w[i]+inverse(w[1-i]))
                    w=tuple(w)
                else: w=apply(v,inv)
                if w not in vertices or w in seen: continue
                seen[w]=[m]+seen[v] if reverse else seen[v]+[m]
                if w in back and w in front:
                    return replay(dict(p,moves=front[w]+back[w]))
                following.append(w)
        if reverse: b=following
        else: f=following
    raise RuntimeError('no path')
print(json.dumps({name:run('certificates/'+name+'.json') for name in
                  ['n_ak2_cyclic13','round01_ak3_archive_control']}))
