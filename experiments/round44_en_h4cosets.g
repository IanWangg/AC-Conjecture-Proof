# Round 44, track en: HLT coset enumerations of H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4> over subgroups, with a 3*10^6 coset limit,
# compared with the index of the image in Q = H4/<<q^9>> (order 972) (research/round-44-en.md, section 2.2). Heuristic evidence only.
# usage: gap -q -o 1500m experiments/round44_en_h4cosets.g < /dev/null
F := FreeGroup("p","q");; p := F.1;; q := F.2;;
rels := [p^2*q*p^-2*q^-2, (p^-1*q)^4];;
Q := F/[p^2*q*p^-2*q^-2, (p^-1*q)^4, q^9];;
for sg in [[q, p^2], [q, p^-1*q*p], [p^2], [q, p^4]] do
  t := CosetTableFromGensAndRels([p, q], rels, sg : max := 3000000, silent := true);
  iQ := Index(Q, Subgroup(Q, List(sg, w -> MappedWord(w, [p, q], [Q.1, Q.2]))));
  if t = fail then Print(sg, ": H4 enumeration exceeded 3000000 cosets; index of the image in Q = ", iQ, "\n");
  else Print(sg, ": index in H4 = ", Length(t[1]), "; index of the image in Q = ", iQ, "\n"); fi;
od;
