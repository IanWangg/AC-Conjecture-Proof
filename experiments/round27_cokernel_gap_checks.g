# Round 27 (cokernel track): GAP sanity checks of the modulus lemma, Theorem V and Theorem W.
# Usage: nice -n 10 timeout 1500 gap -q -o 2g experiments/round27_cokernel_gap_checks.g < /dev/null
# (run with ulimit -v 3000000).  Output: results/round27_cokernel_gap_checks.txt
CosetTableDefaultMaxLimit := 1000000;;
BreakOnError := false;;
F := FreeGroup("x", "y");; x := F.1;; y := F.2;;
c := x^-1*y^-1*x*y;;
Cp := c^3*x^-1*y^2;;                 # C' (cokernel BS(3,4), base c)
r2 := x^-1*y^3*x*y^-4;;              # M3 coordinate (cokernel BS(3,4), base y)
b := x*y*x*y^-1*x^-1*y^-1;;          # ev (1,-1)
a := x^3*y^-4;;                      # ev (3,-4)
cR := y^-1*x^3*y*x^-4;;              # ev (-1,0)
r1 := x^-1*y^2*x*y^-3;;              # BS(2,3) coordinate of P1, P2
P1b := y^-1*x^2*y*x^-3;; P2b := x^-3*y^-1*x^2*y^-1;;
report := function(name, rels)
  local G, n, s;
  G := F / rels;
  n := Size(G);
  if n = infinity then
    Print(name, " : infinite, abelian invariants ", AbelianInvariants(G), "\n");
  else
    s := Image(IsomorphismPermGroup(G));
    Print(name, " : order ", n, ", derived length ", DerivedLength(s),
          ", abelian invariants ", AbelianInvariants(G), "\n");
  fi;
end;;
Print("# Theorem V, case 2e_x+e_y != 0 (coordinate C')\n");
report("<C', b^2>", [Cp, b^2]);
report("<C', b^3>", [Cp, b^3]);
report("<C', cR>", [Cp, cR]);
Print("# Theorem V, case e_x != 0 (coordinate r2)\n");
report("<r2, b^2>", [r2, b^2]);
report("<r2, b^3>", [r2, b^3]);
report("<r2, a^2>", [r2, a^2]);
Print("# Theorem W instances (elliptic images)\n");
u := x*y^-2;;
w1 := (u^2)^-1*y^-1*u^2*y;;          # alpha([x^2,y]), alpha: x -> x y^-2; = conj of c^2 mod C'
G := F/[Cp, w1];; H := Subgroup(G, [G.2]);;
Print("<C', [(xy^-2)^2, y]> : index of <y> = ", Index(G, H), ", abelian invariants ", AbelianInvariants(G), "  (predicted: Z, c = 1)\n");
w2 := x^-1*y^-3*x*y^3;;              # [x, y^3] = y^-1 mod r2
G := F/[r2, w2];; H := Subgroup(G, [G.1]);;
Print("<r2, [x,y^3]> : index of <x> = ", Index(G, H), ", abelian invariants ", AbelianInvariants(G), "  (predicted: Z, y = 1)\n");
G := F/[r2, w2^2];; H := Subgroup(G, [G.1]);;
Print("<r2, [x,y^3]^2> : index of <x> = ", Index(G, H), ", abelian invariants ", AbelianInvariants(G), "  (predicted: y^2 = 1 => y = 1)\n");
Print("# P1, P2: trivial groups; BS(2,3) coordinate with torsion of x\n");
report("<P1>", [r1, P1b]);
report("<P2>", [r1, P2b]);
report("<r1, x^2>", [r1, x^2]);
report("<r1, x^3>", [r1, x^3]);
report("<r1, (xy)^2>", [r1, (x*y)^2]);
QUIT;
