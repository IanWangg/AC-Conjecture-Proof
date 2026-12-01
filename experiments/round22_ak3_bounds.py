"""Aggregate the certified ordinary lower bounds and name every still-open equation."""
from collections import Counter
from pathlib import Path
import json,gzip
from round22_ak3_bundle import BUNDLE,CAT
from round22_ak3_controls import MODES
from round22_ak3_menu import menu
from round22_ak3_shared import necklace,inverse
def make():
    b=json.loads(gzip.decompress(BUNDLE.read_bytes()));sg=json.loads(gzip.decompress(Path('certificates/round22_ak3_subgroups.json.gz').read_bytes()))
    corridors=json.loads(Path('results/round22_ak3_corridors.json').read_bytes())
    five_corridors=json.loads(Path('results/round22_ak3_five_corridors.json').read_bytes())
    for name in five_corridors:
        root=sg['pinch-five']['roots'][name]
        assert root['nonempty_classes'] and not any(root['compatible'].values())
        assert len(root['pinches'])==1 and root['pinches'][0]['classes']==1
    src=[p.split() for p in CAT.read_text().splitlines()];out={};pending={};orbits={}
    for scope,rows,modes in [('five',range(1,10),MODES),('higher',range(10,85),('AAB','ABA','ABB'))]:
        byrow={};tally={m:Counter() for m in modes};hit_atlas=sg['atlas-five' if scope=='five' else 'atlas-higher']['roots']
        for r in rows:
            cnt=Counter();remaining=[]
            for mode in modes:
                keys=set()
                for i,e in enumerate(menu(mode,src[r-1])):
                    name=f'{mode}-{r:02}-{i:02}';v=b[scope].get(name,{})
                    word=tuple(sorted(map(necklace,e['boundary'])));keys.add(min(word,tuple(sorted(necklace(inverse(a)) for a in word))))
                    checks=[v[t]['hit'] for t in ['area','disk','contract','split','packed'] if t in v]
                    if 'node'in v:checks.append(b['nodes'][v['node']]['hit'])
                    assert len(set(checks))<=1
                    proven='node'in v or 'contract'in v and ('split'in v or v['contract']['hit'])
                    if not checks:status='undecided'
                    elif not proven:status='single positive' if checks[0] else 'single negative'
                    elif not checks[0]:status='negative sphere'
                    elif name in corridors or name in five_corridors:status='excluded after separating'
                    elif name in hit_atlas and not hit_atlas[name].get('pinch') and not any(hit_atlas[name]['compatible'].values()):status='excluded by marked subgroups'
                    else:status='positive sphere, ordinary lifting open'
                    if status not in ('negative sphere','excluded after separating','excluded by marked subgroups'):remaining.append(name)
                    tally[mode][status]+=1;cnt[status]+=1
                orbits.setdefault(scope,{}).setdefault(mode,[]).append(len(keys))
            byrow[r]=dict(counts=cnt,ordinary_lower_bound=(5 if scope=='five' else 4)+int(not remaining),open=remaining)
        out[scope]=dict(rows=byrow,histories=tally)
    out['inversion_classes']={s:{m:sum(z) for m,z in q.items()} for s,q in orbits.items()}
    return out
if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser();a.add_argument('--verify',action='store_true');v=a.parse_args();g=make();p=Path('results/round22_ak3_bounds.json')
    if v.verify:assert json.loads(p.read_bytes())==json.loads(json.dumps(g))
    else:p.write_text(json.dumps(g,separators=(',',':'))+'\n')
    print('six-product lower bound:',[r for r,q in g['five']['rows'].items() if q['ordinary_lower_bound']==6])
