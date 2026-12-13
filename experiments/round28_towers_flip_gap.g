F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W := function(s) local m, w, c; m := rec(x := x, X := x^-1, y := y, Y := y^-1); w := One(F);
  for c in s do w := w * m.(String([c])); od; return w; end;;
L := [ ["L20_5 m3", "XYXYxyxYXYXyyxy", "xxyXyXY"], ["L20_5 m4", "XYXYxyxYXYXyyxyXYXYxyyxy", "xxyXyXY"],
       ["L22_2 m3", "XXYxyXXyxYYxy", "YXXyyx"], ["L22_2 m4", "XXYxyXXyxYYxyXXyxYYxy", "YXXyyx"],
       ["L20_5 m2", "XYxYXyy", "xxyXyXY"], ["L22_2 m2", "XXYxy", "YXXyyx"],
       ["L22_5 m3", "XYxYYXyyXYxyy", "XYYxxy"], ["L22_5 m4", "XXYxYYXyyXYxyyXYxxYxy", "XYYxxy"], ["L22_5 m2", "XYXyy", "XYYxxy"] ];;
for e in L do
  G := F / [W(e[2]), W(e[3])];;
  ab := AbelianInvariants(G);;
  ct := CosetTableFromGensAndRels([x,y], [W(e[2]), W(e[3])], [] : max := 2000000, silent := true);;
  if ct = fail then Print(e[1], " ab=", ab, " trivial-subgroup enumeration failed (2e6)\n");
  else Print(e[1], " ab=", ab, " order ", Length(ct[1]), "\n"); fi;
  q := LowIndexSubgroupsFpGroup(G, 6);;
  Print("   subgroups of index <= 6: ", List(q, H -> Index(G, H)), "\n");
od;
QUIT;
