# Round 44 twfam: independent GAP check of certificates/round44_twfam_hp0_fill.txt (points shifted to 1..15).
# GAP permutations act on the right, products read left to right, as in the certificate.
PX := PermList([1,2,3,11,5,6,12,8,9,13,4,0,10,14,7] + 1);;
PY := PermList([9,1,10,4,3,5,7,6,8,0,2,11,12,14,13] + 1);;
ev := function(w)
  local g, ch;
  g := ();
  for ch in w do
    if ch = 'x' then g := g * PX; elif ch = 'X' then g := g * PX^-1;
    elif ch = 'y' then g := g * PY; elif ch = 'Y' then g := g * PY^-1; fi;
  od;
  return g;
end;;
P1 := ev("xxxyxxyxxy");; P2 := ev("xxyxxxyxxy");;
C := ev("YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx");;
Print("X^5 = 1: ", IsOne(PX^5), "  Y^2 = 1: ", IsOne(PY^2), "\n");
Print("1^P1 = 1: ", 1^P1 = 1, "  1^P2 = 1: ", 1^P2 = 1, "\n");
Print("fixed points of C on [1..15]: ", Filtered([1..15], i -> i^C = i), "\n");
Print("cycle type of C: ", CycleLengths(C, [1..15]), "\n");
G := Group(PX, PY);;
Print("|<X,Y>| = ", Size(G), ", transitive: ", IsTransitive(G, [1..15]), "\n");
QUIT;
