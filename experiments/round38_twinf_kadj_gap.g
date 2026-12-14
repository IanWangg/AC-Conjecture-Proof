F := FreeGroup("x","y");; x := F.1;; y := F.2;;
Wd := function(s) local w, c; w := One(F); for c in s do if c='x' then w:=w*x; elif c='X' then w:=w*x^-1; elif c='y' then w:=w*y; elif c='Y' then w:=w*y^-1; fi; od; return w; end;;
res := [];;
DoW := function(Ws, pairs, maxidx) local GW, it, H, hom, Q, a, b, todo, pr, u, v, n, cnt;
  GW := F / [Wd(Ws)];; todo := ShallowCopy(pairs);; cnt := 0;;
  it := LowIndexSubgroupsFpGroupIterator(GW, maxidx);;
  while not IsDoneIterator(it) and Length(todo) > 0 do
    H := NextIterator(it); n := Index(GW, H); if n = 1 then continue; fi; cnt := cnt + 1;
    hom := FactorCosetAction(GW, H);; Q := Image(hom);; a := Image(hom, GW.1);; b := Image(hom, GW.2);;
    for pr in ShallowCopy(todo) do
      u := MappedWord(Wd(pr[1]), [x,y], [a,b]);; v := MappedWord(Wd(pr[2]), [x,y], [a,b]);;
      if not (IsConjugate(Q, u, v) or IsConjugate(Q, u, v^-1)) then
        Add(res, [Ws, pr[1], pr[2], n, ListPerm(a, n) - 1, ListPerm(b, n) - 1]); Remove(todo, Position(todo, pr)); fi;
    od;
  od;
  Print(Ws, " actions ", cnt, " unseparated left ", Length(todo), " ", todo, "\n");
end;;
DoW("XXXYXXXYxyxxxYYYXyy", [["XYYYXyy","XYYYYXyyy"], ["XYYYXyy","XXXYXXXYxyxxxyxY"]], 12);
DoW("XXXYXXXYxYYYXyyyxxyxY", [["XYXYXYXYXy","XYYYYXyyy"], ["XYXYXYXYXy","XXXYXXXYxyxxxyxY"], ["XYXYXYXYXYXYXy","XYYYYXyyy"], ["XYXYXYXYXYXYXy","XXXYXXXYxyxxxyxY"]], 12);
DoW("XXXYXyxxxYYYXyyyxxyXY", [["XYYYXyy","XYYYYXyyy"], ["XYYYXyy","XXXYXXXYxyxxxyxY"]], 12);
DoW("XXXXYYxYXyyyXyyyXYxxxxy", [["XXXyXXXyxYxxxYxy","XXXXyxxxy"], ["XXXyXXXyxYxxxYxy","XYxYYYxYXyyyXyyy"], ["XXXyxxy","XXXXyxxxy"], ["XXXyxxy","XYxYYYxYXyyyXyyy"], ["XXyyXyyXyyXyy","XXXXyxxxy"], ["XXyyXyyXyyXyy","XYxYYYxYXyyyXyyy"], ["XYXYXyxyxy","XXXXyxxxy"], ["XYXYXyxyxy","XYxYYYxYXyyyXyyy"], ["XYxYXyyXyyXyy","XXXXyxxxy"], ["XYxYXyyXyyXyy","XYxYYYxYXyyyXyyy"], ["XYxYxYxYxY","XXXXyxxxy"], ["XYxYxYxYxY","XYxYYYxYXyyyXyyy"], ["XyXyXyXyXyyy","XXXXyxxxy"], ["XyXyXyXyXyyy","XYxYYYxYXyyyXyyy"], ["XYXYXYXyxyxyxy","XXXXyxxxy"], ["XYXYXYXyxyxyxy","XYxYYYxYXyyyXyyy"], ["XYxYxYxYxYxYXy","XXXXyxxxy"], ["XYxYxYxYxYxYXy","XYxYYYxYXyyyXyyy"], ["XYxYxYxYxYxYxY","XXXXyxxxy"], ["XYxYxYxYxYxYxY","XYxYYYxYXyyyXyyy"]], 12);
DoW("XXXXYYxYYYxyXyyyXyxxxxy", [["XXXyxxy","XXXXyxxxy"], ["XXXyxxy","XYxYYYxYXyyyXyyy"], ["XYXYXyxyxy","XXXXyxxxy"], ["XYXYXyxyxy","XYxYYYxYXyyyXyyy"], ["XYXYXYXyxyxyxy","XXXXyxxxy"], ["XYXYXYXyxyxyxy","XYxYYYxYXyyyXyyy"]], 12);
DoW("XXXYXyxxxYXyyyXYYxxxyXY", [["XXXYXXXYXyxxxyXY","XYYYYXyyy"], ["XXXYXXXYXyxxxyXY","XXXYXXXYxyxxxyxY"], ["XYYXyyy","XYYYYXyyy"], ["XYYXyyy","XXXYXXXYxyxxxyxY"], ["XYYYXYYYXyxyyyxy","XYYYYXyyy"], ["XYYYXYYYXyxyyyxy","XXXYXXXYxyxxxyxY"], ["XYYYXyy","XYYYYXyyy"], ["XYYYXyy","XXXYXXXYxyxxxyxY"], ["XYxYXyXyXy","XYYYYXyyy"], ["XYxYXyXyXy","XXXYXXXYxyxxxyxY"], ["XYxYxYXyXy","XYYYYXyyy"], ["XYxYxYXyXy","XXXYXXXYxyxxxyxY"], ["XYYYXyyyy","XYYYYXyyy"], ["XYYYXyyyy","XXXYXXXYxyxxxyxY"], ["XYxYxYXyXyXyXy","XYYYYXyyy"], ["XYxYxYXyXyXyXy","XXXYXXXYxyxxxyxY"], ["XYxYxYxYXyXyXy","XYYYYXyyy"], ["XYxYxYxYXyXyXy","XXXYXXXYxyxxxyxY"]], 12);
DoW("XXXYXXYYYxyyyxyxxxyxY", [["XXXyXXXyXYxxxYXy","XYYYYXyyy"], ["XXXyXXXyXYxxxYXy","XXXYXXXYxyxxxyxY"]], 12);
PrintTo("round38_twinf_kadj_perm.txt", res);
QUIT;
