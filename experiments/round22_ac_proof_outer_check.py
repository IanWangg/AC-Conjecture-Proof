"""Check constructive outer solutions directly as permutations of four objects."""
from itertools import permutations,product
import json
from round22_ac_proof_verify import receipt,mul,inv
def main():
    ps=[p for p in permutations(range(4)) if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
    m=[[ps.index(mul(p,q)) for q in ps] for p in ps]
    iv=[ps.index(inv(p)) for p in ps]
    def ev(w,gs):
        z=0
        for l in w:
            g=gs['uvw'.index(l.lower())];z=m[z][g if l.islower() else iv[g]]
        return z
    def corr(paths,gs):
        z=0
        for path in paths:
            g=gs[path[0]]
            for i in path[1:]:
                h=gs[i];g=m[m[g][h]][m[iv[g]][iv[h]]]
            z=m[z][g]
        return z
    rows=receipt('a4')['exponents']
    for gs in product(range(12),repeat=3):
        ss=[ev(w,gs) for w in ('Wvw','w','vwvUVw')]
        a=ev('wvUVwvWvuVWV',gs)
        for n,row in rows.items():
            n=int(n)
            if abs(n)==6:continue
            def k(g):return m[ev(('w' if n>0 else 'W')*abs(n),g)][corr(row['k_correction'],g)]
            v=m[ev('Uvw',gs)][corr(row['V_correction'],gs)]
            z=k(gs)
            for _ in range(abs(n)):z=m[z][v if n>0 else iv[v]]
            assert z==m[a][k(ss)]
    print(json.dumps(dict(assignments=1728,signed_exponents=[-3,-2,-1,1,2,3]),indent=2))
if __name__=='__main__':main()
