"""Compile every distance-four minimum-seven first row and the fourteen literal entries."""
from pathlib import Path
from collections import Counter
import gzip,json,subprocess,sys
from elementary_verify import inverse,reduce
from round01_ak3_archive import cyclic_key
from round07_automorphism_transport import normalize_pair
from free_waypoint_search import variants,words_upto,expand_edge
from round22_ak3_search_strict import check
w=Path(sys.argv[1]).resolve();scratch=w/'entry-audit';scratch.mkdir(exist_ok=True)
def packed(p):return json.loads(gzip.decompress(Path('certificates',p).read_bytes()))
roots=[tuple(s.split()) for s in (w/'roots.tsv').read_text().splitlines()]
minima=[r['certificate'] for r in packed('round20_ak3_c33_minima_routes.json.gz')]
near=packed('round22_ak3_search_ledgers.json.gz')
seeds=[tuple(l.split()) for l in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
pairs=[tuple(r[2]) for r in json.load(open('results/round22_ak3_search_batch.json'))['closest']]
def align(p,target):
    return dict(p,target=list(target),moves=p['moves']+normalize_pair(tuple(p['target']),tuple(target)))
entries=[align(p,q) for p,q in zip(minima,seeds)]+[align(near[' '.join(q)]['certificate'],q) for q in pairs]
report=[check(scratch,p,w/'strict') for p in entries]
a,b=seeds[6];d={}
bridges=[q for q in words_upto(4) if len(q)==4]
for u in variants(a):
    for v in variants(b):
        for q in bridges:
            c=cyclic_key(reduce(u+q+v+inverse(q)))
            if len(c)==25:d.setdefault((c,cyclic_key(b)),(0,u,v,q))
assert set(d)==set(roots)
hist=Counter();moves=Counter();rows=[]
p=entries[6]
for root in roots:
    state,add=expand_edge(tuple(p['target']),d[root]);assert state==root
    ans=check(scratch,dict(p,moves=p['moves']+add,target=list(state)),w/'strict')
    hist[ans['raw_peak']]+=1;moves[ans['moves']]+=1;rows.append([root,d[root],ans['moves'],ans['raw_peak'],ans['cyclic_peak']])
with gzip.open(w/'first-edges.json.gz','wt') as f:json.dump(rows,f)
separate=json.loads(subprocess.check_output([sys.executable,'-B','experiments/round22_ak3_search_first.py']))
import hashlib
assert separate['sha256']==hashlib.sha256(('\n'.join(a for a,b in roots)+'\n').encode()).hexdigest()
(w/'entry-report.json').write_text(json.dumps(dict(starts=report,first_count=len(roots),first_check=separate,raw_peaks=hist,moves=moves)))
