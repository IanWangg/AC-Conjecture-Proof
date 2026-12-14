# Round 37, track census: all homomorphisms C2 -> 3D4(2) with x of order 7 (up to conjugacy of x), generation test,
# and the number of epimorphisms C2 ->> 3D4(2) up to inner automorphisms (= sum over x-classes of generating solutions / |C(x)|).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g experiments/round37_census_c2epi.g < /dev/null'   (about 1-2 min)
Read("experiments/round37_census_invscreen.g");
S := Prim(819, 211341312);; pp := ClassData(S, "3D4(2)");;
res := [];;
for x in pp[1] do
  xb := x^2; sols := [];
  for cc in List(pp[2], s -> ConjugacyClass(S, s)) do
    for s in cc do y := xb*s; if IsOne(y^13) and IsOne((y^-6*x)^2) then Add(sols, y); fi; od;
  od;
  gen := Number(sols, y -> Size(Group(x, y)) = Size(S));
  Add(res, [Size(Centralizer(S, x)), Length(sols), gen]);
od;
Print("per order-7 class [|C(x)|, solutions, generating]: ", res, "\n");
Print("epimorphisms up to inner automorphisms: ", Sum(res, r -> r[3] / r[1]), "\n");
QUIT;
