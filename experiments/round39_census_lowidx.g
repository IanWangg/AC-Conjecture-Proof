F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
lis := LowIndexSubgroupsFpGroup(L, 12);;
Print(Length(lis), " subgroups\n");
for H in lis do
  n := Index(L, H);
  act := FactorCosetAction(L, H);;
  pa := Image(act, L.1);; pb := Image(act, L.2);;
  fix := Filtered([1..n], i -> i^pb = i);;
  Print("index ", n, ": ord(b) = ", Order(pb), ", b-fixed points ", fix, "\n");
  # stabilizers of b-fixed points (one per b-orbit-type up to ... just all)
  for p in fix do
    # stabiliser of p in the action
    st := PreImage(act, Stabilizer(Image(act), p));;
    iso := IsomorphismFpGroup(st);; P := Image(iso);;
    simp := IsomorphismSimplifiedFpGroup(P);; Q := Image(simp);;
    rels := RelatorsOfFpGroup(Q);;
    bb := Image(simp, Image(iso, L.2));;
    Print("   point ", p, ": ", Length(GeneratorsOfGroup(Q)), " gens, ", Length(rels), " rels, lengths ",
          List(rels, Length), "; b -> ", bb, "\n");
    if Length(rels) <= 8 then for r in rels do Print("      ", r, "\n"); od; fi;
  od;
od;
QUIT;
