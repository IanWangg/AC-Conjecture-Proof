F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W2G := function(w) local r, ch; r := One(F);
  for ch in w do
    if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1;
    elif ch = 'y' then r := r*y; elif ch = 'Y' then r := r*y^-1; fi;
  od; return r; end;;
# [name, W, c, v, p] with p complementary to c (det[ev c; ev p] = +-1)
data := [
 ["L20_5", "XXYYxyyxYXXyxYYXyxxy", "Xy", "xxyXyXY", "y"],
 ["L22_2", "XYYXXyyxxxYXyXXYYxxyxy", "X", "YXXyyx", "y"],
 ["L22_5", "xyyxxYXXYXyyxYxxyXXXYY", "x", "XYYxxy", "y"],
 ["L22_3", "xyXyxxxYXXYXyxxxyXXXYY", "xy", "XXYxyxy", "y"],
 ["L22_4", "XXYXyyxxYxyXXXYYxyxyxY", "y", "XYXyyxY", "x"]];;
for d in data do
  for m in [2,3,4,5] do
    W := W2G(d[2]);; c := W2G(d[3]);; p := W2G(d[5]);;
    ct := CosetTableFromGensAndRels([x,y], [W*c, c^m], [p] : max := 2000000, silent := true);
    if ct = fail then Print(d[1], " m=", m, " index of <p> in <x,y|Wc,c^m>: FAIL\n");
    else Print(d[1], " m=", m, " index of <p> in <x,y|Wc,c^m>: ", Length(ct[1]), "\n"); fi;
  od;
od;
QUIT;
