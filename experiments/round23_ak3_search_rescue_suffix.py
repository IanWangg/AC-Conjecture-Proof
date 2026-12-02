"""Bound two-product primitive exposures on the high-energy sixth endpoints."""
from pathlib import Path
exec(Path('experiments/round23_ak3_search_three_budget.py').read_text().split("base=w/'three-budget.json'")[0])
from round23_ak3_endpoints import tests
from round18_ak3_two_products_replay import control_source
import hashlib
w=Path(sys.argv[1]).resolve()
rows=[tuple(s.split()) for s in (w/'rescue.tsv').read_text().splitlines()]
def screen(a,b):
    out=[]
    for line in tests(a,b):
        u,v,t,n,m=line.split()
        q=(u,v,t,int(n),int(m))
        hit=discrepancy(q)
        if hit:out.append(['original',*hit]);continue
        hit=discrepancy(shorten(q))
        out.append(['shortened',*hit] if hit else None)
    return out
ctrl=control_source()
qs=tests(*ctrl)
a,d=[subprocess.check_output([w/exe],input='\n'.join(qs)+'\n',text=True).splitlines() for exe in ('area','disk')]
assert [x.split()[0] for x in a]==[x.split()[0] for x in d]
positive=[i for i,s in enumerate(a) if int(s.split()[0])]
control=screen(*ctrl)
assert positive and all(control[i] is None for i in positive)
counts=collections.Counter();scope=collections.Counter();hard=[]
dest=w/'rescue-suffix-witnesses.jsonl.gz'
with gzip.open(dest.with_suffix('.tmp'),'wt') as out:
    for i in range(0,len(rows),64):
        chunk=w/f'rescue-suffix-{i}.gz'
        if not chunk.exists():
            val=[screen(a,b) for a,b in rows[i:i+64]]
            chunk.with_suffix('.tmp').write_bytes(gzip.compress(json.dumps(val).encode()))
            chunk.with_suffix('.tmp').rename(chunk)
        batch=json.loads(gzip.decompress(chunk.read_bytes()))
        for index,((a,b),evidence) in enumerate(zip(rows[i:i+64],batch),i):
            assert len(evidence)==6
            remain=[k for k,z in enumerate(evidence) if z is None]
            if remain:hard.append([index,remain])
            scope[len(remain)]+=1
            counts.update(z[0] if z else 'undecided' for z in evidence)
            out.write(json.dumps(evidence,separators=(',',':'))+'\n')
dest.with_suffix('.tmp').rename(dest)
(w/'rescue-suffix.json').write_text(json.dumps(dict(rows=len(rows),counts=counts,open_per_source=scope,unresolved=hard,positive_fixture=positive,fixture_screen=control,source_sha256=hashlib.sha256((w/'rescue.tsv').read_bytes()).hexdigest())))
