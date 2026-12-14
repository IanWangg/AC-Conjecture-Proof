#!/usr/bin/env python3
"""Round 40 twcase: GAP decision of the OPENC lines of round40_twcase_coin.py (research/round-40-twcase.md section 1.6).
For each unseparated non-allowed torus word t: Q = <x, y | x^P' y^2, psi(T)>; coset enumeration of the trivial subgroup
(limit 200,000 cosets); if Q is finite, IsConjugate(Q, psi(c_P), c_P'^{+-1}).  A 'conj=true' or 'conjinv=true' answer is a
coincidence (Proposition C): some base partner of type P has t as a second base-type torus partner, frame outside D.
Usage: python3 round40_twcase_coingap.py coin_output.txt > coin.g ; gap -q -o 2g coin.g < /dev/null | grep ^RES"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_twinf_partners import c0, c1
c = {7: c0, 5: c1}
def gw(w):
    return '*'.join({'x': 'a', 'X': 'a^-1', 'y': 'b', 'Y': 'b^-1'}[ch] for ch in w) if w else 'One(F)'
out = ['F:=FreeGroup("a","b");; a:=F.1;; b:=F.2;;']
for l in open(sys.argv[1]):
    if not l.startswith('OPENC'): continue
    f = l.split(); P, P2, t = int(f[1]), int(f[2]), f[3]; psiT = f[4][5:]; psic = f[5][5:]
    rels = '%s, %s' % (gw('x' * P2 + 'yy'), gw(psiT))
    out.append('G:=F/[%s];; h:=GroupHomomorphismByImages(F,G,[a,b],GeneratorsOfGroup(G));;' % rels)
    out.append('sz:=fail;; ct:=CosetTableFromGensAndRels([a,b],[%s],[] : max:=200000, silent:=true);; if ct<>fail then sz:=Length(ct[1]); fi;;' % rels)
    out.append('if sz<>fail then u:=Image(h,%s);; v:=Image(h,%s);; Print("RES %d %d %s size=",sz," conj=",IsConjugate(G,u,v)," conjinv=",IsConjugate(G,u,v^-1),"\\n"); else Print("RES %d %d %s size>200000\\n"); fi;' % (gw(psic), gw(c[P2]), P, P2, t, P, P2, t))
print('\n'.join(out) + '\nQUIT;')
