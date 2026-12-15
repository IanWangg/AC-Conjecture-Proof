# Round 44, track en: H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4>, its largest solvable quotient Q = H4/<<q^9>> (order 972, R35) and
# the kernel K9 (research/round-44-en.md, section 2.2).  ord q = 9 <=> H4 = Q <=> K9 = 1.  Prints a TzGoGo presentation of K9.
# usage: gap -q -o 2g experiments/round44_en_h4k9.g < /dev/null
F := FreeGroup("p","q");; p := F.1;; q := F.2;;
G := F/[p^2*q*p^-2*q^-2, (p^-1*q)^4];;
H := F/[p^2*q*p^-2*q^-2, (p^-1*q)^4, q^9];;
Print("order of H4/<<q^9>>: ", Size(H), "; order of the image of q: ", Order(H.2), "\n");
epi := GroupHomomorphismByImages(G, H, GeneratorsOfGroup(G), GeneratorsOfGroup(H));;
K := Kernel(epi);;
Print("index of K9: ", Index(G, K), "\n");
P := PresentationSubgroup(G, K);;
Print("K9 Reidemeister-Schreier presentation: ", Length(GeneratorsOfPresentation(P)), " generators, ", Length(RelatorsOfFpGroup(FpGroupPresentation(P))), " relators\n");
TzOptions(P).printLevel := 0;;
TzGoGo(P);;
KK := FpGroupPresentation(P);;
Print("after TzGoGo: ", Length(GeneratorsOfGroup(KK)), " generators, ", Length(RelatorsOfFpGroup(KK)), " relators\n");
Print("abelian invariants of K9: ", AbelianInvariants(KK), "\n");
Print("relator lengths (sorted): ", SortedList(List(RelatorsOfFpGroup(KK), Length)), "\n");
