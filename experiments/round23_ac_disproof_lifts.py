"""Check a fixed mod-4 prefix on every passing singleton sign class."""
import os
import argparse
import json
from itertools import product
from multiprocessing import Pool
from pathlib import Path
from random import Random
import subprocess
from round23_ac_disproof_classes import alternate
from round23_ac_disproof_signs import canonical


def scan(job):
    directory,rep,depth,mode,split,extra,replay,fine=job
    path=directory/(rep+'.json')
    if path.exists():
        return rep,json.loads(path.read_text())
    family=f'central{extra}-' if extra else ''
    witness=directory.parent/f'{family}fixed4-{depth}-primary'/(rep+'.branch')
    if replay and mode=='independent' and witness.is_file():
        trace=json.loads(witness.read_text())
        atoms=[rep,str(len(trace)),*(str(v) for step in trace for v in step)]
        flags=['central-trace',str(extra)] if extra else ['trace']
        checked=subprocess.check_output([directory/'solver',str(depth),'cover',*flags],
                                        input=' '.join(atoms)+'\n',text=True).split()
        assert checked==[rep,'verified']
        tmp=path.with_suffix('.tmp')
        tmp.write_text(json.dumps('+'))
        tmp.replace(path)
        return rep,'+'
    word=rep if mode=='primary' else alternate(rep)
    command=[directory/'solver']
    if mode=='primary':
        command+=(['layers-report',str(extra),str(depth)] if extra else ['witness',str(depth)])
        request=word+'\n'
    else:
        command+=([str(depth),'cover','layers',str(extra)] if extra else [str(depth),'cover','tracked'])
        request=f'{word} {"1"*(len(word)-1)} 4\n'
    weaker=directory.parent/f'fixed4-{depth if extra else depth-1}-{mode}'
    weaker_layers=[weaker]
    if extra>1:weaker_layers.append(directory.parent/f'central{extra-1}-fixed4-{depth}-{mode}')
    for sector in (range(6) if split else [-1]):
        part=directory/(rep+f'.s{sector}')
        if split and part.exists():
            result=part.read_text()
        elif split and any((w/part.name).is_file() and (w/part.name).read_text()=='excluded' for w in weaker_layers):
            result='excluded'
            part.write_text(result)
        else:
            if fine:
                index=['q32-index','0'] if mode=='primary' else ['0','cover','q32-index']
                parities=list(map(int,subprocess.check_output([directory/'solver',*index],text=True).split()))
                assert len(parities)==12 and all(parities.count(k)==4 for k in (1,2,3))
                pairs=[12*i+j for i,a in enumerate(parities) for j,b in enumerate(parities)
                       if a!=b and 2*(a-1)+(b-1)-(b>a)==sector]
                assert len(pairs)==16
            else:pairs=[-1]
            result='excluded'
            for pair in pairs:
                checkpoint=directory/(rep+f'.pair{pair}')
                if fine and checkpoint.is_file():
                    result=checkpoint.read_text()
                else:
                    env=dict(os.environ,AC_R23_SECTOR=str(sector),AC_R23_FIRST_PAIR=str(pair))
                    answer=subprocess.check_output(command,input=request,text=True,env=env).split()
                    assert len(answer)>=2 and answer[0]==word and answer[1] in ('excluded','+')
                    result=answer[1]
                    if mode=='primary' and result=='+':
                        trace=[list(map(int,item.split(','))) for item in answer[2:]]
                        target=directory/(rep+'.branch');tmp=target.with_suffix('.branch-part')
                        tmp.write_text(json.dumps(trace));tmp.replace(target)
                    if fine:
                        tmp=checkpoint.with_suffix('.pair-part');tmp.write_text(result);tmp.replace(checkpoint)
                if result=='+':break
            if split:
                tmp=part.with_suffix('.partial')
                tmp.write_text(result)
                tmp.replace(part)
        if result=='+':break
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(result))
    tmp.replace(path)
    return rep,result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('receipt',type=Path)
    parser.add_argument('work',type=Path)
    parser.add_argument('depth',type=int)
    parser.add_argument('--mode',choices=('primary','independent'),default='primary')
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--sectors',action='store_true',help='checkpoint each first ordered parity pair')
    parser.add_argument('--central-prefix',type=int,default=0,help='use the order-32 quotient on these initial blocks')
    parser.add_argument('--accept-witnesses',action='store_true',
                        help='independently replay available explicit positive primary branches')
    parser.add_argument('--fine-sectors',action='store_true',help='restart separately for each first cyclic subgroup pair')
    parser.add_argument('--domain',type=Path,help='optional fixed list of canonical words, one per line')
    opts=parser.parse_args()
    assert 0<=opts.central_prefix<=opts.depth
    assert not opts.fine_sectors or (opts.sectors and opts.central_prefix)
    family=f'central{opts.central_prefix}-' if opts.central_prefix else ''
    directory=opts.work.resolve()/f'{family}fixed4-{opts.depth}-{opts.mode}'
    directory.mkdir(parents=True,exist_ok=True)
    name='engine' if opts.mode=='primary' else 'schreier'
    building=directory/f'solver.{os.getpid()}.building'
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{name}.cpp'),
                    '-o',building],check=True)
    building.replace(directory/'solver')
    if opts.receipt.suffix=='.txt':
        selected=set(opts.receipt.read_text().splitlines())
        n=len(next(iter(selected)))
        assert all(len(s)==n and canonical(s)==s for s in selected)
        r={s:'+' for letters in product('xXyY',repeat=n)
           if canonical(s:=''.join(letters)) in selected}
    else:r=json.loads(opts.receipt.read_text())
    classes={s:canonical(s) for s,d in r.items() if d=='+'}
    if opts.domain:
        chosen=set(opts.domain.read_text().splitlines())
        assert chosen<=set(classes.values())
        classes={s:k for s,k in classes.items() if k in chosen}
    jobs=[(directory,s,opts.depth,opts.mode,opts.sectors,opts.central_prefix,opts.accept_witnesses,opts.fine_sectors) for s in sorted(set(classes.values()))]
    Random(23).shuffle(jobs)
    with Pool(opts.workers) as pool:
        outcomes=dict(pool.imap_unordered(scan,jobs))
    print(json.dumps({s:outcomes[c] for s,c in classes.items()},sort_keys=True,separators=(',',':')))
