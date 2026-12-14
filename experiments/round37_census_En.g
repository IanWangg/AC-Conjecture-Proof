# Round 37, track census: which E(n), 4 <= n <= 20, present the trivial group? (Theorem E question 3)
# E(n) = <x,y | x^n y x^(1-n) y, W>, W = xyXYYYXYYYXyxyyy.  E(n)^ab = 1, so index 1 over <x> means E(n) = 1.
# Second route: L/<<b^k>> = 1 with k = 2n-1 implies E(n) = 1 (R35 section 4).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g experiments/round37_census_En.g < /dev/null'
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W := x*y*x^-1*y^-3*x^-1*y^-3*x^-1*y*x*y^3;;
for n in [3..20] do
  rels := [x^n*y*x^(1-n)*y, W];;
  t := Runtime();;
  ct := CosetTableFromGensAndRels([x,y], rels, [x] : max := 3000000, silent := true);;
  if ct = fail then Print("E(", n, ") 2n-1=", 2*n-1, " over <x>: failed (3e6)  ", Runtime()-t, " ms\n");
  else Print("E(", n, ") 2n-1=", 2*n-1, " over <x>: index ", Length(ct[1]), "  ", Runtime()-t, " ms\n"); fi;
od;
F2 := FreeGroup("b","a");; b := F2.1;; a := F2.2;;
xx := b^-2;; yy := b*a;;
u := xx*yy^3;; v := yy^-3*xx^-1*yy^-3*xx^-1*yy^-1;;
relsL := [a^2, u^5, v^2];;
for n in [3..20] do
  k := 2*n-1;;
  t := Runtime();;
  ct := CosetTableFromGensAndRels([b,a], Concatenation(relsL,[b^k]), [] : max := 3000000, silent := true);;
  if ct = fail then Print("L/<<b^", k, ">> (n=", n, "): failed (3e6)  ", Runtime()-t, " ms\n");
  else Print("L/<<b^", k, ">> (n=", n, "): order ", Length(ct[1]), "  ", Runtime()-t, " ms\n"); fi;
od;
QUIT;
