"""Compress width-nine templates in guarded independent shards."""
import argparse,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
def main():
    p=argparse.ArgumentParser();p.add_argument('binary');p.add_argument('inputs',type=Path);p.add_argument('outputs',type=Path)
    p.add_argument('--workers',type=int,default=4);args=p.parse_args()
    args.outputs.mkdir(exist_ok=True,parents=True)
    def run(src):
        out=args.outputs/src.name
        if out.exists():return
        tmp=out.with_suffix('.tmp')
        with src.open() as inp,tmp.open('w') as dst,out.with_suffix('.log').open('w') as log:
            proc=subprocess.run(['/usr/bin/time','-f','%e %M','python3','experiments/round21_memory_guard.py','5',args.binary],
                                stdin=inp,stdout=dst,stderr=log)
        proc.check_returncode()
        os.replace(tmp,out)
    with ThreadPoolExecutor(args.workers) as pool:list(pool.map(run,sorted(args.inputs.glob('*.txt'))))
if __name__=='__main__':main()
