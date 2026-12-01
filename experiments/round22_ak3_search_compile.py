"""Recover selected forward ledgers from batch seeds; verify controls independently."""
import gzip,json,random,subprocess,sys
from pathlib import Path
from elementary_verify import replay
from free_waypoint_search import expand_edge
from round01_ak3_archive import cyclic_key
from round22_ak3_search_inputs import seed_proofs
from round22_ak3_search_walk import walk
w=Path(sys.argv[1])
from round22_ak3_search_strict import check,control_check
bundle={}
for name in ['n_ak2_cyclic13','round01_ak3_archive_control']:
    proof=json.loads((w/(name+'.json')).read_text())
    bundle[name]=dict(certificate=proof,verify=control_check(w,proof))
proofs=seed_proofs()
seeds=[tuple(map(cyclic_key,p['target'])) for p in proofs]
rows=json.loads(Path('results/round22_ak3_search_batch.json').read_text())['closest']
wanted={tuple(row[2]) for row in rows}
for batch in range(24):
    here={tuple(s.split()) for s in (w/f'f{batch}.tsv').read_text().splitlines()}
    if not here&wanted: continue
    def save(n,state,path):
        k=tuple(sorted(state))
        if k not in wanted: return
        wanted.remove(k)
        parent=proofs[n]
        state=tuple(parent['target'])
        moves=parent['moves'][:]
        for edge in path:
            state,more=expand_edge(state,edge)
            moves.extend(more)
        assert k==tuple(sorted(state))
        p=dict(format=parent['format'],start=parent['start'],target=list(state),moves=moves)
        bundle[' '.join(k)]=dict(seed=n+1,batch=batch,edges=len(path),certificate=p,verify=check(w,p,w/'strict'))
    walk(seeds,True,random.Random(2*batch),52,820,save)
assert not wanted
with gzip.open('certificates/round22_ak3_search_ledgers.json.gz','wt') as out: json.dump(bundle,out)
