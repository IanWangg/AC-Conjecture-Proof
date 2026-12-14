# Round 38, track census, Theorem E: is b^10 = 1 in L?  (If b has order 2^i 5^j in L, then <b^m> = 1 is normal
# for m = ord(b) and the triviality half of Theorem E follows from the reduction of round 37 section 3.)
# Test: U = preimage of <image of b> = C5 under L -> PSL(2,11) (index 132, b in U); nilpotent quotients
# U/gamma_{c+1}(U) by the nq package; the image of b^10 (and of b^5, b^2) there.
# Usage: gap -q -o 2g experiments/round38_census_Lnq.g < /dev/null
if not IsBound(NQCLASS) then NQCLASS := 4; fi;   # maximal nilpotency class (class 5 did not finish in 420 s)
LoadPackage("nq");;
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
S := PSL(2, 11);; hom := GQuotients(L, S)[1];;
U := PreImage(hom, Subgroup(S, [Image(hom, L.2)]));;
Print("index of U: ", Index(L, U), ", b in U: ", L.2 in U, "\n");
iso2 := IsomorphismFpGroup(U);; P2 := Image(iso2);; simp := IsomorphismSimplifiedFpGroup(P2);;
phi := CompositionMapping(simp, iso2);;
P := Image(phi);;
Print("simplified presentation of U: ", Length(GeneratorsOfGroup(P)), " generators, ", Length(RelatorsOfFpGroup(P)),
      " relators; abelian invariants ", AbelianInvariants(P), "\n");
for c in [1 .. NQCLASS] do
  t0 := Runtime();
  nqe := NqEpimorphismNilpotentQuotient(P, c);;
  N := Image(nqe);;
  bb := Image(nqe, Image(phi, L.2));;
  Print("class ", c, ": nilpotent quotient of Hirsch length ", HirschLength(N), ", torsion subgroup finite: ",
        IsFinite(TorsionSubgroup(N)), "; order of the image of b: ", Order(bb),
        "; b^10 trivial: ", IsOne(bb^10), " (", Int((Runtime() - t0) / 1000), " s)\n");
od;
QUIT;
