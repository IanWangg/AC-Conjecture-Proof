# Round 33, track e977: are the fake-torus neighbours of V20b / U18a torus knot groups?
# For each word w we compare G_w = <a,b | w> with the torus knot group T(p,q) = <a,b | a^p b^-q>:
#  (1) the profile of subgroups of index <= NIDX: multiset of [index, abelian invariants] (LowIndexSubgroupsFpGroup);
#  (2) the number of epimorphisms (up to automorphisms of the target) onto small non-abelian simple groups.
# A difference in either proves non-isomorphism.  Usage: gap -q -o 2g round33_e977_fakegroups.g < /dev/null
F := FreeGroup("a","b");; a := F.1;; b := F.2;;
wordof := function(s) local w, c;
  w := One(F);
  for c in s do
    if c = 'x' then w := w*a; elif c = 'X' then w := w*a^-1;
    elif c = 'y' then w := w*b; elif c = 'Y' then w := w*b^-1; fi;
  od; return w; end;;
profile := function(G, n) local L;
  L := LowIndexSubgroupsFpGroup(G, n);
  L := List(L, H -> [Index(G, H), AbelianInvariants(H)]);
  Sort(L); return L; end;;
targets := [AlternatingGroup(5), PSL(2,7), AlternatingGroup(6), PSL(2,8), PSL(2,11), PSL(2,13), PSL(2,17), AlternatingGroup(7), PSL(2,19), PSL(2,23)];;
epis := function(G) return List(targets, T -> Length(GQuotients(G, T))); end;;
cases := [
  ["V20b-f1", "XXXXYxxyyxxYYxYYxxy", 2, 11],
  ["V20b-f2", "XXXYYXXYxxyyxxYXXYY", 2, 11],
  ["U18a-g1", "XXXXXYXYXyyXYYxxxxyyxYY", 3, 7],
  ["U18a-g2", "XXXXYYxYXyyyyXYYYxyyxYY", 3, 7],
  ["E72-o9 (control, known T(2,5))", "XXXYYXXYY", 2, 5]
];;
NIDX := 7;;
tor := rec();;
for c in cases do
  G := F / [wordof(c[2])];;
  key := Concatenation(String(c[3]), ",", String(c[4]));;
  if not IsBound(tor.(key)) then
    T := F / [a^c[3]*b^-c[4]];;
    tor.(key) := [profile(T, NIDX), epis(T)];;
    Print("TORUS T(", key, ") epis ", tor.(key)[2], " profile size ", Length(tor.(key)[1]), "\n");
  fi;
  pr := profile(G, NIDX);; ep := epis(G);;
  Print(c[1], " ", c[2], " vs T(", key, "): profile size ", Length(pr), " equal ", pr = tor.(key)[1], "; epis ", ep, " equal ", ep = tor.(key)[2], "\n");
  if pr <> tor.(key)[1] then
    Print("   first profile difference: ", Difference(pr, tor.(key)[1]){[1..Minimum(3, Length(Difference(pr, tor.(key)[1])))]}, " / ", Difference(tor.(key)[1], pr){[1..Minimum(3, Length(Difference(tor.(key)[1], pr)))]}, "\n");
  fi;
od;
QUIT;
