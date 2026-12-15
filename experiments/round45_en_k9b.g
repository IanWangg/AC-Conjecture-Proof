# Round 45, track en: K9 in H4, part B continued (research/round-45-en.md, section 3.2): the same exhaustive search as
# experiments/round45_en_k9.g, Part B, over larger simple groups and over the perfect groups of order <= 30000 of GAP's library.
# A pair (a, b) of S with T a T^-1 = a^4, T b T^-1 = b^4 (T = b^2 a^2 b a) and a^9 <> 1 or b^9 <> 1 would prove q^9 <> 1 in H4.
# usage: gap -q -o 2g experiments/round45_en_k9b.g < /dev/null
K9Search := function(name, S)
  local t0, reps, els, sols, a, a2, a4, b, t, found;
  t0 := Runtime();; found := 0;;
  reps := Filtered(List(ConjugacyClasses(S), Representative), a -> Order(a) > 1 and IsOddInt(Order(a)));;
  els := Filtered(AsList(S), b -> IsOddInt(Order(b)));;
  sols := [];;
  for a in reps do
    a2 := a^2;; a4 := a2^2;;
    for b in els do
      t := b^2*a2*b*a;;
      if t*a = a4*t and t*b = b^4*t then
        Add(sols, [Order(a), Order(b), Size(Group(a, b))]);
        if a^9 <> One(S) or b^9 <> One(S) then
          found := found + 1;; Print("FOUND in ", name, ": a = ", a, " b = ", b, "\n");
        fi;
      fi;
    od;
  od;
  Print(name, " (order ", Size(S), "): ", Length(reps), " class reps, ", Length(els), " odd-order b; solutions ",
        Collected(sols), "; ", Int((Runtime() - t0)/1000), "s\n");
  return found;
end;;
total := 0;;
for r in [64, 67, 71, 73, 79, 81, 83, 89, 97, 101, 103, 107, 109, 113, 121, 125, 127] do
  total := total + K9Search(Concatenation("PSL(2,", String(r), ")"), PSL(2, r));;
od;
for gr in [["A10", AlternatingGroup(10)], ["M22", MathieuGroup(22)], ["PSL(3,5)", PSL(3,5)], ["PSU(3,5)", PSU(3,5)],
           ["PSp(4,4)", PSp(4,4)], ["PSL(3,7)", PSL(3,7)]] do
  total := total + K9Search(gr[1], gr[2]);;
od;
np := 0;;
for n in Filtered(SizesPerfectGroups(), m -> m > 1 and m <= 30000) do
  for i in [1 .. NrPerfectLibraryGroups(n)] do
    P := PerfectGroup(IsPermGroup, n, i);;
    np := np + 1;;
    total := total + K9Search(Concatenation("Perfect(", String(n), ",", String(i), ")"), P);;
  od;
od;
Print("Part B2: perfect library groups searched: ", np, "; solutions with a^9 <> 1 or b^9 <> 1: ", total, "\n");
QUIT;
