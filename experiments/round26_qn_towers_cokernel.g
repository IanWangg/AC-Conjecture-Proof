# Is <x,y | C', R^m> finite?  If so, [x,y] has finite order in Q/<<C'>> for Q = <x,y | R^m>,
# and Theorem U (Lean: not_obstructs_of_cokernel_torsion) shows AK(3) is AC-trivial in Q.
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
c := x^-1*y^-1*x*y;;
Cp := c^3*x^-1*y^2;;
Rs := [ ["b=xyxYXY", x*y*x*y^-1*x^-1*y^-1], ["c=YxxxyXXXX", y^-1*x^3*y*x^-4],
        ["xxxYYYY", x^3*y^-4], ["[x,y]", x*y*x^-1*y^-1] ];;
for R in Rs do
  for m in [2..12] do
    rels := [Cp, R[2]^m];;
    ab := AbelianInvariants(F/rels);;
    ct := CosetTableFromGensAndRels([x,y], rels, [] : max := 2000000, silent := true);;
    if ct = fail then s := "fail(>2e6)"; else s := Length(ct[1]); fi;
    # order of the image of c, if finite
    oc := "?";
    if ct <> fail then
      G := F/rels;; hom := IsomorphismPermGroup(G);;
      oc := Order(Image(hom, MappedWord(c,[x,y],GeneratorsOfGroup(G))));;
    fi;
    Print(R[1], " m=", m, " ab=", ab, " |<x,y|C',R^m>|=", s, " ord(c)=", oc, "\n");
  od;
od;
QUIT;
