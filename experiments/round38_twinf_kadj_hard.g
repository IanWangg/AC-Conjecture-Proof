# Round 38 twinf: the K_adj pair left by SL(2,p<=13) and index<=12: W = XXXXYYxYXyyyXyyyXYxxxxy, u = XXXyxxy,
# base partners t7 = XXXXyxxxy, t5 = XYxYYYxYXyyyXyyy.  If <x,y | W, u> has a nontrivial transitive permutation action, then
# u acts trivially there while t7, t5 cannot (<x,y | W, t> = 1), so u is conjugate to neither t^{+-1} in G_W.
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
Wd := function(s) local w, c; w := One(F); for c in s do if c='x' then w:=w*x; elif c='X' then w:=w*x^-1; elif c='y' then w:=w*y; elif c='Y' then w:=w*y^-1; fi; od; return w; end;;
W := Wd("XXXXYYxYXyyyXyyyXYxxxxy");; u := Wd("XXXyxxy");; t7 := Wd("XXXXyxxxy");; t5 := Wd("XYxYYYxYXyyyXyyy");;
Print("|<x,y | W, t7>| = ", Size(F / [W, t7]), "  |<x,y | W, t5>| = ", Size(F / [W, t5]), "\n");
K := F / [W, u];;
Print("abelian invariants of <W,u>: ", AbelianInvariants(K), "\n");
found := false;;
for n in [2..14] do
  if found then break; fi;
  L := LowIndexSubgroupsFpGroup(K, n);;
  for H in L do
    if Index(K, H) = n then
      hom := FactorCosetAction(K, H);; a := Image(hom, K.1);; b := Image(hom, K.2);;
      Print("NONTRIVIAL index ", n, " |image| = ", Size(Group(a, b)), " x = ", ListPerm(a, n) - 1, " y = ", ListPerm(b, n) - 1, "\n");
      found := true; break;
    fi;
  od;
  Print("index ", n, " done, found = ", found, "\n");
od;
QUIT;
