"""Periodic B-Schreier tuples yield finite wreath-product deletion tests."""
from itertools import permutations,product
from pathlib import Path
import json
from round22_ac_proof_check import K,I
from round19_ac_proof_wirtinger_outer import height_rewrite
from round22_ac_proof_middle import b,B,C

def main():
    root=Path(__file__).resolve().parents[1]/'results'
    d=json.loads((root/'round22_ac_proof_refined.json').read_text())
    paths=d['joint']['correction']
    def f(w):
        s=K(w,b)
        def a(i):return I(b)*i+s+b*i
        return s+''.join(K(a(i),a(j)) for i,j in paths)
    l,r=f(d['X']),f(d['Z'])
    res=I(l)+r+I(C)
    ps=list(permutations(range(5)));idx={p:i for i,p in enumerate(ps)}
    mul=[[idx[tuple(p[j] for j in q)] for q in ps] for p in ps]
    iv=[row.index(0) for row in mul]
    seen=set()
    def step(v,w):return mul[mul[iv[w]][mul[v][w]]][v],v
    for g in product(range(len(ps)),repeat=2):
        orbit=[]; local=set()
        while g not in seen and g not in local:
            local.add(g);orbit.append(g);g=step(*g)
        seen.update(local)
        if g not in local:continue
        cyc=orbit[orbit.index(g):]
        # Array of t_i in increasing subscript.
        t=[k[0] for k in reversed(cyc)]
        def ev(w,offset):
            letters,h=height_rewrite(w)
            assert h==0
            z=0
            for i,s in letters:
                u=t[(i+offset)%len(t)]
                z=mul[z][u if s==1 else iv[u]]
            return z
        assert all(ev(B,j)==0 for j in range(len(t)))
        for j in range(len(t)):
            value=ev(res,j)
            if value:
                print(json.dumps(dict(period=len(t),t=[ps[k] for k in t],offset=j,
                    residual=ps[value],C=ps[ev(C,j)]),indent=2));return
    print(json.dumps(dict(all_periodic_pairs_pass=True,degree=5)))
if __name__=='__main__':main()
