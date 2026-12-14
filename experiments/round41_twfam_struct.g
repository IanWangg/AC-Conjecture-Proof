# Round 41 twfam: check of Proposition C (if L = [N1,N2] is abelian then every member is bad, K_v metabelian) and of the
# metabelian-witness pattern (Conjecture MB) on all transitive actions of degree <= NMAX (default 5) and on the degree-10
# action.  For NMAX = 6: echo "NMAX := 6;" > /tmp/n6.g; gap -q -o 2g /tmp/n6.g round41_twfam_struct.g < /dev/null
# usage (from experiments/): gap -q -o 2g round41_twfam_struct.g < /dev/null
Read("round41_twfam_famtest.g");
data := List(SplitString(StringFile("../results/round41_twfam_t1data.txt"), "\n"), l -> SplitString(l, " "));
data := Filtered(data, l -> Length(l) = 2);
D := rec(); for l in data do D.(l[1]) := l[2]; od;
EARLY := false;
Info1 := function(px, py)
  local K, r, pT, pt, N1, N2, L, v, M, Kv, met, sol, nmet, nsol;
  K := Group(px, py);
  r := FamTest(px, py, D.T, D.t, D.c, D.d, D.a, D.b);
  pT := EvW(D.T, px, py); pt := EvW(D.t, px, py);
  N1 := NormalClosure(K, Subgroup(K, [pT])); N2 := NormalClosure(K, Subgroup(K, [pt]));
  L := CommutatorSubgroup(N1, N2);
  nmet := 0; nsol := 0;
  for v in Concatenation(r.bad, r.good) do
    M := NormalClosure(K, Subgroup(K, [v]));
    Kv := K / M;
    if IsSolvableGroup(Kv) then nsol := nsol + 1; if DerivedLength(Kv) <= 2 then nmet := nmet + 1; fi; fi;
  od;
  return rec(order := Size(K), Labelian := IsAbelian(L), Lsize := Size(L), solvK := IsSolvableGroup(K),
             nW := r.nW, nbad := r.nbad, nmet := nmet, nsol := nsol);
end;
px := PermList(List([1,0,4,5,7,6,8,9,3,2], j -> j+1)); py := PermList(List([2,3,4,5,9,8,6,7,0,1], j -> j+1));
Print("E10 ", Info1(px, py), "\n");
F := FreeGroup(2);
if not IsBound(NMAX) then NMAX := 5; fi;
subs := LowIndexSubgroupsFpGroup(F, NMAX);
stats := rec(K := 0, Lab := 0, Lab_allbad := 0, Lnonab := 0, Lnonab_hasmet := 0, viol := 0, allW_bad := 0);
for H in subs do
  if Index(F, H) < 2 then continue; fi;
  hom := FactorCosetAction(F, H);
  r := Info1(Image(hom, F.1), Image(hom, F.2));
  stats.K := stats.K + 1;
  if r.nbad = r.nW then stats.allW_bad := stats.allW_bad + 1; fi;
  if r.Labelian then
    stats.Lab := stats.Lab + 1;
    if r.nbad = r.nW and r.nmet = r.nW then stats.Lab_allbad := stats.Lab_allbad + 1; else stats.viol := stats.viol + 1; fi;
  else
    stats.Lnonab := stats.Lnonab + 1;
    if r.nmet > 0 then stats.Lnonab_hasmet := stats.Lnonab_hasmet + 1; fi;
  fi;
od;
Print("deg<=", NMAX, " ", stats, "\n");
QUIT;
