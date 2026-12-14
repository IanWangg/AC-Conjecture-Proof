# Round 37, track uniform: independent GAP check of the four uniform models for W2_k (k = 5..KMAX).
# GAP acts on the right and multiplies left to right, the convention of experiments/round37_uniform_models.py.
# Points 1..n are Z/n (point i+1 = residue i), extra points n+1, n+2.  Prints, per model and k, whether W2_k = (), and
# the 33 pair verdicts (cycle structures differ); summary at the end.
# Usage: gap -q -o 2g -c 'KMAX := 40;' experiments/round37_uniform_modelcheck.g < /dev/null
if not IsBoundGlobal("KMAX") then KMAX := 30; fi;
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
W2 := k -> a^k*b*a^-1*b^-3*a*b*a^-k*b^2;;
Tw := function(k, e) return a^(k+1)*b^e*a^-k*b^e; end;;
Pw := function(k, m, e) return a^k*b^e*a^-1*b^m*a^-k*b^e; end;;
Qw := k -> a^k*b*a^-1*b^-1*a^-1*b^3*a*b^-1*a^-k*b^-1;;
Qpw := k -> a^k*b^-1*a^-1*b*a^-1*b^-3*a*b*a^-k*b;;
OBS := [[2,1],[-5,1],[-8,1],[5,1],[-2,-1],[5,-1],[8,-1],[-5,-1],[-3,1],[3,-1]];;
pn := function(m, e) if e > 0 then return Concatenation("P", String(m), "p"); else return Concatenation("P", String(m), "m"); fi; end;;
PAIRS := [["Tm","Tp"],["Tp","P2p"],["Tm","P2p"],["Tp","P-5p"],["Tm","P-5p"],["Tp","Q"],["P-2m","P2p"],["P2p","P-5p"],
  ["P2p","Q"],["P-2m","Q"],["P5m","P-5p"],["P-5p","Q"],["P5m","Q"],["Qp","Q"],["Tp","P-8p"],["Tm","P-8p"],["Tp","P5p"],
  ["Tm","P5p"],["P2p","P-8p"],["P-2m","P-8p"],["P2p","P5p"],["P-2m","P5p"],["P-5p","P-8p"],["P5m","P-8p"],["P-5p","P5p"],
  ["P5m","P5p"],["Q","P-8p"],["Qp","P-8p"],["Q","P5p"],["Qp","P5p"],["P8m","P-8p"],["P-8p","P5p"],["P-5m","P5p"]];;
shift := n -> PermList(List([1..n], i -> (i mod n) + 1));;
model := function(name, k) local n, x, y;
  if name = "U1" then n := 2*k; x := shift(n); y := (1, k+1, n+1);
  elif name = "A" then n := k-1; x := shift(n); y := (1, 3, 2, n+1, n+2);
  elif name = "B" then n := 4*k; x := shift(n); y := (1, k+1)*(2*k+1, 3*k+1)*(k+2, 2*k+2, 3*k+2);
  else n := 4*k; x := shift(n); y := (1, k+1)*(2*k+1, 3*k+1)*(k+2, 3*k+2, 2*k+2); fi;
  return [x, y]; end;;
cover := rec();;
for name in ["U1", "A", "B", "Bp"] do
  for k in [5..KMAX] do
    xy := model(name, k);
    deg := Maximum(LargestMovedPoint(xy[1]), LargestMovedPoint(xy[2]));
    ok := MappedWord(W2(k), [a, b], xy) = ();
    words := rec(Tp := Tw(k, 1), Tm := Tw(k, -1), Q := Qw(k), Qp := Qpw(k));
    for me in OBS do words.(pn(me[1], me[2])) := Pw(k, me[1], me[2]); od;
    cs := rec();
    for nm in RecNames(words) do cs.(nm) := CycleStructurePerm(MappedWord(words.(nm), [a, b], xy)); od;
    for pr in PAIRS do
      key := Concatenation(pr[1], "/", pr[2]);
      if not IsBound(cover.(key)) then cover.(key) := []; fi;
      if ok and cs.(pr[1]) <> cs.(pr[2]) then AddSet(cover.(key), [name, k]); fi;
    od;
    if not ok then Print("W2 NOT KILLED ", name, " ", k, "\n"); fi;
  od;
od;
bad := 0;;
for pr in PAIRS do
  key := Concatenation(pr[1], "/", pr[2]);
  ks := Set(List(cover.(key), t -> t[2]));
  ms := Set(List(cover.(key), t -> t[1]));
  if ks <> [5..KMAX] then bad := bad + 1; Print("UNCOVERED ", key, " ", Difference([5..KMAX], ks), "\n"); fi;
  Print(key, " models ", ms, "\n");
od;
Print("pairs uncovered for some 5 <= k <= ", KMAX, ": ", bad, "\n");
QUIT;
