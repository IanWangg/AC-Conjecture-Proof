"""Separate the spheres retaining essential kernel curves from the finite nonempty-sewing list."""
import argparse,json,subprocess
from pathlib import Path
from round22_ak3_atlas import Atlas
from round22_ak3_disks_collect import digest,dump
from round22_ak3_menu import menu
from round22_ak3_orbits import orbit
from round22_ak3_shared import necklace,inverse
def run(w,names):
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')]
    dest=w/'pinch-higher';(dest/'nodes').mkdir(exist_ok=True,parents=True);(dest/'top').mkdir(exist_ok=True)
    engine=Atlas(w,dest,'skip')
    try:
        for name in names:
            p=dest/'top'/(name+'.json')
            if p.exists():continue
            m,r,i=name.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(i)];raw=e['boundary'];ws=tuple(sorted(map(necklace,raw)))
            z=e['multiplicities'];pinches=[]
            for a in range(min(z[:2])+1):
                for b in range(min(z[2:])+1):
                    if not(a or b):continue
                    c=ws
                    for nn,u in zip([a,b],pair):
                        c=list(c)
                        for _ in range(nn):c.remove(necklace(u));c.remove(necklace(inverse(u)))
                    c=tuple(c);ans=[]
                    for prog in ['split2','contract2']:
                        ans.append(subprocess.check_output([w/prog],input=' '.join(c)+'\n',text=True).split()[0])
                    assert ans[0]==ans[1]
                    if ans[0]=='1':
                        st=engine.atlas(c)
                        pinches.append(dict(removed=[a,b],words=c,node=digest(c),classes=len(st)))
            ss=engine.atlas(ws);hist={}
            for state in ss:
                terms=list(state);tags=list(ws);ordered=[]
                for u in raw:
                    i=tags.index(necklace(u));tags.pop(i);ordered.append(terms.pop(i))
                for v in orbit(m,e,ordered)['histories']:
                    s=''.join('+' if n==1 else '-' for n in v['signs']);hist[s]=hist.get(s,0)+v['compatible']
            dump(p,dict(root=digest(ws),nonempty_classes=len(ss),compatible=hist,pinches=pinches))
            print(name,len(ss),len(pinches),hist,flush=True)
    finally:engine.close()
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('names',nargs='+');o=a.parse_args();run(o.work,o.names)
