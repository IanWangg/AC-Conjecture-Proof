# Type M local group: a_2^-1 a_0^k a_2 = a_0^k a_1^e ; u = a_0^k (order n = m/gcd(m,k)), b = a_2, w = u^-1 b^-1 u b = a_1^e
# relators: u^n, b^m, w^m, (w^(e k) b^e)^n
F := FreeGroup("u","b");; u := F.1;; b := F.2;;
res := [];
for m in [2..12] do
  for k in [1..m-1] do
    for e in [1,-1] do
      n := m / Gcd(m,k);
      w := u^-1*b^-1*u*b;
      rels := [u^n, b^m, w^m, (w^(e*k)*b^e)^n];
      ct := CosetTableFromGensAndRels([u,b], rels, [] : max := 400000, silent := true);
      if ct = fail then
        Print("m=",m," k=",k," e=",e," n=",n,"  P infinite or > 4e5\n");
      else
        G := Group(List(ct{[1,3]}, PermList));
        ob := Order(G.2); ou := Order(G.1);
        Print("m=",m," k=",k," e=",e," n=",n,"  |P|=",Size(G),"  ord(b)=",ob,"  ord(u)=",ou, "  ord(w)=", Order(G.1^-1*G.2^-1*G.1*G.2), "\n");
      fi;
    od;
  od;
od;
QUIT;
