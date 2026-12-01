"""Transfer earlier minimum bounds along literal one-product contacts, allowing signed markings."""
from collections import defaultdict,deque
from itertools import permutations,product
from pathlib import Path
import json
from round22_ak3_shared import necklace,inverse
def unoriented(w):return min(necklace(w),necklace(inverse(w)))
def index(a,b):return tuple(sorted((unoriented(a),unoriented(b))))
def markings():
    for x,y in permutations('xy'):
        for a,b in product((x,x.upper()),(y,y.upper())):
            yield str.maketrans('xXyY',a+a.swapcase()+b+b.swapcase())
def matches(rows):
    lookup=defaultdict(list)
    for k,pair in enumerate(rows,1):
        for chart in markings():
            a,b=[w.translate(chart) for w in pair];lookup[index(a,b)].append((k,unoriented(a),unoriented(b)))
    edges=set()
    for i,pair in enumerate(rows,1):
        for d in (0,1):
            a,b=pair[1-d],pair[d]
            for sign in [1,-1]:
                v=b if sign==1 else inverse(b)
                for p in range(len(a)):
                    for q in range(len(b)):
                        out=a[p:]+a[:p]+v[q:]+v[:q]
                        for j,u,w in lookup.get(index(out,b),[]):
                            if i!=j:edges.add((i,d,j,0 if u==unoriented(b) else 1))
    return sorted(edges)
def main():
    rows=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    edges=matches(rows)
    near=sorted({j for i,d,j,e in edges if i<=9<j})
    fixed={(i,d) for i in range(1,10) for d in (0,1)}
    for _ in range(2*len(rows)):
        old=len(fixed)
        for i,d,j,e in edges:
            if (i,d) in fixed:fixed.add((j,e))
        if len(fixed)==old:break
    print(json.dumps(dict(one_step_from_minimum=near,inherited_fixed_directions=sorted((i,d) for i,d in fixed if i>9),edges=edges)))
if __name__=='__main__':main()
