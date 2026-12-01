"""Two unrestricted products from each named Round 22 four-product endpoint on minimum seven."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from collections import Counter
import gzip,hashlib,json,subprocess,sys
from round23_ak3_register import rimword
from round22_ak3_menu import exponents
from round18_ak3_two_products_replay import control_source

def tests(a,b):
    A,B=map(exponents,(a,b));assert abs(A[0]*B[1]-A[1]*B[0])==1
    return [' '.join([a,b,rimword(U[0]+s*V[0],U[1]+s*V[1]),n,m]) for U,V,n,m in ((A,B,'1','2'),(B,A,'2','1')) for s in (0,2,-2)]
def run(w,kind,workers,branch=False):
    name='certificates/round22_ak3_search_seventh.tsv.gz'
    pairs=[s.split() for s in gzip.decompress(Path(name).read_bytes()).decode().splitlines()]
    assert len(pairs)==len({tuple(sorted(p)) for p in pairs})==2116
    if branch:
        name='branch-seeds.json';old=set(tuple(sorted(p)) for p in pairs);pairs=json.loads((w/name).read_bytes())
        assert not old.intersection(map(tuple,pairs)) and len(set(map(tuple,pairs)))==len(pairs)
    dest=w/('branch-endpoints' if branch else 'endpoints');dest.mkdir(exist_ok=True)
    control=control_source()
    def solve(task):
        i,rows=task;f=dest/(str(i)+'.'+kind+'.json')
        if f.exists():return
        r=dict(bounds=[i,i+len(rows)],sources=hashlib.sha256('\n'.join(' '.join(p) for p in rows).encode()).hexdigest())
        if kind=='geometric':
            path=dest/(str(i)+'.tsv');path.write_text(''.join(a+'\t'+b+'\n' for a,b in rows))
            ans=json.loads(subprocess.check_output([w/'two-products',path,'1'],text=True))
            assert ans['rows_checked']==len(rows) or ans['hit'];r.update(ans)
            if ans['hit'] and i>=0:print('POSITIVE SIX',ans['hit'],flush=True)
        else:
            qs=[q for a,b in rows for q in tests(a,b)];res=subprocess.check_output([w/kind],input='\n'.join(qs)+'\n',text=True)
            answers=[list(map(int,x.split()[:4])) for x in res.splitlines()];assert len(qs)==len(answers)
            r.update(queries=len(qs),hits=[q for q,v in zip(qs,answers) if v[0]],visits=sum(x[3] for x in answers))
            if r['hits'] and i>=0:print('POSITIVE SIX',r['hits'],flush=True)
        tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(r));tmp.replace(f)
    jobs=[(-1,[control])]+[(i,pairs[i:i+16]) for i in range(0,len(pairs),16)]
    if kind!='collect':
        with ThreadPoolExecutor(workers) as pool:list(pool.map(solve,jobs))
        return
    summary=dict(rows=0,queries=0,hits=[],source_archive=name,blocks=[])
    for i,rows in jobs:
        out=[json.loads((dest/(str(i)+'.'+k+'.json')).read_bytes()) for k in ('geometric','area','disk')]
        g,a,d=out;assert g['sources']==a['sources']==d['sources'] and a['hits']==d['hits'] and bool(g['hit'])==bool(a['hits'])
        assert g['sources']==hashlib.sha256('\n'.join(' '.join(p) for p in rows).encode()).hexdigest()
        if i<0:assert g['hit'];summary['positive_control']=g['hit'];continue
        assert g['rows_checked']==len(rows) and a['queries']==d['queries']==6*len(rows) and g['complete'] and not g['hit']
        summary['rows']+=len(rows);summary['queries']+=a['queries'];summary['blocks'].append([*g['bounds'],g['sources'],a['visits'],d['visits']])
    (w/('branch-endpoint-summary.json' if branch else 'endpoint-summary.json')).write_text(json.dumps(summary));print(summary['rows'],summary['queries'])
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
