"""Distribute one forced outer rim over independent face-budget subproblems."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import argparse,subprocess,json,os,time
from round22_ak3_branch import children,forced
from round22_ak3_menu import menu
from round22_ak3_shared import inverse,necklace
from round22_ak3_disks_collect import digest,dump
def main(w,name,nworkers):
    m,r,j=name.split('-');pair=[p.split() for p in open('certificates/round18_ak3_c33_low20.tsv')][int(r)-1]
    z=menu(m,pair)[int(j)];ws=tuple(sorted(map(necklace,z['boundary'])));rim=necklace(z['boundary'][-1]);i=ws.index(rim);p=0
    assert forced(ws,i,p);cc=children(ws,i,p);dir=w/'rim-fan';dir.mkdir(exist_ok=True);nodes=w/'hybrid/nodes'
    req=' '.join(map(str,[i,p,*ws]))+'\n'
    assert {tuple(t) for t in json.loads(subprocess.check_output([w/'contacts'],input=req,text=True))}==set(cc)
    def run(t):
        child,info=t;h=digest(child);dest=nodes/(h+'.json')
        if dest.exists():assert not json.loads(dest.read_bytes())['hit'];return
        merged=info[4];assert merged;rem=Counter(child);rem[merged]-=1
        budget=[rem[necklace(a)]+rem[necklace(inverse(a))] for a in pair];assert sum(budget)==len(child)-1
        checks={}
        for prog in ['area','disk']:
            path=dir/(h+'-'+prog+'.json')
            if not path.exists():
                start=time.monotonic();line=' '.join([*pair,merged,*map(str,budget)])+'\n';out=subprocess.check_output([w/prog],text=True,input=line,env=dict(os.environ,AK_DISK_CACHE='5500000')).split(maxsplit=4)
                hit,join,split,visit=map(int,out[:4]);assert not hit
                dump(path,dict(hit=False,joins=join,splits=split,visits=visit,seconds=time.monotonic()-start));print(prog,h[:12],join,flush=True)
            checks[prog]=json.loads(path.read_bytes())
        dump(dest,dict(method='disk',words=child,hit=False,source=pair,rim=merged,budget=budget,checks=checks,joins=checks['area']['joins'],splits=checks['area']['splits']))
    with ThreadPoolExecutor(nworkers) as threads:list(threads.map(run,cc.items()))
    h=digest(ws);top=w/'hybrid/top'/(name+'.json')
    if not top.exists():
        dump(nodes/(h+'.json'),dict(method='branch',words=ws,hit=False,root=i,endpoint=p,children=[digest(t) for t in cc],joins=len(cc)))
        dump(top,dict(node=h,hit=False))
    print('complete',name,len(cc),flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('name');a.add_argument('--workers',type=int,default=1);v=a.parse_args();main(v.work,v.name,v.workers)
