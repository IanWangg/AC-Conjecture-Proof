"""Reach actual first bridges of length four from minimum seven; sample BAB suffixes."""
from pathlib import Path
import hashlib,json,sys,random
from collections import Counter
from free_waypoint_search import variants,words_upto
from elementary_verify import inverse,reduce
from round01_ak3_archive import cyclic_key
w=Path(sys.argv[1])
a,b=(w/'seeds.tsv').read_text().splitlines()[6].split()
bridges=[q for q in words_upto(4) if len(q)==4]
first=set()
for u in variants(a):
    for v in variants(b):
        for q in bridges:
            c=cyclic_key(reduce(u+q+v+inverse(q)))
            if len(c)==25: first.add(c)
rng=random.Random(2207)
levels=[set() for _ in range(3)]
for c in sorted(first):
    p=(c,cyclic_key(b))
    for depth,i in enumerate([1,0,1]):
        hist=[]
        for k in range(48):
            def rot(s):
                if rng.randrange(2): s=inverse(s)
                n=rng.randrange(len(s))
                return s[n:]+s[:n]
            q=rng.choice(bridges) if k%7==0 else ''
            z=cyclic_key(reduce(rot(p[i])+q+rot(p[1-i])+inverse(q)))
            if not z: continue
            candidate=(z,p[1]) if i==0 else (p[0],z)
            hist.append((len(z)+rng.random()*3,candidate))
        p=min(hist)[1]
        levels[depth].add(p)
out=sorted(set(tuple(sorted(p)) for p in levels[-1]))
(w/'seventh.tsv').write_text(''.join(a+'\t'+b+'\n' for a,b in out))
print(json.dumps(dict(first_classes=len(first),first_sha256=hashlib.sha256(("\n".join(sorted(first))+"\n").encode()).hexdigest(),budgets=[48]*3,ordered_counts=list(map(len,levels)),
                      fourth_unordered=len(out),energies=dict(sorted(Counter(len(a)+len(b) for a,b in out).items())))))
