F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
quots := [];
for S in [AlternatingGroup(6), PSL(2,11), PSL(2,19), PSL(2,29), PSL(2,41)] do
  Append(quots, GQuotients(L, S));
od;
lis := LowIndexSubgroupsFpGroup(L, 12);;
for H in lis do Add(quots, FactorCosetAction(L, H)); od;
for hom in quots do
  A := Image(hom, L.1);; B := Image(hom, L.2);; G := Image(hom);;
  UU := Image(hom, ElementOfFpGroup(FamilyObj(L.1), u));;
  ks := Filtered([1..9], k -> IsConjugate(G, UU, B^k));
  Print(Size(G), ": ord b = ", Order(B), ", ord u = ", Order(UU), ", u ~ b^k for k in ", ks,
        "; [a,b^5]=1: ", IsOne(Comm(A, B^5)), "; ord(ab) ", Order(A*B), "\n");
od;
QUIT;
