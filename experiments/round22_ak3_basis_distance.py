"""Lower bounds to any free basis by reversing products in the unique terminal ambient chart."""
from functools import lru_cache
from pathlib import Path
from itertools import product
import argparse,subprocess,json,random
from io import BytesIO
from round22_ak3_ambient import mat,transpose_inverse,mm,mapped
from round22_ak3_menu import exponents
from round22_ak3_shared import inverse,necklace
from round22_ak3_controls import MODES
from round21_ak3_four_products_verify import StrictPath,replay,primitive_cyclic_word,cyclic,cyclic_peak,receivers
from round22_ak3_disks_collect import dump
def patterns():
    now={('x','y')};out=[]
    for k in range(5):
        for a,b in sorted(now):out.append((a,b))
        nxt=set()
        for a,b in now:
            for u,v,i in [(a,b,0),(b,a,1)]:
                for term in (v,inverse(v)):
                    pair=[a,b];pair[i]=u+term;nxt.add(tuple(pair))
        now=nxt
    return out
class Check:
    def __init__(self,w):
        self.bin=subprocess.Popen([w/'basisdist'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    @lru_cache(maxsize=30000)
    def query(self,word,m,n):
        self.bin.stdin.write(f'{word} {m} {n}\n');self.bin.stdin.flush()
        return self.bin.stdout.readline().strip()=='1'
    def lower(self,pair,rows):
        orig=transpose_inverse(mat(*map(exponents,pair)));excluded=[]
        for a,b in rows:
            M=mm(mat(*map(exponents,(a,b))),orig)
            for idx,letters in enumerate((a,b)):
                word=mapped(M,pair[idx]);m=letters.lower().count('x');n=len(letters)-m
                if not self.query(word,m,n):excluded.append([idx,word,m,n]);break
            else:return None
        return excluded
def fixtures(mode):
    rng=random.Random('any-basis-v1-'+mode);alphabet='xyXY'
    for path in sorted(Path('certificates').glob('round22_ak3_*controls.json')):
        item=json.loads(path.read_bytes())[mode];yield item
    for trial in range(1500):
        ops=[]
        for i in receivers(mode,0):
            tail='';k=rng.randrange(1,5)
            for _ in range(k):tail+=rng.choice([v for v in alphabet if not tail or v!=tail[-1].swapcase()])
            ops.append((i,rng.choice([-1,1]),tail))
        rev=StrictPath(['x','y'])
        for i,s,g in reversed(ops):rev.factor(i,1-i,-s,g)
        if max(map(len,rev.rows))>76 or any(primitive_cyclic_word(cyclic(t)) for t in rev.rows):continue
        f=StrictPath(rev.rows,BytesIO())
        for i,s,g in ops:f.factor(i,1-i,s,g)
        assert f.rows==['x','y'] and f.counts['multiply']==5
        cert=dict(format='ordinary-ac-elementary-v1',start=list(rev.rows),target=f.rows,moves=list(map(json.loads,f.sink.getvalue().splitlines()[1:])))
        yield dict(operations=ops,certificate=cert,replay=replay(cert),peak=cyclic_peak(cert))
def run(w):
    check=Check(w);rows=patterns();out=w/'basis-distance';out.mkdir(exist_ok=True)
    for m in MODES:
        f=out/(m+'.json')
        if f.exists():continue
        for i,item in enumerate(fixtures(m)):
            pair=item['certificate']['start'];res=check.lower(pair,rows)
            if res is not None:
                dump(f,dict(item=item,excluded=res));print(m,i,len(rows),max(map(len,pair)),flush=True);break
        else:print(m,'no fixture',flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);v=p.parse_args();run(v.work)
