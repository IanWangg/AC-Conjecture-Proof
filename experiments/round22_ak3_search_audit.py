"""Independent Aut(F2) test by fixing the abelian marking of the ordered rows."""
from pathlib import Path
from functools import lru_cache
from itertools import product
from collections import Counter,defaultdict
import json,sys,subprocess
from elementary_verify import reduce,inverse
from round01_ak3_archive import cyclic_key
def vector(w):
    return (w.count('x')-w.count('X'),w.count('y')-w.count('Y'))
def images(words,a,b):
    table=str.maketrans({'x':a,'X':inverse(a),'y':b,'Y':inverse(b)})
    return tuple(cyclic_key_oriented(reduce(w.translate(table))) for w in words)
def cyclic_key_oriented(w):
    while len(w)>1 and w[0]==w[-1].swapcase(): w=w[1:-1]
    return w
def power(g,n):
    return (g if n>=0 else g.upper())*abs(n)
def frame(p):
    a,b=vector(p[0])
    while b:
        q=a//b
        p=images(p,'y','x'+power('y',-q))
        a,b=b,a-q*b
    assert abs(a)==1
    if a<0: p=images(p,'X','y')
    c,d=vector(p[1])
    assert abs(d)==1
    p=images(p,'x',power('x',-c*d)+power('y',d))
    assert list(map(vector,p))==[(1,0),(0,1)]
    return p
def orbit(p):
    for a,b in [('x','y'),('y','x')]:
        for u,v in product((a,a.upper()),(b,b.upper())):
            im=images(p,u,v)
            yield tuple(sorted(map(cyclic_key,im)))
def signature(p):
    return min(orbit(frame(p)))
def load(path):
    return {tuple(s.split()) for s in path.read_text().splitlines()}
def hist(rows):
    return dict(sorted(Counter(len(a)+len(b) for a,b in rows).items()))
w=Path(sys.argv[1])
f=set().union(*(load(p) for p in w.glob('f[0-9]*.tsv')))
r=set().union(*(load(p) for p in w.glob('r[0-9]*.tsv')))
assert signature(('x','y'))==signature(('xy','y'))
assert signature(('xxyXYY','xxxxYxYxYXY'))==signature(images(('xxyXYY','xxxxYxYxYXY'),'xy','y'))
def write(name,data):
    p=w/(name+'.tsv')
    p.write_text(''.join(a+'\t'+b+'\n' for a,b in sorted(data)))
    return p
native=json.loads(subprocess.check_output([w/'ambient',write('forward',f),write('backward',r)]))
fr={p:signature(p) for p in f}
rr={p:signature(p) for p in r}
rev=set(rr.values())
hits=sum(s in rev for s in fr.values())
assert (hits,len(rev),len(set(fr.values())))==(native['matching_forward_rows'],native['archive_classes'],native['forward_classes'])
# In the homologically fixed frame, compare one exact signed cyclic row;
# use both row orders and all compatible signed alphabet permutations.
idx=defaultdict(dict)
for p,s in sorted(rr.items()):
    for a,b in orbit(s):
        for u,v in [(a,b),(b,a)]: idx[u].setdefault(len(v),p)
best=[]
for p,s in sorted(fr.items()):
    if sum(map(len,p))<=33: continue
    for u,v in [s,s[::-1]]:
        for k,t in idx.get(u,{}).items():
            best.append((abs(k-len(v)),-len(u),p,t,u))
    if len(best)>500: best=sorted(best)[:10]
print(json.dumps(dict(forward=hist(f),backward=hist(r),archive=len(load(w/'known.tsv')),direct=len(f&r),
                      signed=len({min(orbit(p)) for p in f}&{min(orbit(p)) for p in r}),ambient=native,
                      independent_matches=hits,closest=sorted(set(best))[:5],
                      stats=[json.loads(p.read_text()) for p in sorted(w.glob('stats*.json'))],
                      controls=json.loads((w/'control.json').read_text())),indent=2))
