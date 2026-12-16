# Round 53 twfam: necessary condition of the third-partner criterion for t2 = XXXXYXXXXYxyxxxxyxY in finite quotients of
# Gbar_5/H (H = <<rho5phi(t2)>>): coset actions on subgroups U of index <= 10 and on the kernels of U -> U^ab -> Z/m
# (m <= MMAX) for U with infinite abelianization.  For each frame the required conjugacy is D^eps3 ~ C^e2 (r1 = 1 here).
F := FreeGroup("x", "y");; x := F.1;; y := F.2;;
W := function(s) local w, c; w := One(F); for c in s do
  if c = 'x' then w := w*x; elif c = 'X' then w := w*x^-1; elif c = 'y' then w := w*y; else w := w*y^-1; fi; od; return w; end;;
Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;
phi5 := GroupHomomorphismByImages(F, Fab, [x, y], [b*a^2, a]);;
rho5 := GroupHomomorphismByImages(F, Fab, [x, y], [a, b]);;
c5 := W("YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx");;
C := Image(rho5, c5);;
MMAX := 12;;
frames := [ ["(xxxy, YXXYXXXYXXXYXXX)", W("XXyxyxyxYXYXYxyxxx"), [[-1, 1], [1, -1]]],
  ["(YXXX, xxxyxxxyxxxyxxy)", W("xxYXYXYXyxyxyXYXXX"), [[-1, -1], [1, 1]]],
  ["(xxy, YXXYXXYXXYXXX)", W("xxxyxxxyxxyxxxyxxyxxxyXYXXYXXXYXXYXXXYXXYXXXX"), [[-1, -1], [1, 1]]],
  ["(YXX, xxxyxxyxxyxxy)", W("XXXYXXXYXXYXXXYXXYXXXYxyxxyxxxyxxyxxxyxxyxxxx"), [[-1, 1], [1, -1]]] ];;
r1 := Image(phi5, W("XXXXYXXXXYxyxxxxyxY"));;
K1 := Fab / [a^5, b^2, r1];;
Ds := List(frames, f -> Image(phi5, f[2]));;
test := function(act, deg, label)
  local P, A, Bb, imgs, i, sep, h, row;
  P := Image(act);;
  h := GroupHomomorphismByImagesNC(Fab, P, [a, b], [Image(act, K1.1), Image(act, K1.2)]);;
  for i in [1..Length(frames)] do
    sep := ForAll(frames[i][3], row -> not IsConjugate(P, Image(h, Ds[i]^row[1]), Image(h, C^row[2])));;
    if sep then Print("   SEPARATES frame ", frames[i][1], " in ", label, " (degree ", deg, ", |image| = ", Size(P), ")\n"); fi;
  od;
end;;
L := LowIndexSubgroupsFpGroup(K1, 10);;
Print("subgroups of index <= 10: ", Length(L), "\n");
nq := 0;;
for U in L do
  if Index(K1, U) > 1 then
    test(FactorCosetAction(K1, U), Index(K1, U), Concatenation("coset action, index ", String(Index(K1, U)))); nq := nq + 1;
  fi;
  if 0 in AbelianInvariants(U) then
    hU := MaximalAbelianQuotient(U);; AU := Image(hU);;
    for m in [2..MMAX] do
      # kernel of U -> AU -> AU / AU^m, a subgroup of finite index in K1
      Am := Subgroup(AU, List(GeneratorsOfGroup(AU), g -> g^m));;
      if IsNormal(AU, Am) and Index(AU, Am) < 2000 then
        Um := PreImage(hU, Am);;
        if Index(K1, Um) <= 3000 then
          test(FactorCosetAction(K1, Um), Index(K1, Um), Concatenation("cover m = ", String(m), " of index-", String(Index(K1, U)), " subgroup"));
          nq := nq + 1;
        fi;
      fi;
    od;
  fi;
od;
Print("quotients tested: ", nq, "\n");
QUIT;
