# Round 32 (levels): search for homomorphisms M_3(W,c) -> Aut(T) with c <> 1, for almost simple Aut(T).
# Candidates A = (XYYXyxyXYxyxYXXYxyXyxYxy, c = Y) and B = (xyXyxYxyXYYXyxyXYxyxYXXY, c = X) of L24_53.
# M_3 = <x, y | W c, c^3>.  For A (c = y^-1): y -> al of order 3, x -> tau, relation W(tau, al) = al.
# For B (c = x^-1): x -> al of order 3, y -> tau, relation W(al, tau) = al.
# al runs over ALL elements of order 3 of G = Aut(T), tau over representatives of the conjugacy classes of G;
# every homomorphism with c of order 3 is conjugate to one tested.  Any solution has non-abelian image
# (W lies in F2'', so an abelian image would force c = 1).  Output appended to OUTFILE.
# Groups: PGammaL(2,q) for the q listed below (field automorphisms included), PGammaL(3,q), q = 3, 4, 5.
# Usage: sed 's#OUTFILE#path#' round32_levels_autsearch.g > run.g ; gap -q -o 2g run.g < /dev/null
# Positive control (run separately): M_3(R, y) of L24_53 maps onto PGL(2,17).  With R = "XXYxyXyxYxyXYYXyxyXYxyxY",
#   G := PGammaL(2,17); count al (order 3), tau (class reps) with ev(R, tau, al) = al^-1   ->  16 solutions
#   (c = y, so y -> al and Wc = 1 means W(tau, al) = al^-1); the same count in PGammaL(2,16) is 0.
ev := function(s, gx, gy) local w, ch; w := gx^0;
  for ch in s do
    if ch = 'x' then w := w*gx; elif ch = 'X' then w := w/gx;
    elif ch = 'y' then w := w*gy; elif ch = 'Y' then w := w/gy; fi;
  od; return w; end;;
WA := "XYYXyxyXYxyxYXXYxyXyxYxy";; WB := "xyXyxYxyXYYXyxyXYxyxYXXY";;
groups := [];;
# prime q: PGammaL(2,q) = PGL(2,q), where a solution would contradict the integer Groebner basis {1} (cross-check)
for q in [4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 43, 47, 49, 64, 81, 121, 125, 128, 169] do
  Add(groups, [Concatenation("PGammaL(2,", String(q), ")"), PGammaL(2, q)]); od;
for q in [3, 4, 5] do Add(groups, [Concatenation("PGammaL(3,", String(q), ")"), PGammaL(3, q)]); od;
for g in groups do
  G := g[2];; t0 := Runtime();;
  cl := ConjugacyClasses(G);;
  reps := List(cl, Representative);;
  o3 := Concatenation(List(Filtered(cl, C -> Order(Representative(C)) = 3), AsList));;
  solA := 0;; solB := 0;;
  for al in o3 do
    for tau in reps do
      if ev(WA, tau, al) = al then solA := solA + 1;
        AppendTo("OUTFILE", "  SOLUTION A in ", g[1], ": x -> ", tau, ", y -> ", al, "\n"); fi;
      if ev(WB, al, tau) = al then solB := solB + 1;
        AppendTo("OUTFILE", "  SOLUTION B in ", g[1], ": x -> ", al, ", y -> ", tau, "\n"); fi;
    od;
  od;
  AppendTo("OUTFILE", g[1], " |G|=", Size(G), " classes=", Length(cl), " order-3 elements=", Length(o3),
           " solutions A=", solA, " B=", solB, " (", Int((Runtime()-t0)/1000), "s)\n");
od;
QUIT;
