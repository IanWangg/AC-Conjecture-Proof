# Round 56 en (research/round-56-en.md §1.2): epimorphisms G -> PSL(2, p) (p prime) lifted to pairs (A, B) in SL(2, p)
# with the signs chosen so that the first relator maps to I (possible when an exponent sum of W_1 is odd); prints
# 'SL2 p A11 A12 A21 A22 B11 B12 B21 B22 relators-images' (entries 0..p-1, row-vector convention as GAP).
# Usage: Read this file; SL2Lifts(Ws, primes, "out.txt");
SL2Lifts := function(Ws, primes, out)
  local F, G, w2f, p, S, V, hom, P, epis, e, a, b, iso, A, B, ev, sa, sb, r, ok, sgnA, sgnB, img;
  F := FreeGroup("x", "y");
  w2f := function(w) local r, ch; r := One(F); for ch in w do
    if ch='x' then r:=r*F.1; elif ch='X' then r:=r*F.1^-1; elif ch='y' then r:=r*F.2; else r:=r*F.2^-1; fi; od; return r; end;
  ev := function(w, a, b) local r, ch; r := a^0; for ch in w do
    if ch='x' then r:=r*a; elif ch='X' then r:=r*a^-1; elif ch='y' then r:=r*b; else r:=r*b^-1; fi; od; return r; end;
  G := F / List(Ws, w2f);
  PrintTo(out, "");
  for p in primes do
    S := SL(2, p); V := NormedRowVectors(GF(p)^2);
    hom := ActionHomomorphism(S, V, OnLines); P := Image(hom);
    epis := GQuotients(G, P);
    for e in epis do
      A := PreImagesRepresentative(hom, Image(e, G.1)); B := PreImagesRepresentative(hom, Image(e, G.2));
      ok := false;
      for sgnA in [1, -1] do for sgnB in [1, -1] do
        if not ok and ev(Ws[1], sgnA*A, sgnB*B) = One(A) then A := sgnA*A; B := sgnB*B; ok := true; fi;
      od; od;
      img := List(Ws, w -> ev(w, A, B) = One(A));
      AppendTo(out, "SL2 ", p, " ", List(Flat(A), IntFFE), " ", List(Flat(B), IntFFE), " ", img, "\n");
    od;
  od;
end;
