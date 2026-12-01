"""Share exact disk sides across simultaneous inversion of all oriented boundaries."""
import argparse,json,os,subprocess,time
from pathlib import Path
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from round22_ak3_menu import menu
from round22_ak3_controls import MODES
from round22_ak3_shared import necklace,inverse,reorder,reduce
from round22_ak3_disks_collect import digest,dump
from round22_ak3_splits_replay import factors,orient
from round22_ak3_area_replay import recover
def main(w,workers,seconds,rows,modes,scan,first,cache):
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')];groups=defaultdict(list);dest=w/'hybrid'
    def load(p):return json.loads(p.read_bytes())
    def loc(name):return dest/'top'/(name+'.json')
    def node(ws):return dest/'nodes'/(digest(ws)+'.json')
    def notes(group):
        ss=defaultdict(list)
        for name,pair,ws,rim,budget in group:
            for prog,folder in [('area','area-results'),('disk','disk-results'),('contract','contract-results'),('split','split-results'),('packed','packed-results')]:
                path=w/folder/(name+'.json')
                if path.exists():ss[prog].append((name,load(path)))
        return ss
    def link(group):
        ss=notes(group);truth={v['hit'] for ls in ss.values() for _,v in ls};assert len(truth)<=1
        active=next(((name,ws,load(node(ws))) for name,p,ws,r,b in group if node(ws).exists()),None)
        if active:truth.add(active[2]['hit'])
        if not truth:return False
        assert len(truth)==1
        if not active and len(ss)>=2 and truth=={False} and ('area'in ss or 'disk'in ss or 'packed'in ss):
            name,pair,ws,rim,b=group[0];checks={}
            for k,lst in ss.items():
                srcname,v=lst[0];checks[k]={key:v[key] for key in ['hit','joins','splits','visits'] if key in v};checks[k]['from_case']=srcname
            n=(ss.get('area') or ss.get('disk') or ss['packed'])[0][1];v=dict(method='disk',words=ws,hit=False,joins=n['joins'],splits=n['splits'],source=pair,rim=rim,budget=b,checks=checks)
            dump(node(ws),v);active=(name,ws,v)
        if not active and truth=={True}:
            for name,pair,ws,rim,b in group:
                for prog in ('area','disk','packed'):
                    for nm,v in ss.get(prog,[]):
                        if nm!=name:continue
                        if prog=='area' and v.get('trace'):terms=recover(pair,v['trace'],w/'contract2',ws)
                        elif prog in ('disk','packed') and v.get('proof'):t=v['proof'];terms=orient(t[1],factors(t,w/'contract2'),ws)
                        else:continue
                        z=dict(method='disk',words=ws,hit=True,joins=v['joins'],splits=v['splits'],source=pair,rim=rim,budget=b,
                               checks={prog:{key:v[key] for key in ['hit','joins','splits','visits'] if key in v}},factors=terms)
                        dump(node(ws),z);active=(name,ws,z);break
                    if active:break
                if active:break
        if not active:return False
        _,old,z=active;assert z['hit'] in truth
        for name,pair,ws,rim,b in group:
            if loc(name).exists():continue
            if not node(ws).exists():
                assert sorted(necklace(inverse(c)) for c in old)==list(ws)
                v=dict(method='inclusion',words=ws,hit=z['hit'],child=digest(old),chart=['x','y',True])
                if z['hit']:v['factors']=reorder([necklace(inverse(a)) for a in old[::-1]],[inverse(t) for t in z['factors'][::-1]],ws)
                dump(node(ws),v)
            dump(loc(name),dict(node=digest(ws),hit=z['hit']))
        return True
    for m in modes:
        for r in rows:
            pair=src[r-1]
            for i,e in enumerate(menu(m,pair)):
                ws=tuple(sorted(map(necklace,e['boundary'])));key=min(ws,tuple(sorted(necklace(inverse(t)) for t in ws)))
                n=e['multiplicities'];groups[(r,key)].append((f'{m}-{r:02}-{i:02}',pair,ws,e['boundary'][-1],[sum(n[:2]),sum(n[2:])]))
    pending=[]
    for group in groups.values():
        if all(loc(name).exists() for name,*_ in group):continue
        if not link(group):pending.append(group)
    print('remaining inversion classes',len(pending),flush=True)
    if scan:return
    def priority(group):
        have=len(notes(group));name=group[0][0];m,r,_=name.split('-');return (-int(have>0),rows.index(int(r)),modes.index(m),-len(group[0][3]))
    def job(group):
        if link(group):return
        name,pair,ws,rim,b=group[0];req=' '.join([*pair,rim,*map(str,b)])+'\n'
        for prog in ([first,'area' if first=='disk' else 'disk']):
            if prog in notes(group):continue
            start=time.monotonic()
            try:out=subprocess.check_output([w/prog],input=req,text=True,timeout=seconds,env=dict(os.environ,AK_AREA_PROOF='1',AK_DISK_CACHE=str(cache))).split(maxsplit=4)
            except subprocess.TimeoutExpired:continue
            h,j,s,v=map(int,out[:4]);z=dict(hit=bool(h),joins=j,splits=s,visits=v,seconds=time.monotonic()-start,memo_cap=cache)
            if len(out)>4:z['trace' if prog=='area' else 'proof']=json.loads(out[4])
            dump(w/(prog+'-results')/(name+'.json'),z)
            if link(group):return
    with ThreadPoolExecutor(workers) as pool:list(pool.map(job,sorted(pending,key=priority)))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('--workers',type=int,default=1);a.add_argument('--seconds',type=int)
    a.add_argument('--rows',type=int,nargs='+',default=list(range(1,10)));a.add_argument('--modes',nargs='+',default=MODES)
    a.add_argument('--scan',action='store_true');a.add_argument('--first',choices=['disk','area'],default='disk');a.add_argument('--cache',type=int,default=3000000)
    v=a.parse_args();main(v.work,v.workers,v.seconds,v.rows,v.modes,v.scan,v.first,v.cache)
