"""Collect ordinary obstructions from signed and mod-two multiplication pants and marked atlases."""
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
import json
from round23_ak3_pants_queue import existing,lookup,forward
from round23_ak3_pants import profile
from round23_ak3_parity import profiles,by_budget
from round23_ak3_handles import compressed
from round23_ak3_profiles import collapse
def surfaces(w):
    ori=existing(w);un=by_budget(w)
    @lru_cache(None)
    def query(a,b,p,n,m,g,kind):
        rows=(ori if kind=='oriented' else un)[a,b,p]
        for i,j,k,h,ref in rows:assert (n-i)%2==(m-j)%2==0
        ans=lookup(rows,n,m,g)
        if ans and not ans[0]:return dict(method=kind,test=[n,m,g],receipt=ans[1])
    from round23_ak3_envelope import verified
    def proof(a,b,p,mode,row,f,s):
        n,m,g=profile(mode,f,s);assert (n,m,g)==forward(mode,f,s)
        z=query(a,b,p,n,m,g,'oriented')
        if z:return z
        for i,j,k in profiles(mode,f):
            z=query(a,b,p,i,j,k,'unoriented')
            if z:return z
        signed=tuple(1 if c=='+' else -1 for c in s)
        for k,x,X,y,Y in compressed(mode,f,signed):
            z=query(a,b,p,x+X,y+Y,k,'oriented')
            if z:return z
        for k,t,x,X,y,Y in sorted(collapse(mode,f,signed,True)):
            if t:
                z=query(a,b,p,x+X,y+Y,2*k,'unoriented')
                if z:return z
        for orient,kind in ((True,"oriented"),(False,"unoriented")):
            for n,m,k in verified(mode,f,s,orient):
                z=query(a,b,p,n,m,k,kind)
                if z:return z
        for n,m,g in verified(mode,f,s,True):
            z=query(a,b,p,n,m,2*g,'unoriented')
            if z:return dict(z,orientable_implies_euler_genus=2*g)
    return proof
def atlases(w):
    out={}
    for d in (w/'six-atlas').glob('*'):
        if not (d/'verified.json').exists() or '.' in d.name:continue
        r=json.loads((d/'root.json').read_bytes());v=json.loads((d/'verdict.json').read_bytes())
        if d.name.startswith('G-'):
            file=d/'prefix-verified.json'
            if not file.exists():continue
            ver=json.loads(file.read_bytes());assert ver['counts']==v['counts'] and ver['states']==v['total']
            assert not any(t['area'][0] for _,t in r['deletions'])
            for mode,row,_,f,signs in r['labels']:
                for s in signs:
                    k=f'{mode}/{row}/{f}/{s}'
                    if k not in ver['counts']:out[k]=d.name
            continue
        ver=json.loads((d/'verified.json').read_bytes());assert v['total']==ver['states'] and not ver['counts']
        if any(z['area'][0] for _,z in r['deletions']):
            if not (d/'contact.json').exists():continue
            t=json.loads((d/'contact.json').read_bytes())
            assert d.name=='1' and t['contact_placements']==252 and not t['contact_hits'] and not t['common_opposite_donors'] and not any(t['disjoint_assignments'])
        for s in r['signs']:out[f"ABBBB/{r['row']}/{r['first']}/{s}"]=d.name
    from round23_ak3_switch_summary import build
    for s in build(w)['excluded']:out['AAABB/7/0/'+s]='switch-atlas/AAABBB'
    additional=w/'extra-profile-summary.json'
    if additional.is_file():
        for s in json.loads(additional.read_bytes())['excluded']:out['AAABA/7/0/'+s]='switch-atlas/AAABAA'
    return out


def flat_surface_evidence(w):
    # A genus-zero surface is admitted at every nonnegative genus. At Euler
    # genus zero every allowed surface is orientable. Balance determines the
    # cuff orientations from their totals and the unimodular source pair.
    proof=defaultdict(list)
    for d in ('handles','pants','crosscaps','parity'):
        for file in (w/d).glob('*.json'):
            v=json.loads(file.read_bytes());a,b,p,i,j,g=v['query'].split()
            if d=='handles':h=v['checked'];assert h==v['native'][0]
            elif d=='pants':h=v['hit']
            else:h=v['python'];assert h==v['cpp'][0]
            if not h or not int(g):proof[a,b,p].append((int(i),int(j),h,d+'/'+file.name))
    return proof
