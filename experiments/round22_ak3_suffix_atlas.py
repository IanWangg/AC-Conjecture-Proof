"""Check entire marked spherical families after committing to a genuine first product."""
from pathlib import Path
from collections import Counter
import argparse
import gzip
import json
from round22_ak3_shared import necklace, receivers
from round22_ak3_menu import menu
from round22_ak3_atlas import Pinch
from round22_ak3_cached_atlas import CachedAtlas
from round22_ak3_disks_collect import digest,dump
from round22_ak3_orbits import orbit
from round22_ak3_bundle import gzip_json,files
from round22_ak3_subgroups import marked_nodes,terms_for,verify

def group(words,state,pair):
    from round22_ak3_orbits import Core
    from round22_ak3_coset_moves import oriented_point
    from round22_ak3_shared import inverse
    h=Core(state);labels={necklace(u if d==1 else inverse(u)):(i,d) for i,u in enumerate(pair) for d in (-1,1)}
    points=[]
    for u,t in zip(words,state):
        if u not in labels:continue
        i,d=labels[u];c='xy'[i];points.append((c if d==1 else c.upper(),oriented_point(h,t,pair[i],d)))
    return h,points,list(zip(words,state))

def bridges(w,tag,m,e,pair,groups,depth):
    import subprocess
    from round22_ak3_component_audit import independent
    from round22_ak3_frontiers import encode as port
    from round22_ak3_component_contacts import encode as contact
    raw=subprocess.check_output([w/'twocomp',str(depth)],input=port(tag,m,e,groups)+'\n',text=True).splitlines()
    if len(raw)!=1 or raw[0].split()[2:4]!=['0','0']:return dict(closed=False)
    totals={int(s.split(',')[0]):list(map(int,s.split(',')[1:])) for s in raw[0].split()[4:]}
    cs=subprocess.check_output([w/'compcontacts'],input=contact(tag,m,e,groups,pair)+'\n',text=True).splitlines()
    if len(cs)!=1:return dict(closed=False)
    verts=list(map(int,cs[0].split()[2:]));a,b=independent(m,e,pair,[g[2] for g in groups],depth)
    assert a==totals and b==verts and not any(b[1:])
    return dict(closed=True,depth=depth,tests=a,vertices=b)

ARCHIVE=Path('certificates/round22_ak3_prefix_subgroups.json.gz')

def entries(w):
    cases={};source=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')]
    for key,rec in files(w/'first-products').items():
        if not rec['area'][0]:continue
        a,b,rim,na,nb=rec['query'].split()
        for name,sign,depth in rec['labels']:
            m,r,j=name.split('-');old=menu(m,source[int(r)-1])[int(j)];first=old['first_receiver']
            rest=receivers(m,first)[1:];mode=''.join('A' if t==rest[0] else 'B' for t in rest[:-1])
            sg=tuple(1 if c=='+' else -1 for c in sign[1:])
            from round22_ak3_menu import signed_expansion,census
            goal=census(signed_expansion(mode,rest[0],sg))
            for i,v in enumerate(menu(mode,[a,b])):
                if v['first_receiver']==rest[0] and tuple(v['multiplicities'])==goal:break
            else:raise AssertionError('suffix absent')
            assert necklace(v['boundary'][-1])==necklace(rim)
            cases[key+'_'+str(i)]=(mode,[a,b],v)
    return cases

def main(a):
    w=a.work;dest=w/'prefix-atlas'
    for sub in ('nodes','top'):(dest/sub).mkdir(parents=True,exist_ok=True)
    cases=entries(w);dp=w/'prefix-pinch'
    for sub in ('nodes','top','bridges'):(dp/sub).mkdir(parents=True,exist_ok=True)
    if a.verify:
        packet=json.loads(gzip.decompress(ARCHIVE.read_bytes()))
        verify(w,a.full,['atlas-five','pinch-five'],dict(packet,**{'orbit-higher':{},'orbit-five':{}}),lambda key,source:cases[key])
        for k,tests in packet['bridge_tests'].items():
            m,pair,e=cases[k];data=packet['pinch-five'];z=data['roots'][k]['pinches'][0];i=z['removed'].index(1)
            ann=pair[i];from round22_ak3_shared import inverse
            ring=group([necklace(ann),necklace(inverse(ann))],[ann,inverse(ann)],pair)
            for idx,(st,test) in enumerate(zip(data['nodes'][z['node']]['states'],tests)):
                if test['closed']:
                    out=bridges(w,k,m,e,pair,[group(z['words'],st,pair),ring],test['depth'])
                    assert json.loads(json.dumps(out))==test
        return
    if a.pack:
        roots=files(dest/'top');starts=[v['root'] for v in roots.values()]
        pr=files(dp/'top');extras=[z['root'] for z in pr.values()]+[x['node'] for z in pr.values() for x in z['pinches']]
        gzip_json(ARCHIVE,{'atlas-five':dict(roots=roots,nodes=marked_nodes(dest,starts)),'pinch-five':dict(roots=pr,nodes=marked_nodes(dp,extras)), 'bridge_tests':files(dp/'bridges')});return
    solver=CachedAtlas(w,dest,None)
    try:
        for k,(m,pair,e) in cases.items():
            p=dest/'top'/(k+'.json')
            if p.exists():continue
            solver.set_pair(pair);ws=tuple(sorted(map(necklace,e['boundary'])));root=digest(ws)
            try:states=solver.atlas(ws)
            except Pinch:
                dump(p,dict(root=root,pinch=True));print(k,'separating',flush=True);continue
            hits=Counter()
            for st in states:
                for h in orbit(m,e,terms_for(e,ws,st))['histories']:
                    hits[''.join('+' if v==1 else '-' for v in h['signs'])]+=int(h['compatible'])
            dump(p,dict(root=root,pinch=False,classes=len(states),compatible=hits));print(k,len(states),hits,flush=True)
    finally:solver.close()
    from round22_ak3_shared import inverse
    solver=CachedAtlas(w,dp,'skip')
    try:
        for k,(m,pair,e) in cases.items():
            if not json.loads((dest/'top'/(k+'.json')).read_bytes()).get('pinch'):continue
            if (dp/'bridges'/(k+'.json')).exists():continue
            solver.set_pair(pair);ws=tuple(sorted(map(necklace,e['boundary'])));z=e['multiplicities'];positive=[]
            for a0 in range(min(z[:2])+1):
                for b0 in range(min(z[2:])+1):
                    if not(a0 or b0):continue
                    sub=list(ws)
                    for u,t in zip(pair,(a0,b0)):
                        for _ in range(t):sub.remove(necklace(u));sub.remove(necklace(inverse(u)))
                    if solver.positive(tuple(sub)):positive.append(([a0,b0],sub))
            if len(positive)!=1 or sum(positive[0][0])!=1:continue
            (removed,sub),=positive;ss=solver.atlas(tuple(sub));states=solver.atlas(ws);hits=Counter()
            for st in states:
                for h in orbit(m,e,terms_for(e,ws,st))['histories']:
                    hits[''.join('+' if v==1 else '-' for v in h['signs'])]+=int(h['compatible'])
            info=dict(removed=removed,words=sub,node=digest(sub),classes=len(ss))
            dump(dp/'top'/(k+'.json'),dict(root=digest(ws),nonempty_classes=len(states),compatible=hits,pinches=[info]))
            ann=pair[removed.index(1)];ring=group([necklace(ann),necklace(inverse(ann))],[ann,inverse(ann)],pair)
            tests=[bridges(w,k,m,e,pair,[group(sub,st,pair),ring],16) for st in ss]
            dump(dp/'bridges'/(k+'.json'),tests);print(k,len(states),hits,'bridge tests',[t['closed'] for t in tests],flush=True)
    finally:solver.close()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('--verify',action='store_true')
    p.add_argument('--full',action='store_true');p.add_argument('--pack',action='store_true');main(p.parse_args())
