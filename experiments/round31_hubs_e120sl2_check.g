# Independent re-check (GAP) of the SL2(F_7) homomorphisms found by round31_hubs_e120sl2.py
# for the 4 open E120 candidates (research/round-30-bridgelemma.md §4.4).
f := FreeGroup("x", "y");; x := f.1;; y := f.2;;
one := Z(7)^0;;
A := [[0,6],[1,2]]*one;;
B1 := [[1,1],[3,4]]*one;;  B2 := [[0,3],[2,5]]*one;;
cands := [
  [ "XXXXyyyxxxYYYY", x^-4*y^3*x^3*y^-4, x^-4*y^-1*x^3*y^-1, x^-1*y^-4*x^-1*y^3, B1 ],
  [ "XXXXYYYxxxyyyy", x^-4*y^-3*x^3*y^4, x^-4*y*x^3*y,       x^-1*y^-3*x^-1*y^4, B2 ],
  [ "XXXXyyyyxxxYYY", x^-4*y^4*x^3*y^-3, x^-4*y*x^3*y,       x^-1*y^-3*x^-1*y^4, B2 ],
  [ "XXXXYYYYxxxyyy", x^-4*y^-4*x^3*y^3, x^-4*y^-1*x^3*y^-1, x^-1*y^-4*x^-1*y^3, B1 ] ];;
for c in cands do
  ev := w -> MappedWord(w, [x, y], [A, c[5]]);;
  Print(c[1], ": det(x)=", Determinant(A), " det(y)=", Determinant(c[5]),
        " w->I: ", ev(c[2]) = IdentityMat(2, GF(7)),
        "  tr r = ", Trace(ev(c[3])), "  tr t = ", Trace(ev(c[4])), "  tr t^-1 = ", Trace(ev(c[4]^-1)),
        "  |<x,y>| = ", Size(Group(A, c[5])), "\n");
od;
QUIT;
