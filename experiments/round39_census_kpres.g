F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
S := PSL(2, 11);; hom := GQuotients(L, S)[1];;
for H in [Subgroup(S,[Image(hom,L.2)]), TrivialSubgroup(S)] do
  U := PreImage(hom, H);;
  Print("index ", Index(L, U), "\n");
  iso := IsomorphismFpGroup(U);; P := Image(iso);;
  simp := IsomorphismSimplifiedFpGroup(P);; Q := Image(simp);;
  rels := RelatorsOfFpGroup(Q);;
  Print(Length(GeneratorsOfGroup(Q)), " generators, ", Length(rels), " relators, lengths ", List(rels, Length), "\n");
  bb := Image(simp, Image(iso, L.2^5));;
  Print("b^5 -> ", bb, "\n");
  if Length(rels) < 20 then for r in rels do Print("  ", r, "\n"); od; fi;
od;
QUIT;
