# round31_bridge2_sep.g -- Round 31, track bridge2.  Separation of conjugacy classes in G_W = <x,y | W> by
# transitive permutation representations (low-index subgroups up to index NMAX).
# Input file lines: "W u t" (cyclic words over x X y Y).  For each line, search for a transitive representation
# rho of G_W (index <= NMAX) with rho(u), rho(t) of different cycle types; then u is not conjugate to t^{+-1}.
# Output lines: "SEP W u t n img(x) img(y)" (0-based images, letters applied left to right) or "NOSEP W u t NMAX".
F := FreeGroup("a", "b");; ga := F.1;; gb := F.2;;
wordof := function(s)
  local w, c;
  w := One(F);
  for c in s do
    if c = 'x' then w := w*ga; elif c = 'X' then w := w*ga^-1;
    elif c = 'y' then w := w*gb; elif c = 'Y' then w := w*gb^-1; fi;
  od;
  return w;
end;;
lines := SplitString(StringFile(INFILE), "\n");;
out := OutputTextFile(OUTFILE, false);; SetPrintFormattingStatus(out, false);;
for s in lines do
  if Length(s) = 0 then continue; fi;
  v := SplitString(s, " ");;
  G := F/[wordof(v[1])];;
  found := false;
  for n in [2..NMAX] do
    if found then break; fi;
    L := LowIndexSubgroupsFpGroup(G, n);;
    for H in L do
      if Index(G, H) <> n then continue; fi;
      hom := FactorCosetAction(G, H);;
      pu := Image(hom, MappedWord(wordof(v[2]), [ga, gb], GeneratorsOfGroup(G)));;
      pt := Image(hom, MappedWord(wordof(v[3]), [ga, gb], GeneratorsOfGroup(G)));;
      if CycleStructurePerm(pu) <> CycleStructurePerm(pt) then
        px := Image(hom, G.1);; py := Image(hom, G.2);;
        AppendTo(out, "SEP ", v[1], " ", v[2], " ", v[3], " ", n);
        for i in [1..n] do AppendTo(out, " ", i^px - 1); od;
        for i in [1..n] do AppendTo(out, " ", i^py - 1); od;
        AppendTo(out, "\n");
        found := true; break;
      fi;
    od;
  od;
  if not found then AppendTo(out, "NOSEP ", v[1], " ", v[2], " ", v[3], " ", NMAX, "\n"); fi;
od;
CloseStream(out);
QUIT;
