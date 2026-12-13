# Round 33, track collins: GAP re-check of compact cyclic-cover certificates (independent of the Python checker).
# Line: CCCERT W u t Sx=.. Sy=.. m=.. top=i:e,.. Q=n init=perm;perm;.. p=..   (perms as 0-based image lists)
# Semantics (as in round33_collins_cccheck.py): maps compose as (a o b)(w) = a(b(w)); s_{k+r} = s_{k+i1}^e1 o s_{k+i2}^e2 o ..
# (order of `top`); X'(j,w) = (j+1 mod p, w), Y'(j,w) = (j, s_{(-j-m) mod p}(w)) on points j*n+w; X = Sx(X',Y'),
# Y = Sy(X',Y') with words evaluated as composed maps c1 o c2 o ... o cL.  GAP acts on the right (i^(g*h) = (i^g)^h), so
# a composed-map word c1..cL is the GAP product P(cL)*...*P(c1), i.e. MappedWord of the reversed word.
# Checks: W(X,Y) = () and different cycle structures (or numbers of moved points) of u(X,Y), t(X,Y).
# Usage: echo 'INFILE:="file";; Read("experiments/round33_collins_cccheck.g");' | gap -q -o 2g
F:=FreeGroup("a","b");; a:=F.1;; b:=F.2;;
w2f:=function(s) local r,c; r:=One(F);
  for c in s do
    if c='x' then r:=r*a; elif c='X' then r:=r*a^-1; elif c='y' then r:=r*b; elif c='Y' then r:=r*b^-1; fi;
  od; return r; end;;
lev:=function(s,A,B) return MappedWord(w2f(Reversed(s)),[a,b],[A,B]); end;;
kv:=function(f,key) local z; for z in f do if Length(z)>Length(key) and z{[1..Length(key)+1]}=Concatenation(key,"=") then
  return z{[Length(key)+2..Length(z)]}; fi; od; return fail; end;;
ok:=0;; bad:=0;;
for line in SplitString(StringFile(INFILE),"\n") do
  f:=SplitString(line," ");
  if Length(f)>4 and f[1]="CCCERT" then
    n:=Int(kv(f,"Q")); p:=Int(kv(f,"p")); m:=Int(kv(f,"m"));
    top:=List(SplitString(kv(f,"top"),","),z->List(SplitString(z,":"),Int));
    init:=List(SplitString(kv(f,"init"),";"),z->PermList(List(SplitString(z,","),v->Int(v)+1)));
    r:=Length(init);
    s:=ShallowCopy(init);
    for k in [0..p-1] do
      v:=();
      for te in top do v:=s[k+te[1]+1]^te[2]*v; od;     # v := v o g   (g = s_{k+i}^e)
      Add(s,v);
    od;
    periodic:=ForAll([1..r],i->s[p+i]=s[i]);
    N:=p*n;
    LX:=List([0..N-1],q->((QuoInt(q,n)+1) mod p)*n+(q mod n)+1);
    LY:=[];
    for j in [0..p-1] do
      g:=s[((-j-m) mod p)+1];
      for w in [0..n-1] do LY[j*n+w+1]:=j*n+(w+1)^g; od;
    od;
    Xp:=PermList(LX); Yp:=PermList(LY); Unbind(LX); Unbind(LY);
    PX:=lev(kv(f,"Sx"),Xp,Yp); PY:=lev(kv(f,"Sy"),Xp,Yp);
    hom:=lev(f[2],PX,PY)=();
    U:=lev(f[3],PX,PY); T:=lev(f[4],PX,PY);
    sepd:=CycleStructurePerm(U)<>CycleStructurePerm(T) or NrMovedPoints(U)<>NrMovedPoints(T);
    if periodic and hom and sepd then ok:=ok+1; Print("VALID ",f[2]," ",f[3]," ",f[4]," degree ",N,"\n");
    else bad:=bad+1; Print("FAIL ",f[2]," ",f[3]," ",f[4]," periodic ",periodic," hom ",hom," sep ",sepd,"\n"); fi;
  fi;
od;
Print("GAP compact: ",ok," valid, ",bad," invalid\n");
QUIT;
