#!/usr/bin/env python3
"""Round 34, track e562: write a GAP script that looks for a non-trivial finite quotient (LowIndexSubgroupsFpGroup up to
degree N) of each class "r1,r2" (one per line), else enumerates the cosets of <x> (3,000,000 cosets).  A completed
enumeration with index > 1 is a non-trivial transitive action, so it also proves the group non-trivial.
Usage: python3 round34_e562_quotgen.py CLASSES N > lowq.g; gap -q -o 2g lowq.g < /dev/null
"""
import re, sys
# For undecided census classes: look for a non-trivial finite quotient of G = <x,y|r1,r2> (low index <= N),
# else try coset enumeration of G over <x>, <y> with a larger limit.  Output one line per class.
N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
out = ['F := FreeGroup("x","y");; x := F.1;; y := F.2;;']
def gapword(w):
    m = {'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}
    return '*'.join(m[c] for c in w)
for line in open(sys.argv[1]):
    c = line.strip()
    if not c: continue
    r1, r2 = c.split(',')
    out.append('G := F / [%s, %s];;' % (gapword(r1), gapword(r2)))
    out.append('L := LowIndexSubgroupsFpGroup(G, %d);; nt := Filtered(L, H -> Index(G,H) > 1);;' % N)
    out.append('if Length(nt) > 0 then H := nt[1];; hom := FactorCosetAction(G, H);; '
               'Print("%s : NONTRIVIAL (transitive rep of degree ", Index(G,H), ", image order ", Size(Image(hom)), ", x -> ", Image(hom,G.1), ", y -> ", Image(hom,G.2), ")\\n"); '
               'else ia := CosetTableFromGensAndRels([x,y], [%s, %s], [x] : max := 3000000, silent := true);; '
               'if ia <> fail and Length(ia[1]) = 1 then Print("%s : trivial (index 1 over <x>)\\n"); '
               'else Print("%s : undecided (no quotient of degree <= %d; index over <x>: ", ia = fail, ")\\n"); fi; fi;'
               % (c, gapword(r1), gapword(r2), c, c, N))
out.append('QUIT;')
print('\n'.join(out))
