# H_n = <x,y | C', [x,y]^n>,  C' = (x^-1 y^-1 x y)^3 x^-1 y^2.  Claim: H_n = Z/n0 x| Z,
# n0 = n with all factors 2,3 removed, y^-1 c y = c^u, u = 4/3 mod n0, c = x^-1 y^-1 x y.
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
c := x^-1*y^-1*x*y;;
Cp := c^3*x^-1*y^2;;
ok := true;;
for n in [1..40] do
  n0 := n;; while n0 mod 2 = 0 do n0 := n0/2; od; while n0 mod 3 = 0 do n0 := n0/3; od;
  if n0 = 1 then k := 1; else u := (4*Inverse(3 mod n0)) mod n0;; k := OrderMod(u, n0); fi;
  H := F/[Cp, (x*y*x^-1*y^-1)^n];;
  ab := AbelianInvariants(H);;
  G1 := F/[Cp, (x*y*x^-1*y^-1)^n, y^k];;
  G2 := F/[Cp, (x*y*x^-1*y^-1)^n, y^(2*k)];;
  s1 := Size(G1);; s2 := Size(G2);;
  P := Image(IsomorphismPermGroup(G1));;
  hom := IsomorphismPermGroup(G1);;
  cc := Image(hom, MappedWord(c, [x,y], GeneratorsOfGroup(G1)));;
  D := DerivedSubgroup(Image(hom));;
  good := ab = [0] and s1 = n0*k and s2 = 2*n0*k and Order(cc) = n0 and Size(D) = n0 and IsCyclic(D)
          and IsAbelian(D);;
  if not good then ok := false; fi;
  Print("n=", n, " n0=", n0, " k=", k, " ab=", ab, " |H/y^k|=", s1, " |H/y^2k|=", s2,
        " ord(c)=", Order(cc), " |D|=", Size(D), " ok=", good, "\n");
od;
Print("ALL OK: ", ok, "\n");
QUIT;
