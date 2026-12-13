# Round 33 (levels): search for non-trivial finite quotients of
#   K3 = < a_i (i in Z) | a_i^3, a_{i+2} = (a_i^-1 a_{i+1})^3 >,
# the kernel of M3(A) = M3(B) -> Z (witnesses A, B of L24_53 at m = 3; research/round-33-levels.md).
# Criterion (proved there, Lemma Q): K3 has a non-trivial finite quotient iff for some finite simple group T
# the partial map Psi(al, be) = (be, (al^-1 be)^3) on pairs of elements of order dividing 3 has a periodic
# orbit other than (1,1). In such an orbit every entry has order exactly 3 and al^-1 be has order exactly 9.
# For each group: al runs over class representatives of elements of order 3, be over all elements of order 3;
# we iterate Psi while the new entry has order exactly 3 and record the longest survival.  An orbit surviving
# MAXSTEPS steps is tested for exact periodicity (a periodic orbit up to conjugacy is periodic).
# Usage: sed 's#OUTFILE#out.txt#; s#NSTEPS#60#' round33_levels_periodic.g > run.g; gap -q -o 2500m run.g < /dev/null
# (batch 1 = the groups up to A12; put BATCH := 2;; in front of the script for PSL(3,8), PSU(3,8), A13, G2(3), O8+(2))
OUT := "OUTFILE";; MAXSTEPS := NSTEPS;;
PrintTo(OUT, "# periodic-orbit search for K3 (a_{i+2} = (a_i^-1 a_{i+1})^3, a_i^3 = 1)\n");
K3PeriodicSearch := function(T, name)
  local cls, all3, best, bestpair, al, be, A, B, U, C, k, c, npairs, hist, t0, has9, found, seen, j;
  t0 := Runtime();
  cls := Filtered(ConjugacyClasses(T), c -> Order(Representative(c)) = 3);
  has9 := ForAny(ConjugacyClasses(T), c -> Order(Representative(c)) = 9);
  if Length(cls) = 0 or not has9 then
    AppendTo(OUT, name, " |T|=", Size(T), " order-3 classes ", Length(cls), " elements of order 9: ", has9,
             " -> no periodic orbit possible\n");
    return;
  fi;
  all3 := Concatenation(List(cls, AsList));
  best := 0; bestpair := fail; npairs := 0; hist := ListWithIdenticalEntries(MAXSTEPS + 1, 0); found := 0;
  for c in cls do
    al := Representative(c);
    for be in all3 do
      npairs := npairs + 1;
      A := al; B := be; k := 0;
      while k < MAXSTEPS do
        U := A^-1 * B; C := U^3;
        if IsOne(C) or not IsOne(C^3) then break; fi;
        A := B; B := C; k := k + 1;
      od;
      hist[k + 1] := hist[k + 1] + 1;
      if k > best then best := k; bestpair := [al, be]; fi;
      if k = MAXSTEPS then
        # exact periodicity check of the orbit of (A, B)
        seen := [[A, B]];
        for j in [1 .. 2000] do
          U := A^-1 * B; C := U^3;
          if IsOne(C) or not IsOne(C^3) then break; fi;
          A := B; B := C;
          if [A, B] in seen then found := found + 1;
            AppendTo(OUT, "  PERIODIC ORBIT: name=", name, " al=", al, " be=", be, " period<=", Length(seen), "\n");
            break; fi;
          Add(seen, [A, B]);
        od;
      fi;
    od;
  od;
  AppendTo(OUT, name, " |T|=", Size(T), " order-3 classes ", Length(cls), " #elements of order 3 ", Length(all3),
           " pairs ", npairs, " longest survival ", best, " survival histogram ", hist{[1 .. Minimum(best + 1, MAXSTEPS + 1)]},
           " periodic ", found, " time ", Runtime() - t0, " ms\n");
end;;
if not IsBound(BATCH) then BATCH := 1; fi;
if BATCH = 1 then
K3PeriodicSearch(PSL(3,3), "PSL(3,3)"); K3PeriodicSearch(PSU(3,3), "PSU(3,3)"); K3PeriodicSearch(PSL(3,4), "PSL(3,4)");
K3PeriodicSearch(MathieuGroup(11), "M11"); K3PeriodicSearch(MathieuGroup(12), "M12"); K3PeriodicSearch(AlternatingGroup(7), "A7");
K3PeriodicSearch(AlternatingGroup(8), "A8");
K3PeriodicSearch(PSp(4,3), "PSp(4,3)");
K3PeriodicSearch(AlternatingGroup(9), "A9");
K3PeriodicSearch(AlternatingGroup(10), "A10");
K3PeriodicSearch(PSp(6,2), "PSp(6,2)");
K3PeriodicSearch(PSU(4,3), "PSU(4,3)");
K3PeriodicSearch(PSL(4,3), "PSL(4,3)");
K3PeriodicSearch(AlternatingGroup(11), "A11");
K3PeriodicSearch(AlternatingGroup(12), "A12");
fi;
if BATCH = 2 then
K3PeriodicSearch(PSL(3,8), "PSL(3,8)");
K3PeriodicSearch(PSU(3,8), "PSU(3,8)");
K3PeriodicSearch(AlternatingGroup(13), "A13");
K3PeriodicSearch(SimpleGroup("G2(3)"), "G2(3)");
K3PeriodicSearch(SimpleGroup("O8+(2)"), "O8+(2)");
fi;
AppendTo(OUT, "DONE\n");
QUIT;
