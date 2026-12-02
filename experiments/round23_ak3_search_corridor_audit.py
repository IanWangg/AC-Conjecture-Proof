"""Audit the sign-preserving six-product endpoints, then test a seventh product."""
from pathlib import Path
from collections import Counter
import sys,json,gzip,subprocess
w=Path(sys.argv[1]).resolve()
rows=set()
labels={}
for i in range(24):
    with gzip.open(w/f'corridor-{i}.gz','rt') as f:
        data=json.loads(next(f))
        states=set(f)
        labels[data['label']]=dict(data,distinct=len(states))
        rows.update(states)
p=w/'corridor.tsv'
p.write_text(''.join(sorted(rows)))
def run(name,*args,source=None):
    return json.loads(subprocess.check_output([w/name,*args],input=source.read_bytes() if source else None))
r=w/'rplus.tsv'
c=w/'corridor-candidates.tsv'
a=run('frame',r,source=p)
b=run('runs',r,c,source=p)
# An unfiltered Whitehead check is feasible on this catalogue.
native=run('ambient',p,r)
assert native['matching_forward_rows']==a['ambient']==0
control=w/'step-control.tsv'
control.write_text('yyyXX\tyxYXyyX\n')
results={}
for name,path in [('control',control),('scan',p)]:
    results[name]=[run('step',path,'1'),run('brute',path)]
assert results['control'][0]['hit'] and results['control'][1]['hits']==1
assert results['scan'][0]['complete'] and results['scan'][0]['hit'] is None and results['scan'][1]['hits']==0
(w/'corridor-result.json').write_text(json.dumps(dict(labels=labels,energy=Counter(len(s)-2 for s in rows),frame=a,run_filter=b,whitehead=native,products=results)))
