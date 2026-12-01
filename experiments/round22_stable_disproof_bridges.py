"""Run the two-edge cuts in independent, atomically checkpointed jobs."""
import argparse,json,os,subprocess,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from round22_stable_disproof_words import words

def costs(w,basis):
    n=1
    work=0
    for a,b in zip(w,w[1:]):
        factor={'22':8.8,'33':16,'44':19,'23':3.5,'34':3,'43':.26,'32':.045}[a+b]
        n*=factor*(.88 if basis and a==b else 1)
        work+=n if a<=b else n/factor
    return work

def choice(w,gap=2):
    return min((costs(w[:s+1],False)+costs(w[s+gap:][::-1],True),s) for s in range(len(w)-gap))

def main():
    p=argparse.ArgumentParser()
    p.add_argument('binary');p.add_argument('directory',type=Path)
    p.add_argument('--workers',type=int,default=8);p.add_argument('--gib',type=int,default=6)
    p.add_argument('--cap',type=int,default=50000000);p.add_argument('--gap',type=int,choices=(2,3),default=2)
    p.add_argument('--reference',type=Path);p.add_argument('--audit',type=Path);p.add_argument('--only',type=Path)
    args=p.parse_args()
    args.directory.mkdir(parents=True,exist_ok=True)
    reference={}
    if args.reference and args.reference.is_file():
        reference={r['word']:r for r in json.loads(args.reference.read_text())['records']}
    def run(w):
        path=args.directory/(w+'.json')
        if path.exists():return
        gap=args.gap;_,s=choice(w,gap)
        if w in reference:
            s=reference[w]['split'];gap=reference[w].get('gap',2)
        if args.audit:
            original=args.audit/(w+'.json')
            if not original.exists():return
            record=json.loads(original.read_text());s=record['split'];gap=record.get('gap',2)
        start=time.monotonic()
        proc=subprocess.run(['python3','experiments/round21_memory_guard.py',str(args.gib),args.binary,w,str(s),'0',str(args.cap),*([str(gap)] if gap!=2 else [])],
                            capture_output=True,text=True)
        if proc.returncode==0:
            r=json.loads(proc.stdout)
            if args.audit:
                assert all(r[k]==record[k] for k in ('word','layers','split','hits'))
            r.update(seconds=round(time.monotonic()-start,3),guard_kib=int(proc.stderr.split('peak RSS ')[-1].split()[0]))
            tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(r)+'\n');os.replace(tmp,path)
        elif proc.returncode not in (75,125):raise RuntimeError(proc.stderr)
    candidates=words() if not args.only else args.only.read_text().split()
    with ThreadPoolExecutor(args.workers) as pool:list(pool.map(run,sorted(candidates,key=lambda w:choice(w,args.gap))))
if __name__=='__main__':main()
