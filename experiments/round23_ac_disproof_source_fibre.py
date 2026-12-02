"""Check intrinsic first-row dihedral restrictions with a modular/binary suffix."""
import argparse
from itertools import product
import json
from multiprocessing import Pool
import os
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_classes import alternate
from round23_ac_disproof_dihedral_root import write_library
from round23_ac_disproof_signs import canonical


def classify(job):
    folder,rep,depth,independent,phase=job
    path=folder/(rep+'.json')
    if path.is_file():return rep,json.loads(path.read_text())
    s=alternate(rep) if independent else rep
    library=folder/(s[0]+'.dat')
    flags=[str(depth),'cover','fibre',library] if independent else ['fibre',str(depth),library]
    result='excluded'
    for j in range(6):
        sector=folder/(rep+f'.s{j}')
        if sector.exists():ok=sector.read_text()
        else:
            mode='independent' if independent else 'primary'
            weak=folder.parent/f'fixed4-{depth}-{mode}'/sector.name
            if not phase and weak.is_file() and weak.read_text()=='excluded':
                sector.write_text('excluded')
                continue
            row=subprocess.check_output([folder/'solver',*flags],input=s+'\n',text=True,
                                        env=dict(os.environ,AC_R23_SECTOR=str(j))).split()
            assert row in ([s,'+'],[s,'excluded'])
            ok=row[1]
            tmp=sector.with_suffix('.partial');tmp.write_text(ok);tmp.replace(sector)
        if ok=='+':result=ok;break
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(result));tmp.replace(path)
    return rep,result


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('receipt',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('p',type=int,choices=[3,5,7,11])
    p.add_argument('depth',type=int)
    p.add_argument('--phase-height',type=int,help='start after an arbitrarily long homogeneous phase')
    p.add_argument('--independent',action='store_true')
    p.add_argument('--workers',type=int,default=2)
    o=p.parse_args()
    assert o.depth>0
    name='schreier' if o.independent else 'engine'
    head=f'phase{o.phase_height}-' if o.phase_height else ''
    folder=o.work.resolve()/f'{head}sourceD{o.p}-four{o.depth}-{name}';folder.mkdir(parents=True,exist_ok=True)
    subprocess.run(['g++','-std=c++17','-O3',Path(__file__).with_name(f'round23_ac_disproof_{name}.cpp'),
                    '-o',folder/'solver'],check=True)
    if o.receipt.suffix=='.txt':
        wanted=set(o.receipt.read_text().splitlines())
        n=len(next(iter(wanted)))
        words=map(''.join,product('xXyY',repeat=n))
        classes={s:c for s in words if (c:=canonical(s)) in wanted}
    else:
        data=json.loads(o.receipt.read_text())
        if o.phase_height and set(data)=={'x','y'}:
            data={s:value for rows in data.values() for s,value in rows.items()}
        classes={s:canonical(s) for s,v in data.items() if v=='+'}
    reps=sorted(set(classes.values()))
    for c in sorted({(alternate(s) if o.independent else s)[0] for s in reps}):
        lib=folder/(c+'.dat')
        if not lib.exists():
            if o.phase_height:
                from round23_ac_disproof_phase_fibre import write_phase_library
                write_phase_library(lib,c,o.p,o.independent,o.phase_height)
            else:write_library(lib,c,o.p,o.independent)
    jobs=[(folder,s,o.depth,o.independent,o.phase_height) for s in reps]
    Random(23).shuffle(jobs)
    with Pool(o.workers) as pool:answers=dict(pool.imap_unordered(classify,jobs))
    print(json.dumps({s:answers[c] for s,c in classes.items()},sort_keys=True,separators=(',',':')))
