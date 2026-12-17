# Round 55 twfam: Theorem C's side-2 condition for survivor 3 (t2 = XXYXYXXYxyxyxxyxyxY) in E_psi = Gbar5/[Gbar5, ker psi]
# for every epimorphism psi of Gbar5/H2 onto a simple group S in LIST.  E_psi is the largest quotient of Gt2 = Gbar5/[Gbar5,H2]
# that is a central extension of S through psi (order |S| * |K/[Gbar5,K]|, and 0 -> M(S) -> K/[Gbar5,K] -> Z/10 -> 0).
# The row (eps3, k, e2) needs D^eps3 r^k ~ C^e2 in Gt2, hence in E_psi.
# usage (from the repository root): gap -q -o 4g experiments/round55_twfam_epsi.g < /dev/null  (prepend S3WORDS := "experiments/round55_twfam_s3words.g";; LIST := [AlternatingGroup(6), PSL(2,11)];;)
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
Read(S3WORDS);
G5 := F / [a^5, b^2];;
K := F / [a^5, b^2, r];;
for S in LIST do
  for f in GQuotients(K, S) do
    A := Image(f, K.1);; B := Image(f, K.2);;
    hom := GroupHomomorphismByImages(G5, S, GeneratorsOfGroup(G5), [A, B]);;
    Ker := Kernel(hom);;
    gens := List(GeneratorsOfGroup(Ker), UnderlyingElement);;
    rels := Concatenation([a^5, b^2], List(gens, s -> Comm(a, s)), List(gens, s -> Comm(b, s)));;
    Epsi := F / rels;;
    nE := Size(Epsi);;
    iso := IsomorphismPermGroup(Epsi);; Pgrp := Image(iso);;
    ev := w -> Image(iso, MappedWord(w, [a, b], GeneratorsOfGroup(Epsi)));;
    rr := ev(r);;
    Print(StructureDescription(S), ": |ker| gens ", Length(gens), ", |E_psi| = ", nE, ", order of r in E_psi = ", Order(rr),
          ", r central: ", ForAll(GeneratorsOfGroup(Pgrp), g -> g*rr = rr*g), "\n");
    for row in ROWS do
      U := ev(row[2])^row[3] * rr^row[4];; V := ev(Cw)^row[5];;
      Print("   ", row[1], " (eps3,k,e2)=(", row[3], ",", row[4], ",", row[5], "): conjugate in E_psi: ", IsConjugate(Pgrp, U, V),
            "; D~C^e2 in E_psi without r^k: ", IsConjugate(Pgrp, ev(row[2])^row[3], V), "\n");
    od;
  od;
od;
QUIT;
