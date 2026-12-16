"""Round 53 `stable` (research/round-53-stable.md, section 3): a GAP script printing, for every class of a class list
("tw V code" lines), the simplified presentation of Gamma(P) (Round 48's structure(): generators and relators of
pi_1 of the complement; GAP IsomorphismSimplifiedFpGroup).

  python3 -B round53_stable_pres.py LT OUT.g && gap -q -o 2g OUT.g < /dev/null
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round48_stable_bdry import structure  # noqa: E402

lt, outg = sys.argv[1], sys.argv[2]
rows = [l.split() for l in open(lt) if l.strip()]
out = open(outg, 'w')
out.write('SetInfoLevel(InfoWarning, 0);\n')
for i, r in enumerate(rows):
    st = structure(' '.join(r[2:]))
    out.write('F := FreeGroup(%d, "g"); gens := GeneratorsOfGroup(F);\n' % st['ngen'])
    out.write('rels := List(%s, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));\n' % st['rels'])
    out.write('G := F / rels; iso := IsomorphismSimplifiedFpGroup(G); S := Range(iso);\n')
    out.write('Print("ROW %d V=%s ngen ", Length(GeneratorsOfGroup(S)), " rels ", RelatorsOfFpGroup(S), "\\n");\n'
              % (i + 1, r[1]))
out.write('QUIT;\n')
out.close()
