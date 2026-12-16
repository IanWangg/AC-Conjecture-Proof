Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;
rels := [
 ["XXXXYXXYXXYXXYXXYXXYXXY", a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1],
 ["XXXYXXXYXXYXXYXXYXXYXXY", a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1],
 ["XXYXYXXYxyxyxxyxyxY", a^-2*b*a^-2*b*a^-1*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*b*a^2*a*b*a^2*a*b*a^2*b*a^2*a*b*a^2*a*b*a^2*a^-1]];
for r in rels do
  K := Fab / [a^5, b^2, r[2]];
  for gens in [[K.1], [K.2], [K.1, K.2^-1*K.1*K.2]] do
    ind := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(K), RelatorsOfFpGroup(K), List(gens, UnderlyingElement) : max := 2000000, silent := true);
    if ind = fail then Print(r[1], " subgroup ", gens, ": enumeration failed\n");
    else Print(r[1], " index of ", gens, " = ", Length(ind[1]), "\n"); fi;
  od;
od;
QUIT;
