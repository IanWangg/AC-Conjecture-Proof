"""Merge completed beam checkpoints in blocks. Cross-check every block independently."""
import gzip,json,subprocess,sys,os,time
from pathlib import Path
from collections import Counter
w=Path(sys.argv[1]).resolve()
os.environ['LC_ALL']='C'
def run(binary,*params,source=None):
    with (open(source,'rb') if source else open(os.devnull,'rb')) as f:
        return json.loads(subprocess.check_output([w/binary,*params],stdin=f))
def group(g,files):
    path=w/f'group-{g}.tsv'
    counts=Counter()
    with path.open('wb') as out,subprocess.Popen(['sort','--parallel=1','-S','512M','-u'],stdin=subprocess.PIPE,stdout=out) as sort:
        for file in files:
            with gzip.open(file,'rb') as f:
                counts.update(json.loads(next(f)))
                sort.stdin.write(f.read())
        sort.stdin.close()
        assert sort.wait()==0
    r=w/'rplus.tsv'
    a=run('frame',r,source=path)
    cand=w/f'survivors-{g}.tsv'
    b=run('runs',r,cand,source=path)
    assert b['rows']==a['rows']
    native=run('ambient',cand,r) if b['survivors'] else None
    assert a['ambient']==(native['matching_forward_rows'] if native else 0)
    assert not a['ambient'],(g,a,native)
    cand.unlink()
    dest=w/f'group-{g}.json'
    dest.with_suffix('.tmp').write_text(json.dumps(dict(checkpoints=len(files),counts=counts,frame=a,filter=b,whitehead=native)))
    dest.with_suffix('.tmp').rename(dest)
g=int(sys.argv[2]) if len(sys.argv)>2 else 0
limit=int(sys.argv[3]) if len(sys.argv)>3 else None
while True:
    if limit is not None and g>=limit:break
    if (w/f'group-{g}.json').exists():g+=1;continue
    files=[w/f'beam-{e}-{s}.gz' for e in range(8*g,8*g+8) for s in range(120)]
    ready=[p for p in files if p.is_file()]
    done=(w/'beam.done').is_file()
    if len(ready)==len(files) or (done and ready):group(g,ready);g+=1
    elif done:break
    else:time.sleep(20)
