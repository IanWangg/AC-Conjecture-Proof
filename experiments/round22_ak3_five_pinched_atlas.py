"""Enumerate the nonempty sewings and complementary charts of a pinchable minimum equation."""
from pathlib import Path
import argparse,json
from round22_ak3_rim_atlas import RimAtlas
from round22_ak3_shared import inverse,necklace
from round22_ak3_subgroups import terms_for
from round22_ak3_orbits import orbit
from round22_ak3_menu import menu
from round22_ak3_disks_collect import digest,dump
def run(w,names,disk=False,cached=False):
    src=[r.split() for r in open('certificates/round18_ak3_c33_low20.tsv')];dest=w/'pinch-five'
    for part in ('top','nodes','complements'):(dest/part).mkdir(parents=True,exist_ok=True)
    from round22_ak3_disk_atlas import DiskAtlas
    from round22_ak3_cached_atlas import CachedAtlas
    solver=(CachedAtlas if cached else DiskAtlas if disk else RimAtlas)(w,dest,'skip')
    try:
        for name in names:
            m,r,i=name.split('-');pair=src[int(r)-1];solver.set_pair(pair);e=menu(m,pair)[int(i)];z=e['multiplicities']
            scans=json.loads((w/'seams-five'/(name+'.json')).read_bytes());expected=(min(z[:2])+1)*(min(z[2:])+1)-1
            if len(scans)!=expected:continue
            choices=[tuple(map(int,k.split('-'))) for k,v in scans.items() if v['hit']]
            if not choices or any(sum(q)!=1 for q in choices):continue
            ws=tuple(sorted(map(necklace,e['boundary'])));pin=[]
            for a,b in choices:
                words=list(ws)
                for u,n in zip(pair,(a,b)):
                    for j in range(n):words.remove(necklace(u));words.remove(necklace(inverse(u)))
                child=tuple(words);states=solver.atlas(child);pin.append(dict(removed=[a,b],words=child,node=digest(child),classes=len(states)))
            dump(dest/'complements'/(name+'.json'),dict(root=digest(ws),pinches=pin));print(name,'complements',[(z['removed'],z['classes']) for z in pin],flush=True)
            top=dest/'top'/(name+'.json')
            if top.exists():continue
            ans={};states=solver.atlas(ws)
            for st in states:
                for v in orbit(m,e,terms_for(e,ws,st))['histories']:
                    s=''.join('+' if k>0 else '-' for k in v['signs']);ans[s]=ans.get(s,0)+int(v['compatible'])
            dump(top,dict(root=digest(ws),nonempty_classes=len(states),compatible=ans,pinches=pin))
            print(name,'nonempty states',len(states),ans,flush=True)
    finally:solver.close()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('names',nargs='+');p.add_argument('--disk',action='store_true');p.add_argument('--cached',action='store_true');v=p.parse_args();run(v.work,v.names,v.disk,v.cached)
