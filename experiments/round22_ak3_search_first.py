"""Independent contact-free length-four first products from literal minimum 7."""
from itertools import product
from pathlib import Path
from free_waypoint_search import canonical
import sys,json
a,b=Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[6].split()
rows=set()
for letters in product('xyXY',repeat=4):
    q=''.join(letters)
    if any(c==d.swapcase() for c,d in zip(q,q[1:])): continue
    for i in range(len(a)):
        u=a[i:]+a[:i]
        if u[-1]==q[0].swapcase() or u[0]==q[0]: continue
        for orient in (b,b[::-1].swapcase()):
            for j in range(len(b)):
                v=orient[j:]+orient[:j]
                if v[0]==q[-1].swapcase() or v[-1]==q[-1]: continue
                rows.add(canonical(u+q+v+q[::-1].swapcase()))
import hashlib
digest=hashlib.sha256(('\n'.join(sorted(rows))+'\n').encode()).hexdigest()
print(json.dumps(dict(count=len(rows),sha256=digest)))
