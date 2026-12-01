"""Two-source parity covers for five literal AK(3) conjugations."""
from collections import Counter
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

from round22_ac_disproof_support import graphs
from elementary_verify import replay
from primitive_map_pairs import fold
from round19_ac_disproof_four_conjugations import SOURCE
from round21_ac_disproof_five_conjugations import blocks_of, transports

ROOT=Path(__file__).resolve().parents[1]
STAGES=('binary_incidence','integral_incidence','final_envelope','passes')
MASKS=('0111','1011','1101','1111')


@lru_cache(maxsize=8192)
def advance(k,pair,marked):
    options=((a,b) for a,b in product((1,2,3),repeat=2) if a!=b) if marked else [(0,0)]
    return tuple(set(graphs.join(k,pair,ab) for ab in options))


@lru_cache(maxsize=8192)
def score(k,blocks,last,depth):
    if not blocks:
        if not graphs.parities(k):
            return 0
        if not graphs.joint(k):
            return 1
        return 3 if graphs.join(k,('',last),(0,0))==graphs.ROSE else 2
    best=0
    for pair,_ in transports(blocks[0]):
        if pair[0]>pair[1]:
            continue
        for core in advance(k,pair,depth>0):
            best=max(best,score(core,blocks[1:],last,max(0,depth-1)))
            if best==3:
                return best
    return best


def run():
    prior=json.loads((ROOT/'results/round21_ac_disproof_five_conjugations.json').read_text())
    counts={}
    rows={}
    for mask in MASKS:
        counts[mask]=Counter()
        for item in prior['surviving_schedules']:
            if mask not in item['receiver_assignments']:
                continue
            s=item['sequence']
            blocks=tuple(blocks_of(s,mask)[:-1])
            stages=[]
            for depth in (1,2):
                stage=STAGES[score(SOURCE,blocks,s[-1],depth)]
                stages.append(stage)
                if stage!='passes':
                    break
            rows.setdefault(s,{})[mask]=stages
            counts[mask][str(len(stages))+'_'+stages[-1]]+=1
    controls={}
    for s in ('xyXYx','xYyXy','yyxyx'):
        for mask in MASKS:
            blocks=tuple(blocks_of(s,mask)[:-1])
            assert score(graphs.ROSE,blocks,s[-1],2)==3
        controls[s]=list(MASKS)
    schedule='xyXyX'
    moves=[dict(op='conjugate',i=int(c=='y'),g=c) for c in schedule]
    moves.extend([dict(op='invert',i=1),dict(op='multiply',i=0,j=1),
                  dict(op='multiply',i=0,j=1),dict(op='invert',i=1)])
    control=dict(format='ordinary-ac-elementary-v1',start=['xxyyX','y'],
                 target=['x','y'],moves=moves)
    for mask in MASKS:
        blocks=tuple(blocks_of(schedule,mask)[:-1])
        assert score(fold(control['start']),blocks,schedule[-1],2)==3
    nonadjacent=fold(('x','yyy'))
    assert graphs.parities(nonadjacent) and not graphs.joint(nonadjacent)
    return dict(proper_control=dict(ledger=control,replay=replay(control),masks=MASKS),
                nonadjacent_control=dict(generators=['x','yyy'],stage='integral_incidence'),
                stages=STAGES,counts=counts,schedules=rows,basis_controls=controls,
                surviving_schedules=[s for s,row in rows.items() if row['1111'][-1]=='passes'])


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
