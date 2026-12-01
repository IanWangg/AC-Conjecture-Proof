"""Read numerical cyclic runs after literal substitution and check every exceptional exponent."""
from collections import Counter
from itertools import groupby
from pathlib import Path
import gzip,json,subprocess,sys
from round22_ak3_shared import inverse,necklace
from round23_ak3_prefix import A,B,P
from round23_ak3_handle_queue import boundary
def part(c,i,j,n,s):
    a=A[i:]+A[:i];b=B[j:]+B[:j];C=a+c*n+b+inverse(c*n)
    q=' '.join([C,B,P,'5','3','0'])
    ws,_=boundary(q);y='y' if c.lower()=='x' else 'x'
    trans={c:'x',c.swapcase():'X',y:'y',y.swapcase():'Y'}
    v=[necklace(''.join(trans[h] for h in w)) for w in ws]
    for op in s:
        assert op in 'yY'
        sub={'y':'y'+('x' if op=='y' else 'X'),'Y':('X' if op=='y' else 'x')+'Y','x':'x','X':'X'}
        v=[necklace(''.join(sub[h] for h in w)) for w in v]
    x=[];y=[]
    for w in v:
        j=next(k for k in range(len(w)) if w[k].lower()!=w[k-1].lower())
        for c,run in groupby(w[j:]+w[:j]):
            (x if c.lower()=='x' else y).append((1 if c.islower() else -1)*len(list(run)))
    return sorted(x),sorted(y)
def main(w):
    proofs=json.loads((w/'powers.json').read_bytes());records=[]
    actual={f'{c}/{i}/{j}' for c in 'xyXY' for i in range(len(A)) for j in range(len(B))
            if len(necklace(A[i:]+A[:i]+c+B[j:]+B[:j]+inverse(c)))==len(A)+len(B)+2}
    assert actual==set(proofs)
    negative=set()
    prior=json.loads(gzip.decompress(Path('certificates/round22_ak3_first_products.json.gz').read_bytes()))
    for v in prior.values():
        C,donor,rim,n,m=v['query'].split()
        if donor==B and (n,m)==('5','3') and necklace(rim) in (necklace(P),necklace(inverse(P))) and v['area'][0]==v['disk'][0]==0:negative.add(C)
    for k,obj in proofs.items():
        c,i,j=k.split('/');i,j=map(int,(i,j));allowed=None
        assert necklace(A[i:]+A[:i]+c+B[j:]+B[:j]+inverse(c)) in negative
        for shear,v in obj['charts'].items():
            # The coefficient-only letters after the chart have length far below 1000.
            x,y=part(c,i,j,1000,shear);pts=[(int(z>500)-int(z< -500),z) for z in x]
            X=[(e,d-1000*e) for e,d in pts];extra=max([0]+[-d//e for e,d in X if e])
            assert 9*max(abs(d) for e,d in X)==v['upper'] and extra==v['singular_through']
            test=[];ids=[];F=len(X)+len(y);need=F//2-7;assert need==v['threshold']
            for n in range(max(5,extra+1),v['upper']+1):
                small,other=part(c,i,j,n,shear)
                assert sorted(e*n+d for e,d in X)==small and y==other
                ids.append(n);test.append(' '.join(map(str,[n,need,len(X),len(y),*(b for xy in X for b in xy),*y])))
            ans=subprocess.check_output([w/'power-check'],input='\n'.join(test)+'\n',text=True).splitlines() if test else []
            yes=set(range(5,extra+1))|{n for n,s in zip(ids,ans) if s.split()[0]=='1'}
            assert sorted(yes)==v['possible']
            allowed=yes if allowed is None else allowed&yes
        assert sorted(allowed)==obj['open'];records.append(len(allowed))
    print(len(records),sum(records),'rotation/exponent pairs remain after region test')
if __name__=='__main__':main(Path(sys.argv[1]))
