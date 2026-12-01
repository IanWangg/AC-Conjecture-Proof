"""Prove modular exclusions on inversion-equivalent programs and replay every original program."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import fcntl
import hashlib
import os
from pathlib import Path
import subprocess
import time

def canonical(line):
    # Keep the row orientation as a sign at the output of each prefix.
    # Conjugating an inverse is the inverse of the conjugate. Products into
    # inverted receivers act by signed LEFT multiplication in these coordinates.
    sign=[1,1,1]
    ops=bytearray()
    parts=line.split()
    for step in parts[:-1]:
        i,j=int(step[0]),int(step[1])
        if j==3:
            sign[i]*=-1
        else:
            s=(1 if step[2]=='p' else -1)*sign[j]*sign[i]
            ops.append((3*i+j)*4+2*(sign[i]<0)+(s<0))
    return bytes(ops)+parts[-1].encode()+bytes(s<0 for s in sign)

def guarded(binary, lines, c, cap):
    start=time.monotonic()
    p=subprocess.run(['python3','experiments/round21_memory_guard.py','5',binary,str(c),'2',str(cap)],
        input='\n'.join(lines)+'\n',text=True,capture_output=True)
    if p.returncode:raise RuntimeError(p.stderr)
    rows=[s.split(maxsplit=3) for s in p.stdout.splitlines()]
    assert len(rows)==len(lines)
    return rows,dict(seconds=round(time.monotonic()-start,3),guard_kib=int(p.stderr.split('peak RSS ')[-1].split()[0]))

def source_manifest(source,directory):
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    with (directory/'source.sha256').open('a+') as f:
        fcntl.flock(f,fcntl.LOCK_EX);f.seek(0)
        stored=f.read().strip()
        if stored and stored!=digest:
            raise RuntimeError('checkpoint directory belongs to a different ordered program list')
        if not stored:f.write(digest+'\n');f.flush()
    return digest

def main():
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path);p.add_argument('directory',type=Path)
    p.add_argument('primary');p.add_argument('audit')
    p.add_argument('--workers',type=int,default=4);p.add_argument('--cap',type=int,default=2000000)
    p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int)
    args=p.parse_args();d=args.directory;d.mkdir(parents=True,exist_ok=True)
    source_manifest(args.source,d)
    lines=args.source.read_text().splitlines();groups={}
    for index,line in enumerate(lines):groups.setdefault(canonical(line),[]).append(index)
    batches=list(groups.values());del groups
    block=96
    def run(i):
        target=d/f'{i:06d}.json'
        if target.exists():return
        subset=batches[i:i+block]
        reps=[lines[g[0]] for g in subset]
        rows,primary=guarded(args.primary,reps,7,args.cap)
        audit_inputs=[];verified=[];unresolved=[]
        for group,line,(mod,complete,peak,returned) in zip(subset,reps,rows):
            assert line==returned
            if complete!='1' or int(mod)==0:
                unresolved.extend(group);continue
            for j in group:
                audit_inputs.append(f'{mod} 1 {peak} {lines[j]}');verified.append([j,int(mod)])
        audit=dict(seconds=0,guard_kib=0)
        if audit_inputs:
            check,audit=guarded(args.audit,audit_inputs,7,args.cap)
            assert [' '.join(r) for r in check]==audit_inputs
        result=dict(first=i,representatives=len(subset),primary=primary,audit=audit,verified=verified,unresolved=unresolved)
        tmp=target.with_suffix(f'.{os.getpid()}.tmp');tmp.write_text(json.dumps(result,separators=(',',':')));os.replace(tmp,target)
    starts=[i for i in range(0,len(batches),block) if i>=args.start and (args.stop is None or i<args.stop)]
    print(f'{len(lines)} original programs, {len(batches)} representatives, {len(starts)} scheduled blocks',flush=True)
    with ThreadPoolExecutor(args.workers) as pool:list(pool.map(run,starts))

if __name__=='__main__':main()
