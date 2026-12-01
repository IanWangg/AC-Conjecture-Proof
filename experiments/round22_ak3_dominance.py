"""Transfer a checked decision through signed ambient changes and inverse-pair insertion."""
from collections import Counter,defaultdict
from itertools import permutations,product
from functools import lru_cache
from pathlib import Path
import argparse,hashlib,json,os
from round22_ak3_shared import necklace,inverse,reduce,spherical_factors,reorder,conjugator
from round22_ak3_menu import menu
from round22_ak3_controls import MODES
from round22_ak3_disks_collect import dump,digest

CHARTS=[(a,b) for u,v in permutations('xy') for a in (u,u.upper()) for b in (v,v.upper())]
@lru_cache(maxsize=100000)
def mapped(w,a,b,flip):
    return (inverse(w) if flip else w).translate(str.maketrans('xXyY',a+a.swapcase()+b+b.swapcase()))
def signature(ws):
    c=Counter()
    for w in ws:
        v=necklace(inverse(w))
        if w<v:c[w]+=1
        else:c[v]-=1
    return tuple(sorted((w,z) for w,z in c.items() if z))
def main(work):
    cats=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    leaf=work/'hybrid/nodes';top=work/'hybrid/top';available=defaultdict(list);todos=[];count=Counter()
    def add(ws,data):
        for a,b in CHARTS:
            for flip in (False,True):
                mapped_ws=tuple(sorted(necklace(mapped(w,a,b,flip)) for w in ws))
                available[signature(mapped_ws)].append((mapped_ws,data,(a,b,flip)))
    def record(m,r,i,e,higher):
        name=f'{m}-{r:02}-{i:02}.json';ws=sorted(map(necklace,e['boundary']));h=digest(ws)
        p=leaf/(h+'.json');t=top/name
        if p.exists():
            v=json.loads(p.read_bytes());add(ws,(h,v['hit']))
            if not higher and not t.exists():dump(t,dict(node=h,hit=v['hit']))
            return
        dirs=['high-contract','high-split'] if higher else ['contract-results','split-results']
        if all((work/d/name).exists() for d in dirs):
            c,s=[json.loads((work/d/name).read_bytes()) for d in dirs];assert c['hit']==s['hit']
            v=dict(words=ws,method='contract',hit=c['hit'],joins=c['joins'],split_joins=s['joins'],splits=s['splits'])
            if c['hit']:
                facts=spherical_factors(e['boundary'],c['witness'])
                v['factors']=reorder(list(map(necklace,e['boundary'])),facts,ws)
            # Only files actually referred to by a top-level proof are exported.
            dump(p,v);add(ws,(h,v['hit']))
        elif not higher and not t.exists():todos.append((name,ws))
    for m in MODES:
        for r,pair in enumerate(cats[:9],1):
            for j,e in enumerate(menu(m,pair)):record(m,r,j,e,False)
    for name,ws in todos:
        cc=Counter(ws)
        for child,(h,hit),chart in available[signature(ws)]:
            if (hit and Counter(child)<=cc) or (not hit and cc<=Counter(child)):
                v=dict(words=ws,method='inclusion',hit=hit,child=h,chart=chart)
                if hit:
                    old=json.loads((leaf/(h+'.json')).read_bytes());a,b,flip=chart
                    labels=[necklace(mapped(t,a,b,flip)) for t in old['words']]
                    tt=[mapped(t,a,b,flip) for t in old['factors']]
                    if flip:labels.reverse();tt.reverse()
                    delta=cc-Counter(labels)
                    while delta:
                        t=next(iter(delta));u=necklace(inverse(t));assert delta[u]
                        labels.extend([t,u]);tt.extend([t,inverse(t)])
                        delta.subtract([t,u]);delta=+delta
                    v['factors']=reorder(labels,tt,ws)
                    assert not reduce(''.join(v['factors']))
                key=digest(ws)
                if key==h:continue
                dump(leaf/(key+'.json'),v);dump(top/name,dict(node=key,hit=hit));count['hit' if hit else 'negative']+=1;break
    print(json.dumps(count))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);main(ap.parse_args().work)
