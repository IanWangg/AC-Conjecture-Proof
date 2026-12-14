F := FreeGroup("a", "b");; x := F.1;; y := F.2;;
W0 := x^3*y*x^-1*y^-1*x*y*x*y^-1*x^-2*y*x^-1*y^-1*x^-1*y*x^-1*y^-1;;
G := F / [W0];; gx := G.1;; gy := G.2;;
x0 := gx;; x1 := gy*gx*gy^-1;;
a1 := x0*x1*x0*x1^-1*x0^-1*x1;;
L := LowIndexSubgroupsFpGroup(G, 9);;
Print("subgroups of index <= 9: ", Length(L), "\n");
cnt := 0;; diff := 0;;
for H in L do
  hom := FactorCosetAction(G, H);;
  cnt := cnt + 1;
  if Image(hom, a1) <> Image(hom, x1^3) then
    diff := diff + 1;
    if diff <= 3 then Print("index ", Index(G, H), ": a1 <> x1^3, ord x ", Order(Image(hom, gx)), ", images ", Image(hom, gx), " ", Image(hom, gy), "\n"); fi;
  fi;
od;
Print("actions ", cnt, ", with a1 <> x1^3: ", diff, "\n");
Print("orders of x in the actions: ", Collected(List(L, H -> Order(Image(FactorCosetAction(G, H), gx)))), "\n");
QUIT;
