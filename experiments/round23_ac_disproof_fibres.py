"""Intrinsic dihedral source and homogeneous phase checks, including a first-switch rose."""
import argparse
from collections import Counter
from itertools import permutations,product
import json
from pathlib import Path
import subprocess
import sys
from round23_ac_disproof_axis import graph_basis,fold
from round23_ac_disproof_dihedral_root import FORMS,dot,join_graphs,pm,commutator
from round23_ac_disproof_phase_fibre import actions,direct_phase,schreier_phase


def first_rose(c,independent):
    t='x' if c.lower()=='y' else 'y'
    make=direct_phase if independent else schreier_phase
    for a,b in permutations(FORMS,2):
        if (a[0]*b[1]-a[1]*b[0])%2==0:continue
        v=(a[1]%2,a[0]%2);w=(b[1]%2,b[0]%2)
        h,=tuple(n for n in product(range(2),repeat=2) if dot(n,v)%2 and dot(n,w)%2)
        d=commutator(actions(t,h,independent)[1:],3)
        for i,j in permutations(range(3),2):
            if (4*(i-j))%3 not in {d%3,-d%3}:continue
            left=make(t,12,a,h,i,3);right=make(t,12,b,h,j,3)
            if join_graphs(left,right,c)!=(0,0,0,0):continue
            words=[*graph_basis(left),*(c+w+pm.inverse(c) for w in graph_basis(right))]
            assert fold(words)==(0,0,0,0)
            return [*a,*b]
    raise ValueError('missing first-switch rose')


def catalogue(path):
    counts=Counter()
    for s in path.read_text().splitlines():
        if s.startswith('S '):
            fields=s.split();counts['children']+=1
            if fields[5]=='1':counts['roses']+=1
    return dict(counts)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('--independent',action='store_true')
    o=p.parse_args();w=o.work.resolve();w.mkdir(parents=True,exist_ok=True)
    source=w/'intrinsic-fibre-domain.txt';source.write_text('XyYXYxXyY\n')
    def run(name,args):
        s=Path(__file__).with_name('round23_ac_disproof_'+name+'.py')
        cmd=[sys.executable,'-B',s,*map(str,args),'--workers','1']
        if o.independent:cmd.append('--independent')
        return json.loads(subprocess.check_output(cmd,text=True))
    starts={n:run('source_fibre',[source,w,n,3]) for n in (3,5)}
    heights=run('suffix',[2,12,2,w]);seed=w/'height12-source.json';seed.write_text(json.dumps(heights))
    phase=run('source_fibre',[seed,w,3,2,'--phase-height',12])
    code='schreier' if o.independent else 'engine'
    root=w/f'phase12-sourceD3-four2-{code}'
    # Include the actual four signed orientations even when one is redundant for a length-two suffix.
    from round23_ac_disproof_phase_fibre import write_phase_library
    counts={}
    for c in 'xXyY':
        path=root/(c+'.dat')
        if not path.exists():write_phase_library(path,c,3,o.independent,12)
        counts[c]=dict(catalogue(path),first_rose_normals=first_rose(c,o.independent))
    print(json.dumps(dict(literal_source=starts,height12=heights,phase_dihedral=phase,
                          first_opposite_transport=counts),sort_keys=True,indent=2))
