# Round 41 twfam: every transitive action of F2 of degree 2..NMAX (LowIndexSubgroupsFpGroup) as a candidate certificate for
# (TW_fam) on W_t, t = XYYYXyy; exact test with the sections (round41_twfam_famtest.g); stops each test at the first bad class.
# usage (from experiments/): gap -q -o 2g round41_twfam_battery.g < /dev/null      (NMAX = 7 unless bound before)
Read("round41_twfam_famtest.g");
data := List(SplitString(StringFile("../results/round41_twfam_t1data.txt"), "\n"), l -> SplitString(l, " "));
data := Filtered(data, l -> Length(l) = 2);
D := rec(); for l in data do D.(l[1]) := l[2]; od;
F := FreeGroup(2);
if not IsBound(NMAX) then NMAX := 7; fi;
subs := LowIndexSubgroupsFpGroup(F, NMAX);
Print("subgroups: ", Length(subs), "\n");
EARLY := true;
cnt := 0; pass := 0; seen := [];
for H in subs do
  if Index(F, H) < 2 then continue; fi;
  hom := FactorCosetAction(F, H);
  px := Image(hom, F.1); py := Image(hom, F.2);
  K := Group(px, py);
  cnt := cnt + 1;
  if cnt mod 250 = 0 then Print("progress ", cnt, "\n"); fi;
  r := FamTest(px, py, D.T, D.t, D.c, D.d, D.a, D.b);
  if r.nbad = 0 and r.nW > 0 then
    pass := pass + 1;
    Print("PASS deg ", Index(F,H), " |K| ", r.order, " idxN1 ", r.n1, " idxN2 ", r.n2, " |L| ", r.l, " nW ", r.nW, " x ", ListPerm(px, Index(F,H)), " y ", ListPerm(py, Index(F,H)), "\n");
  fi;
  if r.nW = 0 then Print("EMPTY?? deg ", Index(F,H), "\n"); fi;
od;
Print("tested ", cnt, " pass ", pass, "\n");
QUIT;
