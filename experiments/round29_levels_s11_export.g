F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W2G := function(w) local r, ch; r := One(F);
  for ch in w do
    if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1;
    elif ch = 'y' then r := r*y; elif ch = 'Y' then r := r*y^-1; fi;
  od; return r; end;;
data := [
 ["L20_5", "XXYYxyyxYXXyxYYXyxxy", "Xy", "xxyXyXY", "y"],
 ["L22_3", "xyXyxxxYXXYXyxxxyXXXYY", "xy", "XXYxyxy", "y"]];;
for d in data do
  W := W2G(d[2]);; c := W2G(d[3]);; v := W2G(d[4]);; q := W2G(d[5]);;
  G := F / [v];; gens := GeneratorsOfGroup(G);;
  L := LowIndexSubgroupsFpGroup(G, 11);;
  for U in L do
    if Index(G,U) <> 11 then continue; fi;
    hom := FactorCosetAction(G, U);; P := Image(hom);;
    a := Image(hom, MappedWord(W^-2*c, [x,y], gens));; b := Image(hom, MappedWord(c, [x,y], gens));;
    t := Image(hom, MappedWord(q, [x,y], gens));;
    if ForAll([0..Order(t)-1], n -> not IsConjugate(P, a, b*t^n)) then
      Print(d[1], " ", ListPerm(Image(hom, gens[1]), 11), " ", ListPerm(Image(hom, gens[2]), 11), "\n");
      break;
    fi;
  od;
od;
QUIT;
