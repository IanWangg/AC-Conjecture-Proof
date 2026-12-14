# Round 35, track family: GQuotients of H = <x,y | x^p, y^q, (x^-b y)^2, (y^-d x)^2> for the census classes C1 = (4,3,7,4), C2 = (5,2,7,6) and the order-0 class (4,3,11,6).
# For a simple target S, every epimorphism G -> S kills the central z1 = x^p, z2 = y^q, so it factors through H.  (S11-S13: G is perfect, so 0 trivially.)
# Usage: gap -q -o 2g experiments/round35_family_hquot.g < /dev/null   (output: results/round35_family_census.txt)
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
classes := [ [4,3,7,4], [5,2,7,6], [4,3,11,6] ];;
for c in classes do
  a:=c[1];; b:=c[2];; cc:=c[3];; d:=c[4];; p:=a+b;; q:=cc+d;;
  H := F / [x^p, y^q, (x^-b*y)^2, (y^-d*x)^2];;
  G := F / [x^a*y*x^-b*y, x*y^cc*x*y^-d];;
  Print("class ", c, " p=",p," q=",q, "\n");
  for S in [ ["A11",AlternatingGroup(11)], ["A12",AlternatingGroup(12)], ["M22",MathieuGroup(22)], ["M23",MathieuGroup(23)], ["M24",MathieuGroup(24)],
             ["A13",AlternatingGroup(13)], ["S11",SymmetricGroup(11)], ["S12",SymmetricGroup(12)], ["S13",SymmetricGroup(13)] ] do
    t := Runtime();;
    qs := GQuotients(H, S[2]);;
    Print("  GQuotients(H, ", S[1], ") = ", Length(qs), "  (", Runtime()-t, " ms)\n");
  od;
od;
QUIT;
