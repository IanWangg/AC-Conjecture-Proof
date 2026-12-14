# Round 37, track census: export of PSL(5,4) (degree 341; 7 | 4^3-1 and 11 | 4^5-1, so 77 divides |PSL(5,4)|)
# for the compiled scanner experiments/round37_census_scan.c (C1: b=3, q=11, d=4).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2500m experiments/round37_census_invscreen_run3.g < /dev/null'
Read("experiments/round37_census_invscreen.g");
Export := function(S, pp, out)
  local n, gens, img, g, s, str;
  n := LargestMovedPoint(S); gens := GeneratorsOfGroup(S);
  img := g -> JoinStringsWithSeparator(List([1..n], i -> String(i^g - 1)), " ");
  str := OutputTextFile(out, false); SetPrintFormattingStatus(str, false);
  PrintTo(str, n, " ", Length(gens), "\n");
  for g in gens do AppendTo(str, img(g), "\n"); od;
  AppendTo(str, Length(pp[1]), "\n");
  for g in pp[1] do AppendTo(str, img(g), "\n"); od;
  AppendTo(str, Length(pp[2]), "\n");
  for s in pp[2] do AppendTo(str, Size(S) / Size(Centralizer(S, s)), "\n", img(s), "\n"); od;
  CloseStream(str);
end;;
S := PSL(5,4);;
cl := ConjugacyClasses(S);;
pp := [ List(Filtered(cl, c -> Order(Representative(c)) = 7), Representative),
        List(Filtered(cl, c -> Order(Representative(c)) = 2), Representative) ];;
Print("PSL(5,4): |S| = ", Size(S), ", degree ", LargestMovedPoint(S), ", classes ", Length(cl), ", order-7 classes ", Length(pp[1]),
      ", involution classes ", Length(pp[2]), " of sizes ", List(pp[2], s -> Size(S) / Size(Centralizer(S, s))), "\n");
Export(S, pp, "/tmp/claude-0/s/481689775154/scratchpad/census37/exp_L5_4.txt");
Print("exported PSL(5,4)\n");
QUIT;
