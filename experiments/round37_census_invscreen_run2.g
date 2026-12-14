# Round 37, track census: involution screen, second batch, and export of large groups for the compiled scanner
# experiments/round37_census_scan.c (C2 is decided by the 3D4(2) quotient of batch 1; only C1 remains).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2500m experiments/round37_census_invscreen_run2.g < /dev/null'
# Export format (file OUT): line 1 "n ngens"; ngens lines of images (0-based); "k7"; k7 lines (order-7 class reps);
# "k2"; k2 lines "classsize" followed by a line with the involution class representative (GAP may insert
# backslash-newline line continuations, which the scanner removes).  Suz, Co2, Fi22 are too large for the GAP loop
# (about 1 h, 0.5 h, 2.5 h per census group); they were screened with the compiled scanner on these exports
# (results/round37_census_screen.txt sections 4 and 8).
Read("experiments/round37_census_invscreen.g");
C1 := function(S, nm, pp) return Screen(S, "C1", nm, 3, 11, 4, pp); end;;
C1(MathieuGroup(23), "M23", fail);
C1(MathieuGroup(24), "M24", fail);
Export := function(S, pp, out)
  local n, gens, img, g, s;
  n := LargestMovedPoint(S); gens := GeneratorsOfGroup(S);
  img := g -> JoinStringsWithSeparator(List([1..n], i -> String(i^g - 1)), " ");
  PrintTo(out, n, " ", Length(gens), "\n");
  for g in gens do AppendTo(out, img(g), "\n"); od;
  AppendTo(out, Length(pp[1]), "\n");
  for g in pp[1] do AppendTo(out, img(g), "\n"); od;
  AppendTo(out, Length(pp[2]), "\n");
  for s in pp[2] do AppendTo(out, Size(S) / Size(Centralizer(S, s)), "\n", img(s), "\n"); od;
end;;
D := "/tmp/claude-0/s/481689775154/scratchpad/census37/";
S := Prim(819, 211341312);; Export(S, ClassData(S, "3D4(2)"), Concatenation(D, "exp_3D4_2.txt")); Print("exported 3D4(2)\n");
S := Prim(276, 495766656000);; Export(S, ClassData(S, "Co3"), Concatenation(D, "exp_Co3.txt")); Print("exported Co3\n");
S := Prim(1782, 448345497600);; Export(S, ClassData(S, "Suz"), Concatenation(D, "exp_Suz.txt")); Print("exported Suz\n");
S := Prim(2300, 42305421312000);; Export(S, ClassData(S, "Co2"), Concatenation(D, "exp_Co2.txt")); Print("exported Co2\n");
S := Prim(3510, 64561751654400);; Export(S, ClassData(S, "Fi22"), Concatenation(D, "exp_Fi22.txt")); Print("exported Fi22\n");
QUIT;
