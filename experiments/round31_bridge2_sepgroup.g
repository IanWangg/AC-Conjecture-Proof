# round31_bridge2_sepgroup.g -- Round 31, track bridge2.  As round31_bridge2_sep.g, but the low-index subgroups of
# G_W (index <= NMAX) are computed once per frozen relator W.  Input lines "W u t"; output "SEP W u t n img(x) img(y)"
# (0-based, letters applied left to right) or "NOSEP W u t NMAX".
# Usage: echo 'INFILE:="in";; OUTFILE:="out";; NMAX:=12;; Read("round31_bridge2_sepgroup.g");' | gap -q -o 2g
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
groups := rec();; order := [];;
for s in lines do
  if Length(s) = 0 then continue; fi;
  v := SplitString(s, " ");;
  if not IsBound(groups.(v[1])) then groups.(v[1]) := []; Add(order, v[1]); fi;
  Add(groups.(v[1]), [v[2], v[3]]);
od;
out := OutputTextFile(OUTFILE, false);; SetPrintFormattingStatus(out, false);;
for W in order do
  G := F/[wordof(W)];;
  L := Filtered(LowIndexSubgroupsFpGroup(G, NMAX), H -> Index(G, H) >= 2);;
  SortBy(L, H -> Index(G, H));;
  acts := List(L, H -> [Index(G, H), FactorCosetAction(G, H)]);;
  for pr in groups.(W) do
    found := false;
    for ac in acts do
      hom := ac[2];
      pu := Image(hom, MappedWord(wordof(pr[1]), [ga, gb], GeneratorsOfGroup(G)));;
      pt := Image(hom, MappedWord(wordof(pr[2]), [ga, gb], GeneratorsOfGroup(G)));;
      if CycleStructurePerm(pu) <> CycleStructurePerm(pt) then
        n := ac[1];; px := Image(hom, G.1);; py := Image(hom, G.2);;
        AppendTo(out, "SEP ", W, " ", pr[1], " ", pr[2], " ", n);
        for i in [1..n] do AppendTo(out, " ", i^px - 1); od;
        for i in [1..n] do AppendTo(out, " ", i^py - 1); od;
        AppendTo(out, "\n");
        found := true; break;
      fi;
    od;
    if not found then AppendTo(out, "NOSEP ", W, " ", pr[1], " ", pr[2], " ", NMAX, "\n"); fi;
  od;
od;
CloseStream(out);
QUIT;
