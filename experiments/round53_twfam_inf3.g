# Round 53 twfam (certificate export): necessary condition of the third-partner criterion for t2 = XXXXYXXXXYxyxxxxyxY in finite quotients of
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
# export the first separating quotient (cyclic cover m = 2 of an index-10 subgroup) as permutations of a and b
L := LowIndexSubgroupsFpGroup(K1, 10);;
done := false;;
for U in L do
  if not done and Index(K1, U) = 10 and 0 in AbelianInvariants(U) then
    hU := MaximalAbelianQuotient(U);; AU := Image(hU);;
    Am := Subgroup(AU, List(GeneratorsOfGroup(AU), g -> g^2));;
    Um := PreImage(hU, Am);;
    act := FactorCosetAction(K1, Um);; P := Image(act);;
    A := Image(act, K1.1);; B := Image(act, K1.2);;
    h := GroupHomomorphismByImagesNC(Fab, P, [a, b], [A, B]);;
    sep := List([1..Length(frames)], i -> ForAll(frames[i][3], row -> not IsConjugate(P, Image(h, Ds[i]^row[1]), Image(h, C^row[2]))));;
    if ForAll(sep, s -> s) then
      done := true;;
      n := NrMovedPoints(P);;
      PrintTo("/tmp/claude-0/s/481689775154/scratchpad/twfam53/infcert.txt",
        "# Round 53 twfam: permutation quotient of Gbar_5/<<rho5phi(XXXXYXXXXYxyxxxxyxY)>> (cyclic cover m = 2 of an index-10 subgroup)\n",
        "# degree ", n, ", |image| = ", Size(P), "; GAP IsConjugate: D^eps3 not conjugate to C^e2 for all four frames\n",
        "DEGREE ", n, "\nA ", ListPerm(A, n), "\nB ", ListPerm(B, n), "\n");
      Print("exported degree ", n, " |P| = ", Size(P), " sep = ", sep, "\n");
    fi;
  fi;
od;
QUIT;
