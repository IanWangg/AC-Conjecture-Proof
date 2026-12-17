# round55_thick_x4char.g -- Round 55, track thick.  Written for this round (research/round-55-thick.md, section 2.3).
# Exact PSL(2,C) character computation for the two m = 32 D_FAIL orbits with relator x^4YXY (= x^5 (yx)^-2).
# In G = <x,y,z | r1,r2,r3>, z is a word in x,y (ZWORD below; derivation in the report), and every irreducible
# PSL(2,C) representation has tr x = root of c^2+c-1 (x of order 5) and tr xy = 0 (xy of order 2) up to sign.
# Normal form X = [[c,1],[-1,0]], Y = [[0,-s],[1/s,t]] (s = E(4), so tr XY = s + 1/s = 0), t = tr Y free.
# For each key, each c in {E(5)+E(5)^4, E(5)^2+E(5)^3} and each relator r_i and sign e, compute
# g_{i,e}(t) = gcd of the entries of r_i(X,Y,Z(X,Y)) - e*I over CF(20), then the common gcd over the relators.
# Usage: gap -q -o 2g round55_thick_x4char.g < /dev/null
SizeScreen([4096, 24]);
K := CF(20);
t := Indeterminate(K, "t");
one := t^0; zero := 0*t;
s := E(4);
Adj := m -> [[m[2][2], -m[1][2]], [-m[2][1], m[1][1]]];
Ev := function(w, M)
  local P, ch;
  P := [[one, zero], [zero, one]];
  for ch in w do P := P * M[Position("xXyYzZ", ch)]; od;
  return P;
end;
Deg := function(g) if IsZero(g) then return -1; fi; return DegreeOfLaurentPolynomial(g); end;
data := [ ["xxxxYXY,xYYxZZZZZy,xYYYxzzzzzzzzzy", "yxYYxyxYYxyxYYYx"],
          ["xxxxYXY,xYYxZZZZZy,xyxYYYxzzzzyxYY", "yxYYxyxYYxyxYYYx"] ];
# second key: z = A C^-1 with A = yxYYx (z^5), C = XyyyXYXyyXY (z^4): the same word as A^2 B^-1 for the first key
data[2][2] := "yxYYxyxYYxyxYYYx";
for d in data do
  rels := SplitString(d[1], ",");
  for c in [E(5) + E(5)^4, E(5)^2 + E(5)^3] do
    Xm := [[c*one, one], [-one, zero]]; Xi := Adj(Xm);
    Ym := [[zero, -s*one], [s^-1*one, t]]; Yi := Adj(Ym);
    Zm := Ev(d[2], [Xm, Xi, Ym, Yi]); Zi := Adj(Zm);
    M := [Xm, Xi, Ym, Yi, Zm, Zi];
    gs := [];
    for r in rels do
      P := Ev(r, M);
      best := [];
      for e in [1, -1] do
        g := Gcd(Gcd(P[1][2], P[2][1]), Gcd(P[1][1] - e*one, P[2][2] - e*one));
        Add(best, g);
        Print(d[1], " c=", c, " rel ", r, " e=", e, " deg(entries) ", List([P[1][1], P[1][2]], Deg), " gcd degree ", Deg(g), "\n");
      od;
      Add(gs, best);
    od;
    # common solutions: for each sign pattern
    for e2 in [1, 2] do for e3 in [1, 2] do
      g := Gcd(gs[2][e2], gs[3][e3]);
      Print("  COMMON signs r2 ", [1,-1][e2], " r3 ", [1,-1][e3], " degree ", Deg(g), "\n");
      if Deg(g) > 0 then Print("    g = ", g, "\n"); fi;
    od; od;
  od;
od;
QUIT;
