# Round 56 en (research/round-56-en.md §2): like EpiMods (round56_en_epimods.g, which must be Read first), but the bases
# are the images of G = <x, y | Ws> in its transitive actions on the cosets of the subgroups of index <= MAXIDX
# (LowIndexSubgroupsFpGroup), cyclic images skipped, identical generator pairs skipped.
# Usage: LiMods(Ws, s, ts, MAXIDX, primes, DMAX, "out.txt");
LiMods := function(Ws, s, ts, maxidx, primes, DMAX, out)
  local G, L, H, hom, a, b, n, M, seen, key, ne, gs, gt, cs, res, nsep, t, l, U, nm;
  G := F / List(Ws, w2f); ne := 0; seen := [];
  PrintTo(out, "# LiMods ", Ws, " ", s, " index <= ", maxidx, "\n");
  L := LowIndexSubgroupsFpGroup(G, maxidx);
  for H in L do
    n := Index(G, H); if n = 1 then continue; fi;
    hom := FactorCosetAction(G, H);
    a := Image(hom, G.1); b := Image(hom, G.2); M := Group(a, b);
    if IsCyclic(M) then continue; fi;
    key := [ListPerm(a, n), ListPerm(b, n)]; if key in seen then continue; fi; Add(seen, key);
    ne := ne + 1; nm := ReplacedString(StructureDescription(M), " ", "");
    gs := ev(s, a, b); cs := Collected(CycleLengths(gs, [1..n])); res := ""; nsep := 0;
    for t in ts do
      gt := ev(t, a, b);
      if gt = () and gs <> () then Append(res, "k"); nsep := nsep + 1;
      elif Collected(CycleLengths(gt, [1..n])) <> cs then Append(res, "C"); nsep := nsep + 1;
      elif not IsConjugate(M, gt, gs) and not IsConjugate(M, gt, gs^-1) then Append(res, "K"); nsep := nsep + 1;
      else Append(res, "-"); fi;
    od;
    AppendTo(out, "EPI ", ne, " ", nm, " deg ", n, " order ", Size(M), " sep ", nsep, " ", res, " x ", ListPerm(a, n) - 1, " y ", ListPerm(b, n) - 1, "\n");
    for l in primes do
      for U in IrrMods(a, b, n, l, DMAX) do
        AppendTo(out, "MOD ", ne, " ", l, " ", MTX.Dimension(U), " X ");
        PrintMat(out, MTX.Generators(U)[1]); AppendTo(out, " Y "); PrintMat(out, MTX.Generators(U)[2]); AppendTo(out, "\n");
      od;
    od;
  od;
end;
