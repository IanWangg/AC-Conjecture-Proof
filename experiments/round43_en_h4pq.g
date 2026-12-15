# Round 43, track en (research/round-43-en.md, section 2.2): H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4>.
# Abelianisation, the index-4 normal subgroup K = H4' (contains q), its own presentation
# K2 = <a, b | T a T^-1 = a^4, T b T^-1 = b^4>, T = b^2 a^2 b a (a = q, b = p q p^-1; Round 40, section 4.2),
# and the largest 3-quotients of K2 by p-quotient (classes 1..14).
# usage: gap -q -o 2g experiments/round43_en_h4pq.g < /dev/null
F := FreeGroup("p","q");; p := F.1;; q := F.2;;
H := F / [p^2*q*p^-2*q^-2, (p^-1*q)^4];;
Print("H4 abelian invariants ", AbelianInvariants(H), "\n");
L := LowIndexSubgroupsFpGroup(H, 4);;
K := First(L, U -> Index(H, U) = 4 and IsNormal(H, U));;
Print("index-4 normal subgroup found: ", K <> fail, "; contains q: ", H.2 in K, "\n");
iso := IsomorphismFpGroup(K);;
KK := Range(iso);;
Print("K: ", Length(GeneratorsOfGroup(KK)), " generators, relator lengths ", List(RelatorsOfFpGroup(KK), Length), "\n");
Print("K abelian invariants ", AbelianInvariants(KK), "\n");
G := FreeGroup("a","b");; a := G.1;; b := G.2;;
T := b^2*a^2*b*a;;
K2 := G / [T*a*T^-1*a^-4, T*b*T^-1*b^-4];;
Print("K2 abelian invariants ", AbelianInvariants(K2), "\n");
for c in [1..14] do
  hom := EpimorphismPGroup(K2, 3, c);;
  P := Image(hom);;
  Print("class ", c, ": |P| = 3^", Length(Factors(Size(P))), ", ord(a) = ", Order(Image(hom, K2.1)),
        ", ord(b) = ", Order(Image(hom, K2.2)), ", ord(T) = ", Order(Image(hom, K2.2^2*K2.1^2*K2.2*K2.1)), "\n");
od;
QUIT;
