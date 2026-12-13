# Round 32 (levels): low-index subgroups of the flip cokernels M_3(A), M_3(B) of L24_53 (candidates A, B).
# Prints, for each index n, the number of conjugacy classes of subgroups of index n and the number whose
# permutation image (action on cosets) is NON-abelian, i.e. a transitive degree-n quotient with c <> 1
# (M_3' = <<c>>, Round 29 Lemma D1).  Output is appended to the file OUTFILE after every index.
# Usage: sed 's#OUTFILE#path#; s#NMIN#2#; s#NMAX#14#' round32_levels_lowindex.g > run.g ; gap -q -o 2g run.g < /dev/null
# (Round 32 runs: NMIN = 2, NMAX = 14 (first version of this file, one case after the other), then NMIN = 15, NMAX = 19, stopped by hand during index 18.)
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
wd := function(s) local w, ch; w := One(F);
  for ch in s do
    if ch = 'x' then w := w*a; elif ch = 'X' then w := w*a^-1;
    elif ch = 'y' then w := w*b; elif ch = 'Y' then w := w*b^-1; fi;
  od; return w; end;;
cases := [["A", "XYYXyxyXYxyxYXXYxyXyxYxy", "Y"], ["B", "xyXyxYxyXYYXyxyXYxyxYXXY", "X"]];;
groups := List(cases, cs -> F / [wd(Concatenation(cs[2], cs[3])), wd(cs[3])^3]);;
for n in [NMIN..NMAX] do
  for i in [1..Length(cases)] do
    G := groups[i];;
    L := LowIndexSubgroupsFpGroup(G, n);;
    L := Filtered(L, H -> Index(G, H) = n);;
    na := Number(L, H -> not IsAbelian(Image(FactorCosetAction(G, H))));;
    AppendTo("OUTFILE", cases[i][1], " index ", n, ": classes ", Length(L), ", non-abelian images ", na, "\n");
  od;
od;
QUIT;
