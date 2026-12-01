"""Check both program censuses, compare every modular proof, and save replay certificates."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
from round22_stable_disproof_receipts import timing

def main():
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('maximum',type=int)
    args=p.parse_args();w=args.work;rows=[]
    for n in range(args.maximum+1):
        names=(f'all{n}',f'cl{n}',f'indsk{n}')
        a,b,c=(w/(name+'.log') for name in names)
        counters=json.loads(a.read_text().splitlines()[0])
        independent=json.loads((w/f'indsk{n}.json').read_text())
        source=(w/f'cl{n}.txt').read_text().splitlines()
        assert independent=={k:counters[k] for k in ('nielsen','matrix_sequences','structural')}|{'class_survivors':len(source)}
        out=dict(independent,generator=timing(a),classes=timing(b),independent_census=timing(c))
        if source:
            allrows=[];stats={}
            for count,sub in enumerate((f'ns{n}',f'ns{n}audit')):
                path=w/sub;data=[];sec=0;peak=0
                for i in range(0,len(source),12):
                    stem=f'{i:06d}';data.extend((path/(stem+'.txt')).read_text().splitlines())
                    perf=json.loads((path/(stem+'.json')).read_text());sec+=perf['seconds'];peak=max(peak,perf['guard_kib'])
                if count:assert data==allrows
                else:allrows=data
                stats['audit' if count else 'primary']=dict(job_seconds=round(sec,3),guard_kib=peak)
            program=[v.split(maxsplit=3) for v in allrows]
            assert [v[3] for v in program]==source and all(v[1]=='1' and int(v[0])>0 for v in program)
            cert=''.join(f'{m} {s}\n' for m,ok,peak,s in sorted(program,key=lambda v:v[3])).encode()
            cp=Path(f'certificates/round22_stable_disproof_nielsen{n}_moduli.txt.gz')
            cp.write_bytes(gzip.compress(cert,mtime=0))
            out.update(mode=2,moduli=Counter(v[0] for v in program),performance=stats,
                       raw_certificate_sha256=hashlib.sha256(cert).hexdigest())
        out['survivors']=0
        rows.append(out)
    positive=[json.loads((w/k).read_text()) for k in ('skcontrol.json','skindcontrol.json')]
    assert positive==[{'accepted':1,'basis_marking':1}]*2
    print(json.dumps(dict(maximum_nielsen=args.maximum,conjugation_budget='18 - nielsen',control=positive,levels=rows),indent=2))

if __name__=='__main__':main()
