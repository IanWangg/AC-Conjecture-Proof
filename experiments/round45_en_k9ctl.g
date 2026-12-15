# Round 45, track en: positive control for experiments/round45_en_k9.g (research/round-45-en.md, section 3.2): the same search
# in Q' = G'/<<x^9, y^9>> (order 243) must find the pairs generating Q' (a, b of order 9).
# usage: gap -q -o 1g experiments/round45_en_k9ctl.g < /dev/null
F := FreeGroup("x", "y");; x := F.1;; y := F.2;;
T := y^2*x^2*y*x;;
rels := [T*x*T^-1*x^-4, T*y*T^-1*y^-4];;
Qp := F/Concatenation(rels, [x^9, y^9]);;
iso := IsomorphismPermGroup(Qp);; S := Image(iso);;
Print("Q' as perm group: order ", Size(S), "\n");
reps := Filtered(List(ConjugacyClasses(S), Representative), a -> Order(a) > 1 and IsOddInt(Order(a)));;
els := Filtered(AsList(S), b -> IsOddInt(Order(b)));;
sols := [];;
for a in reps do a2 := a^2;; a4 := a2^2;;
  for b in els do t := b^2*a2*b*a;;
    if t*a = a4*t and t*b = b^4*t then Add(sols, [Order(a), Order(b), Size(Group(a, b))]); fi;
  od;
od;
Print("positive control in Q': solutions ", Collected(sols), "\n");
# the images of the generators themselves must be a solution generating Q'
a := Image(iso, Qp.1);; b := Image(iso, Qp.2);; t := b^2*a^2*b*a;;
Print("generator images satisfy the relations: ", t*a = a^4*t and t*b = b^4*t, "; orders ", Order(a), " ", Order(b), "\n");
QUIT;
