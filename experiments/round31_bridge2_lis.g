# round31_bridge2_lis.g -- Round 31, track bridge2.  For every class word W (one per line of the input file,
# letters x X y Y), list all transitive permutation representations of G_W = <x, y | W> of degree 3..NMAX
# (LowIndexSubgroupsFpGroup up to conjugacy, action on the cosets), as lines "W n img(x) img(y)" with
# 0-based images (i -> i^g, GAP's right action, i.e. letters applied left to right).
# Usage: gap -q -o 2g round31_bridge2_lis.g with INFILE, OUTFILE, NMAX bound before reading this file,
#   e.g.  echo 'INFILE:="cls.txt";; OUTFILE:="cls.lis";; NMAX:=10;; Read("round31_bridge2_lis.g");' | gap -q -o 2g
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
  G := F/[wordof(s)];;
  L := LowIndexSubgroupsFpGroup(G, NMAX);;
  for H in L do
    n := Index(G, H);
    if n < 3 then continue; fi;
    hom := FactorCosetAction(G, H);;
    px := Image(hom, G.1);; py := Image(hom, G.2);;
    AppendTo(out, s, " ", n);
    for i in [1..n] do AppendTo(out, " ", i^px - 1); od;
    for i in [1..n] do AppendTo(out, " ", i^py - 1); od;
    AppendTo(out, "\n");
  od;
od;
CloseStream(out);
QUIT;
