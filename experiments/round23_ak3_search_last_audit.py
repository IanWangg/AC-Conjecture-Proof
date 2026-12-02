"""Two independent arbitrary-conjugator terminal-product scans over every block."""
import json,subprocess,sys,time
from pathlib import Path
w=Path(sys.argv[1]).resolve()
def check(tag,p):
    dest=w/f'last-{tag}.json'
    if dest.exists():return
    a=json.loads(subprocess.check_output([w/'step',p,'1']))
    b=json.loads(subprocess.check_output([w/'last',p]))
    assert bool(a['hit'])==bool(b['hits'])==(tag=='control'),(tag,a,b)
    if tag!='control':assert a['complete'] and a['rows_checked']==b['rows']
    tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(dict(seam=a,longest=b)));tmp.rename(dest)
control=w/'step-control.tsv';control.write_text('yyyXX\tyxYXyyX\n');check('control',control)
for name in ['entries','open','corridor','rescue','targeted']:
    check(name,w/(name+'.tsv'))
for p in w.glob('descent-pass-*.json'):check(p.stem,p.with_suffix('.tsv'))
g=0
while True:
    if (w/f'group-{g}.json').exists():check(f'group-{g}',w/f'group-{g}.tsv');g+=1
    elif (w/'beam.done').exists() and not any((w/f'beam-{g*8}-{s}.gz').exists() for s in range(120)):break
    else:time.sleep(12)
