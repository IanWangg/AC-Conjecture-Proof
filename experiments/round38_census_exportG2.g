# Round 38, track census: G2(11) in its 7-dimensional representation over GF(11), for round38_census_mscan.c.
# Construction: the Lie algebra G2 over Q (SimpleLieAlgebra), its 7-dimensional irreducible module
# (HighestWeightModule; GAP's basis is a Z-form), root elements x_r(1) = exp(ad-matrix of the Chevalley basis vector
# e_r) for the simple roots and their negatives, reduced mod 11.  The root subgroups X_{+-alpha_i} (i = 1, 2)
# generate the Chevalley group G2(11) (each X_r = <x_r(1)> since GF(11) is prime).
# Checks: integrality of the exponentials, invariant quadratic form, group order (if it finishes).
# Usage: gap -q -o 2500m experiments/round38_census_exportG2.g < /dev/null
OUTDIR := "/tmp/claude-0/s/481689775154/scratchpad/census38/";;
Lg := SimpleLieAlgebra("G", 2, Rationals);;
V := First([[1, 0], [0, 1]], w -> Dimension(HighestWeightModule(Lg, w)) = 7);;
V := HighestWeightModule(Lg, V);;
B := Basis(V);;
ch := ChevalleyBasis(Lg);;
R := RootSystem(Lg);;
simple := SimpleSystem(R);;
pos := PositiveRoots(R);;
idx := List(simple, r -> Position(pos, r));;
Mat := function(e) return List(B, v -> Coefficients(B, e ^ v)); end;;
ExpNil := function(M)  # exp of a nilpotent matrix (row convention: v -> v*M)
  local res, P, k;
  res := IdentityMat(Length(M)); P := IdentityMat(Length(M)); k := 0;
  repeat
    k := k + 1; P := P * M / k; res := res + P;
  until IsZero(P);
  return res;
end;;
gensQ := [];;
for i in idx do
  Add(gensQ, ExpNil(TransposedMat(Mat(ch[1][i]))));
  Add(gensQ, ExpNil(TransposedMat(Mat(ch[2][i]))));
od;
Print("dimension ", Dimension(V), ", exponentials integral: ", ForAll(gensQ, m -> ForAll(Flat(m), IsInt)), "\n");
F := GF(11);;
gens := List(gensQ, m -> m * One(F));;
G := Group(gens);;
Print("generators: ", Length(gens), ", orders ", List(gens, Order), ", dets ", List(gens, DeterminantMat), "\n");
# invariant quadratic forms (the space of G-invariant symmetric bilinear forms should be 1-dimensional)
inv := MTX.InvariantBilinearForm(GModuleByMats(gens, F));;
Print("invariant bilinear form found: ", inv <> fail, ", module absolutely irreducible: ",
      MTX.IsAbsolutelyIrreducible(GModuleByMats(gens, F)), "\n");
# elements of order 7 and 2 by random search
x := fail;; s := fail;;
repeat
  g := PseudoRandom(G); o := Order(g);
  if x = fail and o mod 7 = 0 then x := g^(o/7); fi;
  if s = fail and o mod 2 = 0 then s := g^(o/2); fi;
until x <> fail and s <> fail;
Print("x: char. poly ", Factors(CharacteristicPolynomial(x)), "\n");
Print("s: char. poly ", Collected(Factors(CharacteristicPolynomial(s))), "\n");
q := 11;; order := q^6 * (q^6 - 1) * (q^2 - 1);;
cs := 2 * (q * (q^2 - 1))^2 / 2;;   # |C(s)| = |(SL2(q) o SL2(q)).2| = |SL2(q)|^2 (one class of involutions)
Print("|G2(11)| = ", order, ", |C(s)| = ", cs, ", involution class size ", order / cs, "\n");
str := OutputTextFile(Concatenation(OUTDIR, "ms_G2_11.txt"), false);; SetPrintFormattingStatus(str, false);;
w := function(m) local r; for r in m do AppendTo(str, JoinStringsWithSeparator(List(r, e -> String(IntFFE(e))), " "), "\n"); od; end;;
AppendTo(str, 11, " ", 7, " ", 0, " ", Length(gens), "\n");
for m in gens do w(m); od;
AppendTo(str, 6, "\n"); for k in [1 .. 6] do w(x^k); od;   # all elements of order 7 of <x>: every element of order 7 of
# G2(11) is conjugate into <x> (7 divides only q^2+q+1 among the torus orders, all such tori are conjugate)
AppendTo(str, 1, "\n", order / cs, "\n"); w(s);
CloseStream(str);
Print("exported ms_G2_11.txt\n");
# The group generated is G2(11) by construction (root subgroups X_{+-alpha_i} generate the Chevalley group, which is
# simple and acts faithfully).  Optional order check (slow: did not finish in 4 minutes with 1.4 GB):
if IsBound(CHECK_ORDER) then
  t0 := Runtime();;
  Print("group order (nice monomorphism): ", Size(G), " expected ", order, " (", Int((Runtime() - t0) / 1000), " s)\n");
fi;
QUIT;
