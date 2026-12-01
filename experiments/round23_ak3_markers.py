"""Audit a rank-three specialization obstruction using disjoint unique bridge subwords."""
from pathlib import Path
import json,subprocess,sys
from round23_ak3_prefix import A,B,P
from round22_ak3_shared import necklace,inverse
from round23_ak3_handle_queue import boundary

def occurrences(word,pattern):
    # Count circular starts. Lengths longer than a single cuff cannot occur as intervals on that cuff.
    if len(pattern)>len(word):return []
    text=word+word[:len(pattern)-1];n=0;hits=[]
    while (n:=text.find(pattern,n))>=0:
        if n<len(word):hits.append(n)
        n+=1
    return hits
def inspect(a,b,g,markers,rim,extra):
    c=a+g+b+inverse(g);assert len(necklace(c))==len(c)
    used=set()
    for start,end in markers:
        u=g[start:end]
        assert len(u)>1 and not (set(range(start,end))&used)
        used.update(range(start,end))
        assert occurrences(c,u)==[len(a)+start]
        assert occurrences(c,inverse(u))==[len(a)+len(g)+len(b)+len(g)-end]
        assert not any(occurrences(w,v) for w in (rim,*extra) for v in (u,inverse(u)))
    return len(markers)
def main(w):
    a=A[1:]+A[:1];b=B
    q=' '.join([necklace(a+'yyyy'+b+'YYYY'),B,P,'5','3'])
    assert len(q.split()[0])==25
    import hashlib
    # The opposite orientation of the primitive rim gives the same decision.
    opts={necklace(P),necklace(inverse(P))}
    records=[v for path in (w/'first-products').glob('*.json') for v in [json.loads(path.read_bytes())]
             if v['query'].split()[:2]==q.split()[:2] and necklace(v['query'].split()[2]) in opts]
    assert records and all(v['area'][0]==v['disk'][0]==0 for v in records)
    examples=[]
    for n in [16,17,24,40,64]:
        g='';items=[]
        for j in range(1,44):
            t=len(g);g+='y'+'x'*(n+j)+'y';items.append((t,len(g)))
        assert inspect(a,b,g,items,P,[B])==43
        out=subprocess.check_output([w/'marker-check'],input=' '.join([a,b,g,P,B,str(len(items)),*(str(t) for ab in items for t in ab)])+'\n',text=True)
        assert out.strip()=='43';examples.append([n,len(g)])
    # An explicitly realized annulus with the long class as its other cuff must fail uniqueness.
    g='yxxyyxxxy';u=g[0:4];c=a+g+b+inverse(g)
    assert occurrences(inverse(c),inverse(u))
    out=subprocess.check_output([w/'marker-check'],input=f'{a} {b} {g} {inverse(c)} {B} 1 0 4\n',text=True)
    assert out.strip()=='0'
    z=dict(first_rotations=[a,b],negative_specialization=records[0]['query'],examples=examples,
           positive_annulus_shared_marker=u,interior_corner_bound=42)
    (w/'marker-results.json').write_text(json.dumps(z));print(z)
if __name__=='__main__':main(Path(sys.argv[1]))
