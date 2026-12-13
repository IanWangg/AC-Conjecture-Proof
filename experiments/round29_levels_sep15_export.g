F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W2G := function(w) local r, ch; r := One(F);
  for ch in w do
    if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1;
    elif ch = 'y' then r := r*y; elif ch = 'Y' then r := r*y^-1; fi;
  od; return r; end;;
data := [
 ["L20_5", "XXYYxyyxYXXyxYYXyxxy", "Xy", "xxyXyXY", "y"],
 ["L22_2", "XYYXXyyxxxYXyXXYYxxyxy", "X", "YXXyyx", "Xy"],
 ["L22_5", "xyyxxYXXYXyyxYxxyXXXYY", "x", "XYYxxy", "xY"],
 ["L22_3", "xyXyxxxYXXYXyxxxyXXXYY", "xy", "XXYxyxy", "y"],
 ["L22_4", "XXYXyyxxYxyXXXYYxyxyxY", "y", "XYXyyxY", "X"]];;
for d in data do
  W := W2G(d[2]);; c := W2G(d[3]);; v := W2G(d[4]);; q := W2G(d[5]);;
  G := F / [v, W^3];; gens := GeneratorsOfGroup(G);;
  L := LowIndexSubgroupsFpGroup(G, 15);; done := false;
  for U in L do
    if Index(G,U) <> 15 or done then continue; fi;
    hom := FactorCosetAction(G, U);; P := Image(hom);;
    a := Image(hom, MappedWord(W*c, [x,y], gens));; b := Image(hom, MappedWord(c, [x,y], gens));;
    t := Image(hom, MappedWord(q, [x,y], gens));;
    if Order(Image(hom, MappedWord(W, [x,y], gens))) = 3 and ForAll([0..Order(t)-1], n -> not IsConjugate(P, a, b*t^n)) then
      Print(d[1], " ", Size(P), " ", StructureDescription(P), " ", ListPerm(Image(hom, gens[1]), 15), " ", ListPerm(Image(hom, gens[2]), 15), "\n");
      done := true;
    fi;
  od;
  if not done then Print(d[1], " none\n"); fi;
od;
QUIT;
