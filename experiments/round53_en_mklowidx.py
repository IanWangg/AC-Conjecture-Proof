#!/usr/bin/env python3
# Round 53 en §1.5: GAP script generator for low-index (transitive permutation action) separation of pairs 'W s t'.
# usage: python3 round53_en_mklowidx.py PAIRS LO HI OUT.g ; gap -q -o 2g OUT.g < /dev/null
# GAP low-index separation script for pairs 'W s t' (one per line); index range [LO..HI]
import sys
pairs=[l.split()[:3] for l in open(sys.argv[1]) if l.strip()]
lo,hi=int(sys.argv[2]),int(sys.argv[3])
g=['F := FreeGroup("a","b");; a:=F.1;; b:=F.2;;',
'wrd := function(s) local r, c; r := One(F); for c in s do if c=\'x\' then r:=r*a; elif c=\'X\' then r:=r*a^-1; elif c=\'y\' then r:=r*b; elif c=\'Y\' then r:=r*b^-1; fi; od; return r; end;;',
'pairs := ['+',\n'.join('["%s","%s","%s"]'%tuple(p) for p in pairs)+'];;',
f'''for pr in pairs do
  G := F/[wrd(pr[1])];;
  s := MappedWord(wrd(pr[2]), GeneratorsOfGroup(F), GeneratorsOfGroup(G));;
  t := MappedWord(wrd(pr[3]), GeneratorsOfGroup(F), GeneratorsOfGroup(G));;
  found := false;; nsub := 0;;
  L := LowIndexSubgroupsFpGroup(G, {hi});;
  for U in L do
    idx := Index(G, U);;
    if idx < {lo} then continue; fi;
    nsub := nsub + 1;;
    hom := FactorCosetAction(G, U);;
    if CycleStructurePerm(Image(hom, s)) <> CycleStructurePerm(Image(hom, t)) then
      Print("SEP ", pr[1], " ", pr[2], " ", pr[3], " deg ", idx, " ", ListPerm(Image(hom, G.1), idx), " ", ListPerm(Image(hom, G.2), idx), "\\n");
      found := true; break;
    fi;
  od;
  if not found then Print("OPEN ", pr[1], " ", pr[2], " ", pr[3], " transitive actions of degree {lo}..{hi}: ", nsub, "\\n"); fi;
od;
QUIT;''']
open(sys.argv[4],'w').write('\n'.join(g)+'\n')
