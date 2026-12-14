# Round 35, track family: GAP tests on the two remaining order-12 census classes C1 = (x^4 y x^-3 y, x y^7 x y^-4), C2 = (x^5 y x^-2 y, x y^7 x y^-6).
# GQuotients onto simple groups whose order is divisible by 7*11 (C1) resp. 7*13 (C2) and not PSL(2,q) (excluded in section 3.2 of research/round-35-family.md), then LowIndexSubgroupsFpGroup.
# Usage: nice -n 10 bash -c "ulimit -v 3000000; gap -q -o 2g experiments/round35_family_c12.g < /dev/null"
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
G1 := F / [ x^4*y*x^-3*y, x*y^7*x*y^-4 ];;
G2 := F / [ x^5*y*x^-2*y, x*y^7*x*y^-6 ];;
Print("AbelianInvariants ", AbelianInvariants(G1), " ", AbelianInvariants(G2), "\n");
prim := function(deg, sz) return First(AllPrimitiveGroups(NrMovedPoints, deg, Size, sz), g -> true); end;;
tryQ := function(G, name, qname, Q)
  local t, q;
  t := Runtime();
  q := GQuotients(G, Q);
  Print(name, " -> ", qname, " (order ", Size(Q), "): ", Length(q), " epimorphisms  (", Int((Runtime()-t)/1000), " s)\n");
end;;
tryQ(G1, "C1", "J1", prim(266, 175560));
tryQ(G2, "C2", "Sz(8)", SuzukiGroup(IsPermGroup, 8));
tryQ(G1, "C1", "HS", prim(100, 44352000));
tryQ(G2, "C2", "G2(3)", prim(351, 4245696));
# tryQ(G1, "C1", "McL", prim(275, 898128000));   # Round 35 run: GAP workspace (2g) exhausted after ~8 min, no result
# (C2 at index 18 needs more than 20 minutes; the Round 35 run stopped after C1 at index 18.)
for n in [11..18] do
  t := Runtime();
  L1 := LowIndexSubgroupsFpGroup(G1, n);;
  Print("C1 LowIndexSubgroupsFpGroup(G, ", n, "): ", Length(L1), " subgroups of index <= ", n, " (", Int((Runtime()-t)/1000), " s)\n");
  t := Runtime();
  L2 := LowIndexSubgroupsFpGroup(G2, n);;
  Print("C2 LowIndexSubgroupsFpGroup(G, ", n, "): ", Length(L2), " subgroups of index <= ", n, " (", Int((Runtime()-t)/1000), " s)\n");
od;
QUIT;
