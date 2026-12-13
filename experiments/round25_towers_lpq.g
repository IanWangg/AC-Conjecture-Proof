# Round 25 (towers track): permutation representations of the lower exponent-p central quotients
# F/lambda_{c+1}(F) of F = F(x,y) (GAP EpimorphismPGroup), images of x and y, for (p,c) with
# p = 2, c <= 3 and p = 3, c <= 2 (larger cases: (2,4) has order 2^18 and (3,3) order 3^10; the
# permutation-representation step for those used > 2.5 GB and was not run).  Output files
# results/round25_towers_lpq_<p>_<c>.txt: two lines, images of 1..d under a and b (1-based), read by
# experiments/round25_towers_fgbfs.cpp (spec "perm FILE").  SmallerDegreePermutationRepresentation
# is randomized, so the permutations may differ between runs; the marked groups (and all distances)
# do not.  Run from the repository root:  gap -q experiments/round25_towers_lpq.g
F := FreeGroup("x","y");
for pc in [[2,1],[2,2],[2,3],[3,1],[3,2]] do
  p := pc[1]; c := pc[2];
  epi := EpimorphismPGroup(F, p, c);
  G := Image(epi);
  Print("p=", p, " c=", c, " order=", p, "^", Length(Factors(Size(G))), "\n");
  iso := IsomorphismPermGroup(G);
  H := Image(iso);
  iso2 := SmallerDegreePermutationRepresentation(H);
  a := Image(iso2, Image(iso, Image(epi, F.1)));
  b := Image(iso2, Image(iso, Image(epi, F.2)));
  d := Maximum(LargestMovedPoint([a,b]), 1);
  PrintTo(Concatenation("results/round25_towers_lpq_", String(p), "_", String(c), ".txt"),
    JoinStringsWithSeparator(List(ListPerm(a, d), String), " "), "\n",
    JoinStringsWithSeparator(List(ListPerm(b, d), String), " "), "\n");
od;
QUIT;
