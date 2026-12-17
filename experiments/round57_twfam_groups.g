# Round 57 twfam: export finite target groups for the C escalation engine experiments/round57_twfam_escal.c.
# For a permutation group G of degree d the file lists
#   line 1: NAME d nb ncls nel npairs
#   line 2: the base points b_1..b_nb (0-based) of a stabiliser chain of G
#   line 3: for each class c (1..ncls) the class of rep(c)^-1 (0-based)
#   line 4: for each class c the order of its elements
#   nel lines: the images of b_1..b_nb under g (0-based) and the class of g (0-based), one line per element g of G
#   npairs lines: a, b as image lists (0-based, i -> i^a): one pair per orbit of G on {(a, b) : [a, b] <> 1} under
#                 simultaneous conjugation (a runs over class representatives, b over double coset representatives).
# An element of G is determined by its base images, so the C engine identifies the class of any element exactly.
# usage: in a driver set OUTDIR and GROUPS := [[name, group], ...]; then Read("experiments/round57_twfam_groups.g");
ExportGroup57 := function(name, G, fname)
  local d, B, cls, nc, invc, ords, out, c, g, a, Ca, K, k, Ck, dc, b, np, line, pairs, i;
  G := Image(SmallerDegreePermutationRepresentation(G));
  d := LargestMovedPoint(G);
  B := BaseStabChain(StabChain(G));
  cls := ConjugacyClasses(G);
  nc := Length(cls);
  invc := List(cls, c -> PositionProperty(cls, x -> Representative(c)^-1 in x) - 1);
  ords := List(cls, c -> Order(Representative(c)));
  pairs := [];
  for a in List(cls, Representative) do
    if a = () then continue; fi;
    Ca := Centralizer(G, a);
    for K in cls do
      k := Representative(K);
      if k = () then continue; fi;
      Ck := Centralizer(G, k);
      for dc in DoubleCosetRepsAndSizes(G, Ck, Ca) do
        b := k^dc[1];
        if a * b <> b * a then Add(pairs, [a, b]); fi;
      od;
    od;
  od;
  out := OutputTextFile(fname, false);
  SetPrintFormattingStatus(out, false);
  PrintTo(out, name, " ", d, " ", Length(B), " ", nc, " ", Size(G), " ", Length(pairs), "\n");
  AppendTo(out, JoinStringsWithSeparator(List(B, x -> String(x - 1)), " "), "\n");
  AppendTo(out, JoinStringsWithSeparator(List(invc, String), " "), "\n");
  AppendTo(out, JoinStringsWithSeparator(List(ords, String), " "), "\n");
  for c in [1..nc] do
    for g in AsList(cls[c]) do
      AppendTo(out, JoinStringsWithSeparator(List(B, x -> String(x^g - 1)), " "), " ", c - 1, "\n");
    od;
  od;
  for np in pairs do
    line := Concatenation(List([1..d], i -> String(i^np[1] - 1)), List([1..d], i -> String(i^np[2] - 1)));
    AppendTo(out, JoinStringsWithSeparator(line, " "), "\n");
  od;
  CloseStream(out);
  Print(name, ": degree ", d, ", base ", Length(B), ", classes ", nc, ", order ", Size(G), ", pairs ", Length(pairs), "\n");
end;

for gp in GROUPS do
  ExportGroup57(gp[1], gp[2], Concatenation(OUTDIR, "/", gp[1], ".grp"));
od;
