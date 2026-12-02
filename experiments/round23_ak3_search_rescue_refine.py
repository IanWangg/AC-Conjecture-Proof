"""Compare two exact planar disk solvers on residual primitive-rim queries."""
from pathlib import Path
exec(Path('experiments/round23_ak3_search_three_budget.py').read_text().split("base=w/'three-budget.json'")[0])
from round23_ak3_endpoints import tests
from round18_ak3_two_products_replay import control_source
import time
w=Path(sys.argv[1]).resolve()
def solve(exe,group,timeout):
    data=''.join(' '.join(map(str,q))+'\n' for q in group)
    lines=subprocess.check_output([w/exe],input=data,text=True,timeout=timeout).splitlines()
    assert len(lines)==len(group)
    return [int(s.split()[0]) for s in lines]
def shortened(line):
    a,b,t,n,m=line.split()
    return shorten((a,b,t,int(n),int(m)))
control=[shortened(s) for s in tests(*control_source())]
a=solve('area',control,12);b=solve('disk',control,12)
assert a==b and any(a)
base=json.load(open(w/'rescue-suffix.json'))
rows=[l.split() for l in (w/'rescue.tsv').read_text().splitlines()]
by_query=collections.defaultdict(list)
for i,indices in base['unresolved']:
    qs=tests(*rows[i])
    for k in indices:by_query[shortened(qs[k])].append((i,k))
queries=sorted(by_query,key=lambda q:(sum(len(s)*h for s,h in zip(q[:3],(*q[3:],1))),q))
def group(i):return queries[i:i+12]
published=None
if sys.argv[2:]==['published']:
    published=json.load(open('results/round23_ak3_search_coverage.json'))['rescue_refine']['negative_groups']
clock=time.monotonic();negative=[];timed=[];skipped=[]
for i in range(0,len(queries),12):
    if published is not None and i not in published:skipped.append(i);continue
    if published is None and time.monotonic()-clock>1950:skipped.append(i);continue
    cache=w/f'rescue-refine-{i}.json';qs=group(i)
    if cache.exists():status=json.load(open(cache))
    else:
        try:
            aa=solve('area',qs,None if published is not None else 6)
            if any(aa):
                (w/'rescue-refine-candidate.json').write_text(json.dumps([(q,by_query[q]) for q,v in zip(qs,aa) if v]))
                raise RuntimeError('positive area result requires literal reconstruction')
            bb=solve('disk',qs,None if published is not None else 6)
            assert aa==bb
            status='negative'
        except subprocess.TimeoutExpired:
            status='timeout'
        cache.with_suffix('.tmp').write_text(json.dumps(status));cache.with_suffix('.tmp').rename(cache)
    (negative if status=='negative' else timed).append(i)
if published is not None:assert negative==published
decided={witness for i in negative for q in group(i) for witness in by_query[q]}
unresolved=[[i,[k for k in ks if (i,k) not in decided]] for i,ks in base['unresolved']]
unresolved=[rec for rec in unresolved if rec[1]]
(w/'rescue-refine.json').write_text(json.dumps(dict(unique_queries=len(queries),negative_groups=negative,timeout_groups=timed,skipped_groups=skipped,negative_unique=sum(len(group(i)) for i in negative),negative_markings=len(decided),open_sources=len(unresolved),open_markings=sum(len(ks) for _,ks in unresolved),unresolved=unresolved,positive_control=a)))
