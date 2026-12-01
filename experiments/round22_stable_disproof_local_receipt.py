"""Prepare conditional comparisons and audit each stage of the five-edge replacement."""
import argparse
import hashlib
import json
import re
from pathlib import Path

def read(p):
    return json.loads(p.read_text())

def count(p):
    with p.open('rb') as f:
        return sum(1 for _ in f)

def prepare(w):
    data=read(w/'norm.json')
    with (w/'relations').open('w') as out:
        for rel,group in sorted(data['residual'].items()):
            for removed,donor,rows in group:
                print(rel or '-',removed,donor,*rows,file=out)

def measured(w,log,output=None):
    body=(w/log).read_text()
    peak=re.findall(r'sampled peak RSS (\d+) KiB',body)
    t=re.findall(r'(?m)^(\d+\.\d+) (\d+)$',body)
    record={'guard_kib':int(peak[-1])}
    if t:
        record['seconds']=float(t[-1][0])
    elif output:
        # Original two Python jobs were timed by the creation and final write
        # of their redirected unbuffered result files.
        import subprocess
        fields=subprocess.check_output(['stat','-c','%W %Y',w/output],text=True).split()
        start,end=map(int,fields)
        if start and end>=start:
            record['approximate_seconds_from_file_timestamps']=end-start
    return record

def collect(w):
    raw=read(w/'local.json');norm=read(w/'norm.json');audit=read(w/'checklocal.json')
    bins=[raw['counts'][k] for k in ('literal','last_equality','rewrite')]
    bins += [norm['normalized'][k] for k in ('one_backward_edge','rewrite_then_edge')]
    bins.append(count(w/'relations'))
    assert bins==audit['bins'] and sum(bins)==raw['cases']==audit['cases']
    assert raw['radius']==audit['ball4']
    generic=read(w/'checkgeneric.json')
    assert generic==dict(cases=bins[-1],unresolved=count(w/'remaining'))
    assert (w/'remaining').read_bytes()==(w/'checkgeneric.left').read_bytes()
    caps=[]
    for i in range(2):
        check=read(w/f'checkcap{i}.json')
        assert check['unresolved']==count(w/f'dcap{i}.left')==count(w/f'cap{i}.left')==0
        assert check['cases']==count(w/f'dcap{i}')
        caps.append(dict(collar=i,specialized_cases=count(w/f'cap{i}'),direct=check,
            specialized_test=measured(w,f'cap{i}.log'),direct_enumeration=measured(w,f'dcap{i}.log'),
            direct_test=measured(w,f'dcap{i}.verify'),independent_test=measured(w,f'checkcap{i}.log')))
    result=dict(cases=raw['cases'],radius4=raw['radius'],strict=raw['counts'],
                normalized=norm['normalized'],preconditional=bins[-1],generic=generic,
                generic_residual_sha256=hashlib.sha256((w/'remaining').read_bytes()).hexdigest(),caps=caps,
                strict_timing=measured(w,'local.log','local.json'),normalize_timing=measured(w,'norm.log','norm.json'),
                independent_local_timing=measured(w,'checklocal.log'),generic_timing=measured(w,'quotient.log'))
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=('prepare','collect'));p.add_argument('work',type=Path)
    args=p.parse_args()
    (prepare if args.action=='prepare' else collect)(args.work)
