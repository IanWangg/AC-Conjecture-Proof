"""Look for unbounded common-row obstructions among trees of powered operation pants."""
from pathlib import Path
from types import SimpleNamespace
from multiprocessing import Pool
from itertools import product
import argparse,json
from round22_ak3_power_trees import select,valid_tree,faces
from round22_ak3_menu import menu,census,signed_expansion
from round22_ak3_shared import necklace,inverse
import round22_ak3_hybrid as hy
def run(p):
    if not json.loads(p.read_bytes())['hit']:return
    m,r,i=p.stem.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(i)];f=e['first_receiver'];P=inverse(e['boundary'][-1])
    for s in product((-1,1),repeat=len(m)+1):
        if census(signed_expansion(m,f,s))!=tuple(e['multiplicities']):continue
        tag=p.stem+'-'+''.join('p' if z==1 else 'm' for z in s)
        for _,ws,tree in select(pair,m,f,s,P,a.width,a.pcap,a.keep):
            h=hy.ident(ws);q=a.dest/(tag+'-'+h+'.json')
            if q.exists():
                if not json.loads(q.read_bytes())['hit']:break
                continue
            node=hy.solve(list(ws),True,a.depth)
            if node:
                out=dict(node=h,hit=node['hit'],case=p.stem,signs=s,tree=tree)
                audit(pair,m,f,s,P,ws,tree);hy.write(q,out)
                if not node['hit']:print('UNBOUNDED',p.stem,s,h,flush=True);break
def audit(pair,m,f,s,P,ws,tree):
    last=2*(len(s)+2)-1
    F={tuple(sorted(v)) for v in faces(m,f,tuple(s))};ends={1,2,3,4,last,last+1}
    roots=[];labels=[]
    for v in tree:
        z,t=valid_tree(v,F,ends);roots.append(z);labels+=t
    assert tuple(sorted(roots)) in F
    words={1:pair[0],3:pair[1],last:P};words.update({k+1:v*2 for k,v in list(words.items())})
    assert sorted(necklace(words[abs(z)] if z>0 else inverse(words[-z])) for z in labels)==list(ws)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('hits',type=Path);ap.add_argument('dest',type=Path)
    ap.add_argument('--width',type=int,default=13);ap.add_argument('--keep',type=int,default=12);ap.add_argument('--pcap',type=int,default=2);ap.add_argument('--depth',type=int,default=0);ap.add_argument('--workers',type=int,default=1);a=ap.parse_args()
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    a.dest.mkdir(exist_ok=True)
    w=a.work;hy.args=SimpleNamespace(dest=w/'hybrid',native=str(w/'contract2'),split=str(w/'split2'),seconds=.3,arcs=[str(w/'arcs'),str(w/'surgery')],arc_seconds=1.4,arc_limit=50000)
    with Pool(a.workers) as pool:
        for _ in pool.imap_unordered(run,sorted(a.hits.glob('*.json'))):pass
