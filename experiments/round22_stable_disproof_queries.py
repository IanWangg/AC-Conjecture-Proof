"""Restore endpoint orientations and retain the largest possible outside budget."""
import sys,json,os
from functools import lru_cache
from itertools import product
from round11_stable_disproof_symbolic4 import ordinary

def layers(start):
    front={tuple(sorted(start))}
    depth={p:0 for p in front}
    for d in range(1,5):
        front={tuple(sorted(q)) for p in front for q in ordinary(p)}-depth.keys()
        depth.update({p:d for p in front})
    return depth
def main():
    source,prefix=sys.argv[1:]
    outside=18-int(os.getenv("AC_INTERVAL_WIDTH","9"))
    endpoints=[layers(('xxxYYYY','xyxYXY')),layers(('x','y'))]
    maps=[]
    for swap,ix,iy in product(range(2),repeat=3):
        x,y=('y','x') if swap else ('x','y')
        if ix:x=x.upper()
        if iy:y=y.upper()
        maps.append(str.maketrans('xXyY',x+x.swapcase()+y+y.swapcase()))
    @lru_cache(50000)
    def orientations(a,b):
        out=[]
        for k,m in enumerate(maps):
            s=tuple(sorted((a.translate(m),b.translate(m))))
            for i,e in enumerate(endpoints):
                if s in e:out.append((1-i,k,outside-e[s]))
        return out
    queries=[{},{}]
    for line in open(source):
        a,b,u,v=line.split()
        for i,k,n in orientations(a,b):
            p=tuple(sorted((u.translate(maps[k]),v.translate(maps[k]))))
            queries[i][p]=max(queries[i].get(p,0),n)
    for i,which in enumerate(('ak','basis')):
        with open(prefix+'-'+which+'.txt','w') as out:
            for (u,v),n in sorted(queries[i].items()):print(n,u,v,file=out)
    print(json.dumps(dict(queries=list(map(len,queries)),short_endpoint_balls=list(map(len,endpoints)))))
if __name__=='__main__':main()
