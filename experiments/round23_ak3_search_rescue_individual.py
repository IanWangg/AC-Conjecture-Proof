"""Retry the undecided primitive rims one equation at a time after the main beam."""
from pathlib import Path
exec(Path('experiments/round23_ak3_search_three_budget.py').read_text().split("base=w/'three-budget.json'")[0])
from concurrent.futures import ThreadPoolExecutor
from round23_ak3_endpoints import tests
from round18_ak3_two_products_replay import control_source
import time,threading
w=Path(sys.argv[1]).resolve()
old=json.load(open(w/'rescue-refine.json'))
rows=[l.split() for l in (w/'rescue.tsv').read_text().splitlines()]
def short(line):
    a,b,t,n,m=line.split();return shorten((a,b,t,int(n),int(m)))
def decision(q,timeout):
    raw=' '.join(map(str,q))+'\n';answers=[]
    for exe in ('area','disk'):
        try:
            r=subprocess.run(['prlimit','--as=3221225472','--',w/exe],input=raw,capture_output=True,text=True,timeout=timeout)
        except subprocess.TimeoutExpired:return 'timeout'
        if r.returncode:
            if 'bad_alloc' in r.stderr or 'out of memory' in r.stderr.lower():return 'memory'
            raise RuntimeError((exe,r.returncode,r.stderr))
        answers.append(int(r.stdout.split()[0]))
    assert answers[0]==answers[1]
    return 'positive' if answers[0] else 'negative'
fixture=[decision(short(q),6) for q in tests(*control_source())]
assert 'positive' in fixture
prior=None
if sys.argv[2:]==['published']:
    prior=json.load(open('results/round23_ak3_search_coverage.json'))['rescue_individual']
    checkset={tuple(item) for item in prior['negative']}
todo=[]
for i,ks in old['unresolved']:
    full=tests(*rows[i])
    for k in ks:
        if prior is None or (i,k) in checkset:todo.append((i,k,short(full[k])))
todo.sort(key=lambda x:(sum(len(s)*n for s,n in zip(x[2][:3],(*x[2][3:],1))),x[:2]))
began=time.monotonic();dest=w/'rescue-individual-checkpoints';dest.mkdir(exist_ok=True)
def search(task):
    i,k,q=task;p=dest/f'{i}-{k}.json'
    if p.is_file():return i,k,json.load(open(p))
    if prior is None and time.monotonic()-began>960:return i,k,'unscheduled'
    status=decision(q,3 if prior is None else None)
    if status=='positive':
        (w/'rescue-individual-candidate.json').write_text(json.dumps(dict(i=i,k=k,query=q,source=rows[i])))
        raise RuntimeError('positive equation requires literal reconstruction')
    p.with_suffix('.tmp').write_text(json.dumps(status));p.with_suffix('.tmp').rename(p)
    return i,k,status
counts=collections.Counter();negative=[]
with ThreadPoolExecutor(max_workers=16) as pool:
    for i,k,status in pool.map(search,todo):
        counts[status]+=1
        if status=='negative':negative.append((i,k))
if prior is not None:assert set(negative)==checkset
hits=set(negative)
remaining=[[i,[k for k in ks if (i,k) not in hits]] for i,ks in old['unresolved']]
remaining=[x for x in remaining if x[1]]
(w/'rescue-individual.json').write_text(json.dumps(dict(negative=sorted(negative),counts=counts,open_sources=len(remaining),open_markings=sum(len(ks) for _,ks in remaining),unresolved=remaining,fixture=fixture)))
