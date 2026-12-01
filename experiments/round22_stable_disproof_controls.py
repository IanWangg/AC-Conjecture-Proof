"""Replay an isolated excursion with real z transport, and exercise positive midpoint and idle queries."""
import argparse,gzip,io,json,subprocess
from pathlib import Path
from round06_stable_proof_strict_escape import StrictPath
from round01_stable_disproof_search import MagnusQuotient
from round11_stable_disproof_symbolic4 import reduce,inverse
from elementary_verify import replay

def call(cmd):
    p=subprocess.run(cmd,capture_output=True,text=True,check=True)
    return json.loads(p.stdout)
def main():
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('--write-certificate',action='store_true')
    opts=p.parse_args();w=opts.work
    start=['xxxYYYY','xyxYXY']
    def stable_control(moves,target,tag):
        sink=io.BytesIO();strict=StrictPath(start,sink)
        strict.add(dict(op='stabilize',generator='z'))
        g=MagnusQuotient(2,9)
        def image():return tuple(g.evaluate(tuple({'x':1,'X':-1,'y':2,'Y':-2}[c] for c in reduce(v.replace('z','').replace('Z','')))) for v in strict.rows)
        prior=image();occupations=[2];counts=[]
        for op,i,*args in moves:
            if op=='p':
                j,sg=args
                if sg<0:strict.add(dict(op='invert',i=j))
                strict.add(dict(op='multiply',i=i,j=j))
                if sg<0:strict.add(dict(op='invert',i=j))
            elif op=='i':strict.add(dict(op='invert',i=i))
            else:strict.add(dict(op='conjugate',i=i,g=args[0]))
            cur=image();assert sorted(cur)!=sorted(prior);prior=cur
            occupations.append(sum(v!=1 for v in cur))
            counts.append(sum('z' in v.lower() for v in strict.rows))
        assert occupations==[2]+[3]*(len(moves)-1)+[2] and max(counts)==2 and strict.rows==[*target,'z']
        strict.add(dict(op='destabilize',generator='z',i=2))
        sink.write((json.dumps(dict(target=strict.rows),separators=(',',':'))+'\n').encode())
        ledger=w/(tag+'-ledger.jsonl');ledger.write_bytes(sink.getvalue())
        cert=Path(f'certificates/round22_stable_disproof_{tag}.json.gz')
        payload=dict(format='strict-stable-jsonl',records=[json.loads(v) for v in sink.getvalue().splitlines()])
        if opts.write_certificate:cert.write_bytes(gzip.compress((json.dumps(payload)+'\n').encode(),mtime=0))
        else:assert json.loads(gzip.decompress(cert.read_bytes()))==payload
        native=call([w/'strict',ledger])
        assert native['moves']==strict.total and native['final_words']==strict.rows
        return native,counts,occupations
    moves=[('p',2,0,1),('c',2,'x'),('p',1,2,1),('c',0,'y'),('i',0),('c',0,'Y'),('p',1,2,-1),('c',2,'X'),('p',2,0,1)]
    native,counts,occupations=stable_control(moves,[inverse(start[0]),start[1]],"positive")
    ten=[('p',2,0,1),('p',1,2,1),('c',1,'x'),('c',1,'y'),('c',2,'x'),('c',2,'y'),
         ('p',1,2,-1),('c',2,'Y'),('c',2,'X'),('p',2,0,-1)]
    literal10,counts10,occupation10=stable_control(ten,[start[0],reduce("yx"+start[1]+"XY")],"positive_width10")
    fox={k:call([w/k,"--control"]) for k in ("matrix","check-nine")}
    fox10={k:call([w/k,"--control-10"]) for k in ("matrix","check-nine")}
    for comparison in (fox,fox10):
        assert comparison["matrix"]==comparison["check-nine"] and comparison["matrix"]["transported_traces"]==1
    # xy,y has the repository's strict three-step ordinary replay to x,y.
    ordinary_ledger=dict(format='ordinary-ac-elementary-v1',start=['xy','y'],target=['x','y'],moves=[
        dict(op='invert',i=1),dict(op='multiply',i=0,j=1),dict(op='invert',i=1)])
    ordinary=replay(ordinary_ledger)
    second=StrictPath(ordinary_ledger['start'])
    for action in ordinary_ledger['moves']:second.add(action)
    assert second.rows==ordinary['endpoint'] and second.total==ordinary['moves']
    outside=w/'positive-query.txt';outside.write_text('1 xy y\n')
    results={}
    for kind in ('free','d10'):
        r=call(['python3','experiments/round21_memory_guard.py','4',w/'outside',kind,'x','y',outside])
        assert r['hits']==1;results[kind]=r
    other=call(['python3','experiments/round21_memory_guard.py','4',w/'outaudit','x','y',outside])
    assert other==results['free']
    results['independent_free']=other
    bridges={}
    for name in ('bridge','audit'):
        r=call(['python3','experiments/round21_memory_guard.py','4',w/name,'234444432','3','1','1000000'])
        assert r['hits']==2116 and r['layers']==[156,156];bridges[name]=r
    generic="- A A a b c\n- A A x b c\n"
    for name in ('bridge','audit'):
        r=call(['python3','experiments/round21_memory_guard.py','4',w/name,'234444432','3','1','1000000','3'])
        assert r['hits']==2116 and r['layers']==[156,10]
        bridges[name+'_gap_three']=r
    caps={}
    for kind,inputs,extra in (("collar","- a b a\n- x b a\n",["0"]),
                              ("generic",generic,[])):
        direct=subprocess.run([w/'quotient',*extra],input=inputs,capture_output=True,text=True,check=True)
        other=subprocess.run([w/'checkcaps',*(extra or ["generic"])],input=inputs,capture_output=True,text=True,check=True)
        assert len(direct.stdout.splitlines())==1 and " x b " in direct.stdout
        checked=json.loads(other.stdout)
        assert checked=={"cases":2,"unresolved":1}
        caps[kind]=checked
    print(json.dumps(dict(strict=native,auxiliary_row_counts=counts,occupation=occupations,
                          width10=dict(strict=literal10,auxiliary_row_counts=counts10,occupation=occupation10,auxiliary_tests=fox10),
                          ordinary=ordinary,ordinary_ledger=ordinary_ledger,ordinary_second_replay=dict(endpoint=second.rows,moves=second.total),local_comparisons=caps,auxiliary_tests=fox,outside=results,bridges=bridges),indent=2))
if __name__=='__main__':main()
