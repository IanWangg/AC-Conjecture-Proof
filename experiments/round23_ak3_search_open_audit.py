from pathlib import Path
import subprocess,sys,json,gzip
from collections import Counter
w=Path(sys.argv[1]).resolve()
labels={};counts=Counter();pairs=set()
for s in range(128):
    with gzip.open(w/f'open-{s}.gz','rt') as f:
        data=json.loads(next(f));counts.update(data['counts']);labels.update(data['labels']);pairs.update(f)
assert len(labels)==10315
p=w/'open.tsv';p.write_text(''.join(sorted(pairs)))
def run(name,*params,source=None):
    with (open(source,'rb') if source else open('/dev/null','rb')) as f:
        return json.loads(subprocess.check_output([w/name,*params],stdin=f))
r=w/'rplus.tsv';cand=w/'open-candidates.tsv'
a=run('frame',r,source=p);b=run('runs',r,cand,source=p);c=run('ambient',p,r)
assert a['ambient']==c['matching_forward_rows']==0
products=[run('step',p,'1'),run('brute',p)]
assert products[0]['complete'] and products[0]['hit'] is None and products[1]['hits']==0
(w/'open-result.json').write_text(json.dumps(dict(counts=counts,labels=labels,frame=a,filter=b,whitehead=c,products=products,energy=Counter(len(l)-2 for l in pairs))))
