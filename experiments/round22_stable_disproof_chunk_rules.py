"""Bound comparison memory by feeding a fresh ordinary ball each block of templates."""
import argparse,itertools,os,subprocess,time,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def main():
    p=argparse.ArgumentParser();p.add_argument('binary');p.add_argument('inputs',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--lines',type=int,default=120000)
    args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    pieces=args.out/'pieces';pieces.mkdir(exist_ok=True)
    def tasks():
        for src in sorted(args.inputs.glob('*.txt')):
            if (args.out/src.name).exists():continue
            with src.open('rb') as f:
                for idx in itertools.count():
                    block=b''.join(itertools.islice(f,args.lines))
                    if not block:break
                    path=pieces/f'{src.stem}.{idx:05d}.txt'
                    if not path.exists():yield path,block
    def run(task):
        path,block=task;start=time.monotonic();tmp=path.with_suffix('.tmp')
        with tmp.open('wb') as dst:
            r=subprocess.run(['python3','experiments/round21_memory_guard.py','4',args.binary],input=block,stdout=dst,stderr=subprocess.PIPE,check=True)
        lines=r.stderr.decode().splitlines()
        counts=list(map(int,next(l for l in lines if l.startswith('rules ')).split()[1:]))
        path.with_suffix('.json').write_text(json.dumps(dict(counts=counts,seconds=round(time.monotonic()-start,3),
            guard_kib=int(lines[-1].split('peak RSS ')[-1].split()[0]))))
        os.replace(tmp,path)
    # Submit in short batches to bound queued input bytes on older Python releases.
    with ThreadPoolExecutor(args.workers) as pool:
        it=tasks()
        while batch:=list(itertools.islice(it,args.workers*2)):list(pool.map(run,batch))
    for src in sorted(args.inputs.glob('*.txt')):
        out=args.out/src.name
        if out.exists():continue
        tmp=out.with_suffix('.tmp')
        with tmp.open('wb') as dst:
            for part in sorted(pieces.glob(src.stem+'.*.txt')):
                with part.open('rb') as f:
                    while b:=f.read(1024*1024):dst.write(b)
        os.replace(tmp,out)
if __name__=='__main__':main()
