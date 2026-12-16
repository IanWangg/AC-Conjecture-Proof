# Round 53 en §1.6 item 6 (research/round-53-en.md): torus quotients of <x, y | W1, R_k>, W1 = xxxxxxxxyXXXXXXXyyyxyyyxYXYYY,
# R_k = x^k y X^(k-1) y = x^(2k-1) (X^(k-1) y)^2, so x^(2k-1) is central in <x, y | R_k>.
# usage: gap -q -o 1g experiments/round53_en_quot.g < /dev/null
F := FreeGroup("x","y");; x:=F.1;; y:=F.2;;
wrd := function(s) local r, c; r := One(F); for c in s do if c='x' then r:=r*x; elif c='X' then r:=r*x^-1; elif c='y' then r:=r*y; elif c='Y' then r:=r*y^-1; fi; od; return r; end;;
W1 := wrd("xxxxxxxxyXXXXXXXyyyxyyyxYXYYY");; R3 := wrd("xxxyXXy");;
Print("R3 = x^5 (X^2 y)^2 in F: ", R3 = x^5*(x^-2*y)^2, "\n");
Print("order of <x,y | W1, R3, x^5, (X^2y)^2> = ", Size(F/[W1, R3, x^5, (x^-2*y)^2]), "\n");
Print("abelian invariants of <x,y | W1, R3>: ", AbelianInvariants(F/[W1, R3]), "\n");
# => x^5 central in <W1,R3> with trivial quotient, so <W1,R3> is cyclic and perfect, hence trivial.
for k in [3, 4] do
  G := F/[W1, x^k*y*x^-(k-1)*y, x^(2*k-1), (x^-(k-1)*y)^2];;
  Print("k = ", k, ": indices of the subgroups of index <= 12: ", List(LowIndexSubgroupsFpGroup(G, 12), U -> Index(G, U)), "\n");
od;
QUIT;
