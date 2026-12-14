# Round 42 twfam: relative p-central covers E = F/[N,F]N^p (p in PR) of every transitive action of F2 of degree 2..NMAX,
# and second covers F/[N',F]N'^p of those with |E| <= MAX2, as candidate certificates for (TW_fam) on W_t (t = XYYYXyy).
# Certification is upward closed (a bad member of a group gives a bad member of each quotient), so a central p-extension
# of K certifies only if the full cover does.  Also records Conjecture MB / MC statistics (MBInfo) for the base actions.
# Output: one line per base action: G [deg, |K|, |L|, |[L,L]|, nW, nbad, ncyc, nmet, viol, [p, d, nW(E), nbad(E)] and [p, q, d2, nW(E2), nbad(E2)] ...]
# (nbad(E) > 0 means some member is bad in E, so E does not certify; EARLY mode stops at the first bad member).
# usage (from experiments/): gap -q -o 2g round42_twfam_ccbattery.g < /dev/null   (NMAX, PR, MAXDEG, MAX2 may be bound first)
EARLY := false;
Read("round42_twfam_mb.g");
data := List(SplitString(StringFile("../results/round41_twfam_t1data.txt"), "\n"), l -> SplitString(l, " "));
data := Filtered(data, l -> Length(l) = 2);
D := rec(); for l in data do D.(l[1]) := l[2]; od;
if not IsBound(NMAX) then NMAX := 6; fi;
if not IsBound(PR) then PR := [2, 3, 5, 7]; fi;
if not IsBound(MAXDEG) then MAXDEG := 40000; fi;
if not IsBound(MAX2) then MAX2 := 1000; fi;
F := FreeGroup(2);
subs := LowIndexSubgroupsFpGroup(F, NMAX);
SortBy(subs, H -> Index(F, H));
st := rec(base := 0, mb := 0, mc := 0, viol := 0, covers := 0, skipped := 0, pass := 0, covers2 := 0, pass2 := 0);
seen := [];
for H in subs do
  if Index(F, H) < 2 then continue; fi;
  hom := FactorCosetAction(F, H);
  px := Image(hom, F.1); py := Image(hom, F.2);
  K := Group(px, py);
  # one representative per isomorphism type of the marked group (x, y) up to simultaneous conjugacy is not needed; all run
  st.base := st.base + 1;
  mi := MBInfo(px, py, D);
  if mi.nmet > 0 then st.mb := st.mb + 1; fi;
  if mi.ncyc > 0 then st.mc := st.mc + 1; else Print("NOMC deg ", Index(F, H), " |K| ", mi.order, " |L| ", mi.l, " nW ", mi.nW, " nmet ", mi.nmet, "\n"); fi;
  st.viol := st.viol + mi.viol;
  line := [Index(F, H), mi.order, mi.l, mi.ll, mi.nW, mi.nbad, mi.ncyc, mi.nmet, mi.viol];
  for p in PR do
    cc := CentralCover(px, py, p, MAXDEG);
    if cc.fail then st.skipped := st.skipped + 1; continue; fi;
    st.covers := st.covers + 1;
    EARLY := true;
    r := FamTest(cc.x, cc.y, D.T, D.t, D.c, D.d, D.a, D.b);
    EARLY := false;
    Add(line, [p, cc.d, r.nW, r.nbad]);
    if r.nbad = 0 and r.nW > 0 then
      st.pass := st.pass + 1;
      Print("PASS cover p ", p, " deg ", Index(F, H), " |E| ", r.order, " x ", ListPerm(cc.x), " y ", ListPerm(cc.y), "\n");
    fi;
    if cc.n * p^cc.d <= MAX2 then
      for q in PR do
        c2 := CentralCover(cc.x, cc.y, q, MAXDEG);
        if c2.fail then st.skipped := st.skipped + 1; continue; fi;
        st.covers2 := st.covers2 + 1;
        EARLY := true;
        r := FamTest(c2.x, c2.y, D.T, D.t, D.c, D.d, D.a, D.b);
        EARLY := false;
        Add(line, [p, q, c2.d, r.nW, r.nbad]);
        if r.nbad = 0 and r.nW > 0 then
          st.pass2 := st.pass2 + 1;
          Print("PASS cover2 p ", p, " q ", q, " deg ", Index(F, H), " |E| ", r.order, "\n");
        fi;
      od;
    fi;
  od;
  Print("G ", line, "\n");
  if st.base mod 50 = 0 then Print("progress ", st, "\n"); fi;
od;
Print("DONE NMAX ", NMAX, " ", st, "\n");
QUIT;
