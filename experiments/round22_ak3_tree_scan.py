"""Decide derived terminal-only spheres and retain their operation-pants derivations."""
import argparse,json
from pathlib import Path
from types import SimpleNamespace
from multiprocessing import Pool
import round22_ak3_hybrid as hy
from round22_ak3_pants_trees import catalogue
def job(task):
    ws,uses=task;idx=hy.ident(ws);p=a.dest/(idx+'.json')
    if p.exists():return
    z=hy.solve(list(ws),True,a.depth)
    if z:hy.write(p,dict(node=idx,hit=z['hit'],uses=uses))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('hits',type=Path);ap.add_argument('dest',type=Path)
    ap.add_argument('--cap',type=int,default=16);ap.add_argument('--depth',type=int,default=2);ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--enhanced',action='store_true')
    a=ap.parse_args();a.dest.mkdir(parents=True,exist_ok=True)
    hy.args=SimpleNamespace(dest=a.work/'hybrid',native=str(a.work/'contract2'),split=str(a.work/'split2'),seconds=.3,masked=[str(a.work/'mask'),str(a.work/'colour')],mask_seconds=4,near=False)
    if a.enhanced:
        hy.args.circuits=str(a.work/'circuitcheck');hy.args.circuit_budget=40;hy.args.maxcycles=4000
        hy.args.links=str(a.work/'liftcheck');hy.args.link_limit=40000;hy.args.link_seconds=10
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    hits={p.stem:json.loads(p.read_text()) for p in a.hits.glob('*.json')}
    with Pool(a.workers) as pool:
        for _ in pool.imap_unordered(job,sorted(catalogue(src,hits,a.cap).items(),key=lambda e:len(e[0]))):pass
