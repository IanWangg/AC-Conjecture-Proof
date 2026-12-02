"""Grow the opposite frontier, emphasizing pairs with two nonprimitive rows."""
import random,sys,gzip,json,subprocess,os
from pathlib import Path
from collections import Counter
w=Path(sys.argv[1]).resolve()
def load(name):return [tuple(l.split()) for l in (w/name).read_text().splitlines()]
known=load('known.tsv')
roots=[('x','y')]*96+random.Random(23291).sample(known,1952)
roots.extend(random.Random(23292).sample(load('rplus.tsv'),2048))
src=w/'counter-roots.tsv';src.write_text(''.join(a+'\t'+b+'\n' for a,b in roots))
counts=Counter();saved=set();shards=[]
env=dict(os.environ,ROUND23_REVERSE_BEAM='1')
exe=w/'descent-both' if (w/'descent-both').exists() else w/'descent'
for rep in range(4):
    for shard in range(128):
        dest=w/f'counter-{rep}-{shard}.gz'
        if not dest.exists():
            tmp=w/'counter-part.tsv'
            subprocess.run([exe,src,str(rep),str(shard),tmp],check=True,env=env)
            dest.with_suffix('.tmp').write_bytes(gzip.compress(tmp.read_bytes()))
            dest.with_suffix('.tmp').rename(dest)
        with gzip.open(dest,'rb') as f:
            stat=json.loads(next(f));counts.update(stat);shards.append(stat);saved.update(f)
(w/'counter-only.tsv').write_bytes(b''.join(sorted(saved)))
before=set((w/'rplus.tsv').read_bytes().splitlines(keepends=True))
result=dict(shards=shards,counts=counts,distinct=len(saved),in_initial=len(saved&before))
saved.update(before)
(w/'counter-union.tsv').write_bytes(b''.join(sorted(saved)))
result['histogram']=dict(Counter(len(row)-2 for row in saved))
(w/'counter.json').write_text(json.dumps(result))
