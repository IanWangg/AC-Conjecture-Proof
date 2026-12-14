#!/usr/bin/env python3
"""Write a GAP script searching low-index subgroups (index <= n) of G_K = <x, y | W_K> for a transitive permutation
quotient in which u is conjugate neither to v nor to v^-1; prints PERM lines (experiments/round36_coord_sepcheck.py
format).  Usage: permsearch.py QUESTIONS.json 'qi:K,qi:K,...' n OUT.g  (then: gap -q -o 2g OUT.g < /dev/null)"""
import sys, json
Q = json.load(open(sys.argv[1])); jobs = [tuple(int(a) for a in s.split(':')) for s in sys.argv[2].split(',')]
n = int(sys.argv[3])
def expand(w, K):
    return ''.join({'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y', 'x': 'x', 'X': 'X'}[c] for c in w)
out = ['SetPrintFormattingStatus("*stdout*", false);;', 'Fr := FreeGroup("a", "b");; aa := Fr.1;; bb := Fr.2;;',
       'w2g := function(s) local g, c; g := One(Fr); for c in s do if c = \'x\' then g := g*aa; elif c = \'X\' then g := g*aa^-1; '
       'elif c = \'y\' then g := g*bb; elif c = \'Y\' then g := g*bb^-1; fi; od; return g; end;;',
       'imgs := function(p, m) return JoinStringsWithSeparator(List([1..m], i -> String(i^p - 1)), ","); end;;',
       'search := function(name, W, u, v, n) local G, L, H, hom, P, gu, gv, m, found;',
       '  G := Fr / [w2g(W)]; found := false;',
       '  L := LowIndexSubgroupsFpGroup(G, n);',
       '  for H in L do',
       '    if Index(G, H) = 1 then continue; fi;',
       '    hom := FactorCosetAction(G, H); P := Image(hom); m := Index(G, H);',
       '    gu := Image(hom, MappedWord(w2g(u), [Fr.1, Fr.2], GeneratorsOfGroup(G)));',
       '    gv := Image(hom, MappedWord(w2g(v), [Fr.1, Fr.2], GeneratorsOfGroup(G)));',
       '    if not IsConjugate(P, gu, gv) and not IsConjugate(P, gu, gv^-1) then',
       '      Print("PERM ", name, " ", W, " ", u, " ", v, " ", m, " ", imgs(Image(hom, G.1), m), " ", imgs(Image(hom, G.2), m), "\\n");',
       '      found := true; break;',
       '    fi;',
       '  od;',
       '  if not found then Print("# ", name, " none up to index ", n, "\\n"); fi;',
       'end;;']
for qi, K in jobs:
    q = Q[qi]
    out.append('search("R42NS%d_K%d", "%s", "%s", "%s", %d);' % (qi, K, expand(q['W'], K), expand(q['u'], K), expand(q['v'], K), n))
out.append('QUIT;')
open(sys.argv[4], 'w').write('\n'.join(out) + '\n')
