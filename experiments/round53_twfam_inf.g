# Round 53 twfam: is Gbar_5/H infinite for t2 = XXXXYXXXXYxyxxxxyxY (H = <<rho5phi(t2)>>)?  Also re-check Q_{T,t2} = 1, Q_{T,t} = 1.
# A finite-index subgroup with infinite abelianization (an abelian invariant 0) certifies that the group is infinite.
F := FreeGroup("x", "y");; x := F.1;; y := F.2;;
W := function(s) local w, c; w := One(F); for c in s do
  if c = 'x' then w := w*x; elif c = 'X' then w := w*x^-1; elif c = 'y' then w := w*y; else w := w*y^-1; fi; od; return w; end;;
T := x^5*y^2;; t := W("XYYYXyy");;
for s in ["XXXXYXXXXYxyxxxxyxY", "XXXXYXXYXXYXXYXXY", "XXYXXYXXYXXYXyxxyXY"] do
  Print(s, ": |F/<<T, t2>>| = ", Size(F/[T, W(s)]), "\n");
od;
Print("|F/<<T, t>>| = ", Size(F/[T, t]), "\n");
Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;
phi5 := GroupHomomorphismByImages(F, Fab, [x, y], [b*a^2, a]);;
for s in ["XXXXYXXXXYxyxxxxyxY", "XXXXYXXYXXYXXYXXY"] do
  r1 := Image(phi5, W(s));;
  K1 := Fab / [a^5, b^2, r1];;
  L := LowIndexSubgroupsFpGroup(K1, 10);;
  inv := List(L, U -> [Index(K1, U), AbelianInvariants(U)]);;
  Print(s, ": Gbar5/H abelian invariants ", AbelianInvariants(K1), "; subgroups of index <= 10: ", Length(L),
        "; with infinite abelianization: ", Filtered(inv, p -> 0 in p[2]), "\n");
  Print("   indices and invariants: ", inv, "\n");
od;
QUIT;
