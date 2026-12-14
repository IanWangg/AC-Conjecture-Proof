F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
lis := Filtered(LowIndexSubgroupsFpGroup(L, 12), H -> Index(L,H) = 12);;
for H in lis do
  act := FactorCosetAction(L, H);;
  pa := Image(act, L.1);; pb := Image(act, L.2);;
  if Order(pb) <> 5 then continue; fi;
  Print("a -> ", ListPerm(pa, 12), "\nb -> ", ListPerm(pb, 12), "\n");
  Print("group order ", Size(Group(pa,pb)), " ", StructureDescription(Group(pa,pb)), "\n");
  iso := IsomorphismFpGroup(H);; P := Image(iso);;
  simp := IsomorphismSimplifiedFpGroup(P);; Q := Image(simp);;
  Print(RelatorsOfFpGroup(Q), "\n");
  for g in GeneratorsOfGroup(Q) do
    w := PreImagesRepresentative(simp, g);; w := PreImagesRepresentative(iso, w);;
    Print("gen ", g, " = ", UnderlyingElement(w), "\n");
  od;
od;
QUIT;
