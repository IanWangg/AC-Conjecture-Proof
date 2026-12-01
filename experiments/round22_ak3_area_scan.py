"""Checkpoint a persistent two-relator disk search, sharing monotone area bounds by row."""
import argparse,json,os,select,subprocess,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from round22_ak3_controls import MODES
from round22_ak3_menu import menu
def main():
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('binary',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--workers',type=int,default=1);ap.add_argument('--seconds',type=float,default=None)
    ap.add_argument('--modes',nargs='+',default=MODES);ap.add_argument('--rows',type=int,nargs='+',default=list(range(1,10)))
    ap.add_argument('--missing',action='store_true');a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    src=[line.split() for line in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    def run(i):
        proc=None;ws=src[i-1];records=[]
        for m in a.modes:
            for j,e in enumerate(menu(m,ws)):
                n=e['multiplicities'];A=n[0]+n[1];B=n[2]+n[3];p=e['boundary'][-1]
                name=f'{m}-{i:02}-{j:02}.json'
                # Start with smaller area budgets. Earlier true/false decisions may answer larger/lesser budgets directly.
                records.append(((A+B,len(p),p,A,B),name,p,A,B))
        try:
            for _,name,p,A,B in sorted(records):
                dest=a.out/name
                if dest.exists():continue
                if a.missing and ((a.work/'hybrid/top'/name).exists() or all((a.work/f/name).exists() for f in ['split-results','contract-results'])):continue
                if proc is None:proc=subprocess.Popen([a.binary],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
                start=time.monotonic();proc.stdin.write(' '.join([*ws,p,str(A),str(B)])+'\n');proc.stdin.flush()
                if not select.select([proc.stdout],[],[],a.seconds)[0]:
                    proc.kill();proc.wait();proc=None;continue
                line=proc.stdout.readline()
                if not line:raise RuntimeError(f'area worker failed at {name}')
                parts=line.split(maxsplit=4);hit,j,s,v=map(int,parts[:4])
                rec=dict(hit=bool(hit),joins=j,splits=s,visits=v,seconds=time.monotonic()-start)
                if len(parts)>4:rec['proof']=json.loads(parts[4])
                tmp=dest.with_suffix('.'+str(os.getpid())+'.tmp');tmp.write_text(json.dumps(rec));tmp.replace(dest)
        finally:
            if proc:proc.stdin.close();proc.wait()
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(run,a.rows))
if __name__=='__main__':main()
