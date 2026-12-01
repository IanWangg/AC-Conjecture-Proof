"""Verify distance five to an arbitrary free basis using right-end inverse-letter matchings."""
from pathlib import Path
from functools import lru_cache
from itertools import product
from collections import Counter
import argparse,json,subprocess
from round22_ak3_controls import MODES
from round22_ak3_ambient import mat,mm,transpose_inverse,mapped
from round22_ak3_menu import exponents
from round22_ak3_shared import inverse,replay,inspect,lift,conjugate
from round21_ak3_four_products_verify import replay as old_replay,cyclic,primitive_cyclic_word
from round22_ak3_basis_distance import Check
def independent(word,m,n):
    dx=[0];dy=[0];positions={k:[] for k in 'xyXY'}
    for i,c in enumerate(word):
        dx.append(dx[-1]+(c=='x')-(c=='X'));dy.append(dy[-1]+(c=='y')-(c=='Y'));positions[c].append(i)
    @lru_cache(None)
    def ok(i,j,a,b):
        if abs(dx[j]-dx[i])>a or abs(dy[j]-dy[i])>b:return False
        if j<=i:return True
        c=word[j-1]
        if c.lower()=='x':
            if a and ok(i,j-1,a-1,b):return True
        elif b and ok(i,j-1,a,b-1):return True
        for k in positions[c.swapcase()]:
            if k<i:continue
            if k>=j-1:break
            x=abs(dx[k]-dx[i]);y=abs(dy[k]-dy[i])
            # Left unmatched counts have the parity of the left signed excess.
            for u in range(x,a+1,2):
                for v in range(y,b+1,2):
                    if ok(i,k,u,v) and ok(k+1,j-1,a-u,b-v):return True
        return False
    return ok(0,len(word),m,n)
def main(w,build=False):
    cert=Path('certificates/round22_ak3_any_basis_controls.json');result=Path('results/round22_ak3_any_basis_distance.json')
    if build:
        controls={m:json.loads((w/'basis-distance'/(m+'.json')).read_bytes())['item'] for m in MODES}
        cert.write_text(json.dumps(controls,separators=(',',':'))+'\n')
    else:controls=json.loads(cert.read_bytes())
    oracle=Check(w);independent_cached=lru_cache(None)(independent);out={}
    for mode,ctrl in controls.items():
        proof=ctrl['certificate'];pair=proof['start'];assert replay(proof)==old_replay(proof)==ctrl['replay'] and proof['target']==['x','y']
        assert all(not primitive_cyclic_word(cyclic(t)) for t in pair)
        factors=[[a] for a in pair];signs=[];receivers=[]
        for i,s,h in ctrl['operations']:
            signs.append(s);receivers.append(i);terms=factors[1-i];terms=terms if s==1 else [inverse(t) for t in terms[::-1]]
            factors[i]+=[conjugate(t,h) for t in terms]
        expected=[0 if c=='A' else 1 for c in mode+mode[-1]]
        assert receivers==expected and lift(pair,mode,0,signs,inspect(pair,mode,0,signs,factors[i]))
        seen=Counter();tests=set();src=transpose_inverse(mat(*map(exponents,pair)))
        paths=[ops for depth in range(5) for ops in product(range(4),repeat=depth)]
        requests=[' '.join([*pair,''.join(map(str,ops)) or '-']) for ops in paths]
        native=iter(subprocess.check_output([w/'basisdist','charts'],input='\n'.join(requests)+'\n',text=True).splitlines())
        for depth in range(5):
            for ops in product(range(4),repeat=depth):
                leaves=['x','y']
                for op in ops:
                    i=op//2;v=leaves[1-i];leaves[i]+=v if op%2==0 else inverse(v)
                transform=mm(mat(*map(exponents,leaves)),src)
                proofrow=next(native).split()
                for j,leaf in enumerate(leaves):
                    assert proofrow[3*j:3*j+3]==[mapped(transform,pair[j]),str(leaf.lower().count('x')),str(leaf.lower().count('y'))]
                for idx,raw in enumerate(leaves):
                    word=mapped(transform,pair[idx]);a=raw.lower().count('x');b=len(raw)-a
                    if oracle.query(word,a,b):continue
                    assert not independent_cached(word,a,b)
                    tests.add((word,a,b));seen[depth]+=1;break
                else:raise AssertionError((mode,ops))
        assert list(seen.values())==[1,4,16,64,256]
        out[mode]=dict(paths_by_length=list(seen.values()),distinct_negative_tests=len(tests),elementary=len(proof['moves']))
        print(mode,out[mode],flush=True)
    result_data=json.dumps(out,separators=(',',':'))+'\n'
    if build:result.write_text(result_data)
    else:assert json.loads(result_data)==json.loads(result.read_bytes())
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('--build',action='store_true');v=p.parse_args();main(v.work,v.build)
