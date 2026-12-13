# Remark 1.6 check: in H_n/<<y^k>> (which contains <c> = Z/n0 faithfully, see round26_qn_hn_check.g),
# the element c^-4 A c^4 y is trivial, A = XXyxYxY, c = XYxy.
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
c := x^-1*y^-1*x*y;; Cp := c^3*x^-1*y^2;; A := x^-2*y*x*y^-1*x*y^-1;;
ok := true;;
for n in [1..40] do
  n0 := n;; while n0 mod 2 = 0 do n0 := n0/2; od; while n0 mod 3 = 0 do n0 := n0/3; od;
  if n0 = 1 then k := 1; else k := OrderMod((4*Inverse(3 mod n0)) mod n0, n0); fi;
  G := F/[Cp, (x*y*x^-1*y^-1)^n, y^k];; hom := IsomorphismPermGroup(G);;
  img := w -> Image(hom, MappedWord(w, [x,y], GeneratorsOfGroup(G)));;
  t := img(c^-4*A*c^4*y);;
  if not IsOne(t) then ok := false; Print("n=", n, " FAIL\n"); fi;
od;
Print("conjugator c^4 works for n=1..40: ", ok, "\n");
QUIT;
