# Round 56, track exact (research/round-56-exact.md section 3): separation of SL(2)-blind words by permutation actions of
# G_W = <x, y | W> on the cosets of its subgroups of index <= MAXIDX (GAP LowIndexSubgroupsFpGroup).  For each triple (W, u, v)
# it prints a line in the format of experiments/round48_exact_permsep.cpp ("SEP W u v k X ... Y ...", 0-based images of the
# points under x and y) as soon as the cycle types of u and v differ (checked independently by round48_exact_sepcheck.py),
# or "UNSEP W u v maxidx N".  Input: a GAP list TRIPLES of [W, u, v] strings and MAXIDX, read from a file given before this one.
SetPrintFormattingStatus("*stdout*", false);
Wd := function(F, s) local w, c, g; g := GeneratorsOfGroup(F); w := One(F);
  for c in s do
    if c = 'x' then w := w * g[1]; elif c = 'X' then w := w * g[1]^-1; elif c = 'y' then w := w * g[2]; else w := w * g[2]^-1; fi;
  od; return w; end;
CT := function(p, k) return Collected(CycleLengths(p, [1..k])); end;
# Triples with the same W share one iterator over the subgroups of index <= MAXIDX (LowIndexSubgroupsFpGroupIterator);
# the search for W stops as soon as every triple of W is separated.
Ws := DuplicateFreeList(List(TRIPLES, T -> T[1]));
for W in Ws do
  F := FreeGroup("a", "b"); G := F / [Wd(F, W)];
  todo := Filtered(TRIPLES, T -> T[1] = W);
  it := LowIndexSubgroupsFpGroupIterator(G, MAXIDX); cnt := 0;
  while Length(todo) > 0 and not IsDoneIterator(it) do
    H := NextIterator(it); cnt := cnt + 1;
    k := Index(G, H);
    if k > 1 then
      hom := FactorCosetAction(G, H); px := Image(hom, G.1); py := Image(hom, G.2);
      rest := [];
      for T in todo do
        pu := MappedWord(Wd(F, T[2]), GeneratorsOfGroup(F), [px, py]); pv := MappedWord(Wd(F, T[3]), GeneratorsOfGroup(F), [px, py]);
        if CT(pu, k) <> CT(pv, k) then
          Print("SEP W ", T[1], " u ", T[2], " v ", T[3], " k ", k, " X");
          for i in [1..k] do Print(" ", (i^px) - 1); od; Print(" Y"); for i in [1..k] do Print(" ", (i^py) - 1); od; Print("\n");
        else Add(rest, T); fi;
      od;
      todo := rest;
    fi;
  od;
  for T in todo do Print("UNSEP W ", T[1], " u ", T[2], " v ", T[3], " maxidx ", MAXIDX, " subgroups ", cnt, "\n"); od;
od;
QUIT;
