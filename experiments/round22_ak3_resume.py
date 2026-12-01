"""Resume only missing sides of two independently implemented decisions."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,subprocess,time,os
from round22_ak3_menu import menu
from round22_ak3_controls import MODES

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('work',type=Path);ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--modes',nargs='+',default=MODES);ap.add_argument('--seconds',type=float,default=None)
    ap.add_argument('--direct-all',action='store_true')
    a=ap.parse_args()
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
    tasks=[]
    for mode in a.modes:
        for row,pair in enumerate(src,1):
            for i,e in enumerate(menu(mode,pair)):
                name=f'{mode}-{row:02}-{i:02}.json'
                if not a.direct_all and (a.work/'hybrid'/'top'/name).exists():continue
                for binary,folder in [('split2','split-results'),('contract2','contract-results')]:
                    dest=a.work/folder/name;dest.parent.mkdir(parents=True,exist_ok=True)
                    if not dest.exists():tasks.append((dest,a.work/binary,e['boundary']))
    def job(task):
        dest,binary,words=task
        if dest.exists() or (not a.direct_all and (a.work/'hybrid'/'top'/dest.name).exists()):return
        start=time.monotonic()
        try:
            s=subprocess.check_output([binary],input=' '.join(words)+'\n',text=True,timeout=a.seconds).split(maxsplit=3)
        except subprocess.TimeoutExpired:return
        val=dict(hit=bool(int(s[0])),joins=int(s[1]),splits=int(s[2]),seconds=time.monotonic()-start)
        if len(s)>3:val['witness']=json.loads(s[3])
        tmp=dest.with_suffix('.'+str(os.getpid())+'.tmp')
        tmp.write_text(json.dumps(val));tmp.replace(dest)
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(job,tasks))
if __name__=='__main__':main()
