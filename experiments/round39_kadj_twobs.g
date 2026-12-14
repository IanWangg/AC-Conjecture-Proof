# Round 39 kadj (research/round-39-kadj.md section 3.2).  Run: gap -q -o 2g round39_kadj_twobs.g < /dev/null > twobs.txt
# (the Round 39 run was stopped during the P = 5 targets once the cover was complete; see results/round39_kadj_twobs.txt)
# Round 39 kadj: finite-quotient obstruction to twist-symmetric base partners.
# G_P = <x,y | x^P y^2>.  r = primitive with ab (P,2), p0 with (p0, r) a basis, chi(p0) = 1.
# Twist-fixed subgroups (up to conjugacy, all twists): K(n,e) = < p0 r^n , r^e p0 r^n r^-e >, n in Z, e = +-1.
# For an epimorphism pi: G_P -> Q, the images depend on n mod m = ord(pi r).  If for all (n mod m, e) the Q-class of pi(c)
# does not meet pi(K(n,e)), no base partner has a twist symmetry.
SetPrintFormattingStatus("*stdout*", false);
F := FreeGroup("x","y"); fx := F.1; fy := F.2;
wd := function(s) local w, c; w := One(F);
  for c in s do if c = 'x' then w := w*fx; elif c = 'X' then w := w*fx^-1; elif c = 'y' then w := w*fy; else w := w*fy^-1; fi; od; return w; end;
DATA := [ [7, "xyXYXXXYXXXYXXXXYXXXYXXXYXyxxxxyxxxyxxxyxxx", "xxxyxxxyx", "xxxyx"],
          [5, "YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx", "xxyxxyx", "xxyx"] ];
targets := [];
for q in [4,5,7,8,9,11,13,16,17,19,23,25,27,29] do Add(targets, [Concatenation("PSL(2,", String(q), ")"), PSL(2,q)]); od;
for q in [3,5,7,9,11,13] do Add(targets, [Concatenation("Image(IsomorphismPermGroup(SL(2,", String(q), ")))"), Image(IsomorphismPermGroup(SL(2,q)))]); od;
for n in [5..8] do Add(targets, [Concatenation("A", String(n)), AlternatingGroup(n)]); od;
for n in [5..7] do Add(targets, [Concatenation("S", String(n)), SymmetricGroup(n)]); od;
for q in [2,3] do Add(targets, [Concatenation("PSL(3,", String(q), ")"), PSL(3,q)]); od;

for D in DATA do
  P := D[1]; G := F/[fx^P*fy^2]; c := wd(D[2]); r := wd(D[3]); p0 := wd(D[4]);
  Print("P = ", P, "\n");
  for T in targets do
    homs := GQuotients(G, T[2]);
    for h in homs do
      Q := Image(h); a := Image(h, G.1); b := Image(h, G.2);
      pc := MappedWord(c, [fx,fy], [a,b]); pr := MappedWord(r, [fx,fy], [a,b]); pp := MappedWord(p0, [fx,fy], [a,b]);
      m := Order(pr); ok := true; bad := [];
      for n in [0..m-1] do for e in [1,-1] do
        g1 := pp*pr^n; g2 := pr^e*g1*pr^-e; H := Subgroup(Q, [g1, g2]);
        if ForAny(ConjugacyClasses(H), cl -> IsConjugate(Q, Representative(cl), pc)) then ok := false; Add(bad, [n,e]); fi;
      od; od;
      Print("Q ", P, " ", T[1], " ", Size(Q), " ", m, " ", ok, " meets=", List(bad, z -> Concatenation(String(z[1]), ":", String(z[2]))), " x=", ListPerm(a, NrMovedPoints(Q) + Maximum(0, LargestMovedPoint(Q) - NrMovedPoints(Q))), " y=", ListPerm(b, LargestMovedPoint(Q)), "\n");
    od;
  od;
od;
QUIT;
