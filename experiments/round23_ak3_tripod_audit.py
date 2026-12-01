"""Verify every discarded bit, the six-way partition and all finite/open collar children."""
from collections import Counter
from itertools import product
from pathlib import Path
import json,subprocess,sys
from round23_ak3_layers import initial
from round23_ak3_tree_bound import parse,join
from round22_ak3_shared import inverse

def nexts(line):
    bits,arms=parse(line);choices=[((1+int(j==0))*len(p),j) for j,(a,b,p,q) in enumerate(arms) if q!='.' and len(p)<12]
    if not choices:return []
    _,j=min(choices);a,b,p,q=arms[j];options=[]
    for n in (0,1):
        for u in product('xyXY',repeat=n):
            z=p+''.join(u)+inverse(q)
            if all(s!=t.swapcase() for s,t in zip(z,z[1:])):options.append((a,b,z,'.'))
    for x,y in product('xyXY',repeat=2):
        if x.swapcase()!=p[-1] and y.swapcase()!=q[-1]:options.append((a,b,p+x,q+y))
    return [join(bits,arms[:j]+[z]+arms[j+1:]) for z in options]

def audit(w,part,n=6):
    name='ABAB-07-02';f=w/'tripod-layers'/f'{name}-splitroot-sat-{part}-{n}';front=Counter(list(initial(w/f'{name}.live.-1'))[part::n]);levels=[]
    for k in range(38):
        if not front:break
        ins=(f/f'{k}.in').read_text().splitlines();out=(f/f'{k}.out').read_text().splitlines();assert Counter(ins)==front and len(out)==len(ins)
        assert not (f/f'{k}.done').read_text().strip()
        front=Counter();tests=[]
        for i,o in zip(ins,out):
            b,ar=parse(i);h,s=parse(o);assert ar==s and not h&~b
            if h:
                nn=nexts(o);assert nn;front.update(nn)
            if b&~h:tests.append(join(b&~h,ar))
        chk=f/f'{k}.audit.json'
        if chk.exists() and "--recheck" not in sys.argv:levels.append(json.loads(chk.read_bytes()));continue
        # The simple independent Rust closure is often sufficient at later levels.
        z=subprocess.check_output([w/'tracks-check',w/(name+'.audit'),'4'],input='\n'.join(tests)+'\n',text=True).splitlines() if tests else []
        assert len(z)==len(tests);z=[r for r in z if not r.startswith('0 ')]
        rejected=[]
        if z:
            ret=subprocess.check_output([w/'tripod-audit',w/(name+'.audit')],input='\n'.join(z)+'\n',text=True).splitlines()
            assert len(ret)==len(z)
            for a,b in zip(z,ret):
                bit,ar=parse(b);assert ar==parse(a)[1]
                if bit:rejected.append(b)
        if rejected:
            (f/f'{k}.disagreement').write_text('\n'.join(rejected)+'\n')
            raise AssertionError((part,k,len(rejected),rejected[0]))
        r=[len(ins),len(tests),len(z),sum(front.values())];chk.write_text(json.dumps(r));levels.append(r);print(part,k,r,flush=True)
    assert not front;(f/'independent.json').write_text(json.dumps(levels))
if __name__=='__main__':audit(Path(sys.argv[1]),int(sys.argv[2]))
