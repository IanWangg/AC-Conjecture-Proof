"""Checkpoint the first-internal-instruction shards of the width-nine comparison."""
import argparse,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument('binary');p.add_argument('directory',type=Path)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--lift',type=Path)
    args=p.parse_args();args.directory.mkdir(exist_ok=True,parents=True)
    def run(spec):
        sign,first=spec;out=args.directory/f'{sign}_{first}.txt'
        if out.exists():return
        tmp=out.with_suffix('.tmp')
        with tmp.open('w') as f,out.with_suffix('.log').open('w') as log:
            proc=subprocess.run(['/usr/bin/time','-f','%e %M','python3','experiments/round21_memory_guard.py','7',
                                 args.binary,str(sign),str(first),str(int(os.getenv('AC_INTERVAL_WIDTH','9'))-3),*([str(args.lift/out.name)] if args.lift else [])],stdout=f,stderr=log)
        proc.check_returncode()
        os.replace(tmp,out)
    # Renaming and inverting x,y covers the four choices at a first conjugation.
    with ThreadPoolExecutor(args.workers) as pool:
        list(pool.map(run,[(s,i) for s in (1,-1) for i in (1,5,6,7,8,16,17,18,19,23,24,25,26)]))
if __name__=='__main__':main()
