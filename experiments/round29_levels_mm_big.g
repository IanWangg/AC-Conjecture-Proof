F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W2G := function(w) local r, ch; r := One(F);
  for ch in w do
    if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1;
    elif ch = 'y' then r := r*y; elif ch = 'Y' then r := r*y^-1; fi;
  od; return r; end;;
# M_3 = <x,y | Wc, c^3> for L22_2 (c = X, p = y) and L22_5 (c = x, p = y); index of <y> = 1 iff M_3 cyclic
for d in [["L22_2", "XYYXXyyxxxYXyXXYYxxyxy", "X"], ["L22_5", "xyyxxYXXYXyyxYxxyXXXYY", "x"]] do
  W := W2G(d[2]);; c := W2G(d[3]);;
  ct := CosetTableFromGensAndRels([x,y], [W*c, c^3], [y] : max := 16000000, silent := true);
  if ct = fail then Print(d[1], " m=3: index of <y> in <x,y|Wc,c^3>: FAIL at 1.6e7 cosets\n");
  else Print(d[1], " m=3: index of <y> in <x,y|Wc,c^3>: ", Length(ct[1]), "\n"); fi;
od;
QUIT;
