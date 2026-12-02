"""Reuse exact negative flat disk decisions across the surviving four-product markings."""
from pathlib import Path
exec(Path('experiments/round23_ak3_search_three_budget.py').read_text().split("base=w/'three-budget.json'")[0])
import hashlib,time
w=Path(sys.argv[1]).resolve()
rows=json.load(open(w/'four-budget.json'))['pairs']
published=None
if sys.argv[2:]==['published']:
    pub=json.load(open('results/round23_ak3_search_coverage.json'))['four_refine']
    published={tuple(q) for q in pub['verified_queries']}
    rows={k:rows[k] for k in pub['source_pairs']}
def run(q,timeout):
    raw=' '.join(map(str,q))+'\n'
    got=[]
    for engine in ('area','disk'):
        got.append(int(subprocess.check_output([w/engine],input=raw,text=True,timeout=timeout).split()[0]))
    assert got[0]==got[1]
    return got[0]
a,b='xxYYY','xyxYXY'
ctrl=shorten((a,b,cyclic_key(reduce(a+'xy'+b+'YX'+a)),2,1))
assert run(ctrl,5)==1
candidates=collections.defaultdict(set)
for pair,info in sorted(rows.items()):
    left,right=pair.split(' / ');f=left.split()
    for index,(slot,mode,signs,end,status) in enumerate(info['survivors']):
        if isinstance(end,int):end=info['survivor_markings'][end]
        p=frame((f[slot],f[1-slot]));moves=list(zip(mode,signs))
        forward=leaves(moves);reverse=leaves([(i,-s) for i,s in reversed(moves)])
        for i,s in moves:
            p=images(p,*(('x'+('Y' if s==1 else 'y'),'y') if i==0 else ('x','y'+('X' if s==1 else 'x'))))
        qs=[query(p,forward[i],end[i]) for i in (0,1)]+[query(end,reverse[i],p[i]) for i in (0,1)]
        for q in qs:
            if sum(q[3:])<3:continue
            q=shorten(q)
            candidates[q].add((pair,index))
def priority(q):
    a,b,t,n,m=q
    return (n+m,(len(a)*n+len(b)*m+len(t))/len(candidates[q]),q)
if published is not None:assert published<=set(candidates)
verified={};timeouts=[];ruled=set()
begin=time.monotonic()
for q in sorted(candidates,key=priority):
    if published is not None:
        if q not in published:continue
    elif time.monotonic()-begin>1200:break
    elif not candidates[q]-ruled:continue
    k=hashlib.sha256(json.dumps(q).encode()).hexdigest()
    path=w/('four-flat-'+k+'.json')
    if path.exists():val=json.load(open(path))
    else:
        try:val=run(q,2 if published is None else None)
        except subprocess.TimeoutExpired:val=None
        path.with_suffix('.tmp').write_text(json.dumps(val));path.with_suffix('.tmp').rename(path)
    if val is None:timeouts.append(q);continue
    verified[q]=val
    if val==0:ruled.update(candidates[q])
if published is not None:assert set(verified)==published
per={k:sorted(i for name,i in ruled if name==k) for k in rows}
out=dict(source_pairs=sorted(rows),source_markings=sum(len(r['survivors']) for r in rows.values()),candidate_queries=len(candidates),
         verified_queries=[list(q) for q in verified],answers=list(verified.values()),timeout_queries=timeouts,
         extra_exclusions=per,remaining={k:len(rows[k]['survivors'])-len(per[k]) for k in rows},positive_fixture=ctrl)
(w/'four-refine.json').write_text(json.dumps(out))
