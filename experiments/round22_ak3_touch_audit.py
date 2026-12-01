"""Independent checks of a specified contact of two pieces and an arbitrary third attachment."""
from pathlib import Path
from multiprocessing import Pool
import argparse,json,subprocess
from round22_ak3_component_audit import independent
from round22_ak3_component_contacts import encode as contact
from round22_ak3_frontiers import encode as disjoint
from round22_ak3_three_contacts import families
from round22_ak3_disks_collect import dump
def run(tag):
    m,e,pair,groups=cases[tag];out=opts.work/'touch-audit'/(tag+'.json')
    if out.exists() and not opts.recheck:return
    args=[opts.work/'twocomp',str(opts.depth)]
    raw=subprocess.check_output(args,input=disjoint(tag,m,e,groups)+'\n',text=True).splitlines()
    if len(raw)!=1 or raw[0].split()[2:4]!=['0','0']:print('open bridge',tag,flush=True);return
    expected={int(s.split(',')[0]):list(map(int,s.split(',')[1:])) for s in raw[0].split()[4:]}
    v=subprocess.check_output([opts.work/'compcontacts'],input=contact(tag,m,e,groups,pair)+'\n',text=True).splitlines()
    if len(v)!=1:print('open contact',tag,flush=True);return
    c=list(map(int,v[0].split()[2:]));q,y=independent(m,e,pair,[s[2] for s in groups],opts.depth)
    assert expected==q and c==y and not any(c[1:])
    result=dict(depth=opts.depth,tests=q,contacts=c)
    if out.exists():assert json.loads(out.read_bytes())==json.loads(json.dumps(result))
    dump(out,result);print(tag,flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('names',nargs='+');a.add_argument('--workers',type=int,default=1);a.add_argument('--recheck',action='store_true',help='rerun completed sectors and compare with saved receipts');a.add_argument('--depth',type=int,default=16);opts=a.parse_args()
    cases={t:(m,e,p,g) for name in opts.names for t,m,e,p,g in families(opts.work,name)}
    (opts.work/'touch-audit').mkdir(exist_ok=True)
    # Interleave the two input orientations for an interrupted checkpoint.
    with Pool(opts.workers) as pool:
        for _ in pool.imap_unordered(run,sorted(cases,key=lambda t:t.split('_')[1:])):pass
