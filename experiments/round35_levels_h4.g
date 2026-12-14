# Round 35 levels: facts about H_m = <p,q | p^2 q p^-2 q^-2, (p^-1 q)^m>, the local group of the
# BG coordinate u' and of the 8 root coordinates (research/round-35-levels.md, sections 2.3-2.4).
# Run: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g experiments/round35_levels_h4.g < /dev/null'
F := FreeGroup("p","q"); p := F.1; q := F.2;
rels4 := [p^2*q*p^-2*q^-2, (p^-1*q)^4];
G := F/rels4;
Print("H_4^ab = ", AbelianInvariants(G), "\n");
# quotients H_4/<<q^N>>
for N in [3, 7, 9, 15, 21, 27] do
  Print("|H_4/<<q^", N, ">>| = ", Size(F/Concatenation(rels4, [q^N])), "\n");
od;
# kernels of H_4 -> H_4/<<q^3>> and H_4 -> H_4/<<q^9>>: abelian invariants
for N in [3, 9] do
  Q := F/Concatenation(rels4, [q^N]);
  iso := IsomorphismPermGroup(Q); P := Image(iso);
  hom := GroupHomomorphismByImagesNC(G, P, GeneratorsOfGroup(G), List(GeneratorsOfGroup(Q), g -> Image(iso, g)));
  K := Kernel(hom);
  Print("kernel of H_4 -> H_4/<<q^", N, ">>: index ", Index(G, K), ", abelian invariants ", AbelianInvariants(K), "\n");
od;
L := DerivedSubgroup(G);
Print("L_4 = H_4': index ", Index(G, L), ", abelian invariants ", AbelianInvariants(L), "\n");
lis := LowIndexSubgroupsFpGroup(G, 12);
Print("subgroups of index <= 12: ", Length(lis), "; indices ", List(lis, S -> Index(G, S)),
      "; abelian invariants ", List(lis, AbelianInvariants), "\n");
# derived series of H_4/<<q^3>> and H_6/<<q^3>>
for m in [4, 6] do
  Q := F/[p^2*q*p^-2*q^-2, (p^-1*q)^m, q^3];
  P := Image(IsomorphismPermGroup(Q));
  Print("H_", m, "/<<q^3>>: order ", Size(P), ", derived series sizes ", List(DerivedSeriesOfGroup(P), Size),
        ", ", StructureDescription(P), "\n");
od;
# orders in H_2, H_3
for m in [2, 3] do
  Q := F/[p^2*q*p^-2*q^-2, (p^-1*q)^m];
  P := Image(IsomorphismPermGroup(Q));
  Print("|H_", m, "| = ", Size(P), ", ord p = ", Order(Image(IsomorphismPermGroup(Q), Q.1)),
        ", ord q = ", Order(Image(IsomorphismPermGroup(Q), Q.2)), "\n");
od;
# Proposition 2.5 (Tietze check): H_m = (BS(1,2) * Z/m)/<<t^-1 (q c^-1)^2>>
F3 := FreeGroup("q","t","c"); q3 := F3.1; t3 := F3.2; c3 := F3.3;
for m in [2, 3] do
  Print("Prop 2.5 presentation, m=", m, ": order ", Size(F3/[t3*q3*t3^-1*q3^-2, c3^m, t3^-1*(q3*c3^-1)^2]), "\n");
od;
Print("Prop 2.5 presentation, m=4 with q^9: order ", Size(F3/[t3*q3*t3^-1*q3^-2, c3^4, t3^-1*(q3*c3^-1)^2, q3^9]), "\n");
# index-2 subgroup H_4^+ = <q, q', t | t q t^-1 = q^2, t q' t^-1 = q'^2, (t^-1 q' q)^2>
F4 := FreeGroup("q","r","t"); q4 := F4.1; r4 := F4.2; t4 := F4.3;
base := [t4*q4*t4^-1*q4^-2, t4*r4*t4^-1*r4^-2, (t4^-1*r4*q4)^2];
Print("|H4+/<<q^9,q'^9>>| = ", Size(F4/Concatenation(base, [q4^9, r4^9])), " (expect 486)\n");
Print("|H4+/<<q^3,q'^3>>| = ", Size(F4/Concatenation(base, [q4^3, r4^3])), " (expect 54)\n");
QUIT;
