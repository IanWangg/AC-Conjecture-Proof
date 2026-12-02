"""Check binary and modular receipts using the independent C++ word engine."""
import argparse
from hashlib import sha256
from itertools import product
import json
from multiprocessing import Pool
from pathlib import Path
import subprocess


def audit(job):
    directory,index,queries=job
    stamp=directory/f'{index}.ok'
    if stamp.exists():
        return len(queries)
    request=''.join(f'{s} {mask} {m}\n' for s,mask,m,_ in queries)
    result=subprocess.run([directory/'schreier'],input=request,text=True,capture_output=True,check=True)
    actual=[line.split() for line in result.stdout.splitlines()]
    expected=[[s,mask,str(m),str(d)] for s,mask,m,d in queries]
    if actual!=expected:
        raise AssertionError(next(((a,b) for a,b in zip(actual,expected) if a!=b),(len(actual),len(expected))))
    stamp.write_text(str(len(queries)))
    return len(queries)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('receipt',type=Path)
    parser.add_argument('work',type=Path)
    parser.add_argument('--workers',type=int,default=12)
    parser.add_argument('--chunk',type=int,default=256)
    opts=parser.parse_args()
    raw=opts.receipt.read_bytes()
    directory=opts.work.resolve()/('schreier-'+sha256(raw).hexdigest()+'-'+str(opts.chunk))
    directory.mkdir(parents=True,exist_ok=True)
    subprocess.run(['g++','-std=c++17','-O3',Path(__file__).with_name('round23_ac_disproof_schreier.cpp'),
                    '-o',directory/'schreier'],check=True)
    rows=json.loads(raw)
    if 'gap_masks' in rows:
        mask_order=rows['gap_masks']
        n=len(next(iter(rows['first_excluding_depth'])))
        assert mask_order==[''.join(b) for b in product('01',repeat=n-1)]
        assert all(len(codes)==len(mask_order) for codes in rows['first_excluding_depth'].values())
        rows={s:{mask_order[i]:(int(c) if c!='+' else '+') for i,c in enumerate(codes)}
              for s,codes in rows['first_excluding_depth'].items()}
    queries=[]
    if isinstance(rows,dict):
        n=len(next(iter(rows)))
        assert set(rows)=={''.join(p) for p in product('xXyY',repeat=n)}
        masks={''.join(p) for p in product('01',repeat=n-1)}
        for s,value in sorted(rows.items()):
            if isinstance(value,dict):
                assert set(value)==masks
                queries.extend((s,m,2,d) for m,d in sorted(value.items()))
            else:
                queries.append((s,'1'*(n-1),2,value))
    else:
        for s,mask,stage in rows:
            if stage.startswith('mod'):
                m,d=map(int,stage[3:].split('_prefix'))
                if m==3: queries.append((s,mask,4,'+'))
                queries.append((s,mask,m,d))
            else:
                raise ValueError(stage)
    jobs=[(directory,i,queries[i:i+opts.chunk]) for i in range(0,len(queries),opts.chunk)]
    with Pool(opts.workers) as pool:
        count=sum(pool.imap_unordered(audit,jobs))
    print(count,'verified schedule-mask tests')
