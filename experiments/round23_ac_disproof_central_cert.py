"""Rebuild the recorded order-32 branch and check it by intrinsic parity covers."""
import argparse
import json
from pathlib import Path
import subprocess


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('certificate',type=Path);p.add_argument('work',type=Path)
    o=p.parse_args();d=o.work.resolve()/'central-replay';d.mkdir(parents=True,exist_ok=True)
    for name in ('engine','schreier'):
        subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{name}.cpp'),
                        '-o',d/name],check=True)
    obj=json.loads(o.certificate.read_text());s=obj['schedule'];q=obj['order32_prefix'];m=obj['mod4_or_finer_prefix']
    rows=obj['assignments']
    def request(records):return ' '.join([s,str(len(records)),*(str(v) for a in records for v in a)])+'\n'
    sizes=subprocess.check_output([d/'engine','central-replay',str(q),str(m)],input=request(rows),text=True).split()
    assert sizes[0]==s and len(sizes)==len(rows)+1
    full=[row+[int(value)] for row,value in zip(rows,sizes[1:])]
    checked=subprocess.check_output([d/'schreier',str(m),'cover','central-trace',str(q)],input=request(full),text=True).split()
    assert checked==[s,'verified']
    print(json.dumps(dict(schedule=s,first_rose_after=len(rows),trace=full),indent=2,sort_keys=True))
