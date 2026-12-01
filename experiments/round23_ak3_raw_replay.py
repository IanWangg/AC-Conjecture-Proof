"""Recompute the paired scalar sphere decisions on their recorded charts; checkpoint each query."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse,hashlib,json,os,subprocess
from round23_ak3_register import chart
def run(w,groups,workers,shard,parts):
    targets={}
    for group in groups:
        for f in sorted((w/group).glob('*.json')):
            r=json.loads(f.read_bytes())
            if 'area' not in r or 'disk' not in r:continue
            q=r['query'];entry=[]
            for eng in ('area','disk'):
                real=r.get(eng+'_test',r.get(eng+'_query',r.get('test',q)));steps=r.get(eng+'_chart',r.get('chart',''));chart(q,real,steps)
                entry.append((eng,real,r[eng][0]))
            assert entry[0][-1]==entry[1][-1]
            digest=hashlib.sha256(json.dumps(entry).encode()).hexdigest();targets[digest]=entry
    work=w/'raw-replay';work.mkdir(exist_ok=True)
    def job(it):
        key,rs=it;f=work/(key+'.json')
        if f.exists():assert json.loads(f.read_bytes())==[list(x) for x in rs];return
        for eng,q,hit in rs:
            txt=subprocess.check_output([w/eng],input=q+'\n',text=True,env=dict(os.environ,AK_DISK_CACHE='800000'))
            assert int(txt.split()[0])==hit,(eng,q,hit,txt)
        tmp=f.with_suffix('.part');tmp.write_text(json.dumps(rs));tmp.replace(f)
    tasks=sorted(targets.items())[shard::parts];print(len(tasks),'paired scalar decisions to verify',flush=True)
    with ThreadPoolExecutor(workers) as pool:list(pool.map(job,tasks))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('groups',nargs='+');a.add_argument('--workers',default=1,type=int)
    a.add_argument('--shard',default=0,type=int);a.add_argument('--parts',default=1,type=int);z=a.parse_args();assert 0<=z.shard<z.parts;run(z.work,z.groups,z.workers,z.shard,z.parts)
