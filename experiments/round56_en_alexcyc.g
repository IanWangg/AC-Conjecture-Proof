# Round 56, track en: abelian invariants of the kernels of Gbar_{W1} -> Z/n and G_{W1} -> Z/n (x -> c^3, y -> c^-2).
# Run: gap -q -o 2g experiments/round56_en_alexcyc.g < /dev/null   (second check of round56_en_alex.py)
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
w2f := function(w) local r, ch; r := One(F); for ch in w do
  if ch='x' then r:=r*x; elif ch='X' then r:=r*x^-1; elif ch='y' then r:=r*y; else r:=r*y^-1; fi; od; return r; end;;
Gb := F / [w2f("xxxxxxxxyXXXXXXXyyyxyyyxYXYYY"), w2f("XXXXXXXXYxxxxxxxYYYXYYYXyxyyy")];;
G1 := F / [w2f("xxxxxxxxyXXXXXXXyyyxyyyxYXYYY")];;
for pr in [["Gbar_W1", Gb], ["G_W1", G1]] do
  Print(pr[1], " ab ", AbelianInvariants(pr[2]), "\n");
  for n in [2..12] do
    C := CyclicGroup(IsPermGroup, n);; c := GeneratorsOfGroup(C)[1];;
    hom := GroupHomomorphismByImages(pr[2], C, GeneratorsOfGroup(pr[2]), [c^3, c^-2]);;
    K := Kernel(hom);;
    Print("  n=", n, " index ", Index(pr[2], K), " K_ab ", AbelianInvariants(K), "\n");
  od;
od;
QUIT;
