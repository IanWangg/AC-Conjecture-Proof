# Finite quotients theta of H_m(v) = <x,y | v, W^m> (and of G_v = <x,y | v>) that separate W^{1-m}c (= Wc in H_m)
# from the whole primitive family P_n = c q^n (n in Z): theta(Wc) conjugate to no theta(c q^n), n mod ord(theta(q)).
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W2G := function(w) local r, ch; r := One(F);
  for ch in w do
    if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1;
    elif ch = 'y' then r := r*y; elif ch = 'Y' then r := r*y^-1; fi;
  od; return r; end;;
data := [
 ["L20_5", "XXYYxyyxYXXyxYYXyxxy", "Xy", "xxyXyXY", "y"],
 ["L22_2", "XYYXXyyxxxYXyXXYYxxyxy", "X", "YXXyyx", "Xy"],
 ["L22_5", "xyyxxYXXYXyyxYxxyXXXYY", "x", "XYYxxy", "xY"],
 ["L22_3", "xyXyxxxYXXYXyxxxyXXXYY", "xy", "XXYxyxy", "y"],
 ["L22_4", "XXYXyyxxYxyXXXYYxyxyxY", "y", "XYXyyxY", "X"]];;
test := function(name, m, rels, Wc, c, q, maxidx)
  local G, gens, L, U, hom, P, a, b, t, n, sep, found, cnt, uwc;
  G := F / rels;; gens := GeneratorsOfGroup(G);
  L := LowIndexSubgroupsFpGroup(G, maxidx);
  cnt := 0; found := false;
  for U in L do
    if Index(G, U) = 1 then continue; fi;
    hom := FactorCosetAction(G, U);; P := Image(hom);;
    a := Image(hom, MappedWord(Wc, [x,y], gens));; b := Image(hom, MappedWord(c, [x,y], gens));;
    t := Image(hom, MappedWord(q, [x,y], gens));;
    cnt := cnt + 1;
    sep := ForAll([0..Order(t)-1], n -> not IsConjugate(P, a, b*t^n));
    if sep then found := true;
      Print(name, " m=", m, ": SEPARATING quotient, index ", Index(G,U), ", |P| = ", Size(P), ", ord(q)=", Order(t), "\n");
      return true;
    fi;
  od;
  Print(name, " m=", m, ": no separating quotient among ", cnt, " coset actions of index <= ", maxidx, "\n");
  return false;
end;;
for d in data do
  W := W2G(d[2]);; c := W2G(d[3]);; v := W2G(d[4]);; q := W2G(d[5]);;
  test(d[1], 2, [v, W^2], W*c, c, q, 12);
  test(d[1], 3, [v, W^3], W*c, c, q, 12);
  test(d[1], 0, [v], W^-2*c, c, q, 12);
od;
QUIT;
