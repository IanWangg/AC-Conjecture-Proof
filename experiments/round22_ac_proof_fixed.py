"""Seek a finite certificate against every conjugator for the selected wings."""
import json
from itertools import permutations, product
from pathlib import Path
from round22_ac_proof_middle import B,C,b,comm

def main(refined=False):
    d=json.loads((Path(__file__).resolve().parents[1]/'results'/('round22_ac_proof_refined.json' if refined else 'round22_ac_proof_middle.json')).read_text())
    for n in range(3,7):
        ps=list(permutations(range(n)))
        idx={p:i for i,p in enumerate(ps)}
        mul=[[idx[tuple(p[j] for j in q)] for q in ps] for p in ps]
        inv=[row.index(0) for row in mul]
        seen=set()
        for x,y in product(range(len(ps)),repeat=2):
            if (x,y) in seen:continue
            for k in range(len(ps)):
                seen.add(tuple(mul[k][mul[g][inv[k]]] for g in (x,y)))
            def ev(w):
                marks=dict(x=x,y=y,X=inv[x],Y=inv[y]); z=0
                for l in w:z=mul[z][marks[l]]
                return z
            a,t=ev(b),tuple(ev(comm(d[w],b)) for w in ('X','Z'))
            # Enlarge to unrestricted exponent of S, retaining zero b exponent.
            gens=[];g=t
            while g not in gens:
                gens.append(g)
                g=tuple(mul[a][mul[j][inv[a]]] for j in g)
            # Every right-translated orbit representative is a possible image.
            orbit=[(0,0)]; touched=set(orbit)
            Bm,Cm=ev(B),ev(C)
            for l,r in orbit:
                if mul[l][Cm]==mul[Bm][r]:break
                for u,v in gens:
                    p=mul[l][u],mul[r][v]
                    if p not in touched:
                        touched.add(p);orbit.append(p)
            else:
                print(json.dumps(dict(n=n,x=ps[x],y=ps[y],paired_subgroup_order=len(orbit),
                                     atoms=gens,B=Bm,C=Cm),indent=2))
                return
    raise ValueError('no witness')
if __name__=='__main__':
    import sys
    main('--refined' in sys.argv)
