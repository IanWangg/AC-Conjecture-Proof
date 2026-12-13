# Round 31 (hubs): the 4 open E120 family-length-1 candidates of research/round-30-bridgelemma.md §4.4.
# For each (w, r, t): look for a finite permutation quotient of G_w = <x,y | w> in which the images of
# r and t have different cycle types (then t is not conjugate to r^{+-1} in G_w).
# Run: gap -q -o 2g experiments/round31_hubs_e120sep.g < /dev/null
f := FreeGroup("x", "y");; x := f.1;; y := f.2;;
cands := [
  [ "XXXXyyyxxxYYYY", x^-4*y^3*x^3*y^-4, x^-4*y^-1*x^3*y^-1, x^-1*y^-4*x^-1*y^3 ],
  [ "XXXXYYYxxxyyyy", x^-4*y^-3*x^3*y^4, x^-4*y*x^3*y,       x^-1*y^-3*x^-1*y^4 ],
  [ "XXXXyyyyxxxYYY", x^-4*y^4*x^3*y^-3, x^-4*y*x^3*y,       x^-1*y^-3*x^-1*y^4 ],
  [ "XXXXYYYYxxxyyy", x^-4*y^-4*x^3*y^3, x^-4*y^-1*x^3*y^-1, x^-1*y^-4*x^-1*y^3 ] ];;
MAXIDX := 12;;
for c in cands do
  G := f / [ c[2] ];;
  found := false;;
  for n in [2..MAXIDX] do
    if found then break; fi;
    L := LowIndexSubgroupsFpGroup(G, n);;
    for H in L do
      if Index(G, H) <> n then continue; fi;
      hom := FactorCosetAction(G, H);;
      gx := Image(hom, G.1);; gy := Image(hom, G.2);;
      ev := w -> MappedWord(w, [x, y], [gx, gy]);;
      ir := ev(c[3]);; it := ev(c[4]);;
      if CycleStructurePerm(ir) <> CycleStructurePerm(it) then
        Print("SEPARATED w=", c[1], " index ", n, " x->", gx, " y->", gy,
              " cycles(r)=", CycleStructurePerm(ir), " cycles(t)=", CycleStructurePerm(it),
              " check w->", ev(c[2]), "\n");
        found := true;; break;
      fi;
    od;
    if not found then Print("  w=", c[1], ": none up to index ", n, " (", Length(L), " subgroups)\n"); fi;
  od;
  if not found then Print("OPEN w=", c[1], " up to index ", MAXIDX, "\n"); fi;
od;
QUIT;
