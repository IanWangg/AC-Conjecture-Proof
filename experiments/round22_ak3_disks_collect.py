"""Merge independent face-budget receipts and replay traced positive disk decompositions."""
from pathlib import Path
import argparse,hashlib,json,os
from round22_ak3_splits_replay import factors,orient
from round22_ak3_menu import menu
from round22_ak3_shared import necklace,reduce,conjugator
def dump(p,v):
    q=p.with_suffix('.'+str(os.getpid())+'.tmp');q.write_text(json.dumps(v,separators=(',',':')));q.replace(p)
def digest(w):return hashlib.sha256(' '.join(w).encode()).hexdigest()
def main(w):
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()];dest=w/'hybrid'
    (dest/'nodes').mkdir(exist_ok=True,parents=True);(dest/'top').mkdir(exist_ok=True)
    names={p.name for d in ['area-results','disk-results'] for p in (w/d).glob('*.json')}
    for name in sorted(names):
        top=dest/'top'/name
        if top.exists():continue
        data={d:json.loads((w/f/name).read_bytes()) for d,f in [('contract','contract-results'),('split','split-results'),('area','area-results'),('disk','disk-results')] if (w/f/name).exists()}
        assert len({u['hit'] for u in data.values()})==1
        hit=next(iter(data.values()))['hit']
        if not (len(data)>=2 or hit and 'disk' in data):continue
        if hit and 'disk' not in data:continue
        m,r,j=Path(name).stem.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(j)];raw=e['boundary'];ws=sorted(map(necklace,raw));key=digest(ws)
        n=e['multiplicities'];A=n[0]+n[1];B=n[2]+n[3]
        p=dest/'nodes'/(key+'.json')
        if not p.exists():
            sides={s:{k:v for k,v in u.items() if k in ('joins','splits','visits','hit')} for s,u in data.items()}
            primary=next(data[d] for d in ['area','disk'] if d in data)
            v=dict(method='disk',words=ws,hit=hit,source=pair,rim=raw[-1],budget=[A,B],checks=sides,
                   joins=primary['joins'],splits=primary['splits'])
            if hit:
                tree=data['disk']['proof'];v['factors']=orient(tree[1],factors(tree,w/'contract2'),ws)
                assert not reduce(''.join(v['factors']))
                for u,b in zip(ws,v['factors']):conjugator(u,b)
            dump(p,v)
        assert json.loads(p.read_bytes())['hit']==hit
        dump(top,dict(node=key,hit=hit))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);main(ap.parse_args().work)
