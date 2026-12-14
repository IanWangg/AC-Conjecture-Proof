# Round 37, track census: GAP check of the certificate certificates/round37_census_C2_3D4_2.txt
# (C2 = <x,y | x^5 y x^-2 y, x y^7 x y^-6> maps onto 3D4(2)), plus two small screens kept for the record.
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g experiments/round37_census_c2ident.g < /dev/null'
Read("experiments/round37_census_invscreen.g");
lines := Filtered(SplitString(StringFile("certificates/round37_census_C2_3D4_2.txt"), "\n"), l -> Length(l) > 0 and l[1] <> '#');;
imgs := List(lines, l -> List(SplitString(l, " "){[2..820]}, Int));;
gx := PermList(imgs[1]);; gy := PermList(imgs[2]);;
Print("orders ", Order(gx), " ", Order(gy), "\n");
Print("x^5 y x^-2 y = 1: ", IsOne(gx^5*gy*gx^-2*gy), ";  x y^7 x y^-6 = 1: ", IsOne(gx*gy^7*gx*gy^-6), "\n");
K := Group(gx, gy);;
Print("|<X,Y>| = ", Size(K), ", simple: ", IsSimple(K), ", type: ", IsomorphismTypeInfoFiniteSimpleGroup(K), "\n");
# the epimorphism from the finitely presented group C2 (GAP's own check of the relators on the f.p. group)
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
C2fp := F / [a^5*b*a^-2*b, a*b^7*a*b^-6];;
hom := GroupHomomorphismByImages(C2fp, K, GeneratorsOfGroup(C2fp), [gx, gy]);;
Print("homomorphism C2 -> <X,Y> defined: ", hom <> fail, ", surjective: ", hom <> fail and Size(Image(hom)) = Size(K), "\n");
Screen(MathieuGroup(22), "C1", "M22", 3, 11, 4, fail);
Screen(PSL(2,13), "C2", "PSL(2,13)", 2, 13, 6, fail);
QUIT;
