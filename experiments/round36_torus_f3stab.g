# Round 36 torus: F3 class W0 with infinite stabilizer.  phi_k: x -> x, y -> y x^k fixes W0.  For each component s and each
# coset action of G_W0 on a subgroup of index <= 9, and each k mod ord(x), test whether phi_k(s) and s have conjugate images
# (s^-1 is excluded by the exponent sum of y).  A k is "excluded" if some action separates phi_k(s) from s.
F := FreeGroup("a", "b");; x := F.1;; y := F.2;;
W0 := x^3*y*x^-1*y^-1*x*y*x*y^-1*x^-2*y*x^-1*y^-1*x^-1*y*x^-1*y^-1;;
G := F / [W0];; gx := G.1;; gy := G.2;;
S := [ ["c1", x*y*x*y^-1*x*y*x^-1*y^-1*x^-1*y*x*y^-1*y^-1], ["c2", x*y*x*y^-1*x*y*x^-1*y^-1*x^-1*y*y*x*y^-1],
       ["c3", x*y*x*y^-1*x*y*x^-1*y^-1*x^-1*y*x*y^-1*x*y^-1] ];;
L := LowIndexSubgroupsFpGroup(G, 9);;
homs := List(L, H -> FactorCosetAction(G, H));;
KMAX := 60;;
for c in S do
  excl := [];;
  for k in [1..KMAX] do
    for sg in [1, -1] do
      kk := sg*k;
      phis := MappedWord(c[2], [x, y], [x, y*x^kk]);;
      sep := false;;
      for h in homs do
        Q := Image(h);; u := MappedWord(c[2], [x, y], [Image(h, gx), Image(h, gy)]);;
        v := MappedWord(phis, [x, y], [Image(h, gx), Image(h, gy)]);;
        if not IsConjugate(Q, u, v) then sep := true; break; fi;
      od;
      if not sep then Add(excl, kk); fi;
    od;
  od;
  Print(c[1], ": k in [-", KMAX, "..", KMAX, "] \\ {0} NOT separated by the ", Length(homs), " coset actions of index <= 9: ", excl, "\n");
od;
QUIT;
