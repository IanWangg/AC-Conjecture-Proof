"""Independent Schreier-word and dense transformation census."""
import json
import sys
from functools import lru_cache
from itertools import permutations,product
from pathlib import Path
from types import FunctionType

EXPERIMENTS=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(EXPERIMENTS))
import primitive_map_pairs as pm
from round05_ac_disproof_third_phase_audit import graph_basis
from round06_stable_disproof_conjugations import START

# The repository's word fold uses integers throughout. Supply a validator
# without the size restriction intended for its downstream byte-map interface.
def validate(g):
    for i,b in enumerate(g):
        if b>=0:
            a,c=divmod(i,4)
            assert g[4*b+(c^1)]==a

fold=FunctionType(pm.fold.__code__,{**pm.fold.__globals__,'validate_graph':validate})


@lru_cache(maxsize=2048)
def words(k,line):
    basis=graph_basis(k)
    if not line:
        return basis
    def bit(w):
        return sum((c.lower()=='x' and line!=1) or (c.lower()=='y' and line!=2)
                   for c in w)%2
    t=next(w for w in basis if bit(w))
    return [pm.reduce(r+w+(pm.inverse(t) if bit(r+w) else ''))
            for r in ('',t) for w in basis]


@lru_cache(maxsize=4096)
def step(k,pair,ab):
    return fold([pm.reduce(g+w+pm.inverse(g)) for g,line in zip(pair,ab) for w in words(k,line)])


@lru_cache(None)
def loop_stage(k):
    n=len(k)//4
    slopes=set()
    for x,y in product((0,1),(2,3)):
        maps=[tuple(k[c::4])+(-1,) for c in (x,y)]
        start=(maps[0],maps[1],1,2)
        todo=[start]
        seen={start}
        while todo:
            a,b,s,t=todo.pop()
            la=any(i==j for i,j in enumerate(a))
            lb=any(i==j for i,j in enumerate(b))
            if la and lb:
                return 2
            if la:
                slopes.add(s)
            if lb:
                slopes.add(t)
            ab=tuple(b[j] for j in a)
            for nxt in ((a,ab,s,s^t),(ab,b,s^t,t)):
                if nxt not in seen:
                    seen.add(nxt)
                    todo.append(nxt)
    return int(len(slopes)>1)


@lru_cache(maxsize=4096)
def visit(k,blocks,depth,last):
    if not blocks:
        stage=loop_stage(k)
        if stage==2 and step(k,('',last),(0,0))==(0,0,0,0):
            return 3
        return stage
    best=0
    block=blocks[0]
    pairs=set()
    for assignment in product((0,1),repeat=len(block)):
        pair=tuple(pm.reduce(''.join(c for c,i in zip(block,assignment) if i==r)[::-1])
                   for r in (0,1))
        if sum(map(len,pair))==len(block):
            pairs.add(tuple(sorted(pair)))
    for pair in sorted(pairs):
        for ab in permutations((1,2,3),2) if depth else [(0,0)]:
            z=visit(step(k,pair,ab),blocks[1:],max(depth-1,0),last)
            best=max(best,z)
            if best==3:
                return 3
    return best


def verify():
    folder=EXPERIMENTS.parent/'results'
    prior=json.loads((folder/'round21_ac_disproof_five_conjugations.json').read_text())
    expected=json.loads((folder/'round22_ac_disproof_incidence.json').read_text())
    names=['binary_incidence','integral_incidence','final_envelope','passes']
    source=fold(START)
    def stages(k,s,mask):
        ends=[j+1 for j,c in enumerate(mask) if c=='1']
        blocks=tuple(s[i:j] for i,j in zip([0]+ends,ends))
        first=visit(k,blocks,1,s[-1])
        row=[names[first]]
        if first==3:
            row.append(names[visit(k,blocks,2,s[-1])])
        return row
    for s,masks in expected['basis_controls'].items():
        for mask in masks:
            assert stages(fold(('xy','y')),s,mask)==['passes','passes']
    from round06_stable_proof_strict_escape import StrictPath
    control=expected['proper_control']
    ledger=control['ledger']
    path=StrictPath(ledger['start'])
    path.extend(ledger['moves'])
    assert path.rows==ledger['target']
    schedule=''.join(m['g'] for m in ledger['moves'] if m['op']=='conjugate')
    for mask in control['masks']:
        assert stages(fold(ledger['start']),schedule,mask)==['passes','passes']
    assert loop_stage(fold(expected['nonadjacent_control']['generators']))==1
    for item in prior['surviving_schedules']:
        s=item['sequence']
        row={mask:stages(source,s,mask) for mask in item['receiver_assignments']}
        assert row==expected['schedules'][s],(s,row,expected['schedules'][s])
    print('All schedule-mask stages and basis controls agree.')


if __name__=='__main__':
    verify()
