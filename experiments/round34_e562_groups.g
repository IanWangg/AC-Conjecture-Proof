# Round 34, track e562: group computations for the family E(n) = (x^n y x^(1-n) y, W), W = xyXYYYXYYYXyxyyy.
# Usage: gap -q -o 2g experiments/round34_e562_groups.g < /dev/null   (about 2 minutes)
# Part 1 (P_n): E(n) trivial <=> P_n = <b,a | b^(2n-1), a^2, W(b^-2, b a)> trivial (report section 7).
F := FreeGroup("b","a");; b := F.1;; a := F.2;;
x := b^-2;; y := b*a;;
W := x*y*x^-1*y^-3*x^-1*y^-3*x^-1*y*x*y^3;;
for n in [2..40] do
  m := 2*n-1;;
  ct := CosetTableFromGensAndRels([b,a], [b^m, a^2, W], [] : max := 2000000, silent := true);;
  if ct = fail then Print("n=", n, " m=", m, " m mod 5=", m mod 5, " : |P_n| enumeration failed (2e6)\n");
  else Print("n=", n, " m=", m, " m mod 5=", m mod 5, " : |P_n| = ", Length(ct[1]), "\n"); fi;
od;
# Part 2: K = <b,a | a^2, W(b^-2, b a)> and its quotients K/<<b^k>>, transitive quotients of degree <= 16.
W := x*y*x^-1*y^-3*x^-1*y^-3*x^-1*y*x*y^3;;
Print("W(b^-2,ba) = ", W, "\n");
w := b^-1*a*b^2*a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b^2*a*b^-1*a*b*a*b*a;;
K := F / [a^2, W];;
Print("K abelian invariants: ", AbelianInvariants(K), "\n");
for k in [1,2,3,4,5,6,7,8,9,10,15,20,30] do
  ct := CosetTableFromGensAndRels([b,a], [a^2, W, b^k], [] : max := 2000000, silent := true);;
  if ct = fail then Print("K/<<b^", k, ">>: enumeration failed\n"); else Print("K/<<b^", k, ">> order ", Length(ct[1]), "\n"); fi;
od;
ct := CosetTableFromGensAndRels([b,a], [a^2, W], [] : max := 2000000, silent := true);;
if ct = fail then Print("K: enumeration over trivial subgroup failed\n"); else Print("K order ", Length(ct[1]), "\n"); fi;
ct := CosetTableFromGensAndRels([b,a], [a^2, W], [b] : max := 2000000, silent := true);;
if ct = fail then Print("K: enumeration over <b> failed\n"); else Print("[K:<b>] = ", Length(ct[1]), "\n"); fi;
K := F / [a^2, W];;
L := LowIndexSubgroupsFpGroup(K, 16);;
Print("low index subgroups up to 16: ", Length(L), "\n");
res := [];
for H in L do
  hom := FactorCosetAction(K, H);;
  I := Image(hom);;
  ob := Order(Image(hom, K.1));;
  b10c := IsCentral(I, Subgroup(I, [Image(hom, K.1)^10]));;
  b5c := IsCentral(I, Subgroup(I, [Image(hom, K.1)^5]));;
  Add(res, [Index(K,H), Size(I), ob, b5c, b10c]);
od;
Print(Collected(res), "\n");
# Part 3: degree-6 permutation images of E(3) (x of order 5; used for Lean E_nontrivial).
F2 := FreeGroup("x","y");; x := F2.1;; y := F2.2;;
W2 := x*y*x^-1*y^-3*x^-1*y^-3*x^-1*y*x*y^3;;
G := F2 / [x^3*y*x^-2*y, W2];;
L := LowIndexSubgroupsFpGroup(G, 6);;
for H in L do
  if Index(G,H) = 6 then
    hom := FactorCosetAction(G, H);;
    px := Image(hom, G.1);; py := Image(hom, G.2);;
    Print("index 6: |image| = ", Size(Image(hom)), " x -> ", px, " (order ", Order(px), ")  y -> ", py, " (order ", Order(py), ")\n");
  fi;
od;
QUIT;
