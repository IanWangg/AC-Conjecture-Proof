"""Fill the zero endpoint strata of the initial signed six-product pass."""
import sys,json,gzip,subprocess
from collections import Counter
from pathlib import Path
from round01_ak3_archive import pair_key
w=Path(sys.argv[1]).resolve()
prior=json.load(open(w/'open-result.json'))['labels']
subprocess.run([sys.executable,'-B','experiments/round23_ak3_search_open.py',w,'rescue'],check=True)
pairs=set();counts=Counter();strata=0;hist=Counter()
for s in range(128):
    with gzip.open(w/f'rescue-{s}.gz','rt') as f:
        data=json.loads(next(f));counts.update(data['counts']);pairs.update(f)
        for label,ns in data['labels'].items():
            assert all(bool(a)!=bool(b) for a,b in zip(prior[label],ns))
            strata+=sum(bool(n) for n in ns);hist.update(n for n in ns if n)
p=w/'rescue.tsv';p.write_text(''.join(sorted(pairs)))
def run(exe,*args,source=None):
    with (open(source,'rb') if source else open('/dev/null','rb')) as f:return json.loads(subprocess.check_output([w/exe,*args],stdin=f))
r=w/'rplus.tsv'
a=run('frame',r,source=p);native=run('ambient',p,r)
assert a['ambient']==native['matching_forward_rows']==0
products=[run('step',p,'1'),run('brute',p)]
assert products[0]['complete'] and products[1]['hits']==0
data=dict(frame=a,whitehead=native,products=products,strata=strata,retained_per_stratum=hist,counts=counts,energy=Counter(len(l)-2 for l in pairs))
(w/'rescue-result.json').write_text(json.dumps(data))
roots={pair_key(l.split()) for l in (w/'descent-roots.tsv').read_text().splitlines()}
entry=w/'entries.tsv';entry.write_text(''.join(a+'\t'+b+'\n' for a,b in sorted(roots)))
for name,file in [('rescue',p),('entries',entry)]:
    res=run('bulk','scan',w/'counter-index',file);assert res['euclidean']==res['subtractive']==res['signed']==0
    (w/f'bulk-{name}.json').write_text(json.dumps(res))
