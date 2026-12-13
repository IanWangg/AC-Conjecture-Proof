F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W2G := function(w) local r, ch; r := One(F);
  for ch in w do
    if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1;
    elif ch = 'y' then r := r*y; elif ch = 'Y' then r := r*y^-1; fi;
  od; return r; end;;
data := [
 ["L20_5", "XXYYxyyxYXXyxYYXyxxy", "Xy", "xxyXyXY"],
 ["L22_2", "XYYXXyyxxxYXyXXYYxxyxy", "X", "YXXyyx"],
 ["L22_5", "xyyxxYXXYXyyxYxxyXXXYY", "x", "XYYxxy"],
 ["L22_3", "xyXyxxxYXXYXyxxxyXXXYY", "xy", "XXYxyxy"],
 ["L22_4", "XXYXyyxxYxyXXXYYxyxyxY", "y", "XYXyyxY"]];;
for d in data do
  for m in [2,3,4] do
    W := W2G(d[2]);; c := W2G(d[3]);; v := W2G(d[4]);;
    ct := CosetTableFromGensAndRels([x,y], [v, W^m], [c] : max := 3000000, silent := true);
    if ct = fail then Print(d[1], " m=", m, " index of <c> in <x,y|v,W^m>: FAIL (limit)\n");
    else Print(d[1], " m=", m, " index of <c> in <x,y|v,W^m>: ", Length(ct[1]), "\n"); fi;
  od;
od;
QUIT;
