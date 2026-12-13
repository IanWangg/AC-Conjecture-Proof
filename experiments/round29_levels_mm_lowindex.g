F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W2G := function(w) local r, ch; r := One(F);
  for ch in w do
    if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1;
    elif ch = 'y' then r := r*y; elif ch = 'Y' then r := r*y^-1; fi;
  od; return r; end;;
data := [
 ["L20_5", "XXYYxyyxYXXyxYYXyxxy", "Xy"],
 ["L22_2", "XYYXXyyxxxYXyXXYYxxyxy", "X"],
 ["L22_5", "xyyxxYXXYXyyxYxxyXXXYY", "x"],
 ["L22_3", "xyXyxxxYXXYXyxxxyXXXYY", "xy"],
 ["L22_4", "XXYXyyxxYxyXXXYYxyxyxY", "y"]];;
for d in data do
  W := W2G(d[2]);; c := W2G(d[3]);;
  for m in [2,3] do
    G := F / [W*c, c^m];; gens := GeneratorsOfGroup(G);;
    L := LowIndexSubgroupsFpGroup(G, 12);;
    res := [];
    for U in L do
      hom := FactorCosetAction(G, U);; P := Image(hom);;
      oc := Order(Image(hom, MappedWord(c, [x,y], gens)));
      if oc > 1 then Add(res, [Index(G,U), Size(P), oc]); fi;
    od;
    Print(d[1], " m=", m, " <x,y|Wc,c^m>: ", Length(L), " subgroups of index <= 12; quotients with c <> 1: ", Set(res), "\n");
  od;
od;
QUIT;
