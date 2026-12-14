# Round 39 census: the action of L = <a,b | a^2, u^5, v^2> on the 330 cosets of U = preimage of <abar> under
# L ->> PSL(2,11) (U contains a and b^5).  Writes "N", "PA", "PB" (1-based image lists; point 1 = U) for
# experiments/round39_census_rsproof.py.
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
S := PSL(2, 11);; hom := GQuotients(L, S)[1];;
U := PreImage(hom, Subgroup(S, [Image(hom, L.1)]));;
act := FactorCosetAction(L, U);;
pa := Image(act, L.1);; pb := Image(act, L.2);;
n := Index(L, U);;
Assert(0, 1^pa = 1 and 1^(pb^5) = 1);
PrintTo("results/round39_census_act330.txt", "N ", n, "\nPA ", JoinStringsWithSeparator(List(ListPerm(pa, n), String), " "),
        "\nPB ", JoinStringsWithSeparator(List(ListPerm(pb, n), String), " "), "\n");
QUIT;
