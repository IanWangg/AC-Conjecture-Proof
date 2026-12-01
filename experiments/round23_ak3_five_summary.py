"""Collect the complete finite partitions and verify that every open-language leaf was rejected."""
from pathlib import Path
import json,sys
from collections import Counter
from round23_ak3_layers import initial
def run(w):
    def obj(f):return json.loads(f.read_bytes())
    table={};geometries={}
    for name in ('ABAB-07-02','ABAB-07-05'):
        ps=obj(w/'ports-checked.json')[name];partition={}
        for mid in (-1,0,1,2):
            v=list(initial(w/f'{name}.live.{mid}'));partition[mid]=dict(raw_ports=[17952,1202784,197472,376992][mid+1],ports=ps[str(mid)][0],live_one_letter=len(v))
            if mid>=0:
                d=w/'layers'/f'{name}.{mid}';base=obj(d/'independent.json')
                dep=w/'deepen'/f'{name}.{mid}';deeper=[obj(p) for p in sorted(dep.glob('[0-9]*.json'),key=lambda p:int(p.stem))]
                assert (dep/'independent.json').exists() and not deeper[-1]['next']
                end=sum(len(z['terminal']) for z in deeper);o=dict(base=base,deeper=[z['counts'] for z in deeper],deep_terms=end)
                if name.endswith('02'):
                    pair=w/'pair-layers'/f'{name}.{mid}';extra=[obj(p) for p in sorted(pair.glob('[0-9]*.json'),key=lambda p:int(p.stem))]
                    assert (pair/'independent.json').exists() and not extra[-1]['next'] and not any(q['terminal'] for q in extra)
                    o['final']=[z['counts'] for z in extra]
                else:assert not end
                geometries[f'{name}.{mid}']=o
        table[name]=partition
    d=w/'star-layers/ABAB-07-05';lv=[]
    for p in sorted(d.glob('*.out'),key=lambda p:int(p.stem)):
        v=p.read_text().splitlines();lv.append([len(v),sum(not z.startswith('0 ') for z in v)])
        assert not p.with_suffix('.done').stat().st_size
    assert lv[-1][1]==0 and len(list(d.glob('checked-*-3.json')))==3
    geometries['ABAB-07-05.-1']=lv
    sh=[];whole=Counter()
    for i in range(6):
        d=w/'tripod-layers'/f'ABAB-07-02-splitroot-sat-{i}-6';ck=obj(d/'independent.json');levels=[]
        whole.update((d/'0.in').read_text().splitlines())
        for j,r in enumerate(ck):
            vals=(d/f'{j}.out').read_text().splitlines();levels.append([len(vals),sum(not z.startswith('0 ') for z in vals),r[2]])
            assert not (d/f'{j}.done').stat().st_size
        assert not levels[-1][1];sh.append(levels)
    assert whole==Counter(initial(w/'ABAB-07-02.live.-1'));geometries['ABAB-07-02.-1']=sh
    touch=obj(w/'contact-results.json');assert all(all(v[1]==0 for v in d.values()) for d in touch.values())
    return dict(ports=table,shapes=geometries,contact={k:[len(v),sum(bool(q[0]) for q in v.values()),sum(bool(q[1]) for q in v.values())] for k,v in touch.items()},
                equation_signs={'ABAB-07-02':['-+---','++--+','++-+-','+++-+','++++-'],'ABAB-07-05':['+-+--']},
                ordinary_excluded=['ABAB-07-02','ABAB-07-05'],minima_product_lower_bound=[6]*9)
if __name__=='__main__':
    w=Path(sys.argv[1]);v=run(w);(w/'five-summary.json').write_text(json.dumps(v,indent=2));print(v['ordinary_excluded'])
