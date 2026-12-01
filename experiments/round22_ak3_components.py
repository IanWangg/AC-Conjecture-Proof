"""Separate nonpinching components when both single opposite pairs and their union can split."""
from collections import Counter
from pathlib import Path
import argparse,json
from round22_ak3_disk_atlas import DiskAtlas
from round22_ak3_shared import inverse,necklace
from round22_ak3_disks_collect import digest,dump
from round22_ak3_menu import menu
from round22_ak3_orbits import orbit
from round22_ak3_subgroups import terms_for
def run(w,names,cached=False):
    from round22_ak3_cached_atlas import CachedAtlas
    dest=w/'pinch-five';solver=(CachedAtlas if cached else DiskAtlas)(w,dest,'skip');src=[r.split() for r in open('certificates/round18_ak3_c33_low20.tsv')]
    folder=w/'components-five';folder.mkdir(exist_ok=True)
    for name in names:
        m,r,i=name.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(i)];solver.set_pair(pair);ws=tuple(sorted(map(necklace,e['boundary'])))
        f=w/'seams-five'/(name+'.json');scans=json.loads(f.read_bytes());n=e['multiplicities']
        assert len(scans)==(min(n[:2])+1)*(min(n[2:])+1)-1
        assert {k for k,z in scans.items() if z['hit']}=={'1-0','0-1','1-1'}
        parts=[tuple(sorted(map(necklace,[v,inverse(v)]))) for v in pair];roots={}
        def one(label,words):
            states=solver.atlas(words);roots[label]=dict(node=digest(words),classes=len(states),words=words)
            dump(folder/(name+'.json'),roots);print(name,label,len(states),flush=True)
            return states
        def complement(omitted):
            rest=Counter(ws);rest.subtract(omitted);assert min(rest.values())>=0;return tuple(sorted(rest.elements()))
        one('A',parts[0]);one('B',parts[1]);one('AB',tuple(sorted(parts[0]+parts[1])))
        one('minusAB',complement(parts[0]+parts[1]));one('minusA',complement(parts[0]));one('minusB',complement(parts[1]))
        states=one('root',ws);ans=Counter()
        for st in states:
            for h in orbit(m,e,terms_for(e,ws,st))['histories']:ans[''.join('+' if k>0 else '-' for k in h['signs'])]+=int(h['compatible'])
        roots['root']['compatible']=ans;dump(folder/(name+'.json'),roots)
    solver.close()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('names',nargs='+');p.add_argument('--cached',action='store_true');v=p.parse_args();run(v.work,v.names,v.cached)
