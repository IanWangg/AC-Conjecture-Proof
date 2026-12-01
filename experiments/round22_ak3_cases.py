"""Resume named disk equations with per-case persistent receipts."""
import argparse,json,os,subprocess,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from round22_ak3_menu import menu
def main():
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('solver',choices=['area','disk'])
    ap.add_argument('cases',nargs='+');ap.add_argument('--workers',type=int,default=1);ap.add_argument('--seconds',type=float)
    a=ap.parse_args();w=a.work;src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    def run(name):
        m,r,j=name.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(j)];z=e['multiplicities'];budget=[sum(z[:2]),sum(z[2:])]
        dest=w/(a.solver+'-results')/(name+'.json')
        if dest.exists():return
        start=time.monotonic()
        try:s=subprocess.check_output([w/a.solver],input=' '.join([*pair,e['boundary'][-1],*map(str,budget)])+'\n',text=True,timeout=a.seconds).split(maxsplit=4)
        except subprocess.TimeoutExpired:return
        h,js,ss,v=map(int,s[:4]);out=dict(hit=bool(h),joins=js,splits=ss,visits=v,seconds=time.monotonic()-start)
        if len(s)>4:out['proof']=json.loads(s[4])
        dest.parent.mkdir(exist_ok=True);tmp=dest.with_suffix('.'+str(os.getpid())+'.tmp');tmp.write_text(json.dumps(out));tmp.replace(dest)
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(run,a.cases))
if __name__=='__main__':main()
