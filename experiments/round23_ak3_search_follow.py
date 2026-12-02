"""Extend the six-product witnesses of all 10,315 ordinary-open signed histories."""
from pathlib import Path
from collections import Counter
import gzip,json,os,subprocess,sys
w=Path(sys.argv[1]).resolve()
with gzip.open(w/'signed-six-ledgers.jsonl.gz','rt') as f:
    records=sorted((json.loads(l) for l in f),key=lambda r:r['label'])
roots=w/'follow-roots.tsv'
roots.write_text(''.join('\t'.join(r['endpoint'])+'\n' for r in records))
assert len(records)==10315
counts=Counter();perpass=[];pieces=[]
for rep in (420,421,422):
    dest=w/f'follow-pass-{rep}.tsv'
    ctr=Counter()
    with dest.open('wb') as out,subprocess.Popen(['sort','--parallel=1','-u'],env=dict(os.environ,LC_ALL='C'),stdin=subprocess.PIPE,stdout=out) as sorter:
        for shard in range(128):
            ch=w/f'follow-{rep}-{shard}.gz'
            if not ch.exists():
                tmp=w/'follow.tmp.tsv'
                subprocess.run([w/'descent',roots,str(rep),str(shard),tmp],check=True)
                ch.with_suffix('.tmp.gz').write_bytes(gzip.compress(tmp.read_bytes()));ch.with_suffix('.tmp.gz').rename(ch)
            with gzip.open(ch,'rb') as f:ctr.update(json.loads(next(f)));sorter.stdin.write(f.read())
        sorter.stdin.close();assert sorter.wait()==0
    assert ctr['roots']==10315
    counts.update(ctr);perpass.append(ctr);pieces.append(dest)
p=w/'follow.tsv'
with p.open('wb') as out:subprocess.run(['sort','--parallel=1','-mu',*pieces],env=dict(os.environ,LC_ALL='C'),stdout=out,check=True)
def run(exe,*args,source=None):
    with (source.open('rb') if source else open('/dev/null','rb')) as src:return json.loads(subprocess.check_output([w/exe,*args],stdin=src))
initial=w/'rplus.tsv'
frame=run('frame',initial,source=p)
reduced=w/'follow-candidates.tsv'
runs=run('runs',initial,reduced,source=p)
ambient=run('ambient',reduced,initial) if runs['survivors'] else None
larger=run('bulk','scan',w/'counter-index',p)
assert (ambient['matching_forward_rows'] if ambient else 0)==frame['ambient']==larger['euclidean']==larger['subtractive']==larger['signed']==0
step=run('step',p,'1');last=run('last',p)
assert step['complete'] and step['hit'] is None and step['rows_checked']==last['rows']==frame['rows'] and last['hits']==0
energy=Counter(len(row)-2 for row in p.open('rb'))
(w/'last-follow.json').write_text(json.dumps(dict(seam=step,longest=last)))
(w/'bulk-follow.json').write_text(json.dumps(larger))
(w/'follow-result.json').write_text(json.dumps(dict(counts=counts,passes=perpass,frame=frame,filter=runs,whitehead=ambient,energy=energy)))
