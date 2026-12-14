# Round 43 twfam: independent GAP check of experiments/round43_twfam_jg.py (no shared code).
# Input (read before this file): UG := list of words u_g (strings over x, X, y, Y).
# For each word: Alexander polynomial from the Fox derivative in y (the Python script uses the derivative in x),
#   Delta = (d w / d y)^phi * (s - 1) / (s^3 - 1)  with phi(x) = s^3, phi(y) = s^-7 (up to a unit +-s^k),
# Brown's criterion for f = (3, -7) (unique maximum and unique minimum along the cyclic path; the word is cyclically
# reduced), factorization over Z (GAP Factors), and the verdict CLOSED / fibred-open / not-fibred.
# Output lines: "CHK <word> fibred=<0|1> deg=<n> monic=<0|1> proper=<number of proper monic divisors, value +-1 at 1> <verdict>"
s := Indeterminate(Rationals, "s");
PrimZ := function(f)
  local c, L, g;
  c := CoefficientsOfUnivariatePolynomial(f);
  L := Lcm(List(c, DenominatorRat)); c := c * L;
  g := Gcd(c); c := c / g;
  if c[Length(c)] < 0 then c := -c; fi;
  return UnivariatePolynomial(Rationals, c, 1);
end;
for w in UG do
  e := 0; pts := []; Dy := 0 * s; K := 400;
  for c in w do
    Add(pts, e);
    if c = 'y' then Dy := Dy + s^(e + K); fi;
    if c = 'Y' then Dy := Dy - s^(e + 7 + K); fi;
    if c = 'x' then e := e + 3; elif c = 'X' then e := e - 3; elif c = 'y' then e := e - 7; else e := e + 7; fi;
  od;
  if e <> 0 then Error("f(w) <> 0"); fi;
  mx := Maximum(pts); mn := Minimum(pts);
  fib := Number(pts, z -> z = mx) = 1 and Number(pts, z -> z = mn) = 1;
  q := Dy * (s - 1);
  r := QuotientRemainder(q, s^3 - 1);
  if not IsZero(r[2]) then Error("not divisible"); fi;
  D := r[1];
  cf := CoefficientsOfUnivariatePolynomial(D);
  i0 := PositionProperty(cf, c -> c <> 0);
  cf := cf{[i0 .. Length(cf)]};
  D := UnivariatePolynomial(Rationals, cf, 1);
  n := Length(cf) - 1;
  monic := AbsInt(cf[1]) = 1 and AbsInt(cf[Length(cf)]) = 1;
  # factor over Q (GAP Factors), then make each factor primitive in Z[s] (Gauss's lemma)
  fs := Factors(D);
  fs := List(fs, PrimZ);
  fs := Filtered(fs, f -> DegreeOfLaurentPolynomial(f) > 0);
  proper := 0;
  for sub in Combinations([1 .. Length(fs)]) do
    if Length(sub) > 0 and Length(sub) < Length(fs) then
      p := Product(fs{sub});
      c2 := CoefficientsOfUnivariatePolynomial(p);
      d := Length(c2) - 1;
      if d > 0 and d < n and AbsInt(c2[1]) = 1 and AbsInt(c2[Length(c2)]) = 1 and AbsInt(Value(p, 1)) = 1 then
        proper := proper + 1;
      fi;
    fi;
  od;
  if fib and proper = 0 then v := "CLOSED"; elif fib then v := "fibred-open"; else v := "not-fibred"; fi;
  if fib then fb := 1; else fb := 0; fi; if monic then mo := 1; else mo := 0; fi;
  Print("CHK ", w, " fibred=", fb, " deg=", n, " monic=", mo, " proper=", proper, " ", v, "\n");
od;
QUIT;
