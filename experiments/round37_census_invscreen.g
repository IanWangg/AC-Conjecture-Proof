# Round 37, track census: exhaustive "involution screen" for homomorphisms of the census groups
#   C1 = (x^4 y x^-3 y, x y^7 x y^-4)  ->  H1 = <x,y | x^7, y^11, (x^-3 y)^2, (y^-4 x)^2>
#   C2 = (x^5 y x^-2 y, x y^7 x y^-6)  ->  H2 = <x,y | x^7, y^13, (x^-2 y)^2, (y^-6 x)^2>
# onto (or into) a finite group S.  Every non-trivial homomorphism C -> S with x of order 7 factors through H
# when S is simple; for an arbitrary S we test the H-relations, which imply the C-relations (x^7 = 1 and
# y^q = 1 turn x^a y x^-b y into (x^-b y)^2 and x y^c x y^-d into a conjugate of (y^-d x)^2).
# Method: x runs over representatives of the classes of elements of order 7 (up to conjugacy in S this is
# complete), s runs over ALL involutions of S (all classes, every element), y := x^b s, so x^-b y = s is an
# involution; then test y^q = 1 and (y^-d x)^2 = 1.  (y = 1 is impossible: x^b would be an involution.)
# This is exhaustive: every homomorphism with x of order 7 is conjugate to one with x a class representative,
# and then s = x^-b y is an involution (s = 1 would give y = x^b, so y^q = x^(bq) = 1 forces x = 1).
# A hit gives a certificate (X, Y) checked on the ORIGINAL relators of C.
# Usage: gap -q -o 2g experiments/round37_census_invscreen.g < /dev/null
Screen := function(S, name, cl, b, q, d, pp)
  local t, reps7, invcls, x, s, y, nsol, ninv, cc, e, xb, ok, F, gx, gy, r1, r2, a, c;
  t := Runtime();
  if pp = fail then
    reps7 := List(Filtered(ConjugacyClasses(S), c -> Order(Representative(c)) = 7), Representative);
    invcls := Filtered(ConjugacyClasses(S), c -> Order(Representative(c)) = 2);
  else
    reps7 := pp[1]; invcls := List(pp[2], s -> ConjugacyClass(S, s));
  fi;
  nsol := 0; ninv := Sum(invcls, Size);
  for x in reps7 do
    xb := x^b;
    for cc in invcls do
      for s in cc do
        y := xb * s;
        if IsOne(y^q) and IsOne((y^-d*x)^2) then
          nsol := nsol + 1;
          if nsol = 1 then
            # check the original relators of C: x^a y x^-b y, x y^c x y^-d with a = 7 - b, c = q - d
            a := 7 - b; c := q - d;
            r1 := x^a*y*x^-b*y; r2 := x*y^c*x*y^-d;
            Print("  HIT ", name, " -> ", cl, ": x = ", x, "\n  y = ", y, "\n  original relators trivial: ", IsOne(r1) and IsOne(r2),
                  "  |<x,y>| = ", Size(Group(x, y)), "\n");
          fi;
        fi;
      od;
    od;
  od;
  Print(name, " -> ", cl, ": |S| = ", Size(S), ", order-7 classes ", Length(reps7), ", involutions ", ninv,
        ", solutions ", nsol, "  (", Int((Runtime() - t) / 1000), " s)\n");
  return nsol;
end;;

# Class representatives of elements of order ord by random sampling; cents = centralizer orders of all classes
# of elements of order ord (from the ATLAS character table in ctbllib), found up to conjugacy in S.
RepsBySampling := function(S, ord, cents)
  local reps, g, o, h, c, tries;
  reps := []; tries := 0;
  while Length(reps) < Length(cents) and tries < 200000 do
    tries := tries + 1;
    g := PseudoRandom(S); o := Order(g);
    if o mod ord = 0 then
      h := g^(o/ord);
      c := Size(Centralizer(S, h));
      if c in cents and not ForAny(reps, r -> Size(Centralizer(S, r)) = c and IsConjugate(S, r, h)) then Add(reps, h); fi;
    fi;
  od;
  if Length(reps) < Length(cents) then Error("sampling incomplete"); fi;
  return reps;
end;;

ClassData := function(S, tblname)
  local t, o, c;
  t := CharacterTable(tblname);
  o := OrdersClassRepresentatives(t); c := SizesCentralizers(t);
  if Size(t) <> Size(S) then Error("table/group size mismatch"); fi;
  return [ RepsBySampling(S, 7, c{Filtered([1..Length(o)], i -> o[i] = 7)}),
           RepsBySampling(S, 2, c{Filtered([1..Length(o)], i -> o[i] = 2)}) ];
end;;

Prim := function(deg, sz) return First(AllPrimitiveGroups(NrMovedPoints, deg, Size, sz), g -> true); end;;
