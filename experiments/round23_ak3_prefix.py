"""Resume the positive-first-sign spherical suffix census, checkpointing each decision engine."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib,json,os,subprocess,time
from round22_ak3_marking import charts
from round22_ak3_prefix_disks import first_products
from round22_ak3_shared import inverse,necklace
from round22_ak3_menu import menu

A='xxyXYY';B='xxYxYxYXyxY';P=menu('ABAB',[A,B])[2]['boundary'][-1]
def solve(a):
    dest=a.work/'prefix23';dest.mkdir(exist_ok=True)
    old=set()
    for p in (a.work/'first-products').glob('*.json'):
        v=json.loads(p.read_bytes());C,b,r,n,m=v['query'].split()
        if v['area'][0]==v['disk'][0] and b==B and {necklace(r),necklace(inverse(r))}=={necklace(P),necklace(inverse(P))} and (n,m)==('5','3'):old.add(C)
    def one(job):
        d,C=job
        if C in old:return
        filename=dest/(hashlib.sha256(C.encode()).hexdigest()+'.json')
        obj=json.loads(filename.read_bytes()) if filename.exists() else dict(depth=d,C=C)
        if all(s in obj for s in ['area','disk']):return
        base=tuple(map(necklace,(C,B,P)))
        options=[(base,'')]+charts([C,B,P],a.chart_depth)
        ranked=sorted(options,key=lambda r:5*len(r[0][0])+3*len(r[0][1])+2*len(r[0][2]))
        idx=a.chart%len(ranked);ws,ops=ranked[idx]
        if a.chart<0:ws,ops=base,''
        line=' '.join([*ws,'5','3'])
        for engine in ('area','disk'):
            if engine in obj:continue
            st=time.monotonic()
            try:
                text=subprocess.check_output([a.work/engine],input=line+'\n',text=True,timeout=a.seconds,
                                                env=dict(os.environ,AK_DISK_CACHE='400000'))
            except subprocess.TimeoutExpired:continue
            obj[engine]=dict(values=list(map(int,text.split()[:4])),chart=ops,query=line,seconds=round(time.monotonic()-st,3))
            if all(k in obj for k in ('area','disk')):assert obj['area']['values'][0]==obj['disk']['values'][0]
            tmp=filename.with_suffix('.tmp');tmp.write_text(json.dumps(obj));tmp.replace(filename)
    jobs=[(d,w) for d,w,_ in first_products(A,B,a.radius) if a.minimum<=d<=a.radius]
    if a.reverse:jobs.reverse()
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(one,jobs))
    print(len(jobs),'first classes in requested distance interval',flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('--radius',type=int,default=5)
    ap.add_argument('--minimum',type=int,default=4);ap.add_argument('--seconds',type=float,default=120)
    ap.add_argument('--workers',type=int,default=12);ap.add_argument('--chart',type=int,default=0)
    ap.add_argument('--chart-depth',type=int,default=2);ap.add_argument('--reverse',action='store_true');solve(ap.parse_args())
