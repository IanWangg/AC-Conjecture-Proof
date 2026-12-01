"""Check every symbolic exception and lifted incidence in the independent enumerator."""
import argparse,json,os,subprocess,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def main():
    p=argparse.ArgumentParser();p.add_argument('binary')
    for k in ('raw','rules','systems','out'):p.add_argument(k,type=Path)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--gib',type=int,default=5)
    args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    def run(path):
        out=args.out/(path.stem+'.json')
        if out.exists():return
        start=time.monotonic()
        result=subprocess.run(['python3','experiments/round21_memory_guard.py',str(args.gib),args.binary,*path.stem.split('_'),
                               str(path),str(args.rules/path.name),str(args.systems/path.name)],capture_output=True,text=True,check=True)
        j=json.loads(result.stdout)
        j.update(seconds=round(time.monotonic()-start,3),guard_kib=int(result.stderr.split('peak RSS ')[-1].split()[0]))
        tmp=out.with_suffix('.tmp');tmp.write_text(json.dumps(j)+'\n');os.replace(tmp,out)
    with ThreadPoolExecutor(args.workers) as pool:list(pool.map(run,sorted(args.raw.glob('*.txt'))))
if __name__=='__main__':main()
