# Round 38 twinf: coset actions of G_W of index 13..16 for the unseparated (K_adj) pair (W, u = XXXyxxy, t7, t5).
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
Wd := function(s) local w, c; w := One(F); for c in s do if c='x' then w:=w*x; elif c='X' then w:=w*x^-1; elif c='y' then w:=w*y; elif c='Y' then w:=w*y^-1; fi; od; return w; end;;
W := Wd("XXXXYYxYXyyyXyyyXYxxxxy");; u := Wd("XXXyxxy");; t7 := Wd("XXXXyxxxy");; t5 := Wd("XYxYYYxYXyyyXyyy");;
GW := F / [W];; cnt := 0;; t0 := Runtime();; done7 := false;; done5 := false;;
it := LowIndexSubgroupsFpGroupIterator(GW, 16);;
while not IsDoneIterator(it) and not (done7 and done5) do
  H := NextIterator(it); n := Index(GW, H); if n < 13 then continue; fi; cnt := cnt + 1;
  hom := FactorCosetAction(GW, H);; Q := Image(hom);; a := Image(hom, GW.1);; b := Image(hom, GW.2);;
  uu := MappedWord(u, [x,y], [a,b]);; v7 := MappedWord(t7, [x,y], [a,b]);; v5 := MappedWord(t5, [x,y], [a,b]);;
  if not done7 and not (IsConjugate(Q, uu, v7) or IsConjugate(Q, uu, v7^-1)) then
    Print("SEP7 ", n, " ", ListPerm(a, n) - 1, " ", ListPerm(b, n) - 1, "\n"); done7 := true; fi;
  if not done5 and not (IsConjugate(Q, uu, v5) or IsConjugate(Q, uu, v5^-1)) then
    Print("SEP5 ", n, " ", ListPerm(a, n) - 1, " ", ListPerm(b, n) - 1, "\n"); done5 := true; fi;
  if cnt mod 20 = 0 then Print("progress ", cnt, " actions of index >= 13, ", Runtime() - t0, " ms\n"); fi;
od;
Print("DONE index 13..16 actions ", cnt, " sep7 ", done7, " sep5 ", done5, " ", Runtime() - t0, " ms\n");
QUIT;
