# round54_thick_gquot.g -- Round 54, track thick.  Written for this round.
# Independent GAP check of a negative verdict of round54_thick_pslsearch.py: the group of the tight m = 31 orbit
# (xY^4xZyZ, xYzXYxZxZ, x^3zx^2zx^2zx^2z) is perfect and has no epimorphism onto A5 or PSL(2,p), 7 <= p <= 31.
# (Dickson: the perfect subgroups of PSL(2,p) are 1, A5 and PSL(2,p), so a perfect group has no non-trivial
# homomorphism to PSL(2,p) for these p.)   Run: gap -q -o 2g round54_thick_gquot.g < /dev/null
F := FreeGroup("x", "y", "z");
W := function(s) local w, c, i;
  w := One(F);
  for c in s do
    i := Position("xyz", LowercaseChar(c));
    if c in "XYZ" then w := w * GeneratorsOfGroup(F)[i]^-1; else w := w * GeneratorsOfGroup(F)[i]; fi;
  od;
  return w;
end;
G := F / List(["xYYYYxZyZ", "xYzXYxZxZ", "xxxzxxzxxzxxz"], W);
Print("abelian invariants ", AbelianInvariants(G), "\n");
for H in [AlternatingGroup(5), PSL(2,7), PSL(2,11), PSL(2,13), PSL(2,17), PSL(2,19), PSL(2,23), PSL(2,29), PSL(2,31)] do
  Print(Size(H), " epimorphisms: ", Length(GQuotients(G, H)), "\n");
od;
QUIT;
