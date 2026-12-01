"""Pack or restore the replay inputs. Only completed checkpoint files enter an archive."""
from pathlib import Path
import argparse,gzip,hashlib,json,os

PREFIX='round23_ak3_'
def files(w,kind):
    if kind=='trees':
        for name in ('ABAB-07-02','ABAB-07-05'):
            for ext in ('in','audit',*(f'{t}.{i}' for t in ('ports','live') for i in (-1,0,1,2))):yield w/(name+'.'+ext)
            for mid in range(3):
                d=w/'layers'/f'{name}.{mid}'
                for pat in ('*.in','*.out','*.done','independent.json'):yield from sorted(d.glob(pat))
                d=w/'deepen'/f'{name}.{mid}';yield from sorted(d.glob('*.json'))
            folders=(sorted((w/'tripod-layers').glob(name+'-splitroot-sat-*-6')) if name.endswith('02') else [w/'star-layers'/name])
            for d in folders:
                for pat in ('*.in','*.out','*.done','*.json'):yield from sorted(d.glob(pat))
        for d in sorted((w/'pair-layers').glob('ABAB-07-02.*')):
            for pat in ('*.json','[0-9]*.in'):yield from sorted(d.glob(pat))
        for name in ('ports-checked.json','contact-results.json'):yield w/name
    elif kind=='prefix':
        for d in ('first-products','prefix23','prefix-proofs'):yield from sorted((w/d).glob('*.json'))
        for n in ('powers.json','marker-results.json'):yield w/n
    elif kind=='six':
        for d in ('six','six-budget','duals','handles','crosscaps','pants','parity','six-circuits'):yield from sorted((w/d).glob('*.json'))
    elif kind=='fixed_six':
        yield from sorted((w/'fixed-six').glob('*.json'))
    elif kind=='atlas':
        yield w/'atlas-menu.json'
        for d in sorted((w/'six-atlas').glob('*')):
            for key in ('root.json','verdict.json','verified.json','prefix-verified.json','contact.json'):
                if (d/key).exists():yield d/key
            for sub in ('nodes','oracle'):yield from sorted((d/sub).glob('*.json'))
    elif kind=='switch':
        for i in (0,1,2):
            d=w/'switch-atlas'/str(i)
            for k in ('menu.json','summary.json','bridges.json','macro.json','extra.json','top-verified.json'):
                if (d/k).exists():yield d/k
            for folder in ('nodes','oracle','vertices','ports-3','bridge-audit'):
                yield from sorted((d/folder).glob('*.json'))
        d=w/'switch-atlas/3'
        for file in ('base.in','base.audit','signs.json','checked.json',*(f'base.{t}.{k}' for t in ('ports','live') for k in (-1,0,1,2)),
                     *(f'{t}.{k}' for t in ('start','refined') for k in (-1,0,1,2)),'check.1','check.2'):
            if (d/file).is_file():yield d/file
        yield w/'switch-partitions.json'
        for g in ('native-positive-*','positive-*','cases-*-single-0-1','audit-*-single-0-1','cases-*-double-*-4-S6','joint-audit-*-*-4-D7'):
            for f in sorted(d.glob(g)):
                for pattern in ('*.in','*.out','*.coarse','*.subset','*.anchor','*.switch-sweep-check','*.switch-parallel-check','summary.json'):yield from sorted(f.glob(pattern))
    elif kind=='extra':
        for d in (w/'switch-atlas/4',w/'switch-atlas/5',w/'switch-atlas/6'):
            for f in sorted(d.rglob('*')):
                if f.is_file() and f.suffix not in ('.tmp','.part','.partial') and (f.suffix=='.json' or d.name=='6' and (f.parent==d or (f.parent/'summary.json').is_file())):yield f
        for folder in ('corridor-prefix','corridor-sew'):
            yield from sorted((w/folder).glob('*.json'))
        for f in ('extra-profile-summary.json','corridor-prefix-summary.json','corridor-sew-summary.json'):
            if (w/f).is_file():yield w/f
    elif kind=='endpoints':
        for f in ('branch-seeds.json','branch-metadata.json'):yield w/f
        for d in ('branch','endpoints','branch-endpoints'):yield from sorted((w/d).glob('*.json'))
    elif kind=='controls':
        for n in ('controls.json','control-ledgers.json','calibration.json','calibration-plus.json','positive-trees.json','six-controls.json','switch-control.json','sweep-controls.json','parallel-controls.json','fork-controls.json','fourth-controls.json'):yield w/n
    else:raise ValueError(kind)
def pack(w,kind):
    dst=Path('certificates')/(PREFIX+kind+'.json.gz');tmp=dst.with_suffix('.tmp')
    with tmp.open('wb') as raw,gzip.GzipFile(filename='',mode='wb',fileobj=raw,mtime=0,compresslevel=8) as output:
        output.write(b'{"format":1,"files":{');first=True
        for path in files(w,kind):
            if not path.is_file():raise FileNotFoundError(path)
            if not first:output.write(b',')
            first=False;k=path.relative_to(w).as_posix()
            val=json.loads(path.read_bytes()) if path.suffix=='.json' else path.read_text()
            output.write(json.dumps(k).encode()+b':'+json.dumps(val,separators=(',',':'),ensure_ascii=True).encode())
        output.write(b'}}')
    tmp.replace(dst);print(dst,dst.stat().st_size)
def restore(w,kind):
    path=Path('certificates')/(PREFIX+kind+'.json.gz')
    with gzip.open(path,'rt') as f:obj=json.load(f)
    assert obj['format']==1
    for k,v in obj['files'].items():
        rel=Path(k);assert not rel.is_absolute() and '..' not in rel.parts
        target=w/rel
        if target.exists():continue
        target.parent.mkdir(exist_ok=True,parents=True);target.write_text(json.dumps(v,separators=(',',':')) if target.suffix=='.json' else v)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('mode',choices=['pack','restore']);a.add_argument('work',type=Path);a.add_argument('kinds',nargs='+')
    z=a.parse_args()
    for kind in z.kinds:(pack if z.mode=='pack' else restore)(z.work,kind)
