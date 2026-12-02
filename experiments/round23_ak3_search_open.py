"""Stratified signed walks for every ordinary-open six-product register entry."""
import gzip,hashlib,json,random,sys
from collections import Counter
from functools import lru_cache
from pathlib import Path
from elementary_verify import inverse,reduce
from free_waypoint_search import words_upto
from round01_ak3_archive import cyclic_word,min_rotation,pair_key
w=Path(sys.argv[1]).resolve()
raw=gzip.decompress(Path('certificates/round23_ak3_six_register.json.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()==json.load(open('results/round23_ak3_six.json'))['register_uncompressed_sha256']
entries=sorted(k for k,v in json.loads(raw).items() if v['ordinary']=='open')
assert len(entries)==10315
seeds=[l.split() for l in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
bridges=[[q for q in words_upto(d) if len(q)==d] for d in range(6)]
def rot(s,rng):
    j=rng.randrange(len(s))
    return s[j:]+s[:j]
@lru_cache(65536)
def exp(w):
    return (w.count('x')-w.count('X'),w.count('y')-w.count('Y'))
args=sys.argv[2:]
rescue=args[:1]==['rescue']
if rescue:args=args[1:]
trace=tuple(args[:2]) if args else None
missing=json.load(open(w/'open-result.json'))['labels'] if rescue else {}
tag='rescue' if rescue else 'open'
def step(u,v,q,rng):
    global latest
    a,b=rot(u,rng),rot(v,rng)
    if trace: latest=(a,b,q)
    return min_rotation(cyclic_word(reduce(a+q+b+inverse(q))))
for shard in range(128):
    out=w/f'{tag}-{shard}.gz'
    if trace:
        if shard!=int(args[2]):continue
    elif out.exists():continue
    counts=Counter()
    kept=set()
    labels={}
    for n in range(shard,len(entries),128):
        key=entries[n];mode,row,slot,signs=key.split('/')
        a,b=seeds[int(row)-1]
        if slot=='1':a,b=b,a
        donor=b if signs[0]=='+' else inverse(b)
        rng=random.Random(230023+n)
        successes=[]
        for d in range(6):
            if rescue and missing[key][d]:
                successes.append(0);continue
            first=set();paths={}
            while len(first)<2:
                c=step(a,donor,rng.choice(bridges[d]),rng)
                if d==0 or len(c)==len(a)+len(b)+2*d:
                    first.add(c)
                    if trace:paths[c,b]=[(0,*latest)]
            beam=[(c,b) for c in sorted(first)]
            for depth,(receiver,sgn) in enumerate(zip(mode[1:]+mode[-1],signs[1:]),2):
                i=int(receiver=='B');opts={};new_paths={}
                for pair in beam:
                    u,v=pair[i],pair[1-i]
                    if sgn=='-':v=inverse(v)
                    predicted=tuple(x+y for x,y in zip(exp(u),exp(v)))
                    for k in range(24):
                        q=rng.choice(bridges[1+k%4]) if k%5==0 and not rescue else ''
                        c=step(u,v,q,rng)
                        counts['products']+=1
                        if len(c)+len(v)>(512 if rescue else 128):continue
                        assert exp(c)==predicted
                        target=(pair[0],c) if i else (c,pair[1])
                        opts[target]=len(c)+len(v)
                        if trace:new_paths[target]=paths[pair]+[(i,*latest)]
                rank=sorted(opts,key=lambda p:opts[p]+rng.random()*6)
                beam=rank[:2]+rng.sample(rank[2:],min(2,len(rank[2:])))
                counts[str(depth)]+=len(beam)
                if trace:paths=new_paths
            if trace:
                for pair in beam:
                    if pair_key(pair)==trace:
                        print(json.dumps(dict(minimum=int(row),slot=int(slot),edges=paths[pair])));raise SystemExit
            kept.update(pair_key(p) for p in beam)
            successes.append(len(beam))
        labels[key]=successes
    if trace:raise RuntimeError('missing trace')
    with gzip.open(out.with_suffix('.tmp'),'wt') as f:
        f.write(json.dumps(dict(counts=counts,labels=labels))+'\n')
        for p in sorted(kept):f.write('\t'.join(p)+'\n')
    out.with_suffix('.tmp').rename(out)
