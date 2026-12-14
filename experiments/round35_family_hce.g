# Round 35, track family: coset enumeration of H for C1 = (4,3,7,4), C2 = (5,2,7,6) over <x> and <y> (max 12,000,000 cosets).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g experiments/round35_family_hce.g < /dev/null'
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
for c in [ [4,3,7,4], [5,2,7,6] ] do
  a:=c[1];; b:=c[2];; cc:=c[3];; d:=c[4];; p:=a+b;; q:=cc+d;;
  rels := [x^p, y^q, (x^-b*y)^2, (y^-d*x)^2];;
  for sub in [ [x], [y] ] do
    t := Runtime();;
    ct := CosetTableFromGensAndRels([x,y], rels, sub : max := 12000000, silent := true);;
    if ct = fail then Print(c, " over ", sub, ": failed (12e6) ", Runtime()-t, " ms\n");
    else Print(c, " over ", sub, ": index ", Length(ct[1]), " ", Runtime()-t, " ms\n"); fi;
  od;
od;
QUIT;
