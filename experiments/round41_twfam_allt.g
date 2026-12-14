# Round 41 twfam: all 48 coincidences: does some transitive action of degree <= NMAX certify (TW_fam) on W_t?  (FamTest2: exact when
# (N1 cap N2) = [N1,N2] in K, otherwise the upper bound U; both sound for certification)
# usage (from experiments/): python3 round41_twfam_alltdata.py round41_twfam_allt_data.g; gap -q -o 2g round41_twfam_allt.g < /dev/null
# (NMAX = 6 unless bound before; the data file is generated, it is not part of the repository)
Read("round41_twfam_famtest.g"); Read("round41_twfam_allt_data.g");
EARLY := true;
if not IsBound(NMAX) then NMAX := 6; fi;
F := FreeGroup(2);
subs := Filtered(LowIndexSubgroupsFpGroup(F, NMAX), H -> Index(F, H) >= 2);
acts := List(subs, function(H) local hom; hom := FactorCosetAction(F, H); return [Image(hom, F.1), Image(hom, F.2), Index(F, H)]; end);
Print("actions: ", Length(acts), "\n");
for row in ALLT do
  pass := 0; modes := []; empty := 0;
  for a in acts do
    r := FamTest2(a[1], a[2], row[4], row[3], row[5], row[6]);
    Add(modes, r.mode);
    if r.nW = 0 then empty := empty + 1; fi;
    if r.nbad = 0 and r.nW > 0 then
      pass := pass + 1;
      Print("PASS ", row[1], " ", row[2], " ", row[3], " deg ", a[3], " |K| ", r.order, " mode ", r.mode, " x ", ListPerm(a[1], a[3]), " y ", ListPerm(a[2], a[3]), "\n");
    fi;
  od;
  Print("ROW ", row[1], " ", row[2], " ", row[3], " ", row[7], " tested ", Length(acts), " pass ", pass, " empty ", empty, " modes ", Collected(modes), "\n");
od;
QUIT;
