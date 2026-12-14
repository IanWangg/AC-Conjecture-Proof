# Round 38, track census, Theorem E: the order of b in finite quotients of L given by low-index subgroups.
# If <b^m> is normal in L for some m = 2^i 5^j, then in every finite quotient Q the {2,5}'-part of <b> is
# normal in Q (it equals <b^m> for i, j large).  If b had finite order 2^i 5^j in L, <b^(2^i 5^j)> = 1 would be
# normal and the triviality half of Theorem E would follow from the reduction of round 37 section 3.
# Usage: gap -q -o 2g experiments/round38_census_Lorder.g < /dev/null
if not IsBound(LOWINDEX_N) then LOWINDEX_N := 12; fi;   # maximal index (22 did not finish in 420 s)
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
ords := [];; bad := [];;
for N in [LOWINDEX_N] do
  t0 := Runtime();
  lis := LowIndexSubgroupsFpGroup(L, N);;
  Print("index <= ", N, ": ", Length(lis), " subgroups (up to conjugacy), ", Int((Runtime() - t0) / 1000), " s\n");
  for U in lis do
    act := FactorCosetAction(L, U);;
    Q := Image(act);;
    bb := Image(act, L.2);;
    ob := Order(bb);;
    Add(ords, ob);
    pp := Product(Filtered(Factors(ob), p -> p in [2, 5]));;
    if ob <> pp then
      P := Subgroup(Q, [bb^pp]);;
      if not IsNormal(Q, P) then Add(bad, [Index(L, U), ob, Size(Q)]); fi;
    fi;
  od;
od;
Print("orders of b in these quotients (with multiplicity): ", Collected(ords), "\n");
Print("quotients where the {2,5}'-part of <b> is not normal: ", bad, "\n");
QUIT;
