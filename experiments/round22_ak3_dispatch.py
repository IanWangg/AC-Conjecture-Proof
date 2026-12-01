"""Per-equation checkpoints; set --seconds to checkpoint slow cases as pending."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import time
from round22_ak3_menu import menu
from round22_ak3_controls import MODES

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('binary',type=Path)
    ap.add_argument('checkpoint',type=Path)
    ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('--seconds',type=float,default=None)
    ap.add_argument('--modes',nargs='+',default=MODES)
    args=ap.parse_args()
    binary=args.binary.resolve()
    source=Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()
    args.checkpoint.mkdir(parents=True,exist_ok=True)
    tasks=[]
    for mode in args.modes:
        indices=range(9) if len(mode)==4 else (range(9,68) if mode=='AAA' else range(9,84))
        for row in indices:
            for index,eq in enumerate(menu(mode,source[row].split())):
                dest=args.checkpoint/f'{mode}-{row+1:02}-{index:02}.json'
                if not dest.exists():tasks.append((dest,eq))
    def run(task):
        dest,eq=task
        start=time.monotonic()
        try:
            result=subprocess.run([binary],input=' '.join(eq['boundary'])+'\n',
                                  capture_output=True,text=True,check=True,timeout=args.seconds)
        except subprocess.TimeoutExpired:return
        fields=result.stdout.split(maxsplit=3)
        hit,joins,splits=map(int,fields[:3])
        data=dict(hit=bool(hit),joins=joins,splits=splits,seconds=round(time.monotonic()-start,4))
        if len(fields)==4:data['witness']=json.loads(fields[3])
        temp=dest.with_suffix('.tmp')
        temp.write_text(json.dumps(data)+'\n')
        temp.replace(dest)
    with ThreadPoolExecutor(args.workers) as pool:
        for _ in pool.map(run,tasks):pass
if __name__=='__main__':main()
