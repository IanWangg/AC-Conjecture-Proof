# Round 33, track collins: GAP re-check of explicit permutation certificates "SEP W u t n X(0-based) Y(0-based)"
# (letters applied left to right = GAP's right action, so MappedWord evaluates exactly the checker's permutation).
# Usage: echo 'INFILE:="file.sep";; Read("experiments/round33_collins_sepcheck.g");' | gap -q -o 2g
F:=FreeGroup("a","b");; a:=F.1;; b:=F.2;;
w2f:=function(s) local r,c; r:=One(F);
  for c in s do
    if c='x' then r:=r*a; elif c='X' then r:=r*a^-1; elif c='y' then r:=r*b; elif c='Y' then r:=r*b^-1; fi;
  od; return r; end;;
ok:=0;; bad:=0;;
for line in SplitString(StringFile(INFILE),"\n") do
  f:=SplitString(line," ");
  if Length(f)>4 and f[1]="SEP" then
    n:=Int(f[5]);
    PX:=PermList(List(f{[6..5+n]},s->Int(s)+1)); PY:=PermList(List(f{[6+n..5+2*n]},s->Int(s)+1));
    hom:=MappedWord(w2f(f[2]),[a,b],[PX,PY])=();
    cu:=CycleStructurePerm(MappedWord(w2f(f[3]),[a,b],[PX,PY]));
    ct:=CycleStructurePerm(MappedWord(w2f(f[4]),[a,b],[PX,PY]));
    # cycle structure as list over lengths >= 2; also compare number of fixed points via degree n
    if hom and (cu<>ct or NrMovedPoints(MappedWord(w2f(f[3]),[a,b],[PX,PY]))<>NrMovedPoints(MappedWord(w2f(f[4]),[a,b],[PX,PY]))) then ok:=ok+1;
    else bad:=bad+1; Print("FAIL ",f[2]," ",f[3]," ",f[4],"\n"); fi;
  fi;
od;
Print("GAP: ",ok," valid, ",bad," invalid\n");
QUIT;
