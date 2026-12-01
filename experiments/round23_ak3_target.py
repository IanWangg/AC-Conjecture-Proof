"""Concentrate the paired exact face-budget solvers on a specified six-product receiver family."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse,gzip,hashlib,json,os,subprocess,time
from round23_ak3_six import universe
from round23_ak3_six_budget import gather,decision
from round23_ak3_register import inherited,chart
from round22_ak3_marking import charts
from round22_ak3_shared import necklace
def run(args):
    w=args.work;known=gather(w)
    for key,vs in inherited().items():known[key]+=vs
    tasks=[]
    for q,ls in universe().items():
        a,b,p,n,m=q.split()
        if decision(known[a,b,p],int(n),int(m)):continue
        if not any(mode in args.modes and row in args.rows for mode,row,*_ in ls):continue
        tasks.append(q)
    folder=w/'six-budget';folder.mkdir(exist_ok=True)
    def inner(q):
        f=folder/(hashlib.sha256(q.encode()).hexdigest()+'.json');r=json.loads(f.read_bytes()) if f.exists() else dict(query=q)
        a,b,p,n,m=q.split();opts=[((a,b,p),'')]+charts((a,b,p),args.depth)
        opts.sort(key=lambda z:(int(n)*len(z[0][0])+int(m)*len(z[0][1])+len(z[0][2]),len(z[1]),z[1]))
        z,ops=opts[args.chart%len(opts)] if args.chart>=0 else ((a,b,p),'')
        test=' '.join([*z,n,m]);chart(q,test,ops)
        for eng in ('area','disk'):
            if eng in r:continue
            st=time.monotonic()
            try:ans=subprocess.check_output([w/eng],input=test+'\n',text=True,timeout=args.seconds,env=dict(os.environ,AK_DISK_CACHE=str(args.cache)))
            except subprocess.TimeoutExpired:continue
            r[eng]=list(map(int,ans.split()[:4]));r[eng+'_query']=test;r[eng+'_chart']=ops;r[eng+'_seconds']=round(time.monotonic()-st,3)
            if 'area' in r and 'disk' in r:assert r['area'][0]==r['disk'][0]
            tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(r,separators=(',',':')));tmp.replace(f)
        if all(v in r for v in ('area','disk')):print(r['disk'][0],q,flush=True)
    def solve(q):
        import fcntl
        lock=folder/(hashlib.sha256(q.encode()).hexdigest()+'.lock')
        with lock.open('w') as stream:
            try:fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:return
            inner(q)
    print('open sphere queries',len(tasks),'chart',args.chart,flush=True)
    with ThreadPoolExecutor(args.workers) as pool:list(pool.map(solve,tasks))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('--modes',nargs='+',default=['ABBBB'])
    a.add_argument('--rows',nargs='+',type=int,default=list(range(1,10)));a.add_argument('--workers',type=int,default=6)
    a.add_argument('--chart',type=int,default=0);a.add_argument('--depth',type=int,default=3);a.add_argument('--seconds',type=float,default=120)
    a.add_argument('--cache',type=int,default=650000);run(a.parse_args())
