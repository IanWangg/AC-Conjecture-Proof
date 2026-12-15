# Round 44, track en: Schur-multiplier (deficiency) tests for H4 = Q, Q = H4/<<q^9>> of order 972 (research/round-44-en.md, section 2.2).
# Schur: a finite group with a presentation with g generators and r relators has d(M(G)) <= r - g.  If H4 = Q, then every
# subgroup of index m of Q (Reidemeister-Schreier: m+1 generators, 2m relators) and of Q' = H4' (balanced presentation of R39)
# satisfies d(M(U)) <= m - 1.  No violation means the obstruction gives nothing.  usage: gap -q -o 2g experiments/round44_en_h4mult.g < /dev/null
F := FreeGroup("p","q");; p := F.1;; q := F.2;;
Qf := F/[p^2*q*p^-2*q^-2, (p^-1*q)^4, q^9];;
Qp := Image(IsomorphismPermGroup(Qf));; Q := Image(IsomorphismPcGroup(Qp));;
dM := function(U) local inv, ps; inv := AbelianInvariantsMultiplier(U);
  if inv = [] then return 0; fi;
  ps := Set(List(inv, x -> FactorsInt(x)[1]));
  return Maximum(List(ps, pr -> Number(inv, x -> x mod pr = 0))); end;;
Print("|Q| = ", Size(Q), "\n");
# test 1 (rigorous): if H4 = Q, every subgroup U of index m in Q has an RS presentation with m+1 generators and 2m relators,
# so d(M(U)) <= m - 1 (Schur).
cls := ConjugacyClassesSubgroups(Q);;
Print("conjugacy classes of subgroups of Q: ", Length(cls), "\n");
bad := [];
for c in cls do U := Representative(c); m := Index(Q, U); d := dM(U);
  if d > m - 1 then Add(bad, [m, Size(U), AbelianInvariantsMultiplier(U)]); fi; od;
Print("test 1 violations (index, order, multiplier): ", bad, "\n");
# test 2: H4' has the balanced presentation <x, y | T x T^-1 = x^4, T y T^-1 = y^4>, T = y^2 x^2 y x (R39); if H4 = Q then
# H4' = Q' and every subgroup U of index m in Q' has d(M(U)) <= m - 1; in particular M(Q') = 0.
Qd := DerivedSubgroup(Q);;
Print("|Q'| = ", Size(Qd), ", abelian invariants ", AbelianInvariants(Qd), ", multiplier ", AbelianInvariantsMultiplier(Qd), "\n");
cls2 := ConjugacyClassesSubgroups(Qd);;
bad2 := [];
for c in cls2 do U := Representative(c); m := Index(Qd, U); d := dM(U);
  if d > m - 1 then Add(bad2, [m, Size(U), AbelianInvariantsMultiplier(U)]); fi; od;
Print("test 2 violations (index in Q', order, multiplier): ", bad2, "\n");
# sanity check of the R39 presentation: abelianisation and the quotient by x^9, y^9
G2 := FreeGroup("x","y");; x := G2.1;; y := G2.2;; T := y^2*x^2*y*x;;
P := G2/[T*x*T^-1*x^-4, T*y*T^-1*y^-4];;
Print("R39 presentation: abelian invariants ", AbelianInvariants(P), "\n");
P9 := G2/[T*x*T^-1*x^-4, T*y*T^-1*y^-4, x^9, y^9];;
Print("order of its quotient by x^9, y^9: ", Size(P9), "\n");
