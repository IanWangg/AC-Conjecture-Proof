"""Check arbitrary two-product exposure on a stratified sample, block by block."""
import json,hashlib,sys,random
from pathlib import Path
import subprocess
from round23_ak3_endpoints import tests
from round18_ak3_two_products_replay import control_source
w=Path(sys.argv[1]).resolve()
sources=['f0.tsv','corridor.tsv','open.tsv','descent-pass-0.tsv']
pool=[];used=set()
for i,name in enumerate(sources):
    eligible=[tuple(s.split()) for s in (w/name).read_text().splitlines()
              if len(s)-1<=52 and tuple(s.split()) not in used]
    picked=random.Random(2374+i).sample(eligible,4096)
    used.update(picked);pool.append(picked)
interleaved=[p for group in zip(*pool) for p in group]
family=''
if len(sys.argv)>2:
    family='low-'
    extra=set()
    for filename,cap in [('corridor.tsv',50),('open.tsv',35)]:
        extra.update(tuple(l.split()) for l in (w/filename).read_text().splitlines() if len(l)-1<=cap)
    interleaved=sorted(extra.difference(used))
def check(rows,i):
    raw=''.join(a+'\t'+b+'\n' for a,b in rows)
    p=w/'suffix-check.tsv';p.write_text(raw)
    g=json.loads(subprocess.check_output([w/'two-products',p,'1']))
    qs=[q for a,b in rows for q in tests(a,b)]
    results=[]
    for engine in ('area','disk'):
        lines=subprocess.check_output([w/engine],input='\n'.join(qs)+'\n',text=True).splitlines()
        assert len(lines)==len(qs)
        results.append([int(s.split()[0]) for s in lines])
    assert results[0]==results[1] and bool(g['hit'])==any(results[0])
    assert bool(g['hit'])==(i==-1),(i,g)
    return dict(rows=len(rows),queries=len(qs),positive_queries=sum(results[0]),geometric=g,sha256=hashlib.sha256(raw.encode()).hexdigest())
for i in [-1,*range(0,len(interleaved),64)]:
    dest=w/f'suffix-{family}{i}.json'
    if dest.exists():continue
    ans=check([control_source()] if i<0 else interleaved[i:i+64],i)
    dest.with_suffix('.tmp').write_text(json.dumps(ans))
    dest.with_suffix('.tmp').rename(dest)
