# Round 53 twfam: Theorem C' side (1) for t2 = XXYXXYXyxxyXY, where Gbar_5/H_1 = A5 has Schur multiplier Z/2:
# exact conjugacy test D1^eps3 r^k ~ C^e1 in Gt1 = <a, b | a^5, b^2, [a, r], [b, r]>, r = rho5(t2).
Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;
C := b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a*b*a*a*b*a*a*a*b*a*a*a*b*a*a*b*a*a*a*b*a*a*a*b*a*a*b*a;;
r := a^-1*a^-1*b*a^-1*a^-1*b*a^-1*b*a*a*b*a^-1*b;;
Gt := Fab / [a^5, b^2, Comm(a, r), Comm(b, r)];;
ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(Gt), RelatorsOfFpGroup(Gt), [] : max := 2000000, silent := true);;
P := Group(List(ct{[1,3]}, PermList));; h := GroupHomomorphismByImagesNC(Fab, P, [a, b], GeneratorsOfGroup(P){[1,2]});;
Print("|Gt1| = ", Size(P), " ", StructureDescription(P), "; order of r = ", Order(Image(h, r)), "\n");
Print("  frame (xxy, YXYXX) row (eps3, k, e1, e2) = (-1, 1, -1, 1): D1^eps3 r^k ~ C^e1 in Gt1: ", IsConjugate(P, Image(h, (a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*b*a*a*a*a*b*a*a*a*b*a*a*a*a*b*a*a*a*b*a*a*a*a*b*a)^(-1) * r^(1)), Image(h, C^(-1))), "\n");
Print("  frame (xxy, YXYXX) row (eps3, k, e1, e2) = (1, -1, 1, -1): D1^eps3 r^k ~ C^e1 in Gt1: ", IsConjugate(P, Image(h, (a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*b*a*a*a*a*b*a*a*a*b*a*a*a*a*b*a*a*a*b*a*a*a*a*b*a)^(1) * r^(-1)), Image(h, C^(1))), "\n");
Print("  frame (YXX, xxyxy) row (eps3, k, e1, e2) = (-1, -1, 1, -1): D1^eps3 r^k ~ C^e1 in Gt1: ", IsConjugate(P, Image(h, (a*a*b*a*a*a*b*a*a*a*a*b*a*a*a*b*a*a*a*a*b*a*a*a*b*a*b*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a^-1)^(-1) * r^(-1)), Image(h, C^(1))), "\n");
Print("  frame (YXX, xxyxy) row (eps3, k, e1, e2) = (1, 1, -1, 1): D1^eps3 r^k ~ C^e1 in Gt1: ", IsConjugate(P, Image(h, (a*a*b*a*a*a*b*a*a*a*a*b*a*a*a*b*a*a*a*a*b*a*a*a*b*a*b*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a^-1)^(1) * r^(1)), Image(h, C^(-1))), "\n");
Print("  frame (xxxy, YXXXYXXXX) row (eps3, k, e1, e2) = (-1, 0, 1, -1): D1^eps3 r^k ~ C^e1 in Gt1: ", IsConjugate(P, Image(h, (a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*a^-1*b*a*b*a*a*a*a*a*b*a*a*a*a*a*b*a*b*a^-1*a^-1)^(-1) * r^(0)), Image(h, C^(1))), "\n");
Print("  frame (xxxy, YXXXYXXXX) row (eps3, k, e1, e2) = (1, 0, -1, 1): D1^eps3 r^k ~ C^e1 in Gt1: ", IsConjugate(P, Image(h, (a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*a^-1*b*a*b*a*a*a*a*a*b*a*a*a*a*a*b*a*b*a^-1*a^-1)^(1) * r^(0)), Image(h, C^(-1))), "\n");
Print("  frame (YXXX, xxxxyxxxy) row (eps3, k, e1, e2) = (-1, 0, -1, 1): D1^eps3 r^k ~ C^e1 in Gt1: ", IsConjugate(P, Image(h, (a*a*a*b*a*a*a*a*a*b*a*a*a*a*a*b*a^-1*b*a^-1*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*a^-1*b*a^-1*b*a*a)^(-1) * r^(0)), Image(h, C^(-1))), "\n");
Print("  frame (YXXX, xxxxyxxxy) row (eps3, k, e1, e2) = (1, 0, 1, -1): D1^eps3 r^k ~ C^e1 in Gt1: ", IsConjugate(P, Image(h, (a*a*a*b*a*a*a*a*a*b*a*a*a*a*a*b*a^-1*b*a^-1*a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*a^-1*b*a^-1*b*a*a)^(1) * r^(0)), Image(h, C^(1))), "\n");
QUIT;
