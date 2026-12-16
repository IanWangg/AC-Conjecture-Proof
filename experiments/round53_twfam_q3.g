# Round 53 twfam: the P' = 5 census candidates t2 with Q_{T,t2} = 1 (R52): (a) Q_{t,t2} is not cyclic (transitive actions of
# degree <= 8 with non-abelian image); (b) the partner condition.  If w in W_t has t2 as a T(2,5)-partner with frame beta
# (beta(t2) ~ T^{+-1}), then in Q_{t,t2} = <x,y | t, t2> the image of w is conjugate to d^{+-1} (w = conj d^{+-1} mod N_t) and
# to d2^{+-1}, d2 = beta^-1(c5) (w = conj d2^{+-1} mod <<t2>>).  So a finite quotient of Q_{t,t2} in which d is conjugate to
# neither d2 nor d2^-1 shows that no member of W_t has t2 as a partner with that frame.
# usage: gap -q -o 2g experiments/round53_twfam_q3.g < /dev/null
F := FreeGroup("x", "y");; x := F.1;; y := F.2;;
w := function(s) local r, c; r := One(F);
  for c in s do
    if c = 'x' then r := r*x; elif c = 'X' then r := r*x^-1; elif c = 'y' then r := r*y; else r := r*y^-1; fi;
  od; return r; end;;
t := w("XYYYXyy");; T := w("xxxxxyy");; c5 := w("YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx");;
phi := GroupHomomorphismByImages(F, F, [x, y], [w("yxx"), w("x")]);;
d := PreImagesRepresentative(phi, c5);;
Print("d = phi^-1(c5) has length ", Length(d), "\n");
frames := [
  ["XXXXYXXYXXYXXYXXY", "y", "YYx"],
  ["XXXXYXXYXXYXXYXXY", "Y", "Xyy"],
  ["XXXXYXXYXXYXXYXXY", "xxxxxy", "YXXXXXYXXXXXX"],
  ["XXXXYXXYXXYXXYXXY", "YXXXXX", "xxxxxxyxxxxxy"],
  ["XXXXYXXXXYxyxxxxyxY", "xxxy", "YXXYXXXYXXXYXXX"],
  ["XXXXYXXXXYxyxxxxyxY", "YXXX", "xxxyxxxyxxxyxxy"],
  ["XXXXYXXXXYxyxxxxyxY", "xxy", "YXXYXXYXXYXXX"],
  ["XXXXYXXXXYxyxxxxyxY", "YXX", "xxxyxxyxxyxxy"]];;
for t2s in Set(List(frames, f -> f[1])) do
  t2 := w(t2s);;
  Q := F / [t, t2];;
  piQ := GroupHomomorphismByImages(F, Q, [x, y], [Q.1, Q.2]);;
  L := Filtered(LowIndexSubgroupsFpGroup(Q, 8), H -> Index(Q, H) > 1);;
  acts := List(L, H -> FactorCosetAction(Q, H));;
  Print("t2 = ", t2s, ": abelian invariants ", AbelianInvariants(Q), "; subgroups of index 2..8: ", Length(L),
        "; non-abelian images: ", Number(acts, a -> not IsAbelian(Image(a))), "\n");
  for a in acts do
    if not IsAbelian(Image(a)) then
      Print("  CERT-NONCYCLIC ", t2s, " degree ", NrMovedPoints(Image(a)), " x -> ", Image(a, Q.1), " y -> ", Image(a, Q.2),
            " |image| = ", Size(Image(a)), "\n");
      break;
    fi;
  od;
  for f in Filtered(frames, f -> f[1] = t2s) do
    beta := GroupHomomorphismByImages(F, F, [x, y], [w(f[2]), w(f[3])]);;
    d2 := PreImagesRepresentative(beta, c5);;
    sep := [];
    for a in acts do
      G := Image(a);; pd := Image(a, Image(piQ, d));; pd2 := Image(a, Image(piQ, d2));;
      if not IsConjugate(G, pd, pd2) and not IsConjugate(G, pd, pd2^-1) then Add(sep, a); fi;
    od;
    Print("  frame (", f[2], ", ", f[3], "): |d2| = ", Length(d2), ", quotients (of ", Length(acts), ") with d not conj d2^{+-1}: ", Length(sep), "\n");
    if Length(sep) > 0 then
      a := sep[1];;
      Print("    CERT-FRAME ", t2s, " ", f[2], " ", f[3], " degree ", NrMovedPoints(Image(a)), " x -> ", Image(a, Q.1), " y -> ", Image(a, Q.2),
            " d -> ", Image(a, Image(piQ, d)), " d2 -> ", Image(a, Image(piQ, d2)), "\n");
    fi;
  od;
od;
QUIT;
