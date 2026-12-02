"""Checkpointed novelty beams. Run from the repo; deterministic per root and pass."""
import argparse,gzip,json,os,random,time
from collections import Counter
from pathlib import Path
from multiprocessing import Pool
from elementary_verify import inverse,reduce
from round01_ak3_archive import cyclic_key
from round22_ak3_search_walk import walk
from free_waypoint_search import words_upto
parser=argparse.ArgumentParser()
parser.add_argument('work',type=Path)
parser.add_argument('--seconds',type=int,default=18900)
parser.add_argument('--workers',type=int,default=29)
parser.add_argument('--start-pass',type=int,default=0)
parser.add_argument('--passes',type=int)
parser.add_argument('--receipt',type=Path,help='Regenerate exactly the passes and partial shards in the final receipt')
args=parser.parse_args()
w=args.work.resolve()
roots=[tuple(l.split()) for l in (w/'roots.tsv').read_text().splitlines()]
roots.extend(tuple(row[2]) for row in json.load(open('results/round22_ak3_search_batch.json'))['closest'])
bridges=words_upto(4)
def grow(start,n,epoch,counts,pairs,visit=None):
    rng=random.Random((epoch*4000+n)*119+23)
    beam=[start]
    seen={start}
    for d in range(1,10):
        i=(d%2 if n<3564 else (d+epoch)%2)
        if n<3564 and d>=5:i=(epoch+d+n)%2
        options={}
        via={}
        for p in beam:
            for k in range(36):
                def rot(s):
                    if rng.randrange(2):s=inverse(s)
                    j=rng.randrange(len(s))
                    return s[j:]+s[:j]
                q=rng.choice(bridges) if k%6==0 else ''
                u,v=rot(p[i]),rot(p[1-i])
                c=cyclic_key(reduce(u+q+v+inverse(q)))
                energy=len(c)+len(p[1-i])
                counts['proposed']+=1
                if energy>84 or not c:continue
                t=(p[0],c) if i else (c,p[1])
                if t not in seen:
                    options[t]=energy
                    if visit:via[t]=(p,(i,u,v,q))
        if not options:break
        rank=sorted(options,key=lambda p:options[p]+rng.random()*8)
        beam=rank[:3]+rng.sample(rank[3:],min(3,len(rank[3:])))
        if visit:
            for t in beam:visit(t,*via[t])
        seen.update(beam)
        pairs.update(tuple(sorted(p)) for p in beam)
        counts[str(d)]+=len(beam)

def batch(job):
    epoch,shard=job
    path=w/f'beam-{epoch}-{shard}.gz'
    if path.exists():return
    pairs=set()
    counts=Counter()
    for n in range(shard,len(roots),120):
        grow(roots[n],n,epoch,counts,pairs)
    tmp=path.with_suffix('.tmp')
    with gzip.open(tmp,'wt') as f:
        f.write(json.dumps(counts)+'\n')
        for a,b in sorted(pairs):f.write(a+'\t'+b+'\n')
    tmp.rename(path)
if __name__=='__main__':
    end=time.monotonic()+args.seconds
    with Pool(args.workers) as pool:
        if args.receipt:
            ledger=json.loads(args.receipt.read_text())
            jobs=[(e,s) for e in range(ledger['full_passes']) for s in range(120)]
            jobs.extend((int(e),s) for e,shards in ledger['partial_passes'].items() for s in shards)
            for _ in pool.imap_unordered(batch,jobs): pass
            raise SystemExit
        epoch=args.start_pass
        while (epoch<args.start_pass+args.passes if args.passes is not None else time.monotonic()<end):
            for _ in pool.imap_unordered(batch,[(epoch,s) for s in range(120)]):
                if args.passes is None and time.monotonic()>end:break
            epoch+=1
