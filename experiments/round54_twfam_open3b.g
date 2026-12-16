Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;
r := a^-2*b*a^-2*b*a^-1*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*b*a^2*a*b*a^2*a*b*a^2*b*a^2*a*b*a^2*a*b*a^2*a^-1;
K := Fab / [a^5, b^2, r];
Print("abelian invariants ", AbelianInvariants(K), "\n");
for g in [K.1*K.2, K.1^2*K.2, K.1*K.2*K.1^-1*K.2, K.1*K.2*K.1^2*K.2, (K.1*K.2)^2] do
  ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(K), RelatorsOfFpGroup(K), [UnderlyingElement(g)] : max := 3000000, silent := true);
  if ct = fail then Print("subgroup <", g, ">: failed\n"); else Print("index of <", g, "> = ", Length(ct[1]), "\n"); fi;
od;
for H in [AlternatingGroup(5), PSL(2,11), AlternatingGroup(6), PSL(2,19), PSL(2,29), PSL(2,31), PSL(2,9), PSL(2,16), PSL(2,41), AlternatingGroup(7)] do
  Print(StructureDescription(H), ": ", Length(GQuotients(K, H)), " epimorphisms\n");
od;
L := LowIndexSubgroupsFpGroup(K, 16);
Print("low index subgroups (index <= 16): ", List(L, s -> Index(K, s)), "\n");
QUIT;
