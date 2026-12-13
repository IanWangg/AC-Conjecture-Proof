# Round 32 (levels): second run of the search of experiments/round32_levels_autsearch.g (same method), now for
# G = Aut(T), T further small simple groups (GAP SimpleGroup + AutomorphismGroup, made a permutation group).
# All homomorphisms M_3(W,c) -> G with c of order 3, up to conjugacy, for the L24_53 candidates
#   A = (XYYXyxyXYxyxYXXYxyXyxYxy, c = Y): y -> al (order 3), x -> tau, W(tau, al) = al;
#   B = (xyXyxYxyXYYXyxyXYxyxYXXY, c = X): x -> al (order 3), y -> tau, W(al, tau) = al;
# al over all elements of order 3 of G, tau over class representatives.  Output appended to OUTFILE.
# Usage: sed 's#OUTFILE#path#' round32_levels_autsearch2.g > run.g ; gap -q -o 2g run.g < /dev/null
ev := function(s, gx, gy) local w, ch; w := gx^0;
  for ch in s do
    if ch = 'x' then w := w*gx; elif ch = 'X' then w := w/gx;
    elif ch = 'y' then w := w*gy; elif ch = 'Y' then w := w/gy; fi;
  od; return w; end;;
WA := "XYYXyxyXYxyxYXXYxyXyxYxy";; WB := "xyXyxYxyXYYXyxyXYxyxYXXY";;
for nm in ["PSU(3,3)", "PSp(4,3)", "Sz(8)", "J1", "PSL(3,4)", "PSU(3,4)", "PSU(3,5)", "M22", "PSL(2,243)", "PSL(2,256)"] do
  t0 := Runtime();;
  T := SimpleGroup(nm);; G := Image(IsomorphismPermGroup(AutomorphismGroup(T)));;
  cl := ConjugacyClasses(G);;
  reps := List(cl, Representative);;
  o3 := Concatenation(List(Filtered(cl, C -> Order(Representative(C)) = 3), AsList));;
  solA := 0;; solB := 0;;
  for al in o3 do
    for tau in reps do
      if ev(WA, tau, al) = al then solA := solA + 1;
        AppendTo("OUTFILE", "  SOLUTION A in Aut(", nm, "): x -> ", tau, ", y -> ", al, "\n"); fi;
      if ev(WB, al, tau) = al then solB := solB + 1;
        AppendTo("OUTFILE", "  SOLUTION B in Aut(", nm, "): x -> ", al, ", y -> ", tau, "\n"); fi;
    od;
  od;
  AppendTo("OUTFILE", "Aut(", nm, ") |G|=", Size(G), " classes=", Length(cl), " order-3 elements=", Length(o3),
           " solutions A=", solA, " B=", solB, " (", Int((Runtime()-t0)/1000), "s)\n");
od;
QUIT;
