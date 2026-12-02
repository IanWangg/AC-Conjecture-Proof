"""Recover a signed sixth endpoint in every ordinary-open label at first distance zero."""
import gzip,hashlib,json,random,sys
from collections import Counter
from pathlib import Path
from free_waypoint_search import expand_edge,words_upto
from round07_automorphism_transport import normalize_pair
from round22_ak3_search_strict import check

w=Path(sys.argv[1]).resolve()
test=w/'signed-ledger-audit'
test.mkdir(exist_ok=True)
def inv(s):return s[::-1].swapcase()
def oriented(s):
    stack=[]
    for c in s:
        if stack and stack[-1]==c.swapcase():stack.pop()
        else:stack.append(c)
    start,end=0,len(stack)
    while end-start>1 and stack[start]==stack[end-1].swapcase():start+=1;end-=1
    t=''.join(stack[start:end])
    if not t:return ''
    return min(t[k:]+t[:k] for k in range(len(t)))
def key(p):return tuple(sorted(min(oriented(t),oriented(inv(t))) for t in p))
def rotate(s,rng):
    k=rng.randrange(len(s))
    return s[k:]+s[:k]

bridges=[[q for q in words_upto(d) if len(q)==d] for d in range(5)]
open_counts=json.load(open(w/'open-result.json'))['labels']
register=json.load(gzip.open('certificates/round23_ak3_six_register.json.gz','rt'))
labels=sorted(k for k,v in register.items() if v['ordinary']=='open')
assert set(labels)==set(open_counts)
minima=[r['certificate'] for r in json.load(gzip.open('certificates/round20_ak3_c33_minima_routes.json.gz','rt'))]
seeds=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
hist=Counter();sources=Counter();distinct=set();move_hist=Counter()
dest=w/'signed-six-ledgers.jsonl.gz'
with gzip.open(dest.with_suffix('.tmp'),'wt') as out:
    for shard in range(128):
        archive={}
        for branch in ('rescue','open'):
            with gzip.open(w/f'{branch}-{shard}.gz','rt') as f:
                next(f)
                archive[branch]={tuple(l.split()) for l in f}
        for n in range(shard,len(labels),128):
            label=labels[n];mode,row,slot,signs=label.split('/')
            a,b=seeds[int(row)-1]
            if slot=='1':a,b=b,a
            rescue=not open_counts[label][0]
            branch='rescue' if rescue else 'open'
            rng=random.Random(230023+n)
            first={}
            while len(first)<2:
                q=rng.choice(bridges[0]);u=rotate(a,rng);v=rotate(b if signs[0]=='+' else inv(b),rng)
                first[oriented(u+v),b]=[(0,u,v,q)]
            paths={t:first[t] for t in sorted(first)}
            for receiver,sign in zip(mode[1:]+mode[-1],signs[1:]):
                i=int(receiver=='B');options={}
                for pair,path in paths.items():
                    donor=pair[1-i] if sign=='+' else inv(pair[1-i])
                    for k in range(24):
                        q=rng.choice(bridges[1+k%4]) if k%5==0 and not rescue else ''
                        u,v=rotate(pair[i],rng),rotate(donor,rng)
                        product=oriented(u+q+v+inv(q))
                        if len(product)+len(donor)>(512 if rescue else 128):continue
                        target=(pair[0],product) if i else (product,pair[1])
                        options[target]=path+[(i,u,v,q)]
                ranked=sorted(options,key=lambda t:sum(map(len,t))+rng.random()*6)
                selected=ranked[:2]+rng.sample(ranked[2:],min(2,len(ranked[2:])))
                paths={t:options[t] for t in selected}
            assert len(paths)==(4 if rescue else open_counts[label][0])
            endpoint=next(iter(paths));edges=paths[endpoint];outkey=key(endpoint)
            assert outkey in archive[branch] and len(edges)==6
            proof=minima[int(row)-1]
            st=(a,b);ops=proof['moves']+normalize_pair(tuple(proof['target']),st)
            marking_moves=len(ops)
            for edge in edges:
                st,more=expand_edge(st,edge);ops+=more
            assert key(st)==outkey
            ledger=dict(proof,target=list(st),moves=ops)
            checked=check(test,ledger,w/'strict')
            assert sum(m['op']=='multiply' for m in ops[marking_moves:])==6
            digest=hashlib.sha256(json.dumps(ledger,sort_keys=True,separators=(',',':')).encode()).hexdigest()
            hist[sum(map(len,st))]+=1;move_hist[checked['moves']]+=1;distinct.add(outkey);sources[branch]+=1
            out.write(json.dumps(dict(label=label,source=branch,edges=edges,endpoint=st,strict=checked,sha256=digest),separators=(',',':'))+'\n')
dest.with_suffix('.tmp').rename(dest)
(w/'signed-six-receipt.json').write_text(json.dumps(dict(labels=len(labels),sources=sources,distinct=len(distinct),energy=hist,moves=move_hist)))
