"""Schedule only missing independent sides, checking longer primitive rims first."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse,json,os,subprocess,time
from round22_ak3_menu import menu
from round22_ak3_controls import MODES
from round22_ak3_disks_collect import dump,digest
from round22_ak3_splits_replay import factors,orient
from round22_ak3_area_replay import recover
from round22_ak3_shared import necklace
def main():
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--outer',action='store_true');ap.add_argument('--seconds',type=float);ap.add_argument('--cache',type=int,default=2000000);ap.add_argument('--modes',nargs='+',default=MODES)
    ap.add_argument('--rows',nargs='+',type=int,default=list(range(1,10)));a=ap.parse_args();w=a.work
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    for d in ('area-results','disk-results','hybrid/top','hybrid/nodes'):(w/d).mkdir(parents=True,exist_ok=True)
    def load(p):return json.loads(p.read_bytes())
    def sides(name):return {p:load(w/d/name) for p,d in [('contract','contract-results'),('split','split-results'),('disk','disk-results'),('area','area-results')] if (w/d/name).exists()}
    jobs=[]
    for m in a.modes:
        for row in a.rows:
            pair=src[row-1]
            for i,e in enumerate(menu(m,pair)):
                name=f'{m}-{row:02}-{i:02}.json'
                if (w/'hybrid/top'/name).exists():continue
                ss=sides(name)
                if 'contract' in ss and 'split' in ss:continue
                z=e['multiplicities'];balance=sum(min(z[j],z[j+1]) for j in (0,2))
                key=(-int(bool(ss)),balance,-len(e['boundary'][-1]),a.rows.index(row))
                jobs.append((key,name,pair,e))
    def run(task):
        _,name,pair,e=task;top=w/'hybrid/top'/name
        if top.exists():return
        ss=sides(name);words=sorted(map(necklace,e['boundary']));key=digest(words);p=w/'hybrid/nodes'/(key+'.json')
        rim=e['boundary'][-1];n=e['multiplicities'];budget=[sum(n[:2]),sum(n[2:])];req=' '.join([*pair,rim,*map(str,budget)])+'\n'
        def finish():
            assert len({z['hit'] for z in ss.values()})<=1
            ref=next(iter(ss.values()),{})
            if not ref:return False
            if p.exists():
                assert load(p)['hit']==ref['hit'];dump(top,dict(node=key,hit=ref['hit']));return True
            terms=None
            if ref['hit']:
                if ss.get('disk',{}).get('proof'):
                    t=ss['disk']['proof'];terms=orient(t[1],factors(t,w/'contract2'),words)
                elif ss.get('area',{}).get('trace'):terms=recover(pair,ss['area']['trace'],w/'contract2',words)
                else:return False
            elif len(ss)<2:return False
            if not ('area' in ss or 'disk' in ss):return False
            primary=ss.get('area',ss.get('disk'));checks={s:{k:v for k,v in z.items() if k in ('hit','joins','splits','visits')} for s,z in ss.items()}
            rec=dict(method='disk',words=words,hit=ref['hit'],joins=primary['joins'],splits=primary['splits'],source=pair,rim=rim,budget=budget,checks=checks)
            if terms:rec['factors']=terms
            dump(p,rec);dump(top,dict(node=key,hit=ref['hit']));return True
        if finish():return
        for prog in ['area','disk']:
            if prog in ss:continue
            if top.exists():return
            start=time.monotonic()
            try:q=subprocess.check_output([w/prog],input=req,text=True,timeout=a.seconds,env=dict(os.environ,AK_DISK_CACHE=str(a.cache),AK_AREA_PROOF='1',**({'AK_OUTER':'1'} if a.outer else {}))).split(maxsplit=4)
            except subprocess.TimeoutExpired:continue
            h,j,s,v=map(int,q[:4]);z=dict(hit=bool(h),joins=j,splits=s,visits=v,seconds=time.monotonic()-start,memo_cap=a.cache)
            if len(q)>4:z['trace' if prog=='area' else 'proof']=json.loads(q[4])
            if a.outer:z['outer']=True
            dump(w/(prog+'-results')/name,z);ss[prog]=z
            if finish():return
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(run,sorted(jobs,key=lambda t:t[0])))
if __name__=='__main__':main()
