# round55_thick_torus.g -- Round 55, track thick.  Written for this round (research/round-55-thick.md, 2.3 and 3).
# Exact PSL(2,C) characters of balanced presentations with a "torus" relator a^(n-1) B A B (i.e. (ab)^2 = a^n) in
# which the third generator c is a word W(a,b) in the group.  In an irreducible representation a^n = (ab)^2 is
# central, so a has order n and ab order 2 in PSL(2,C): tr a = E(n)^k + E(n)^-k, tr ab = 0, and the representation is
# A = [[cc,1],[-1,0]], B = [[0,-s],[1/s,t]] (s = E(4)), t = tr B free.  For each relator r and sign e the script
# computes the gcd over CF(lcm(4,n)) of the entries of r(A,B,W(A,B)) - e*I, then the common gcd for each sign
# pattern.  A common root t gives an irreducible PSL(2,C) representation; no common root for all k and all signs
# means: no irreducible SL(2,C) representation (then G = 1 if G is the group of an integral homology sphere, by
# Zentner 2018; never used here: every case below has a root).
# Usage: gap -q -o 2g round55_thick_torus.g < /dev/null
SizeScreen([4096, 24]);
Adj := m -> [[m[2][2], -m[1][2]], [-m[2][1], m[1][1]]];
Deg := function(g) if IsZero(g) then return -1; fi; return DegreeOfLaurentPolynomial(g); end;
Run := function(key, n, roles, W)
  local K, t, one, zero, s, Ev, rels, k, cc, A, B, C, M, gs, r, P, best, e, g, e2, e3, i, signs, pat;
  K := CF(Lcm(4, n));
  t := Indeterminate(K, "t");
  one := t^0; zero := 0*t; s := E(4);
  Ev := function(w, M)
    local P, ch;
    P := [[one, zero], [zero, one]];
    for ch in w do P := P * M.([ch]); od;
    return P;
  end;
  rels := SplitString(key, ",");
  for k in [1 .. Int((n - 1) / 2)] do
    cc := E(n)^k + E(n)^-k;
    A := [[cc*one, one], [-one, zero]];
    B := [[zero, -s*one], [s^-1*one, t]];
    M := rec();
    M.([roles[1]]) := A; M.([UppercaseChar(roles[1])]) := Adj(A);
    M.([roles[2]]) := B; M.([UppercaseChar(roles[2])]) := Adj(B);
    C := Ev(W, M);
    M.([roles[3]]) := C; M.([UppercaseChar(roles[3])]) := Adj(C);
    gs := [];
    for r in rels do
      P := Ev(r, M);
      best := [];
      for e in [1, -1] do
        Add(best, Gcd(Gcd(P[1][2], P[2][1]), Gcd(P[1][1] - e*one, P[2][2] - e*one)));
      od;
      Add(gs, best);
    od;
    for pat in Tuples([1, 2], Length(rels)) do
      g := gs[1][pat[1]];
      for i in [2 .. Length(rels)] do g := Gcd(g, gs[i][pat[i]]); od;
      if Deg(g) > 0 then
        Print(key, " n=", n, " k=", k, " signs ", List(pat, j -> [1, -1][j]), " COMMON degree ", Deg(g), "\n");
        Print("   g = ", g, "\n");
        Print("   factors over Q: ", List(Factors(PolynomialRing(Rationals, [t]), g * One(Rationals)), Deg), "\n");
      fi;
    od;
    Print(key, " n=", n, " k=", k, " done; per-relator gcd degrees ", List(gs, b -> List(b, Deg)), "\n");
  od;
end;
# the two m = 32 D_FAIL orbits (z = W(x,y)), cf. round55_thick_x4char.g
Run("xxxxYXY,xYYxZZZZZy,xYYYxzzzzzzzzzy", 5, "xyz", "yxYYxyxYYxyxYYYx");
Run("xxxxYXY,xYYxZZZZZy,xyxYYYxzzzzyxYY", 5, "xyz", "yxYYxyxYYxyxYYYx");
# three tight open census orbits of Round 54 (PRE_D_OK, m = 29, 31)
# (x^4YXY, xY^2xZ^4y, xY^3xz^7y): z^4 = A = yxYYx, z^7 = B = XyyyXY, z = A^2 B^-1
Run("xxxxYXY,xYYxZZZZy,xYYYxzzzzzzzy", 5, "xyz", "yxYYxyxYYxyxYYYx");
# (x^4YXY, xY^2xZ^4y, xY^3xz^9y): z^4 = A, z^9 = B, z = B A^-2
Run("xxxxYXY,xYYxZZZZy,xYYYxzzzzzzzzzy", 5, "xyz", "XyyyXYXyyXYXyyXY");
# (xY^2Z^2xz, x^6ZXZ, xy^9Zxz): (xz)^2 = x^7; y^2 = ZZxzx, y^9 = XZXz, y = y^9 (y^2)^-4
Run("xYYZZxz,xxxxxxZXZ,xyyyyyyyyyZxz", 7, "xzy", "XZXzXZXzzXZXzzXZXzzXZXzz");
QUIT;
