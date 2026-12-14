# Round 41 twfam: exact finite-quotient test of (TW_fam) on W_t (research/round-41-twfam.md, Section 1.2).
# FamTest(px, py, T, t, c, d, a, b): K = <px, py>; with the sections a, b the image of W_t in K is computed exactly (the
# preimage of the union of Cl(c(a,b)^{+-1}) * Cl(d(c',d')^{+-1}) in K/[N1,N2], N1 = <<T>>, N2 = <<t>>, c' = x a^-1, d' = y b^-1);
# with a = b = fail an upper bound U (conjugate to c^{+-1} mod N1 and to d^{+-1} mod N2) is used.  A class v is "bad" when
# pT ~ pt^{+-1} in K/<<v>>.  FamTest2 finds the sections inside K/[N1,N2] itself (exact when (N1 cap N2) = [N1,N2] in K).
# EvW(s, gx, gy): evaluate a word over x,X,y,Y (left to right) with generator images gx, gy.
EvW := function(s, gx, gy)
  local r, ch;
  r := gx^0;
  for ch in s do
    if ch = 'x' then r := r*gx; elif ch = 'X' then r := r*gx^-1;
    elif ch = 'y' then r := r*gy; elif ch = 'Y' then r := r*gy^-1; fi;
  od;
  return r;
end;

# Returns record: classes in image of W_t (exact if sections given, else upper bound U), and bad classes
# (v with pT ~ pt^{+-1} in K/<<v>>).
FamTest := function(px, py, Tw, tw, cw, dw, aw, bw)
  local K, pT, pt, pc, pd, N1, N2, L, hom, KL, ab_, bb_, cp, dp, A, B, cA, dB, Sbar, e1, e2, cls, inW, C, v, hv,
        bad, good, M, hq, Q, hn1, hn2, c1cl, d2cl, imv, res, Z, exact;
  K := Group(px, py);
  pT := EvW(Tw, px, py); pt := EvW(tw, px, py); pc := EvW(cw, px, py); pd := EvW(dw, px, py);
  N1 := NormalClosure(K, Subgroup(K, [pT])); N2 := NormalClosure(K, Subgroup(K, [pt]));
  L := CommutatorSubgroup(N1, N2);
  cls := ConjugacyClasses(K);
  inW := [];
  exact := aw <> fail;
  if exact then
    hom := NaturalHomomorphismByNormalSubgroup(K, L); KL := Image(hom);
    ab_ := Image(hom, EvW(aw, px, py)); bb_ := Image(hom, EvW(bw, px, py));
    cp := Image(hom, px) * ab_^-1; dp := Image(hom, py) * bb_^-1;
    A := Subgroup(KL, [ab_, bb_]); B := Subgroup(KL, [cp, dp]);
    cA := EvW(cw, ab_, bb_); dB := EvW(dw, cp, dp);
    Sbar := [];
    for e1 in [1, -1] do for e2 in [1, -1] do
      Sbar := Union(Sbar, Set(ListX(AsList(ConjugacyClass(A, cA^e1)), AsList(ConjugacyClass(B, dB^e2)), \*)));
    od; od;
    for C in cls do
      if Image(hom, Representative(C)) in Sbar then Add(inW, Representative(C)); fi;
    od;
  else
    hn1 := NaturalHomomorphismByNormalSubgroup(K, N1); hn2 := NaturalHomomorphismByNormalSubgroup(K, N2);
    for C in cls do
      v := Representative(C);
      if (IsConjugate(Image(hn1), Image(hn1, v), Image(hn1, pc)) or IsConjugate(Image(hn1), Image(hn1, v), Image(hn1, pc)^-1))
         and (IsConjugate(Image(hn2), Image(hn2, v), Image(hn2, pd)) or IsConjugate(Image(hn2), Image(hn2, v), Image(hn2, pd)^-1)) then
        Add(inW, v);
      fi;
    od;
  fi;
  bad := []; good := [];
  if IsBound(EARLY) and EARLY then
    # cheap first: classes whose normal closure is K are bad
    inW := ShallowCopy(inW);
    SortBy(inW, v -> -Order(v));
  fi;
  for v in inW do
    M := NormalClosure(K, Subgroup(K, [v]));
    hq := NaturalHomomorphismByNormalSubgroup(K, M); Q := Image(hq);
    if IsConjugate(Q, Image(hq, pT), Image(hq, pt)) or IsConjugate(Q, Image(hq, pT), Image(hq, pt)^-1) then
      Add(bad, v);
      if IsBound(EARLY) and EARLY then break; fi;
    else
      Add(good, v);
    fi;
  od;
  return rec(order := Size(K), n1 := Index(K, N1), n2 := Index(K, N2), l := Size(L), nW := Length(inW),
             nbad := Length(bad), bad := bad, good := good, exact := exact);
end;

# FamTest2: variant of FamTest that computes the sections a-bar, b-bar inside K/L (L = [N1, N2]) when Q_t = 1:
# a-bar is the unique element of N2/L with x-bar a-bar^-1 in N1/L, provided Z = (N1 cap N2)/L is trivial.
# Falls back to the upper bound U otherwise.  Returns rec as FamTest plus field mode.
FamTest2 := function(px, py, Tw, tw, cw, dw)
  local K, pT, pt, N1, N2, L, I, hom, KL, N1b, N2b, sect, ab_, bb_, cp, dp, A, B, cA, dB, Sbar, e1, e2, inW, C, v, M, hq, Q,
        bad, nW, r;
  K := Group(px, py);
  pT := EvW(Tw, px, py); pt := EvW(tw, px, py);
  N1 := NormalClosure(K, Subgroup(K, [pT])); N2 := NormalClosure(K, Subgroup(K, [pt]));
  if ClosureGroup(N1, N2) <> K then
    r := FamTest(px, py, Tw, tw, cw, dw, fail, fail); r.mode := "U(Q!=1)"; return r;
  fi;
  L := CommutatorSubgroup(N1, N2); I := Intersection(N1, N2);
  if Size(I) <> Size(L) then
    r := FamTest(px, py, Tw, tw, cw, dw, fail, fail); r.mode := "U(Z!=1)"; return r;
  fi;
  hom := NaturalHomomorphismByNormalSubgroup(K, L); KL := Image(hom);
  N1b := Image(hom, N1); N2b := Image(hom, N2);
  sect := function(g)
    local n2;
    for n2 in N2b do if g * n2^-1 in N1b then return n2; fi; od;
    return fail;
  end;
  ab_ := sect(Image(hom, px)); bb_ := sect(Image(hom, py));
  cp := Image(hom, px) * ab_^-1; dp := Image(hom, py) * bb_^-1;
  A := Subgroup(KL, [ab_, bb_]); B := Subgroup(KL, [cp, dp]);
  cA := EvW(cw, ab_, bb_); dB := EvW(dw, cp, dp);
  Sbar := [];
  for e1 in [1, -1] do for e2 in [1, -1] do
    Sbar := Union(Sbar, Set(ListX(AsList(ConjugacyClass(A, cA^e1)), AsList(ConjugacyClass(B, dB^e2)), \*)));
  od; od;
  inW := [];
  for C in ConjugacyClasses(K) do
    if Image(hom, Representative(C)) in Sbar then Add(inW, Representative(C)); fi;
  od;
  bad := 0;
  SortBy(inW, v -> -Order(v));
  for v in inW do
    M := NormalClosure(K, Subgroup(K, [v]));
    hq := NaturalHomomorphismByNormalSubgroup(K, M); Q := Image(hq);
    if IsConjugate(Q, Image(hq, pT), Image(hq, pt)) or IsConjugate(Q, Image(hq, pT), Image(hq, pt)^-1) then
      bad := bad + 1; if EARLY then break; fi;
    fi;
  od;
  return rec(order := Size(K), nW := Length(inW), nbad := bad, mode := "exact");
end;
