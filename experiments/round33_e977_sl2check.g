F := GF(11);; one := One(F);;
A := [[0,1],[10,4]]*one;; B := [[0,3],[7,2]]*one;;
ev := function(w, A, B) local M, c; M := IdentityMat(2, F);
  for c in w do
    if c = 'x' then M := M*A; elif c = 'X' then M := M*A^-1;
    elif c = 'y' then M := M*B; elif c = 'Y' then M := M*B^-1; fi;
  od; return M; end;;
Print("det ", Determinant(A), " ", Determinant(B), "\n");
Print("H(A,B)=I: ", ev("xxxxYYYYYXyyyyyy", A, B) = IdentityMat(2,F), "\n");
for w in ["xxxxxxyxy", "yyxxxxx", "yyyyyyyxYYYYYYx", "yyyyXYYYYYX"] do
  Print(w, " trace ", IntFFE(TraceMat(ev(w, A, B))), " order ", Order(ev(w,A,B)), "\n");
od;
G := Group(A, B);; Print("|<A,B>| = ", Size(G), "\n");
QUIT;
