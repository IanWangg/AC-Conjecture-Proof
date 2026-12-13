F := FreeGroup("x","y");; x := F.1;; y := F.2;;
W := "XYXXyyxxxYYXyxyXXXYYxxxy";;
wd := function(s) local r, ch; r := One(F); for ch in s do
  if ch = 'x' then r := r*x; elif ch = 'X' then r := r*x^-1; elif ch = 'y' then r := r*y; else r := r*y^-1; fi; od; return r; end;;
G := F / [wd(Concatenation(W, "x")), x^2];;
L := LowIndexSubgroupsFpGroup(G, 16);;
for H in L do
  if Index(G,H) = 16 then
    hom := FactorCosetAction(G, H);
    I := Image(hom);
    if Size(I) = 336 then
      Print("X ", Image(hom,G.1), "\nY ", Image(hom,G.2), "\n");
      Print("structure ", StructureDescription(I), "\n");
      break;
    fi;
  fi;
od;
QUIT;
