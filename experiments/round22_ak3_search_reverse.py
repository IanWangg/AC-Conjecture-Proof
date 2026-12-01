"""Compile the reverse witnesses for the closest normalized rows."""
from pathlib import Path
import gzip,json,random,sys
from round22_ak3_search_strict import control_check
from round01_ak3_archive import entries,FILE_PATTERNS,certificate,pair_key,expand
from round22_ak3_search_walk import walk
from free_waypoint_search import expand_edge,normalize
w=Path(sys.argv[1])
targets={tuple(x[3]) for x in json.loads(Path('results/round22_ak3_search_batch.json').read_text())['closest']}
known=[tuple(s.split()) for s in (w/'known.tsv').read_text().splitlines()]
roots={t:(t,[]) for t in targets if t in set(known)}
for batch in range(24):
    if targets==roots.keys(): break
    rows={tuple(s.split()) for s in (w/f'r{batch}.tsv').read_text().splitlines()}
    if not (targets-roots.keys())&rows: continue
    def save(n,state,path):
        k=tuple(sorted(state))
        if k in targets: roots.setdefault(k,(known[n],path[:]))
    walk(known,False,random.Random(2*batch+1),52,820,save)
assert targets==roots.keys()
out={}
for name,start,moves,printed in entries(w,'pure.zip',FILE_PATTERNS[1]):
    for step,p in enumerate(printed):
        for t,(root,path) in roots.items():
            if t in out or pair_key(p)!=root: continue
            prefix=certificate(printed[-1],moves[step:],undo=True)
            state=tuple(prefix['target'])
            ops=prefix['moves']
            for i in (0,1):
                state,add=normalize(state,i)
                ops+=add
            if state!=root:
                ops+=expand(state,('swap',))
                state=state[::-1]
            assert state==root
            for e in path:
                state,add=expand_edge(state,e)
                ops+=add
            assert tuple(sorted(state))==t
            proof=dict(prefix,target=list(state))
            out[' '.join(t)]=dict(archive=name,step=step,product_depth=len(path),certificate=proof,verify=control_check(w,proof))
    if len(out)==len(targets): break
assert len(out)==len(targets)
with gzip.open('certificates/round22_ak3_search_reverse.json.gz','wt') as f: json.dump(out,f)
