"""Checkpoint modular proofs or their independent replays for consecutive program blocks."""
import argparse
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def main():
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path);p.add_argument('directory',type=Path);p.add_argument('binary')
    p.add_argument('n',type=int);p.add_argument('--mode',type=int,default=2)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--cap',type=int,default=1000000)
    p.add_argument('--audit',type=Path);p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int)
    args=p.parse_args();args.directory.mkdir(exist_ok=True,parents=True)
    lines=args.source.read_text().splitlines()
    def run(i):
        target=args.directory/f'{i:06d}.txt'
        if target.is_file():return
        programs=lines[i:i+12]
        inputs=programs
        if args.audit:
            src=args.audit/target.name
            if not src.is_file():raise RuntimeError(f'missing primary block {src}')
            inputs=src.read_text().splitlines()
            assert [line.split(maxsplit=3)[3] for line in inputs]==programs
        start=time.monotonic()
        proc=subprocess.run(['python3','experiments/round21_memory_guard.py','6',args.binary,str(18-args.n),str(args.mode),str(args.cap)],
                            input='\n'.join(inputs)+'\n',text=True,capture_output=True,check=True)
        records=proc.stdout.splitlines()
        assert len(records)==len(inputs)
        assert [line.split(maxsplit=3)[3] for line in records]==programs
        if any(line.split()[1]!='1' for line in records):
            raise RuntimeError(f'incomplete program in block {i}; increase --cap and resume')
        if args.audit and inputs!=records:raise RuntimeError(f'audit disagreement in block {i}')
        target.with_suffix('.json').write_text(json.dumps(dict(seconds=round(time.monotonic()-start,3),
                    guard_kib=int(proc.stderr.split('peak RSS ')[-1].split()[0]))))
        tmp=target.with_suffix('.tmp');tmp.write_text(proc.stdout);os.replace(tmp,target)
    starts=[i for i in range(0,len(lines),12) if args.start<=i and (args.stop is None or i<args.stop)]
    with ThreadPoolExecutor(args.workers) as pool:list(pool.map(run,starts))
if __name__=='__main__':main()
