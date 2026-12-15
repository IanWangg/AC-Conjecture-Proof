# Round 45, track en: K9 in H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4> (research/round-45-en.md, section 3).
#
# H4' = <<q>> (index 4) has the presentation G' = <x, y | T x T^-1 = x^4, T y T^-1 = y^4>, T = y^2 x^2 y x, with x = q,
# y = p q p^-1, T = p^4 (Reidemeister-Schreier, section 3.1).  Since 9 | ord q when ord q is finite and K9 = 1 <=> q^9 = 1:
#   any homomorphism phi: G' -> S (S finite) with phi(x)^9 <> 1 or phi(y)^9 <> 1 proves q^9 <> 1 in H4, i.e. K9 <> 1.
# Part B: exhaustive search, for each S in a list of finite groups, over all pairs (a, b) with a a representative of a conjugacy
#   class of S of odd order > 1 (x ~ x^4 forces odd order; a = 1 forces b^3 = 1) and b in S of odd order.  Every homomorphism
#   G' -> S with phi(x) <> 1 is conjugate to one of these.  Prints the solutions found (orders of a, b, size of <a, b>).
# Part C: HLT coset enumerations of G' over <>, <x>, <y> with a 2*10^7 coset limit (if K9 = 1: index 243, 27, 27).
# usage: gap -q -o 2g experiments/round45_en_k9.g < /dev/null
F := FreeGroup("x", "y");; x := F.1;; y := F.2;;
T := y^2*x^2*y*x;;
rels := [T*x*T^-1*x^-4, T*y*T^-1*y^-4];;
G := F/rels;;
# sanity: the solvable quotient. G'/<<x^9, y^9>> must have order 243 (= |Q'|).
Print("|G'/<<x^9,y^9>>| = ", Size(F/Concatenation(rels, [x^9, y^9])), "\n");
groups := [
  ["A5", AlternatingGroup(5)], ["A6", AlternatingGroup(6)], ["A7", AlternatingGroup(7)], ["A8", AlternatingGroup(8)],
  ["PSL(3,3)", PSL(3,3)], ["PSU(3,3)", PSU(3,3)], ["PSL(3,4)", PSL(3,4)], ["M11", MathieuGroup(11)],
  ["PSU(4,2)", PSU(4,2)], ["Sz(8)", Image(IsomorphismPermGroup(SuzukiGroup(IsPermGroup, 8)))], ["M12", MathieuGroup(12)],
  ["PSU(3,4)", PSU(3,4)], ["A9", AlternatingGroup(9)] ];;
# odd-order elements of PGL(2, r) or S_n lie in PSL(2, r) or A_n, so those groups add nothing.
for r in [7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 43, 47, 49, 53, 59, 61] do
  Add(groups, [Concatenation("PSL(2,", String(r), ")"), PSL(2, r)]);
od;
found := 0;;
for gr in groups do
  S := gr[2];; t0 := Runtime();;
  reps := Filtered(List(ConjugacyClasses(S), Representative), a -> Order(a) > 1 and IsOddInt(Order(a)));;
  sols := [];;
  els := Filtered(AsList(S), b -> IsOddInt(Order(b)));;
  for a in reps do
    a2 := a^2;; a4 := a2^2;;
    for b in els do
      t := b^2*a2*b*a;;
      if t*a = a4*t then
        if t*b = b^4*t then
          Add(sols, [Order(a), Order(b), Size(Group(a, b))]);
          if a^9 <> One(S) or b^9 <> One(S) then
            found := found + 1;;
            Print("FOUND in ", gr[1], ": a = ", a, " b = ", b, " orders ", Order(a), " ", Order(b), "\n");
          fi;
        fi;
      fi;
    od;
  od;
  Print(gr[1], " (order ", Size(S), "): ", Length(reps), " class reps, ", Length(els), " odd-order b; solutions (ord a, ord b, |<a,b>|) ",
        Collected(sols), "; ", Int((Runtime() - t0)/1000), "s\n");
od;
Print("Part B: solutions with a^9 <> 1 or b^9 <> 1: ", found, "\n");
for sg in [[], [x], [y]] do
  t0 := Runtime();;
  tab := CosetTableFromGensAndRels([x, y], rels, sg : max := 20000000, silent := true);;
  if tab = fail then Print("Part C: G' over ", sg, ": exceeded 2*10^7 cosets (", Int((Runtime() - t0)/1000), "s)\n");
  else Print("Part C: G' over ", sg, ": index ", Length(tab[1]), " (", Int((Runtime() - t0)/1000), "s)\n"); fi;
od;
QUIT;
