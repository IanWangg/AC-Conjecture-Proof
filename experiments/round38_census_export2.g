# Round 38, track census: export of controls and groups of Lie type for experiments/round38_census_mscan.c.
#  - controls: the census class (4,3,8,5) = (x^4 y x^-3 y, x y^8 x y^-5) maps onto PSL(2,13) (R35 certificate);
#    H = <x,y | x^7, y^13, (x^-3 y)^2, (y^-5 x)^2>, parameters b,q,d = 3,13,5.  Exported twice: as 14x14
#    permutation matrices over GF(5) (exact mode) and as SL(2,13) (projective mode).
#  - SL(n,p) in projective mode (screening PSL(n,p); images of the perfect group C1 in PGL(n,p) lie in PSL(n,p)),
#    with representatives of all GL-classes of elements of order 7 (projectively) and of involutions (s^2 scalar,
#    det s = 1, s not scalar) up to scalars; used with mode gl (uniform GL-conjugates).
#  - Sp(4,p), G2-type and other groups in walk mode.
# Usage: gap -q -o 2g experiments/round38_census_export2.g < /dev/null
OUTDIR := "/tmp/claude-0/s/481689775154/scratchpad/census38/";;
ExportMS := function(gens, reps7, reps2, sizes2, p, proj, out)
  local n, str, w, m;
  n := Length(gens[1]);
  str := OutputTextFile(out, false); SetPrintFormattingStatus(str, false);
  w := function(m) local r; for r in m do AppendTo(str, JoinStringsWithSeparator(List(r, e -> String(IntFFE(e))), " "), "\n"); od; end;
  AppendTo(str, p, " ", n, " ", proj, " ", Length(gens), "\n");
  for m in gens do w(m); od;
  AppendTo(str, Length(reps7), "\n"); for m in reps7 do w(m); od;
  AppendTo(str, Length(reps2), "\n");
  for m in [1..Length(reps2)] do AppendTo(str, sizes2[m], "\n"); w(reps2[m]); od;
  CloseStream(str);
end;;

# --- control 1: PSL(2,13) on 14 points as permutation matrices over GF(5)
if not IsBound(EXPORT2_LIB_ONLY) then
G := PSL(2,13);; if NrMovedPoints(G) <> 14 then Error("degree"); fi;
cl := ConjugacyClasses(G);;
r7 := List(Filtered(cl, c -> Order(Representative(c)) = 7), Representative);;
r2 := List(Filtered(cl, c -> Order(Representative(c)) = 2), Representative);;
pm := g -> PermutationMat(g, 14, GF(5));;
ExportMS(List(GeneratorsOfGroup(G), pm), List(r7, pm), List(r2, pm), List(r2, s -> Size(ConjugacyClass(G, s))), 5, 0,
         Concatenation(OUTDIR, "ms_ctl_L2_13_perm.txt"));
Print("control PSL(2,13) perm: order-7 classes ", Length(r7), ", involution classes ", Length(r2), " sizes ", List(r2, s -> Size(ConjugacyClass(G, s))), "\n");
fi;

# --- generic SL(n,p) projective classes: elements whose image in PGL has order 7 resp. 2.
# Representatives of GL(n,p)-classes of matrices g in SL(n,p) with g^7 = 1 (projective order 7; for 7 coprime to
# the order of scalars every projective element of order 7 has such a lift) resp. g^2 = scalar (g not scalar),
# found from rational canonical forms: we enumerate all monic products of irreducible factors of t^7 - 1
# (resp. t^2 - c) of degree n.
CompanionOf := function(f, F)   # companion matrix of monic polynomial f
  local c, d, m, i;
  c := CoefficientsOfUnivariatePolynomial(f); d := Length(c) - 1;
  m := NullMat(d, d, F);
  for i in [1..d-1] do m[i][i+1] := One(F); od;
  for i in [1..d] do m[d][i] := -c[i]; od;
  return m;
end;;
BlockDiag := function(blocks, F)
  local n, m, o, b, i, j;
  n := Sum(blocks, Length); m := NullMat(n, n, F); o := 0;
  for b in blocks do for i in [1..Length(b)] do for j in [1..Length(b)] do m[o+i][o+j] := b[i][j]; od; od; o := o + Length(b); od;
  return m;
end;;
# all multisets of irreducible factors (with multiplicity) of total degree n; semisimple matrices only
# (for p not dividing the order, elements of order 7 / 2 are semisimple)
SemisimpleReps := function(facs, n, F)
  local res, rec_, degs;
  res := [];
  degs := List(facs, Degree);
  rec_ := function(i, left, chosen)
    local k;
    if left = 0 then Add(res, BlockDiag(List(chosen, f -> CompanionOf(f, F)), F)); return; fi;
    if i > Length(facs) then return; fi;
    for k in [0..QuoInt(left, degs[i])] do
      rec_(i + 1, left - k * degs[i], Concatenation(chosen, ListWithIdenticalEntries(k, facs[i])));
    od;
  end;
  rec_(1, n, []);
  return res;
end;;
SLProjReps := function(n, p)
  local F, t, f7, facs7, r7, r2, c, f2, m, q, keep, key, keys, z, det;
  F := GF(p); t := Indeterminate(F, "t");
  facs7 := Factors(PolynomialRing(F, [t]), t^7 - 1);
  facs7 := Set(facs7);
  r7 := Filtered(SemisimpleReps(facs7, n, F), m -> IsOne(DeterminantMat(m)) and not IsDiagonalMat(m) or
                 (IsDiagonalMat(m) and Length(Set(DiagonalOfMat(m))) > 1 and IsOne(DeterminantMat(m))));
  # projective identification: g ~ z*g for scalars z with (z g)^7 = 1 and det(z g) = 1; keep one per class of char polys up to scaling
  keys := []; keep := [];
  for m in r7 do
    key := Set(List(Filtered(Elements(F), z -> not IsZero(z) and IsOne(z^7) and IsOne(z^n)), z -> CharacteristicPolynomial(z * m)));
    if not key in keys then Add(keys, key); Add(keep, m); fi;
  od;
  r7 := keep;
  # involutions: g^2 = c I; up to scalars c ranges over F^*/(F^*)^2
  r2 := []; keys := [];
  for c in Filtered(Elements(F), z -> not IsZero(z)) do
    facs7 := Set(Factors(PolynomialRing(F, [t]), t^2 - c));
    for m in SemisimpleReps(facs7, n, F) do
      if not IsOne(DeterminantMat(m)) then continue; fi;
      if IsDiagonalMat(m) and Length(Set(DiagonalOfMat(m))) = 1 then continue; fi;
      key := Set(List(Filtered(Elements(F), z -> not IsZero(z)), z -> CharacteristicPolynomial(z * m)));
      if not key in keys then Add(keys, key); Add(r2, m); fi;
    od;
  od;
  return [r7, r2];
end;;
GLClassSize := function(m, p)
  local n, G;
  n := Length(m);
  return Size(GL(n, p)) / Size(Centralizer(GL(n, p), m));
end;;
ExportSL := function(n, p, out)
  local rr, sizes, gens;
  rr := SLProjReps(n, p);
  sizes := List(rr[2], m -> GLClassSize(m, p));
  gens := GeneratorsOfGroup(SL(n, p));
  ExportMS(gens, rr[1], rr[2], sizes, p, 1, out);
  Print("SL(", n, ",", p, ") projective: x classes ", Length(rr[1]), ", involution classes ", Length(rr[2]), " GL-class sizes ", sizes,
        "; |C_GL(x)| = ", List(rr[1], m -> Size(Centralizer(GL(n, p), m))), "\n");
end;;
# (round38_census_export3.g reads this file with EXPORT2_LIB_ONLY bound, for its functions only)
if not IsBound(EXPORT2_LIB_ONLY) then
ExportSL(2, 13, Concatenation(OUTDIR, "ms_ctl_SL2_13.txt"));
ExportSL(4, 11, Concatenation(OUTDIR, "ms_SL4_11.txt"));
ExportSL(6, 3, Concatenation(OUTDIR, "ms_SL6_3.txt"));
fi;
