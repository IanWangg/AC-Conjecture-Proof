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
 ["L22_3", "xyXyxxxYXXYXyxxxyXXXYY", "xy"]];;
targets := [SymmetricGroup(5), AlternatingGroup(5), SymmetricGroup(6), AlternatingGroup(6), PGL(2,7), PSL(2,7), PSL(2,8),
  PGL(2,9), PSL(2,11), PGL(2,11), PSL(2,13), PGL(2,13), SymmetricGroup(7), AlternatingGroup(7), PSL(2,16), PSL(2,17), PSL(2,19),
  PSL(3,3), PSL(2,25), PSL(2,27), PSU(3,3), AlternatingGroup(8), SymmetricGroup(8)];;
for d in data do
  W := W2G(d[2]);; c := W2G(d[3]);;
  G := F / [W*c, c^3];; found := [];
  for P in targets do
    h := GQuotients(G, P);
    if Length(h) > 0 then Add(found, [StructureDescription(P), Length(h)]); fi;
  od;
  Print(d[1], " m=3: epimorphisms of <x,y|Wc,c^3> onto targets: ", found, "\n");
od;
QUIT;
