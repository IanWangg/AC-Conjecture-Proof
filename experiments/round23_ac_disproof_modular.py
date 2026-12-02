"""Refine singleton survivors by a prescribed cyclic modulus at successive blocks."""
import argparse
import json
from multiprocessing import Pool
from pathlib import Path
import subprocess


def batch(job):
    binary,cache,words,m,independent=job
    rows={}
    todo=[]
    for s in words:
        path=cache/(s+'.json')
        if path.exists():
            rows[s]=json.loads(path.read_text())
        else:
            todo.append(s)
    if not todo:
        return rows
    if independent:
        request=''.join(f'{s} {"1"*(len(s)-1)} {m}\n' for s in todo)
        command=[binary]
    else:
        request='\n'.join(todo)+'\n'
        command=[binary,'refine',str(m)]
    output=subprocess.check_output(command,text=True,input=request)
    for line in output.splitlines():
        fields=line.split()
        s,raw=fields[0],fields[-1]
        rows[s]=raw if raw=='+' else int(raw)
        path=cache/(s+'.json')
        temp=path.with_suffix('.tmp')
        temp.write_text(json.dumps(rows[s]))
        temp.replace(path)
    assert set(rows)==set(words)
    return rows


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('receipt',type=Path,help='flat singleton word to stage JSON')
    p.add_argument('work',type=Path)
    p.add_argument('modulus',type=int)
    p.add_argument('--workers',type=int,default=8)
    p.add_argument('--chunk',type=int,default=4)
    p.add_argument('--schreier',action='store_true')
    p.add_argument('--classes',action='store_true',help='reuse homogeneous sign equivalence')
    opts=p.parse_args()
    engine='schreier' if opts.schreier else 'engine'
    directory=opts.work.resolve()/f'cyclic{opts.modulus}-{engine}'
    directory.mkdir(exist_ok=True,parents=True)
    binary=directory/'program'
    subprocess.run(['g++','-std=c++17','-O3',Path(__file__).with_name(f'round23_ac_disproof_{engine}.cpp'),
                    '-o',binary],check=True)
    rows=json.loads(opts.receipt.read_text())
    if 'gap_masks' in rows:
        assert rows['gap_masks'][-1]=='1'*len(rows['gap_masks'][-1])
        rows={s:code[-1] for s,code in rows['first_excluding_depth'].items()}
    words=sorted(s for s,d in rows.items() if d=='+')
    if opts.classes:
        from round23_ac_disproof_signs import canonical
        from round23_ac_disproof_classes import alternate
        classes={s:alternate(canonical(s)) if opts.schreier else canonical(s) for s in words}
        words=sorted(set(classes.values()))
    jobs=[(binary,directory,words[i:i+opts.chunk],opts.modulus,opts.schreier)
          for i in range(0,len(words),opts.chunk)]
    with Pool(opts.workers) as pool:
        stages={s:d for part in pool.imap_unordered(batch,jobs) for s,d in part.items()}
    if opts.classes: stages={s:stages[r] for s,r in classes.items()}
    print(json.dumps(stages,sort_keys=True,separators=(',',':')))
