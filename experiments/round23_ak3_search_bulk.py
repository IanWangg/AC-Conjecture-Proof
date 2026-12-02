"""Apply two separately normalized reverse indexes to all completed frontier blocks."""
from pathlib import Path
import sys,subprocess,json,time,os
w=Path(sys.argv[1]).resolve()
def call(*args):return subprocess.check_output([w/'bulk',*args])
def check(name,file):
    dest=w/f'bulk-{name}.json'
    if dest.exists():return
    x=json.loads(call('scan',w/'counter-index',file))
    assert x['euclidean']==x['subtractive']==x['signed']==0,(name,x)
    tmp=dest.with_suffix(f'.{os.getpid()}.tmp');tmp.write_text(json.dumps(x));tmp.rename(dest)
if len(sys.argv)>2:
    for i in range(int(sys.argv[2]),int(sys.argv[3])):
        while not (w/f'group-{i}.json').exists():time.sleep(5)
        check(f'group-{i}',w/f'group-{i}.tsv')
    raise SystemExit
control=w/'bulk-positive.tsv';control.write_text('x\ty\n')
call('build',w/'bulk-fixture',control)
control.write_text('XY\tY\nX\tY\n')
c=json.loads(call('scan',w/'bulk-fixture',control))
assert (c['euclidean'],c['subtractive'],c['signed'])==(2,2,1)
(w/'bulk-control.json').write_text(json.dumps(c))
r=w/'counter-union.tsv'
if not (w/'counter-index.ready').exists():
    call('build',w/'counter-index',r)
    (w/'counter-index.ready').touch()
for name in ('open','corridor'):check(name,w/f'{name}.tsv')
g=0
while True:
    for p in w.glob('descent-pass-*.json'):check(p.stem,p.with_suffix('.tsv'))
    if (w/f'group-{g}.json').exists():check(f'group-{g}',w/f'group-{g}.tsv');g+=1
    elif (w/'beam.done').exists() and not any((w/f'beam-{g*8}-{s}.gz').exists() for s in range(120)):break
    else:time.sleep(15)
