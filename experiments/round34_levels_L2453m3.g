# Round 34 (levels): finite-group steps of the level-3 closure of L24_53 by the coordinate u' = XYxYXyxyy
# (research/round-34-levels.md, section 4.2).  gap -q -o 1g experiments/round34_levels_L2453m3.g < /dev/null
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
G := F / [ x^-1*y^-1*x*y^-1*x^-1*y*x*y*y, y^7 ];;          # <x,y | u', y^7>
Print("index of <x> in <x,y | u', y^7> = ", Index(G, Subgroup(G, [G.1])), "\n");
F2 := FreeGroup("p","q");; p := F2.1;; q := F2.2;;
H := F2 / [p^2*q*p^-2*q^-2, (q^-1*p)^3];;                   # local group H_3
Print("|H_3| = ", Size(H), ", [H_3 : <q>] = ", Index(H, Subgroup(H,[H.2])), ", [H_3 : <q^7>] = ", Index(H, Subgroup(H,[H.2^7])), "\n");
Print("H_3 = ", StructureDescription(Image(IsomorphismPermGroup(H))), "\n");
QUIT;
