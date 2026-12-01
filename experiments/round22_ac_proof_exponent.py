"""Test exponent-six kernels by periodic Schreier tuples and wreath cycle types."""
from itertools import permutations,product
import json
from round22_ac_proof_middle import b,B,C,inv
from round10_ac_proof_blocks import A
from round19_ac_proof_wirtinger_outer import height_rewrite

def run(n,even):
    ps=[p for p in permutations(range(n)) if not even or sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2==0]
    pm=[[ps.index(tuple(p[i] for i in q)) for q in ps] for p in ps]
    iv=[row.index(0) for row in pm]
    def mult(seq):
        z=0
        for i in seq:z=pm[z][i]
        return z
    assert all(mult([g]*6)==0 for g in range(len(ps)))
    rows={}
    for donor in (B,C):
        r=2 if donor==B else 3
        visited=set();cnt=0
        for a in product(range(len(ps)),repeat=r):
            local=set();orbit=[]
            while a not in local and a not in visited:
                local.add(a);orbit.append(a)
                if r==2:
                    v,w=a
                    a=(mult([iv[w],v,w,v]),v)
                else:
                    u,v,w=a
                    a=(v,w,mult([w,v,w,v,iv[u],iv[v]]))
            visited.update(local)
            if a not in local:continue
            cnt+=1
            cyc=orbit[orbit.index(a):]
            t=[q[0] for q in (reversed(cyc) if r==2 else cyc)]
            def ev(w,k):
                terms,h=height_rewrite(w)
                return mult(t[(i+k)%len(t)] if s==1 else iv[t[(i+k)%len(t)]] for i,s in terms)
            assert all(ev(donor,k)==0 for k in range(len(t)))
            # (lamp,shift) multiplication shifts second lamp forward by first height.
            v,z=(mult(ev(w,k) for k in range(len(t))) for w in (A,inv(b)))
            if all(pm[v][g]!=pm[g][z] for g in range(len(ps))):
                rows[donor]=dict(t=[ps[i] for i in t],A_norm=ps[v],stable_norm=ps[z]);break
        else:rows[donor]=dict(cycles=cnt)
    return rows
if __name__=='__main__':print(json.dumps({'S3':run(3,False),'A4':run(4,True)},indent=2))
