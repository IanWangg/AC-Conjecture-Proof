# Round 38, track census: Theorem E and the normality hypothesis of R37 census section 3.
# L = < a, b | a^2, u^5, v^2 >, u = b^-1 a b a b a, v = (a b^-1)^3 b^2 (a b^-1)^3 b^2 (a b^-1)   (R35 section 4).
# Hypothesis (R37): <b^m> is normal in L for some m = 2^i 5^j.  If so, then in every non-abelian simple quotient Q
# of L the image of <b^m> is a normal cyclic subgroup, hence trivial, so the order of the image of b divides m.
# This script lists epimorphisms of L onto small simple groups (GQuotients, complete for each target) and prints
# the order of the image of b; an order with a prime factor other than 2, 5 refutes the hypothesis for every m.
# Usage: gap -q -o 2g experiments/round38_census_Lquot.g < /dev/null
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := (a*b^-1)^3*b^2*(a*b^-1)^3*b^2*(a*b^-1);;
L := F / [a^2, u^5, v^2];;
targets := [ ["A5", AlternatingGroup(5)], ["L2(7)", PSL(2,7)], ["A6", AlternatingGroup(6)], ["L2(8)", PSL(2,8)],
  ["L2(11)", PSL(2,11)], ["L2(13)", PSL(2,13)], ["L2(17)", PSL(2,17)], ["A7", AlternatingGroup(7)],
  ["L2(19)", PSL(2,19)], ["L2(16)", PSL(2,16)], ["L3(3)", PSL(3,3)], ["U3(3)", PSU(3,3)], ["L2(23)", PSL(2,23)],
  ["L2(25)", PSL(2,25)], ["M11", MathieuGroup(11)], ["L2(27)", PSL(2,27)], ["L2(29)", PSL(2,29)], ["L2(31)", PSL(2,31)],
  ["A8", AlternatingGroup(8)], ["L3(4)", PSL(3,4)], ["L2(37)", PSL(2,37)], ["U4(2)", PSU(4,2)], ["Sz(8)", SuzukiGroup(IsPermGroup, 8)],
  ["L2(32)", PSL(2,32)], ["L2(41)", PSL(2,41)], ["L2(43)", PSL(2,43)], ["L2(47)", PSL(2,47)], ["L2(49)", PSL(2,49)],
  ["U3(4)", PSU(3,4)], ["L2(53)", PSL(2,53)], ["M12", MathieuGroup(12)], ["L2(59)", PSL(2,59)], ["L2(61)", PSL(2,61)],
  ["U3(5)", PSU(3,5)], ["J1", PrimitiveGroup(266, 1)], ["A9", AlternatingGroup(9)], ["L2(64)", PSL(2,64)], ["L2(71)", PSL(2,71)],
  ["L2(79)", PSL(2,79)], ["L2(81)", PSL(2,81)], ["L3(5)", PSL(3,5)], ["M22", MathieuGroup(22)], ["J2", PrimitiveGroup(100, 1)],
  ["L2(89)", PSL(2,89)], ["A10", AlternatingGroup(10)], ["L2(101)", PSL(2,101)], ["L2(109)", PSL(2,109)], ["L2(121)", PSL(2,121)],
  ["L2(125)", PSL(2,125)], ["L2(131)", PSL(2,131)], ["L2(139)", PSL(2,139)], ["L2(149)", PSL(2,149)], ["L2(151)", PSL(2,151)],
  ["L2(169)", PSL(2,169)], ["L2(179)", PSL(2,179)], ["L2(181)", PSL(2,181)], ["L2(191)", PSL(2,191)], ["L2(199)", PSL(2,199)] ];;
bad := [];;
for t in targets do
  st := Runtime();
  qs := GQuotients(L, t[2]);
  ords := List(qs, h -> Order(Image(h, L.2)));
  Print(t[1], ": ", Length(qs), " epimorphisms up to Aut, orders of b: ", ords, "  (", Int((Runtime() - st) / 1000), " s)\n");
  for o in ords do if Filtered(Set(Factors(o)), p -> not p in [2, 5]) <> [] then Add(bad, [t[1], o]); fi; od;
od;
Print("orders of b with a prime factor other than 2, 5: ", bad, "\n");
QUIT;
