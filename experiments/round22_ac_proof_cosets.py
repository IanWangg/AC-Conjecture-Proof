"""All alternating wing images in the mixed four-point marking."""
from itertools import permutations,product
import json
from pathlib import Path
from round22_ac_proof_check import I,K
def main():
    root=Path(__file__).resolve().parents[1]/'results'
    data=json.loads((root/'round22_ac_proof_middle.json').read_text())
    ps=list(permutations(range(4))); id=ps[0]
    def mul(p,q):return tuple(p[j] for j in q)
    def inv(p):return tuple(p.index(j) for j in range(4))
    def evaluate(w,marks):
        p=id
        for l in w:
            q=marks[l.lower()]
            p=mul(p,q if l.islower() else inv(q))
        return p
    marks=dict(x=(0,1,3,2),y=(1,2,0,3))
    b=evaluate('Xyx',marks)
    B=evaluate('XXYxyXyxYY',marks); C=evaluate('XXYYxyXyyxYY',marks)
    alts=[p for p in ps if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0]
    def atom(p):return mul(mul(p,b),inv(mul(b,p)))
    assert atom(evaluate(data['X'],marks))==atom(evaluate(data['Z'],marks))
    # Verify inequivalent cycle types by conjugation itself.
    assert all(mul(k,C)!=mul(B,k) for k in ps)
    pairs=[(p,q) for p,q in product(alts,repeat=2) if mul(atom(p),C)==mul(B,atom(q))]
    assert all(mul(atom(p),atom(p))==id for p in alts)
    vals=sorted(set(mul(inv(p),q) for p,q in pairs))
    print(json.dumps(dict(wing_pairs=len(pairs),ambient_pairs=len(alts)**2,
          allowed_V=vals,excluded_V=[p for p in alts if p not in vals],
          candidate_V=evaluate(data['V'],marks)),indent=2))
if __name__=='__main__':main()
