# Round 35, track family: Theorem E computations on L = K/<u0^5> = <b,a | a^2, u0^5, v0^2> (report section 4).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g experiments/round35_family_L.g < /dev/null'
F := FreeGroup("b","a");; b := F.1;; a := F.2;;
x := b^-2;; y := b*a;;
u := x*y^3;; v := y^-3*x^-1*y^-3*x^-1*y^-1;;
W := x*y*x^-1*y^-3*x^-1*y^-3*x^-1*y*x*y^3;;
Print("check: ", u^5*v^2, "\n");
rels := [a^2, u^5, v^2];;
ct := CosetTableFromGensAndRels([b,a], rels, [] : max := 4000000, silent := true);;
if ct = fail then Print("L: enumeration over 1 failed\n"); else Print("|L| = ", Length(ct[1]), "\n"); fi;
ct := CosetTableFromGensAndRels([b,a], rels, [b] : max := 4000000, silent := true);;
if ct = fail then Print("L: enumeration over <b> failed\n"); else Print("[L:<b>] = ", Length(ct[1]), "\n"); fi;
for k in [1,2,3,5,7,9,10,11,13,15,20] do
  ct := CosetTableFromGensAndRels([b,a], Concatenation(rels,[b^k]), [] : max := 2000000, silent := true);;
  if ct = fail then Print("L/<<b^", k, ">>: failed\n"); else Print("L/<<b^", k, ">> order ", Length(ct[1]), "\n"); fi;
od;
QUIT;
