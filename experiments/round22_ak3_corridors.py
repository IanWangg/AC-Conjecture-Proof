"""Enumerate all assignments of marked peripheral vertices to a signed expansion."""
from collections import defaultdict,Counter
from itertools import permutations,product
from pathlib import Path
from round22_ak3_pinch_data import chart_path
import argparse,json
from round22_ak3_coset_moves import sites,pinched
from round22_ak3_orbits import Core
from round22_ak3_menu import menu
def rules(labels,values,m,f,s):
    word,edges=sites(m,f,s);kinds=sorted(set(labels));sets=[set(permutations([q for c,q in zip(labels,values) if c==k])) for k in kinds]
    rr=set()
    for sel in product(*sets):
        groups={k:iter(a) for k,a in zip(kinds,sel)};arr=[next(groups[k]) for k in word]
        rule=[];ok=True
        for ops in edges.values():
            pairs=sorted(set((arr[i],arr[j]) for i,j in ops))
            if len({a for a,b in pairs})!=len(pairs) or len({b for a,b in pairs})!=len(pairs):ok=False;break
            if len(pairs)>1:rule.append(tuple(pairs))
        if ok:rr.add(tuple(sorted(rule,key=lambda a:(-len(a),a))))
    return sorted(rr)
def make(w,folder="pinch-higher",names=None):
    all_=pinched(w,folder,names);src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')]
    for name,obj in all_.items():
        m,r,j=name.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(j)]
        z=json.loads(chart_path(w,folder,name).read_bytes())['pinches'][0]
        st=json.loads((w/folder/'nodes'/(z['node']+'.json')).read_bytes())['states'][0];h=Core(st);u=pair[z['removed'].index(1)]
        row=[name,h.n,len(h.positive),*(t for edge in h.positive for t in edge),u,len(obj['disjoint'])]
        for s in obj['disjoint']:
            rr=rules(obj['labels'],obj['points'],m,e['first_receiver'],[1 if c=='+' else -1 for c in s]);row.extend([s,len(rr)])
            for rule in rr:
                row.append(len(rule))
                for edges in rule:row.extend([len(edges),*(v for p in edges for v in p)])
        yield ' '.join(map(str,row))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('--folder',default='pinch-higher');ap.add_argument('--names',nargs='+');v=ap.parse_args();print('\n'.join(make(v.work,v.folder,v.names)))
