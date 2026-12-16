# Round 53 twfam: for each census survivor t2, the groups Gbar_5/H_1 (H_1 = <<rho5(t2)>>) and Gbar_5/H_2
# (H_2 = <<rho5phi(t2)>>): order (coset enumeration, limit 10^6; "infinite?" if it does not finish) and Schur multiplier.
Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;
info := function(r) local K, ct, P;
  K := Fab / [a^5, b^2, r];
  ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(K), RelatorsOfFpGroup(K), [] : max := 1000000, silent := true);
  if ct = fail then return ["infinite?", "-"]; fi;
  P := Group(List(ct{[1,3]}, PermList));
  return [Size(P), AbelianInvariantsMultiplier(P), StructureDescription(P)];
end;;
Print("XXXXYXXYXXYXXYXXYXXYXXY: Gbar5/H1 ", info(a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1), "\n");
Print("XXXYXXXYXXYXXYXXYXXYXXY: Gbar5/H1 ", info(a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1), "\n");
Print("XXXXXXXYY: Gbar5/H1 ", info(a^-1*a^-1*a^-1*a^-1*a^-1*a^-1*a^-1*b*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-1*a^-1), "\n");
Print("XXXXXXYXY: Gbar5/H1 ", info(a^-1*a^-1*a^-1*a^-1*a^-1*a^-1*b*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-1), "\n");
Print("XXYXXYXXYXyXY: Gbar5/H1 ", info(a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*b*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a*a^-2*b*a^-1), "\n");
Print("XXYXXYXyxxyXY: Gbar5/H1 ", info(a^-1*a^-1*b*a^-1*a^-1*b*a^-1*b*a*a*b*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a*b*a^2*b*a^2*a*a^-2*b*a^-1), "\n");
Print("XYYXYYXyxyyxy: Gbar5/H1 ", info(a^-1*b*b*a^-1*b*b*a^-1*b*a*b*b*a*b), "; Gbar5/H2 ", info(a^-2*b*a^-1*a^-1*a^-2*b*a^-1*a^-1*a^-2*b*a*b*a^2*a*a*b*a^2*a), "\n");
Print("XXYXYXXYxyxyxxyxyxY: Gbar5/H1 ", info(a^-1*a^-1*b*a^-1*b*a^-1*a^-1*b*a*b*a*b*a*a*b*a*b*a*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-1*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*b*a^2*a*b*a^2*a*b*a^2*b*a^2*a*b*a^2*a*b*a^2*a^-1), "\n");
Print("XXYXXYXXYXyxxyxxyXY: Gbar5/H1 ", info(a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*b*a*a*b*a*a*b*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a*b*a^2*b*a^2*a*b*a^2*b*a^2*a*a^-2*b*a^-1), "\n");
Print("XXXXYXXYXXYXXYXXY: Gbar5/H1 ", info(a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1), "\n");
Print("XXXXYXXXXYxyxxxxyxY: Gbar5/H1 ", info(a^-1*a^-1*a^-1*a^-1*b*a^-1*a^-1*a^-1*a^-1*b*a*b*a*a*a*a*b*a*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-2*b*a^-2*b*a^-1*b*a^2*a*b*a^2*b*a^2*b*a^2*b*a^2*a*b*a^2*a^-1), "\n");
Print("XYYYYXyyy: Gbar5/H1 ", info(a^-1*b*b*b*b*a^-1*b*b*b), "; Gbar5/H2 ", info(a^-2*b*a^-1*a^-1*a^-1*a^-1*a^-2*b*a*a*a), "\n");
Print("XXYXXYXXYXXYXXYXyXY: Gbar5/H1 ", info(a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*b*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a*a^-2*b*a^-1), "\n");
Print("XXYXXYXXYXXYXyxxyXY: Gbar5/H1 ", info(a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*a^-1*b*a^-1*b*a*a*b*a^-1*b), "; Gbar5/H2 ", info(a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a^-2*b*a^-1*a^-2*b*a*b*a^2*b*a^2*a*a^-2*b*a^-1), "\n");
QUIT;
