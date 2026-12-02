"""Check exact overlap and coordinate minima for an independently continued frontier."""
import hashlib,json,os,subprocess,sys
from collections import Counter
from pathlib import Path
w=Path(sys.argv[1]).resolve();ext=Path(sys.argv[2]).resolve()
p=ext/'extension.tsv'
sources=[*sorted(w.glob('group-*.tsv')),*sorted(w.glob('descent-pass-*.tsv'))]
sources.extend(w/(tag+'.tsv') for tag in ('entries','corridor.sorted','open','rescue','targeted','follow'))
if not (w/'corridor.sorted.tsv').is_file():
    with (w/'corridor.sorted.tsv').open('wb') as out:subprocess.run(['sort','-u',w/'corridor.tsv'],env=dict(os.environ,LC_ALL='C'),stdout=out,check=True)
env=dict(os.environ,LC_ALL='C')
with subprocess.Popen(['sort','--parallel=1','--batch-size=512','-mu',*sources],env=env,stdout=subprocess.PIPE) as merged:
    with subprocess.Popen(['comm','-13','-',p],env=env,stdin=merged.stdout,stdout=subprocess.PIPE) as diff:
        merged.stdout.close()
        hist=Counter();digest=hashlib.sha256()
        for line in diff.stdout:hist[len(line)-2]+=1;digest.update(line)
        assert diff.wait()==0 and merged.wait()==0
joint=json.loads(subprocess.check_output([w/'merge-check',*sources,p]))
with p.open('rb') as stream:primitive=json.loads(subprocess.check_output([w/'primitive'],stdin=stream))
assert '1' not in primitive
(w/'extension-overlap.json').write_text(json.dumps(dict(new=sum(hist.values()),new_energy=hist,new_sha256=digest.hexdigest(),joint_energy=joint,primitive_length=primitive)))
