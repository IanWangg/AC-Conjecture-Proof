"""Independent stack-and-all-rotations reconstruction of twelve beam checkpoint shards."""
import gzip,hashlib,itertools,json,random,sys
from collections import Counter
from pathlib import Path
w=Path(sys.argv[1]).resolve()
seeds=[tuple(l.split()) for l in (w/'roots.tsv').read_text().splitlines()]
seeds+=[tuple(p[2]) for p in json.load(open('results/round22_ak3_search_batch.json'))['closest']]
tails=[''.join(t) for d in range(5) for t in itertools.product('xXyY',repeat=d) if all(v!=u.swapcase() for u,v in zip(t,t[1:]))]
def key(raw):
    s=[]
    for g in raw:
        if s and s[-1]==g.swapcase():s.pop()
        else:s.append(g)
    while len(s)>1 and s[0]==s[-1].swapcase():s=s[1:-1]
    a=''.join(s)
    return min((v[i:]+v[:i] for v in [a,a[::-1].swapcase()] for i in range(len(v))),default='')
def regenerate(epoch,shard):
    counts=Counter();saved=set()
    for n in range(shard,len(seeds),120):
        r=random.Random(23+119*(n+4000*epoch))
        def draw(word):
            if r.randrange(2):word=word[::-1].swapcase()
            cut=r.randrange(len(word));return word[cut:]+word[:cut]
        level=[seeds[n]];tabu=set(level)
        for d in range(1,10):
            row=(d+epoch)%2 if n>=3564 else d%2 if d<=4 else (d+epoch+n)%2
            cand={}
            for point in level:
                for k in range(36):
                    q=r.choice(tails) if k%6==0 else ''
                    out=key(draw(point[row])+q+draw(point[1-row])+q[::-1].swapcase());counts['proposed']+=1
                    p=list(point);p[row]=out;p=tuple(p);energy=sum(map(len,p))
                    if out and energy<=84 and p not in tabu:cand[p]=energy
            ordered=sorted(cand,key=lambda p:cand[p]+8*r.random())
            if not ordered:break
            level=ordered[:3]+r.sample(ordered[3:],min(3,len(ordered[3:])))
            counts[str(d)]+=len(level);tabu.update(level);saved.update(tuple(sorted(p)) for p in level)
    return counts,saved
out={}
for epoch,shard in [(0,0),(0,84),(1,85),(2,86),(3,87),(4,88),(5,119),(9,1),(23,55),(41,77),(50,111),(71,19)]:
    path=w/f'beam-{epoch}-{shard}.gz';raw=gzip.decompress(path.read_bytes());lines=raw.decode().splitlines()
    c,ps=regenerate(epoch,shard)
    assert c==json.loads(lines[0]) and sorted(ps)==[tuple(l.split()) for l in lines[1:]]
    out[path.name]=dict(count=len(ps),digest=hashlib.sha256(raw).hexdigest())
(w/'beam-independent.json').write_text(json.dumps(out))
