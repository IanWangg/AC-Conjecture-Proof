"""Recover the fourth conjugator on the AAABAA three-piece graph and retain its shared pair."""
from pathlib import Path
from collections import Counter,defaultdict
import json,sys,subprocess
from round23_ak3_extra_triple import setup,enc
from round23_ak3_switch_check import models
from round22_ak3_menu import signed_expansion
from round22_ak3_corridors import rules
from round22_ak3_corridor_check import moves,constraints
from round23_ak3_tree_bound import parse,join
def build(w):
    d=w/'switch-atlas/6';m,gs=setup(w);P=m['actual'].split()[:2]
    pieces,marks,ix,_=models(gs,P)
    # Extract just the original graph header; read the two numbering schemes independently.
    graph=(d/'base.in').read_text().split();k=2
    for _ in gs:k+=2+3*int(graph[k+1])
    head=graph[:k];raw=(d/'base.audit').read_text().split();n=int(raw[0]);au=raw[:1+4*n]
    from round22_ak3_orbits import Core
    from round22_ak3_coset_moves import oriented_point
    from round22_ak3_shared import inverse,necklace
    pts=[];off=0
    for ws in gs:
        H=Core(ws)
        for t in ws:
            for j,v in enumerate(P):
                for s in (1,-1):
                    if necklace(t)==necklace(v if s==1 else inverse(v)):pts.append(('xy'[j] if s==1 else 'XY'[j],off+oriented_point(H,t,v,s)))
        off+=H.n
    reps=defaultdict(list)
    for md,r,idx,f,ss in m['labels']:
        for x in ss:reps[''.join(sorted(x[:3]))+x[3]+''.join(sorted(x[4:]))].append(x)
    seq=[];by={}
    for k,xs in sorted(reps.items()):
        s=xs[0];sg=[1 if h=='+' else -1 for h in s]
        exp=signed_expansion('AAABA',0,sg);labels=''.join(c for c,_ in pts)
        flip=Counter(labels)!=Counter(exp)
        if flip:labels=labels.swapcase()
        assert Counter(labels)==Counter(exp);ind=defaultdict(list)
        for typ,v,neg in marks:ind[typ,(1-2*neg)*(-1 if flip else 1)].append(ix[v])
        def norm(z):return sorted({tuple(sorted(tuple(sorted(x)) for x in rule)) for rule in z})
        a=norm(rules(labels,[v for c,v in pts],'AAABA',0,sg));b=norm(constraints(moves('AAABA',0,sg),ind));assert a==b
        assert all(sorted(map(len,h))==[2,3,3,3] for h in a)
        seq.append(a);by[k]=dict(histories=xs,representative=s,rules=len(a));print(k,len(a),flush=True)
    (d/'fourth.in').write_text(' '.join(map(str,head+enc(seq)))+'\n');(d/'fourth.audit').write_text(' '.join(map(str,au+enc(seq)))+'\n');(d/'fourth.json').write_text(json.dumps(by))
def run(w,mid):
    d=w/'switch-atlas/6';by=json.loads((d/'fourth.json').read_bytes());pats=list(json.loads((d/'signs.json').read_bytes()));dirs=sorted(d.glob(f'{mid}-*-*-*-*-D2'))
    want=defaultdict(int)
    for folder in dirs:
        f=folder/'summary.json'
        if f.exists():
            z=json.loads(f.read_bytes())
            for v in z['terminal']:
                mask,ar=parse(v);text=v.split(' ',1)[1]
                for j,k in enumerate(by):
                    if mask>>pats.index(k[:3])&1:want[text]|=1<<j
    src=d/f'fourth-{mid}.sectors';src.write_text(''.join(f'{v} {k}\n' for k,v in sorted(want.items())))
    if not want:return
    with (d/'fourth.in').open() as fi:cpp=subprocess.check_output([w/'traffic',src,'3'],stdin=fi,text=True).splitlines()
    with src.open() as fi:rust=subprocess.check_output([w/'tracks-check',d/'fourth.audit','3'],stdin=fi,text=True).splitlines()
    assert cpp==rust and len(cpp)==len(want);out=d/f'fourth-{mid}.verdict';out.write_text(''.join(v+'\n' for v in cpp));print(Counter(x.split()[0] for x in cpp))
if __name__=='__main__':
    w=Path(sys.argv[1])
    if len(sys.argv)==2:build(w)
    else:run(w,int(sys.argv[2]))
