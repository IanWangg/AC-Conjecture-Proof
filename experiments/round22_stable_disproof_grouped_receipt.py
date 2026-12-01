"""Assemble the degree-independent eleven-Nielsen census and checked modular certificates."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
from round22_stable_disproof_receipts import timing
from round22_stable_disproof_grouped import canonical

def main():
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('--partial',action='store_true')
    args=p.parse_args();w=args.work
    census=json.loads((w/'indsk11.json').read_text());primary=json.loads((w/'all11.log').read_text().splitlines()[0])
    assert all(census[k]==primary[k] for k in ('nielsen','matrix_sequences','structural'))
    digest=hashlib.sha256((w/'cl11.txt').read_bytes()).hexdigest()
    assert digest==(w/'group11'/'source.sha256').read_text().strip()
    lines=(w/'cl11.txt').read_text().splitlines()
    assert len(lines)==census['class_survivors']==len(set(lines))
    groups={}
    for j,line in enumerate(lines):groups.setdefault(canonical(line),[]).append(j)
    members=list(groups.values());del groups
    n=len(members);count=0;proofs={};seen=set();caps=set();times={k:dict(job_seconds=0,guard_kib=0) for k in ('primary','audit')}
    starts=[];ends=[]
    for i in range(0,n,96):
        path=w/'group11'/f'{i:06d}.json'
        if not path.exists():
            if args.partial:continue
            raise RuntimeError(f'missing block {i}')
        v=json.loads(path.read_text());assert v['first']==i and v['representatives']==min(96,n-i)
        expected={k for g in members[i:i+96] for k in g}
        checked=dict(v['verified'])
        assert len(checked)==len(v['verified']) and expected==set(checked)|set(v['unresolved'])
        assert set(checked).isdisjoint(v['unresolved']) and seen.isdisjoint(expected)
        assert all(2<=m<=65536 and m&(m-1)==0 for m in checked.values())
        end=path.stat().st_mtime;ends.append(end)
        starts.append(end-v['primary']['seconds']-v['audit']['seconds'])
        count+=v['representatives'];seen.update(expected);proofs.update(checked);caps.update(v['unresolved'])
        for k in times:
            times[k]['job_seconds']+=v[k]['seconds']
            times[k]['guard_kib']=max(times[k]['guard_kib'],v[k]['guard_kib'])
    if not args.partial and (caps or len(proofs)!=len(lines)):raise RuntimeError('unresolved program')
    rows=sorted((line,proofs.get(i,0)) for i,line in enumerate(lines))
    raw=''.join(f'{m} {line}\n' for line,m in rows).encode()
    Path('certificates/round22_stable_disproof_nielsen11_moduli.txt.gz').write_bytes(gzip.compress(raw,mtime=0))
    result=dict(**census,ordered_source_sha256=digest,representatives=n,representatives_compared=count,verified=len(proofs),
       elapsed_span_seconds=round(max(ends)-min(starts),2) if ends else 0,
       pending=len(lines)-len(seen),inconclusive=len(caps),mode=2,conjugation_budget=7,
       moduli=Counter(proofs.values()),performance=times,generator=timing(w/'all11.log'),
       classes=timing(w/'cl11.log'),independent_census=timing(w/'indsk11.log'),
       raw_certificate_sha256=hashlib.sha256(raw).hexdigest())
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
