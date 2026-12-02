"""Start new deterministic passes directly after the published checkpoint."""
import gzip,json,os,subprocess,sys
from pathlib import Path
from collections import Counter
w=Path(sys.argv[1]).resolve();n=int(sys.argv[2])
w.mkdir(parents=True,exist_ok=True)
workers=int(os.environ.get('ROUND23_WORKERS',28))
if not 1<=workers<=28 or n<1:raise ValueError('expected 1..28 workers and positive pass count')
res=json.load(open('results/round23_ak3_search_coverage.json'))
first=1+max([res['full_passes']-1,*map(int,res['partial_passes'])])
for target,source in [('roots','first'),('counter-union','reverse')]:
    with gzip.open(f'certificates/round23_ak3_search_{source}.tsv.gz','rb') as src,(w/(target+'.tsv')).open('wb') as dst:
        import shutil;shutil.copyfileobj(src,dst)
subprocess.run(['c++','-O3','-std=c++17','experiments/round23_ak3_search_bulk.cpp','-o',w/'bulk'],check=True)
subprocess.run([w/'bulk','build',w/'extension-index',w/'counter-union.tsv'],check=True)
if len(sys.argv)>3:first=int(sys.argv[3])
subprocess.run([sys.executable,'-B','experiments/round23_ak3_search_beam.py',w,'--workers',str(workers),'--start-pass',str(first),'--passes',str(n)],check=True)
aggregate=Counter()
p=w/'extension.tsv'
with p.open('wb') as output,subprocess.Popen(['sort','--parallel=1','-u'],env=dict(os.environ,LC_ALL='C'),stdin=subprocess.PIPE,stdout=output) as sort:
    for e in range(first,first+n):
        for s in range(120):
            with gzip.open(w/f'beam-{e}-{s}.gz','rb') as src:
                aggregate.update(json.loads(next(src)));sort.stdin.write(src.read())
    sort.stdin.close();assert sort.wait()==0
decision=json.loads(subprocess.check_output([w/'bulk','scan',w/'extension-index',p]))
print(json.dumps(dict(first=first,passes=n,counts=aggregate,lookup=decision)))
