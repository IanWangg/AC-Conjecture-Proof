# For the AP conjugation law with u = a_0^k of order n = m/gcd(m,k) (k mod m not m/2): find a finite quotient of
# P(m,k,e) = <u,b | u^n, b^m, w^m, (w^(e k) b^e)^n>, w = u^-1 b^-1 u b, in which b has order exactly m.
F := FreeGroup("u","b");; u := F.1;; b := F.2;;
for m in [3,4,5,6,8,9,10,12] do
  for k in [1..m-1] do
    if 2*k <> m then
    for e in [1,-1] do
      n := m / Gcd(m,k);
      w := u^-1*b^-1*u*b;
      P := F / [u^n, b^m, w^m, (w^(e*k)*b^e)^n];
      found := false; deg := 0;
      for N in [1..18] do
        L := LowIndexSubgroupsFpGroup(P, N);
        for H in L do
          if Index(P,H) = N then
            hom := FactorCosetAction(P, H);
            if Order(Image(hom, P.2)) = m then found := true; deg := N; break; fi;
          fi;
        od;
        if found then break; fi;
      od;
      Print("m=",m," k=",k," e=",e," n=",n,"  quotient with ord(b)=m: ", found, " degree ", deg, "\n");
    od;
    fi;
  od;
od;
QUIT;
