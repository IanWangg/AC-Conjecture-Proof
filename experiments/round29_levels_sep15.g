F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W2G := function(w) local r, ch; r := One(F);
  for ch in w do
    if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1;
    elif ch = 'y' then r := r*y; elif ch = 'Y' then r := r*y^-1; fi;
  od; return r; end;;
data := [
 ["L20_5", "XXYYxyyxYXXyxYYXyxxy", "Xy", "xxyXyXY", "y"],
 ["L22_2", "XYYXXyyxxxYXyXXYYxxyxy", "X", "YXXyyx", "Xy"],
 ["L22_3", "xyXyxxxYXXYXyxxxyXXXYY", "xy", "XXYxyxy", "y"],
 ["L22_4", "XXYXyyxxYxyXXXYYxyxyxY", "y", "XYXyyxY", "X"]];;
MAXIDX := 15;;
for d in data do
  W := W2G(d[2]);; c := W2G(d[3]);; v := W2G(d[4]);; q := W2G(d[5]);;
  for m in [3] do
    G := F / [v, W^m];; gens := GeneratorsOfGroup(G);;
    L := LowIndexSubgroupsFpGroup(G, MAXIDX);;
    info := [];
    for U in L do
      if Index(G, U) = 1 then continue; fi;
      hom := FactorCosetAction(G, U);; P := Image(hom);;
      a := Image(hom, MappedWord(W*c, [x,y], gens));; b := Image(hom, MappedWord(c, [x,y], gens));;
      t := Image(hom, MappedWord(q, [x,y], gens));; w := Image(hom, MappedWord(W, [x,y], gens));;
      sep := ForAll([0..Order(t)-1], n -> not IsConjugate(P, a, b*t^n));
      Add(info, [Index(G,U), Size(P), Order(w), sep]);
    od;
    Print(d[1], " m=", m, " index<=", MAXIDX, ": [index, |P|, ord(W), separates] = ", Set(info), "\n");
  od;
od;
QUIT;
