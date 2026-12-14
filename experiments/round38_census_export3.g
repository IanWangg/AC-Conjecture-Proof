# Round 38, track census: exports for experiments/round38_census_mscan.c, third batch.
#  - PSL(4,23) (projective mode, uniform GL-conjugates; 7 | 23^3-1, 11 | 23-1), with the representatives of
#    SLProjReps (round38_census_export2.g); GL-class sizes by the formula for semisimple elements
#    |C_GL(m)| = prod over irreducible factors f^k of the char. polynomial of |GL(k, q^deg f)|.
#  - PSp(4,43) (projective mode, walk mode; 7 | 43-1, 11 | 43+1).  Sp(4,43) is GAP's Sp(4,43) with invariant form
#    J = antidiag(1,1,-1,-1), basis (e1,e2,f2,f1).  Elements of projective order 7 lift to x with x^7 = 1, x
#    semisimple with eigenvalues z^i, z^j, z^-j, z^-i (z a primitive 7th root of unity in GF(43)); classes in
#    Sp(4,43) are determined by the eigenvalues (simply connected group with connected centralisers), i.e. by the
#    orbit of (i,j) under the Weyl group (signed permutations): 9 classes, representatives 0 <= j <= i <= 3, (i,j) <> 0.
#    Projective involutions lift to s with s^2 = 1, s <> +-1 (one class, sA = diag(-1,1,1,-1), centraliser Sp2 x Sp2)
#    or s^2 = -1 (one class, sB, centraliser GU(2,43); -1 is a non-square mod 43).  Both facts are checked below on
#    the analogous groups Sp(4,3), Sp(4,7) (q = 3 mod 4) by complete conjugacy-class lists.
# Usage: gap -q -o 2g experiments/round38_census_export3.g < /dev/null
EXPORT2_LIB_ONLY := true;;
Read("/home/user/ac-conjecture-proof/experiments/round38_census_export2.g");
SSCentOrder := function(m, q)
  local c, res;
  res := 1;
  for c in Collected(Factors(CharacteristicPolynomial(m))) do
    res := res * Size(GL(c[2], q^Degree(c[1])));
  od;
  return res;
end;;
rr := SLProjReps(4, 23);;
sizes := List(rr[2], m -> Size(GL(4, 23)) / SSCentOrder(m, 23));;
ExportMS(GeneratorsOfGroup(SL(4, 23)), rr[1], rr[2], sizes, 23, 1, Concatenation(OUTDIR, "ms_SL4_23.txt"));
Print("SL(4,23) projective: x classes ", Length(rr[1]), ", involution classes ", Length(rr[2]), ", GL-class sizes ", sizes,
      "; |C_GL(x)| = ", List(rr[1], m -> SSCentOrder(m, 23)), "\n");

# checks on Sp(4,3), Sp(4,7): elements with s^2 = -1 form one class with centraliser order |GU(2,q)|; elements
# with s^2 = 1, s <> +-1 form one class with centraliser order |Sp(2,q)|^2
for q in [3, 7] do
  G := Sp(4, q);;
  cl := ConjugacyClasses(G);;
  cB := Filtered(cl, c -> Representative(c)^2 = -One(G));;
  cA := Filtered(cl, c -> Representative(c)^2 = One(G) and not Representative(c) in [One(G), -One(G)]);;
  Print("Sp(4,", q, "): classes with s^2 = -1: ", List(cB, c -> Size(Centralizer(G, Representative(c)))),
        " (|GU(2,q)| = ", Size(GU(2, q)), "); classes with s^2 = 1, s <> +-1: ", List(cA, c -> Size(Centralizer(G, Representative(c)))),
        " (|Sp(2,q)|^2 = ", Size(Sp(2, q))^2, ")\n");
od;

q := 43;; F := GF(q);; G := Sp(4, q);;
J := InvariantBilinearForm(G).matrix;;
Print("Sp(4,43) form: ", List(J, r -> List(r, IntFFE)), "\n");
InSp := m -> m * J * TransposedMat(m) = J and IsOne(DeterminantMat(m));;
z := First(Elements(F), e -> not IsOne(e) and IsOne(e^7));;
reps7 := [];; c7 := [];;
for i in [0..3] do for j in [0..i] do
  if i = 0 and j = 0 then continue; fi;
  m := DiagonalMat([z^i, z^j, z^-j, z^-i]) * One(F);
  if not InSp(m) then Error("not in Sp"); fi;
  Add(reps7, m);
  if j = 0 then Add(c7, (q - 1) * Size(Sp(2, q)));
  elif i = j then Add(c7, Size(GL(2, q)));
  else Add(c7, (q - 1)^2); fi;
od; od;
Print("order-7 classes: ", Length(reps7), ", |C_Sp(x)| = ", c7, ", |C_PSp(x)| = ", List(c7, c -> c / 2), "\n");
sA := DiagonalMat([-1, 1, 1, -1]) * One(F);;
sB := NullMat(4, 4, F);; sB[1][4] := One(F);; sB[4][1] := -One(F);; sB[2][3] := One(F);; sB[3][2] := -One(F);;
if not (InSp(sA) and InSp(sB) and IsOne(sA^2) and sB^2 = -sA^0) then Error("involutions"); fi;
MA := Size(G) / Size(Sp(2, q))^2;; MB := Size(G) / Size(GU(2, q));;
Print("matrix class sizes: A ", MA, ", B ", MB, "\n");
ExportMS(GeneratorsOfGroup(G), reps7, [sA, sB], [MA, MB], q, 1, Concatenation(OUTDIR, "ms_Sp4_43.txt"));
Print("exported ms_Sp4_43.txt\n");
QUIT;
