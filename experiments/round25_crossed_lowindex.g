# Round 25, track `crossed`: low-index (finite quotient) checks.  Run: gap -q -b experiments/round25_crossed_lowindex.g
# Convention: comm(u,v) = u v u^-1 v^-1 (NOT GAP's Comm).
comm := function(u,v) return u*v*u^-1*v^-1; end;;
#
# Part 1. The group G_w = <x,y,w | r1 = y^-1 w^4 y, w = r2 [y^-1 w^2 y, x]> describing F(x,y,z)/<<u1,u3>>
# for the explicit E3 realization (research/round-25-crossed.md, Section 6.2); w is nontrivial.
F := FreeGroup("x","y","w");; x := F.1;; y := F.2;; w := F.3;;
r1 := comm(x,comm(x,y^-1))^2*y*comm(y^-1,x)*y^-1;;
r2 := comm(x,comm(comm(y^-1,x),x));;
u := y^-1*w^2*y;;
G := F/[r1^-1*y^-1*w^4*y, w^-1*r2*comm(u,x)];;
Print("G_w abelian invariants: ", AbelianInvariants(G), "\n");
L := LowIndexSubgroupsFpGroup(G, 7);;
bad := Filtered(L, U -> not G.3 in U);;
Print("G_w: subgroups of index <= 7: ", Length(L), "; not containing w: ", Length(bad), "\n");
#
# Part 2. H = F(x,y,z)/<<s1,s2>>, s1 = z^-2 q c q^-1, s2 = [x,z^-1]; is z e conjugate to z^{+-1}?
F3 := FreeGroup("x","y","z");; X := F3.1;; Y := F3.2;; Z := F3.3;;
c := comm(X,Y);; q := Y^-1*c*Y;; p := (X*Y^-1)*c^-1*(X*Y^-1)^-1;; e := q*p;;
s1 := Z^-2*q*c*q^-1;; s2 := X*Z^-1*X^-1*Z;;
H := F3/[s1,s2];;
hom := GroupHomomorphismByImages(F3, H, [X,Y,Z], GeneratorsOfGroup(H));;
LH := LowIndexSubgroupsFpGroup(H, 6);;
ne := 0;; nonconj := 0;;
for U in LH do
  act := FactorCosetAction(H, U);
  Gim := Image(act);
  iz := Image(act, Image(hom, Z)); ize := Image(act, Image(hom, Z*e));
  if Image(act, Image(hom, e)) <> () then ne := ne + 1; fi;
  if not (IsConjugate(Gim, iz, ize) or IsConjugate(Gim, iz^-1, ize)) then nonconj := nonconj + 1; fi;
od;
Print("H: subgroups of index <= 6: ", Length(LH), "; e nontrivial in ", ne,
      " coset actions; z e not conjugate to z^{+-1} in ", nonconj, " of them\n");
QUIT;
